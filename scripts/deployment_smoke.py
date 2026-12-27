"""Deploy Stockline with Compose, deploy a bad version, find it and roll back. Linux with Docker.

    python -m scripts.deployment_smoke

Standard library only. The project, its volume and the images have a random name, and are always removed.
"""
import os
import secrets
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from scripts.image_smoke import docker, source_version
from scripts.pipeline_smoke import SOURCE, Checks, call

NEXT = "9.9.9"
# Healthy, with the right version, and useless: only the real operation finds this defect.
DEFECT = ("quantity = row.fetchone()[0] + change", 'raise RuntimeError("planted defect")')


def edit(path, old, new):
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise ValueError("the planted defect does not fit " + path.name)
    path.write_text(text.replace(old, new), encoding="utf-8")


def compose(project, image, *arguments):
    environment = dict(os.environ, STOCKLINE_IMAGE=image, STOCKLINE_PORT="0")
    return docker("compose", "--project-name", project, "--file", str(SOURCE / "compose.yaml"), *arguments, env=environment)


def deploy(project, image):
    """Put this image in the air and return the port that it received."""
    compose(project, image, "up", "--detach", "--wait", "--wait-timeout", "60")
    return int(compose(project, image, "port", "api", "8090").rsplit(":", 1)[1])


def check(port, version):
    """Run the learner's own check, as a pipeline does, and return its exit code and what it says."""
    result = subprocess.run([sys.executable, str(SOURCE / "tools" / "check_deployment.py"), "http://127.0.0.1:%d" % port, version],
                            capture_output=True, text=True, timeout=120)
    return result.returncode, (result.stdout + result.stderr).splitlines()[-1]


def run():
    checks, project, version = Checks(), "stockline-deploy-" + secrets.token_hex(6), source_version()
    good, bad = project + ":good", project + ":bad"
    with tempfile.TemporaryDirectory() as folder:
        copy = shutil.copytree(SOURCE, Path(folder) / "stockline", ignore=shutil.ignore_patterns("__pycache__", "*.db", "dist"))
        edit(copy / "app" / "__init__.py", version, NEXT)
        edit(copy / "app" / "stock.py", *DEFECT)
        try:
            docker("build", "--tag", good, str(SOURCE))
            docker("build", "--tag", bad, str(copy))
            port = deploy(project, good)
            checks.expect("the first deployment works", check(port, version), (0, "The deployment works."))
            call(port, "POST", "/movements", {"sku": "BOLT-M8", "change": 10})
            port = deploy(project, bad)
            checks.expect("the bad version is healthy and says its version",
                          (call(port, "GET", "/health")[0], call(port, "GET", "/version")[1]), (200, {"version": NEXT}))
            checks.expect("the check after the deployment refuses it", check(port, NEXT)[0], 1)
            port = deploy(project, good)
            checks.expect("the rollback works", check(port, version), (0, "The deployment works."))
            checks.expect("the data of before the bad version is still there",
                          call(port, "GET", "/stock"), (200, {"BOLT-M8": 10, "DEPLOY-CHECK": 0}))
        finally:
            environment = dict(os.environ, STOCKLINE_IMAGE=good)
            for command in (["compose", "--project-name", project, "--file", str(SOURCE / "compose.yaml"), "down", "--volumes"],
                            ["rmi", "--force", good, bad]):
                subprocess.run(["docker", *command], capture_output=True, timeout=120, env=environment)
    return checks.passed


if __name__ == "__main__":
    print("Deployment smoke: %d checks passed." % run())
