"""Ask a running Stockline if a deployment worked: python tools/check_deployment.py URL VERSION [--wait SECONDS]

Three questions, in this order: is it healthy, is it the expected version, and does one real operation work?
The operation records one unit of DEPLOY-CHECK and takes it out again, so the stock does not change.
"""

import argparse
import http.client
import json
import sys
import time
import urllib.error
import urllib.request

SKU = "DEPLOY-CHECK"


def ask(url, data=None):
    """Return the status and the JSON of the answer, also when the status is an error."""
    body = None if data is None else json.dumps(data).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, body), timeout=5) as answer:
            return answer.status, json.load(answer)
    except urllib.error.HTTPError as error:
        with error:
            return error.code, json.load(error)


def wait_until_healthy(url, seconds, pause=1):
    deadline = time.monotonic() + seconds
    while True:
        try:
            status, _ = ask(url + "/health")
            found = f"status {status}"
            if status == 200:
                return
        except (OSError, ValueError, http.client.HTTPException) as error:
            found = str(error) or type(error).__name__
        if time.monotonic() >= deadline:
            raise ValueError(f"not healthy after {seconds} seconds: {found}")
        time.sleep(pause)


def check(url, version, seconds):
    """Yield one line for each question that was answered well, or raise ValueError with the first problem."""
    wait_until_healthy(url, seconds)
    yield "healthy"
    status, answer = ask(url + "/version")
    if status != 200 or answer != {"version": version}:
        raise ValueError(f"expected version {version}, found {answer}")
    yield f"version {version}"
    quantities = []
    for change in (1, -1):
        status, answer = ask(url + "/movements", {"sku": SKU, "change": change})
        if status != 201:
            raise ValueError(f"the movement of {change} unit was refused: {status} {answer}")
        quantities.append(answer["quantity"])
    if quantities[0] - quantities[1] != 1:
        raise ValueError(f"the two movements gave the quantities {quantities}")
    yield "one movement in and one out"


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Check a deployment of Stockline from outside.")
    parser.add_argument("url", help="for example: http://127.0.0.1:8090")
    parser.add_argument("version", help="for example: 0.2.0")
    parser.add_argument("--wait", type=int, default=60, help="how many seconds it can take to become healthy")
    options = parser.parse_args(arguments)
    try:
        for line in check(options.url.rstrip("/"), options.version, options.wait):
            print("ok  " + line, flush=True)
    except (OSError, ValueError, http.client.HTTPException) as error:
        print(f"deployment refused: {error}", file=sys.stderr)
        return 1
    print("The deployment works.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
