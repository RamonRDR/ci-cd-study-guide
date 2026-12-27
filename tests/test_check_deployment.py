"""The check after a deployment, against small servers that answer well or badly."""
import contextlib
import io
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from stockline.tools import check_deployment


class Service(BaseHTTPRequestHandler):
    """Answers like Stockline 0.2.0 with an empty stock."""
    refuse = False

    def reply(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.reply(200, {"version": "0.2.0"} if self.path == "/version" else {"status": "ok"})

    def do_POST(self):
        change = json.loads(self.rfile.read(int(self.headers["Content-Length"])))["change"]
        if self.refuse:
            return self.reply(409, {"error": "no"})
        self.server.quantity += change
        self.reply(201, {"sku": check_deployment.SKU, "quantity": self.server.quantity})

    def log_message(self, *arguments):
        pass


class CheckDeploymentTests(unittest.TestCase):
    def check(self, version="0.2.0", refuse=False):
        server = ThreadingHTTPServer(("127.0.0.1", 0), type("Handler", (Service,), {"refuse": refuse}))
        server.quantity = 0
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        output = io.StringIO()
        try:
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                code = check_deployment.main(["http://127.0.0.1:%d/" % server.server_port, version, "--wait", "5"])
        finally:
            server.shutdown()
            thread.join()
            server.server_close()
        self.assertEqual(server.quantity, 0, "the check changed the stock")
        return code, output.getvalue().splitlines()

    def test_a_good_deployment(self):
        self.assertEqual(self.check(), (0, ["ok  healthy", "ok  version 0.2.0", "ok  one movement in and one out",
                                            "The deployment works."]))

    def test_another_version(self):
        self.assertEqual(self.check("9.9.9"), (1, ["ok  healthy",
                         "deployment refused: expected version 9.9.9, found {'version': '0.2.0'}"]))

    def test_healthy_but_useless(self):
        code, lines = self.check(refuse=True)
        self.assertEqual((code, lines[-1]), (1, "deployment refused: the movement of 1 unit was refused: 409 {'error': 'no'}"))

    def test_nobody_answers(self):
        output = io.StringIO()
        with contextlib.redirect_stderr(output):
            code = check_deployment.main(["http://127.0.0.1:1", "0.2.0", "--wait", "0"])
        self.assertEqual(code, 1)
        self.assertIn("not healthy after 0 seconds", output.getvalue())


if __name__ == "__main__":
    unittest.main()
