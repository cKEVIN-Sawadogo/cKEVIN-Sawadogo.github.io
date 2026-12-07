"""Harnais commun : sert le site construit (dist/) et expose son plan."""
import functools
import http.server
import socketserver
import threading
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

import pytest

RACINE = Path(__file__).resolve().parent.parent
DIST = RACINE / "dist"


class _Gestionnaire(http.server.SimpleHTTPRequestHandler):
    """Comme GitHub Pages : 404.html et statut 404 pour une page absente."""

    def log_message(self, *args):
        pass

    def send_error(self, code, message=None, explain=None):
        page = DIST / "404.html"
        if code == 404 and page.exists():
            corps = page.read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
            return
        super().send_error(code, message, explain)


@pytest.fixture(scope="session")
def site_url():
    assert DIST.exists(), "Construire le site d'abord : npm run build"
    gestionnaire = functools.partial(_Gestionnaire, directory=str(DIST))
    serveur = socketserver.ThreadingTCPServer(("127.0.0.1", 0), gestionnaire)
    serveur.daemon_threads = True
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{serveur.server_address[1]}"
    serveur.shutdown()


@pytest.fixture(scope="session")
def urls_du_plan():
    plan = DIST / "sitemap-0.xml"
    assert plan.exists(), "dist/sitemap-0.xml absent"
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    racine = ET.parse(plan).getroot()
    return sorted(urlparse(loc.text).path for loc in racine.findall("s:url/s:loc", ns))
