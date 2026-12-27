"""Build the Stockline image, run it and check what the guide promises. Linux with Docker.

    python -m scripts.image_smoke

Standard library only. The image and the container have a random name, and both are always removed.
"""
import json
import secrets
import subprocess
import time

from scripts.pipeline_smoke import SOURCE, Checks, call


def docker(*arguments, **options):
    return subprocess.run(["docker", *arguments], check=True, capture_output=True, text=True, timeout=300,
                          **options).stdout.strip()


def wait_until_healthy(name, attempts=60, pause=1):
    for _ in range(attempts):
        state = json.loads(docker("inspect", "--format", "{{json .State}}", name))
        if state["Health"]["Status"] == "healthy":
            return
        if state["Status"] != "running":
            break
        time.sleep(pause)
    raise RuntimeError("Stockline was not healthy in time:\n" + docker("logs", "--tail", "20", name))


def run():
    checks, name = Checks(), "stockline-image-" + secrets.token_hex(6)
    version = source_version()
    try:
        docker("build", "--tag", name, "--build-arg", "VERSION=" + version, "--build-arg", "REVISION=smoke", str(SOURCE))
        labels = json.loads(docker("inspect", "--format", "{{json .Config.Labels}}", name))
        checks.expect("the labels tell the version and the commit",
                      [labels.get("org.opencontainers.image." + key) for key in ("version", "revision")], [version, "smoke"])
        docker("run", "--detach", "--name", name, "--read-only", "--tmpfs", "/data:uid=10001", "--publish", "127.0.0.1::8090", name)
        wait_until_healthy(name)
        port = int(docker("port", name, "8090/tcp").rsplit(":", 1)[1])
        checks.expect("the running version is the one of the source", call(port, "GET", "/version"), (200, {"version": version}))
        checks.expect("one real operation works", call(port, "POST", "/movements", {"sku": "BOLT-M8", "change": 3}),
                      (201, {"sku": "BOLT-M8", "quantity": 3}))
        checks.expect("the process is not root", docker("exec", name, "id", "-u"), "10001")
        checks.expect("the PostgreSQL driver is inside", docker("exec", name, "python", "-c", "import psycopg; print('yes')"), "yes")
        docker("stop", "--time", "20", name)
        checks.expect("the container stops cleanly", docker("inspect", "--format", "{{.State.ExitCode}}", name), "0")
    finally:
        for command in (["rm", "--force", "--volumes", name], ["rmi", "--force", name]):
            subprocess.run(["docker", *command], capture_output=True, timeout=60)
    return checks.passed


def source_version():
    """Read the version where the source keeps it, without importing the app."""
    text = (SOURCE / "app" / "__init__.py").read_text(encoding="utf-8")
    return text.split('__version__ = "')[1].split('"')[0]


if __name__ == "__main__":
    print("Image smoke: %d checks passed." % run())
