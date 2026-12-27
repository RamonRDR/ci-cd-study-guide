"""Package Stockline the way a pipeline does, run the package and check what the guide promises.

Standard library only. The same source must give the same bytes on every system.
"""
import hashlib
import http.client
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import threading
import zipfile
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "stockline"
# A fixed date and system make the archive reproducible.
STAMP = (2026, 1, 1, 0, 0, 0)
ENTRY_POINT = b"import sys\n\nfrom app.server import main\n\nsys.exit(main())\n"
LISTENING = re.compile(r"stockline (\S+) listening on 127\.0\.0\.1:(\d+)")


def build(source, target):
    """Write a reproducible, runnable zip of the app package and return its SHA-256."""
    files = {"__main__.py": ENTRY_POINT}
    for path in (source / "app").glob("*.py"):
        files["app/" + path.name] = path.read_bytes().replace(b"\r\n", b"\n")
    if len(files) == 1:
        raise ValueError("no app package in " + str(source))
    with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED) as archive:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, STAMP)
            info.create_system = 3
            info.external_attr = 0o644 << 16
            archive.writestr(info, files[name])
    return digest(target)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def call(port, method, path, data=None):
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        connection.request(method, path, None if data is None else json.dumps(data))
        response = connection.getresponse()
        return response.status, json.loads(response.read())
    finally:
        connection.close()


class Checks:
    def __init__(self):
        self.passed = 0

    def expect(self, label, actual, expected):
        if actual != expected:
            raise AssertionError("%s: expected %r, got %r" % (label, expected, actual))
        self.passed += 1
        print("ok  " + label)


def run():
    checks = Checks()
    with tempfile.TemporaryDirectory() as folder:
        first, second = Path(folder) / "a.pyz", Path(folder) / "b.pyz"
        checksum = build(SOURCE, first)
        checks.expect("two builds of the same source are identical", build(SOURCE, second), checksum)
        # -I keeps the current folder and PYTHON* variables out, so only the package can answer.
        command = [sys.executable, "-I", str(first)]
        version = subprocess.run(command + ["--version"], capture_output=True, text=True,
                                 timeout=30, check=True).stdout.split()[1]
        environment = dict(os.environ, STOCKLINE_HOST="127.0.0.1", STOCKLINE_PORT="0",
                           STOCKLINE_DB=str(Path(folder) / "smoke.db"))
        process = subprocess.Popen(command, stdout=subprocess.PIPE, text=True, env=environment, cwd=folder)
        # A server that never answers ends the read below instead of blocking the job.
        watchdog = threading.Timer(60, process.kill)
        watchdog.start()
        try:
            line = process.stdout.readline()
            match = LISTENING.match(line)
            if not match:
                raise AssertionError("the package did not start: %r" % line)
            port = int(match[2])
            checks.expect("the running version is the packaged one",
                          call(port, "GET", "/version"), (200, {"version": version}))
            checks.expect("the service is healthy", call(port, "GET", "/health"), (200, {"status": "ok"}))
            checks.expect("one real operation works",
                          call(port, "POST", "/movements", {"sku": "BOLT-M8", "change": 3}),
                          (201, {"sku": "BOLT-M8", "quantity": 3}))
            if os.name == "posix":
                process.send_signal(signal.SIGTERM)
                process.communicate(timeout=30)
                checks.expect("the service stops cleanly on SIGTERM", process.returncode, 0)
            else:
                print("--  clean stop not checked: this system has no SIGTERM handler")
        finally:
            watchdog.cancel()
            if process.poll() is None:
                process.kill()
            process.communicate()
        with first.open("ab") as handle:
            handle.write(b"changed")
        checks.expect("a changed package no longer matches its checksum", digest(first) != checksum, True)
        print("sha256 " + checksum)
    return checks.passed


if __name__ == "__main__":
    print("Pipeline smoke: %d checks passed." % run())
