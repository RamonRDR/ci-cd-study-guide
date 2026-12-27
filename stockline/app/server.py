"""HTTP layer of Stockline (standard library only)."""
import json
import os
import signal
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from app import __version__
from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movement

MAX_BODY = 4096


class Handler(BaseHTTPRequestHandler):
    stock = None

    def reply(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/version":
            return self.reply(200, {"version": __version__})
        if self.path not in ("/health", "/stock"):
            return self.reply(404, {"error": "not found"})
        # Health reads the database too: a process that cannot reach its data is not healthy.
        quantities = self.stock.quantities()
        return self.reply(200, {"status": "ok"} if self.path == "/health" else quantities)

    def do_POST(self):
        length = self.headers.get("Content-Length", "")
        if not (length.isascii() and length.isdigit()) or int(length) > MAX_BODY:
            self.close_connection = True
            return self.reply(413, {"error": "send Content-Length up to %d" % MAX_BODY})
        body = self.rfile.read(int(length))
        if self.path != "/movements":
            return self.reply(404, {"error": "not found"})
        try:
            sku, change = check_movement(json.loads(body))
            quantity = self.stock.move(sku, change)
        except InvalidMovement as error:
            return self.reply(422, {"error": str(error)})
        except ValueError:
            return self.reply(422, {"error": "body must be JSON"})
        except NotEnoughStock as error:
            return self.reply(409, {"error": str(error)})
        return self.reply(201, {"sku": sku, "quantity": quantity})

    def log_message(self, format, *args):
        print("%s %s" % (self.address_string(), format % args), flush=True)


def make_server(host, port, database):
    handler = type("StocklineHandler", (Handler,), {"stock": Stock(database)})
    return ThreadingHTTPServer((host, port), handler)


def main(arguments=None):
    arguments = sys.argv[1:] if arguments is None else arguments
    if arguments == ["--version"]:
        print("stockline " + __version__)
        return 0
    if arguments:
        print("usage: stockline [--version]", file=sys.stderr)
        return 2
    server = make_server(os.environ.get("STOCKLINE_HOST", "127.0.0.1"),
                         int(os.environ.get("STOCKLINE_PORT", "8090")),
                         os.environ.get("STOCKLINE_DB", "stockline.db"))

    def stop(signum, frame):
        # shutdown() waits for the serving loop, so it cannot run in this same thread.
        threading.Thread(target=server.shutdown).start()

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    print("stockline %s listening on %s:%d" % ((__version__,) + server.server_address[:2]), flush=True)
    server.serve_forever()
    server.server_close()
    print("stockline stopped", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
