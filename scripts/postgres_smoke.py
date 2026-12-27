"""Run the PostgreSQL tests of Stockline against a disposable database in a container. Linux with Docker.

    python -m scripts.postgres_smoke

Standard library only. The driver goes to a temporary environment, installed with its hashes. The
container has a random name and password and a port on 127.0.0.1 only, and is always removed.
"""
import os
import secrets
import subprocess
import sys
import tempfile
import time
import venv
from pathlib import Path

STOCKLINE = Path(__file__).resolve().parents[1] / "stockline"
IMAGE = "postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325"


def docker(*arguments, **options):
    return subprocess.run(["docker", *arguments], check=True, capture_output=True, text=True, timeout=300, **options).stdout


def wait_until_ready(name, attempts=60, pause=1):
    # While it creates the database, the image runs a temporary server that listens only on a socket.
    # Asking by TCP avoids taking that one for the real server.
    for _ in range(attempts):
        try:
            return docker("exec", name, "pg_isready", "-h", "127.0.0.1", "-U", "postgres")
        except subprocess.CalledProcessError:
            time.sleep(pause)
    raise RuntimeError("PostgreSQL was not ready in time:\n" + docker("logs", "--tail", "20", name))


def with_database(action):
    """Start PostgreSQL, call the action with its address and remove the container, whatever happens."""
    name, password = "stockline-smoke-" + secrets.token_hex(6), secrets.token_hex(16)
    try:
        # The value travels in the environment, so it does not appear in the list of processes.
        docker("run", "--detach", "--name", name, "--env", "POSTGRES_PASSWORD", "--publish", "127.0.0.1::5432", IMAGE,
               env=dict(os.environ, POSTGRES_PASSWORD=password))
        wait_until_ready(name)
        port = docker("port", name, "5432/tcp").strip().rsplit(":", 1)[1]
        return action("postgresql://postgres:%s@127.0.0.1:%s/postgres" % (password, port))
    finally:
        # --volumes also removes the volume that the image creates for the data.
        subprocess.run(["docker", "rm", "--force", "--volumes", name], capture_output=True, timeout=60)


def run():
    with tempfile.TemporaryDirectory() as folder:
        venv.create(folder, with_pip=True)
        python = str(Path(folder) / "bin" / "python")
        subprocess.run([python, "-m", "pip", "install", "--quiet", "--disable-pip-version-check", "--require-hashes",
                        "-r", str(STOCKLINE / "requirements" / "postgres.txt")], check=True, timeout=300)

        def tests(address):
            return subprocess.run([python, "-W", "error", "-m", "unittest", "discover", "-s", "tests_postgres", "-v"],
                                  cwd=STOCKLINE, env=dict(os.environ, STOCKLINE_TEST_DB=address), timeout=300).returncode
        return with_database(tests)


if __name__ == "__main__":
    code = run()
    print("PostgreSQL smoke: " + ("the tests failed." if code else "the tests passed and the container was removed."))
    sys.exit(code)
