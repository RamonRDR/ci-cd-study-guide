"""Read a workflow or a composite action and list its problems. Standard library only; nothing is executed.

The reader accepts the part of YAML that this guide uses: indented mappings and lists, plain and
quoted values, [flow, lists], {} and text blocks with |. It refuses the rest instead of guessing.
"""
import json
import re

PINNED = re.compile(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+@[0-9a-f]{40}")
WORKFLOW_KEYS = {"name", "run-name", "on", "permissions", "env", "defaults", "concurrency", "cache-mode", "jobs"}
JOB_KEYS = {"name", "permissions", "needs", "if", "runs-on", "snapshot", "environment", "concurrency", "cache-mode",
            "outputs", "env", "defaults", "steps", "timeout-minutes", "strategy", "continue-on-error", "container",
            "services", "uses", "with", "secrets"}
STEP_KEYS = {"id", "if", "name", "uses", "run", "working-directory", "shell", "with", "env", "continue-on-error",
             "timeout-minutes", "background", "wait", "wait-all", "cancel", "parallel"}
# A job that calls a reusable workflow accepts only these keys, and a composite action has its own.
CALL_KEYS = {"name", "uses", "with", "secrets", "strategy", "needs", "if", "concurrency", "cache-mode", "permissions"}
ACTION_KEYS = {"name", "author", "description", "inputs", "outputs", "runs", "branding"}
ACTIONS = ("uses", "run", "wait", "wait-all", "cancel", "parallel")
IMAGE = re.compile(r"[a-z0-9./_-]+:[A-Za-z0-9._-]+@sha256:[0-9a-f]{64}")
OUTSIDE = re.compile(r"\b(?:github\.event\.[\w.]+|github\.head_ref|github\.ref_name|inputs\.[\w-]+|secrets\.\w+)")
# These triggers run with the permissions and the secrets of the repository, even for a fork.
TRUSTED_TRIGGERS = ("pull_request_target", "workflow_run")
PROPOSED = re.compile(r"github\.(?:event\.(?:pull_request|workflow_run)\.(?:head|merge)|head_ref)|refs/pull/")
KEY = re.compile(r"""("[^"]*"|'[^']*'|[^\s\[\]{}"'#&*!|>%@`,][^:#]*?)\s*:(?:\s+(.*))?$""")


class Unreadable(ValueError):
    """The file is not the YAML that this reader accepts."""

    def __init__(self, number, message):
        super().__init__("line %d: %s" % (number, message))


def strip_comment(text):
    quote = ""
    for index, character in enumerate(text):
        if quote:
            quote = "" if character == quote else quote
        elif character in "\"'" and (index == 0 or text[index - 1] in " [,"):
            quote = character
        elif character == "#" and (index == 0 or text[index - 1] == " "):
            return text[:index].rstrip()
    return text.rstrip()


class Reader:
    def __init__(self, text):
        self.raw = text.splitlines()
        self.lines, self.position = [], 0
        for number, line in enumerate(self.raw, 1):
            self.lines.append((number, len(line) - len(line.lstrip(" ")), strip_comment(line.strip(" "))))

    def peek(self):
        while self.position < len(self.lines) and not self.lines[self.position][2]:
            self.position += 1
        if self.position == len(self.lines):
            return 0, -1, ""
        number, indent, text = self.lines[self.position]
        if text.startswith("\t"):
            raise Unreadable(number, "indent with spaces, not tabs")
        return number, indent, text

    def scalar(self, number, text):
        if text[0] in "\"'":
            if len(text) < 2 or text[-1] != text[0] or text[0] in text[1:-1] or "\\" in text:
                raise Unreadable(number, "this quoted value is not supported: " + text)
            return text[1:-1]
        if text == "{}":
            return {}
        if text[0] == "[":
            if text[-1] != "]" or any(character in text[1:-1] for character in "[]{}"):
                raise Unreadable(number, "this list is not supported: " + text)
            return [self.scalar(number, item.strip()) for item in text[1:-1].split(",") if item.strip()]
        if text[0] in "{&*!%@`|" or re.search(r":(\s|$)", text):
            raise Unreadable(number, "this value is not supported: " + text)
        return text

    def text_block(self, parent):
        lines = []
        while self.position < len(self.raw):
            line = self.raw[self.position]
            if line.strip() and len(line) - len(line.lstrip(" ")) <= parent:
                break
            lines.append(line)
            self.position += 1
        margin = min((len(line) - len(line.lstrip(" ")) for line in lines if line.strip()), default=0)
        return "\n".join(line[margin:].rstrip() for line in lines).strip()

    def node(self, indent):
        """Read the mapping or the list that starts at this indentation."""
        result = None
        while True:
            number, level, text = self.peek()
            if level < indent:
                return result
            if level > indent:
                raise Unreadable(number, "unexpected indentation")
            item = text == "-" or text.startswith("- ")
            if result is None:
                result = [] if item else {}
            if item != isinstance(result, list):
                raise Unreadable(number, "a list and a mapping are mixed at the same level")
            if item:
                rest = text[1:].lstrip()
                if rest and not KEY.fullmatch(rest):
                    self.position += 1
                    result.append(self.scalar(number, rest))
                elif rest:
                    # "- key: value" starts a mapping whose indentation is the one of the key.
                    inner = indent + len(text) - len(rest)
                    self.lines[self.position] = (number, inner, rest)
                    result.append(self.node(inner))
                else:
                    self.position += 1
                    result.append(self.child(indent))
            else:
                self.entry(result, number, indent, text)

    def entry(self, mapping, number, indent, text):
        match = KEY.fullmatch(text)
        if not match:
            raise Unreadable(number, "expected key: value")
        key, value = match[1].strip("\"'"), match[2]
        if key in mapping:
            raise Unreadable(number, "repeated key: " + key)
        self.position += 1
        if not value:
            mapping[key] = self.child(indent)
        elif value[0] == ">":
            raise Unreadable(number, "use | for a block of commands; > joins its lines")
        elif re.fullmatch(r"\|[+-]?", value):
            mapping[key] = self.text_block(indent)
        else:
            mapping[key] = self.scalar(number, value)

    def child(self, indent):
        _, level, text = self.peek()
        if level > indent or (level == indent and (text == "-" or text.startswith("- "))):
            # A list may have the indentation of its key; the items end where the next key starts.
            return self.node(level) if level > indent else self.same_level_list(level)
        return ""

    def same_level_list(self, indent):
        start = self.position
        while self.position < len(self.lines):
            _, level, text = self.lines[self.position]
            if text and (level < indent or (level == indent and not (text == "-" or text.startswith("- ")))):
                break
            self.position += 1
        end, rest = self.position, self.lines
        self.position, self.lines = start, rest[:end]
        result = self.node(indent)
        self.position, self.lines = end, rest
        return result


def load(text):
    reader = Reader(text)
    number, indent, _ = reader.peek()
    if indent < 0:
        raise Unreadable(1, "the file is empty")
    if indent:
        raise Unreadable(number, "unexpected indentation")
    result = reader.node(0)
    if not isinstance(result, dict):
        raise Unreadable(number, "a workflow starts with a key, not with a list")
    return result


def names(value):
    """Triggers and dependencies can be one name, a list or a mapping."""
    return [value] if isinstance(value, str) and value else list(value)


def permission_errors(value, allowed):
    if isinstance(value, str):
        return ["permission not needed: " + (value or "(empty)")]
    if not isinstance(value, dict):
        return ["permissions must be a mapping"]
    return ["permission not needed: %s: %s" % (scope, access) for scope, access in value.items()
            if access not in ("none", allowed.get(scope))]


def commands(step):
    script = step.get("run", "")
    return [line.strip() for line in script.splitlines()] if isinstance(script, str) else []


def lookup(workflow, path):
    """Follow a path like jobs.test.steps.0.if; a list position is a number. Return None if it is missing."""
    value = workflow
    for part in path.split("."):
        if isinstance(value, list) and part.isdigit() and int(part) < len(value):
            value = value[int(part)]
        elif isinstance(value, dict) and part in value:
            value = value[part]
        else:
            return None
    return value


def value_errors(workflow, expected):
    """An exercise can ask for the exact value of some keys; null means that the key must not exist."""
    errors = []
    for path, value in expected.items():
        actual = lookup(workflow, path)
        if actual != value:
            shown = ["(nothing)" if item is None else item if isinstance(item, str) else json.dumps(item)
                     for item in (value, actual)]
            errors.append("%s: expected %s, found %s" % (path, shown[0], shown[1]))
    return errors


def image_errors(job, where):
    services = job.get("services")
    images = dict(services) if isinstance(services, dict) else {}
    if "container" in job:
        images["container"] = job["container"]
    result = []
    for name, value in images.items():
        image = value.get("image", "") if isinstance(value, dict) else value
        if not (isinstance(image, str) and IMAGE.fullmatch(image)):
            result.append("%s: image without a tag and a digest: %s: %s" % (where, name, image))
    return result


def outside_errors(step, where):
    """Text that other people choose must reach a command by env, never inside the script itself."""
    script = step.get("run")
    found = [value for expression in re.findall(r"\$\{\{(.*?)\}\}", script if isinstance(script, str) else "")
             for value in OUTSIDE.findall(expression)]
    return ["%s: %s inside the command: %s" % (where, "secret" if value.startswith("secrets.") else "text from outside", value)
            for value in found]


def step_errors(step, where):
    if not isinstance(step, dict):
        return [where + ": a step must be a mapping"]
    errors = [where + ": unknown key: " + key for key in step if key not in STEP_KEYS]
    if sum(key in step for key in ACTIONS) != 1:
        errors.append(where + ": use exactly one of uses and run")
    action = step.get("uses", "./")
    if not (isinstance(action, str) and (action.startswith("./") or PINNED.fullmatch(action))):
        errors.append("%s: action without a full commit SHA: %s" % (where, action))
    if step.get("continue-on-error") == "true":
        errors.append(where + ": continue-on-error hides a failure")
    if any(re.search(r"\|\|\s*(true|exit 0)\b", line) for line in commands(step)):
        errors.append(where + ": the command ignores its own failure")
    return errors + outside_errors(step, where)


def call_errors(where, job, jobs):
    """A job that calls a reusable workflow: the time limit and the runner belong to the called file."""
    errors = ["%s: this key does not work together with uses: %s" % (where, key) for key in job if key not in CALL_KEYS]
    called = job["uses"]
    if not (isinstance(called, str) and (called.startswith("./") or PINNED.fullmatch(called))):
        errors.append("%s: reusable workflow without a full commit SHA: %s" % (where, called))
    if job.get("secrets") == "inherit":
        errors.append(where + ": secrets: inherit gives every secret")
    return errors + need_errors(where, job, jobs)


def need_errors(where, job, jobs):
    return ["%s: needs a job that does not exist: %s" % (where, needed)
            for needed in names(job.get("needs", [])) if needed not in jobs]


def job_errors(name, job, jobs):
    where = "job " + name
    if not isinstance(job, dict):
        return [where + ": a job must be a mapping"]
    if "uses" in job:
        return call_errors(where, job, jobs)
    errors = ["%s: unknown key: %s" % (where, key) for key in job if key not in JOB_KEYS]
    if not job.get("runs-on"):
        errors.append(where + ": no runs-on")
    timeout = job.get("timeout-minutes")
    if not timeout:
        errors.append(where + ": no timeout-minutes")
    elif not (isinstance(timeout, str) and re.fullmatch(r"[1-9][0-9]{0,2}", timeout)):
        errors.append(where + ": timeout-minutes must be a whole number of minutes")
    errors.extend(need_errors(where, job, jobs))
    if job.get("continue-on-error") == "true":
        errors.append(where + ": continue-on-error hides a failure")
    errors.extend(image_errors(job, where))
    steps = job.get("steps")
    if not isinstance(steps, list):
        return errors + [where + ": no steps"]
    for number, step in enumerate(steps, 1):
        errors.extend(step_errors(step, "%s, step %d" % (where, number)))
    return errors


def command_errors(command, jobs):
    """The command must be a complete line of a step that comes after the checkout of its job."""
    found = False
    for name, job in jobs.items():
        steps = job.get("steps") if isinstance(job, dict) else None
        checked_out = False
        for number, step in enumerate(steps if isinstance(steps, list) else [], 1):
            if not isinstance(step, dict):
                continue
            checked_out = checked_out or str(step.get("uses", "")).startswith("actions/checkout@")
            if command in commands(step):
                found = True
                if not checked_out:
                    return ["job %s, step %d: the code is not on the runner yet" % (name, number)]
    return [] if found else ["missing command: " + command]


def action_errors(action, exercise):
    """A composite action has no triggers and no permissions: it receives those of the job that uses it."""
    errors = ["unknown key: " + key for key in action if key not in ACTION_KEYS]
    errors.extend("missing key: " + key for key in ("name", "description") if not action.get(key))
    runs = action["runs"]
    if not isinstance(runs, dict) or runs.get("using") != "composite" or not isinstance(runs.get("steps"), list):
        return errors + ["runs: expected using: composite and a list of steps"]
    for number, step in enumerate(runs["steps"], 1):
        errors.extend(step_errors(step, "action, step %d" % number))
        if isinstance(step, dict) and "run" in step and not step.get("shell"):
            errors.append("action, step %d: a run of an action needs a shell" % number)
    written = [line for step in runs["steps"] if isinstance(step, dict) for line in commands(step)]
    errors.extend("missing command: " + command for command in exercise.get("commands", ()) if command not in written)
    return errors + value_errors(action, exercise.get("values", {}))


def data_errors(text, exercise):
    """A configuration file that is not a workflow, such as dependabot.yml: only the exact values count."""
    try:
        return value_errors(load(text), exercise.get("values", {}))
    except Unreadable as error:
        return [str(error)]


def workflow_errors(text, exercise=None):
    """List the problems of a workflow. An exercise adds triggers, commands, permissions and exact values."""
    exercise = exercise or {}
    if exercise.get("kind") == "data":
        return data_errors(text, exercise)
    try:
        workflow = load(text)
    except Unreadable as error:
        return [str(error)]
    if "runs" in workflow:
        return action_errors(workflow, exercise)
    errors = ["unknown key: " + key for key in workflow if key not in WORKFLOW_KEYS]
    triggers = names(workflow.get("on", []))
    if not triggers:
        errors.append("no trigger: on")
    errors.extend("missing trigger: " + name for name in exercise.get("triggers", ()) if name not in triggers)
    # Without an exercise, any named permission is accepted; only the general ones are refused.
    given = workflow.get("permissions")
    allowed = exercise.get("permissions")
    if given is None:
        errors.append("permissions are not declared")
    elif allowed is not None or not isinstance(given, dict):
        errors.extend(permission_errors(given, allowed or {}))
    jobs = workflow.get("jobs")
    if not isinstance(jobs, dict) or not jobs:
        return errors + ["no jobs"]
    for name, job in jobs.items():
        errors.extend(job_errors(name, job, jobs))
        if isinstance(job, dict) and "permissions" in job and (allowed is not None or not isinstance(job["permissions"], dict)):
            errors.extend("job %s: %s" % (name, error) for error in permission_errors(job["permissions"], allowed or {}))
    for trigger in (name for name in TRUSTED_TRIGGERS if name in triggers):
        errors.extend("%s downloads the code of a pull request: job %s, step %d" % (trigger, name, number)
                      for name, job in jobs.items() if isinstance(job, dict) and isinstance(job.get("steps"), list)
                      for number, step in enumerate(job["steps"], 1)
                      if isinstance(step, dict) and PROPOSED.search(json.dumps(step.get("with", {})) + str(step.get("run", ""))))
    for command in exercise.get("commands", ()):
        errors.extend(command_errors(command, jobs))
    return errors + value_errors(workflow, exercise.get("values", {}))
