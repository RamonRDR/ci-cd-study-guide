import contextlib
import http.client
import io
import json
import tempfile
import threading
import unittest
from pathlib import Path

from app import __version__
from app.server import main, make_server


class ServerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.server = make_server("127.0.0.1", 0, str(Path(folder.name) / "test.db"))
        self.server.RequestHandlerClass.log_message = lambda *args: None
        thread = threading.Thread(target=self.server.serve_forever)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def call(self, method, path, body=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=10)
        try:
            connection.request(method, path, body)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def move(self, sku, change):
        return self.call("POST", "/movements", json.dumps({"sku": sku, "change": change}))

    def test_flow(self):
        self.assertEqual(self.call("GET", "/health"), (200, {"status": "ok"}))
        self.assertEqual(self.call("GET", "/version"), (200, {"version": __version__}))
        self.assertEqual(self.call("GET", "/stock"), (200, {}))
        self.assertEqual(self.move("BOLT-M8", 10), (201, {"sku": "BOLT-M8", "quantity": 10}))
        self.assertEqual(self.move("BOLT-M8", -4), (201, {"sku": "BOLT-M8", "quantity": 6}))
        self.assertEqual(self.move("BOLT-M8", -7), (409, {"error": "only 6 in stock"}))
        self.assertEqual(self.call("GET", "/stock"), (200, {"BOLT-M8": 6}))

    def test_errors(self):
        self.assertEqual(self.call("GET", "/missing")[0], 404)
        self.assertEqual(self.call("POST", "/missing", "{}")[0], 404)
        self.assertEqual(self.call("POST", "/movements", "{"), (422, {"error": "body must be JSON"}))
        self.assertEqual(self.move("BOLT-M8", 0)[0], 422)
        self.assertEqual(self.call("POST", "/movements", "x" * 5000)[0], 413)


class CommandLineTests(unittest.TestCase):
    def test_version_and_usage(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(["--version"]), 0)
        self.assertEqual(output.getvalue(), "stockline " + __version__ + "\n")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(["--unknown"]), 2)


if __name__ == "__main__":
    unittest.main()
