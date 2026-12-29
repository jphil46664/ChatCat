"""Preview ChatCat locally with python app.py."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial

if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory=str(Path(__file__).resolve().parent))
    print("ChatCat at http://127.0.0.1:5000")
    ThreadingHTTPServer(("127.0.0.1", 5000), handler).serve_forever()
