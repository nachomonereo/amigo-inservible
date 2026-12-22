# -*- coding: utf-8 -*-
"""
Exportador automatizado de PDFs A4 a doble cara (escala 1:1 vectorial) y capturas
de verificación visual mediante Google Chrome Headless + servidor HTTP local efímero.
"""
import functools
import http.server
import shutil
import socketserver
import subprocess
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "impresion"
OUT_DIR.mkdir(exist_ok=True)

SCRATCH_DIR = Path(r"C:\Users\nacho\.gemini\antigravity\brain\097c48ff-9c74-4e52-b796-9e647ac21872\scratch")
SCRATCH_DIR.mkdir(parents=True, exist_ok=True)

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def main():
    handler = functools.partial(QuietHandler, directory=str(ROOT))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    base_url = f"http://127.0.0.1:{port}/index.html"
    tmp_dir = Path(tempfile.mkdtemp(prefix="amigo_pdf_"))
    profile_dir = tmp_dir / "profile"

    jobs = [
        ("Amigo_Inservible_72_Cartas_A4_DobleCara.pdf", f"{base_url}?printview=1"),
        ("Amigo_Inservible_Caras_y_1_Contracarta.pdf", f"{base_url}?printview=1&duplex=singleback"),
        ("Amigo_Inservible_Modo_Calco_Para_Dibujar_A_Mano.pdf", f"{base_url}?printview=1&artmode=trace"),
    ]

    try:
        for filename, url in jobs:
            tmp_pdf = tmp_dir / filename
            cmd = [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                f"--user-data-dir={profile_dir}",
                "--no-pdf-header-footer",
                "--virtual-time-budget=3000",
                f"--print-to-pdf={tmp_pdf}",
                url,
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            dest = OUT_DIR / filename
            shutil.copy2(tmp_pdf, dest)
            print(f"PDF generado: {dest.name} ({dest.stat().st_size // 1024} KB)")

        # Capturas PNG para inspección visual de calidad
        screenshots = [
            ("preview_galeria.png", f"{base_url}", "1440,1050"),
            ("preview_pliego_a4.png", f"{base_url}?printview=1", "1100,1550"),
        ]
        for sname, url, win_size in screenshots:
            tmp_png = SCRATCH_DIR / sname
            cmd = [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--user-data-dir={profile_dir}",
                f"--window-size={win_size}",
                "--virtual-time-budget=3000",
                f"--screenshot={tmp_png}",
                url,
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"Captura generada: {tmp_png} ({tmp_png.stat().st_size // 1024} KB)")
    finally:
        httpd.shutdown()
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
