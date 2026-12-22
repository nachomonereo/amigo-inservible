# -*- coding: utf-8 -*-
"""
Exportador automatizado de PDFs A4 listos para imprenta digital (escala 1:1):
1) Amigo_Inservible_72_Cartas_A4_SOLO_TEXTOS_Sin_Dibujos.pdf (16 págs: 72 cartas SOLO CON TEXTOS sin dibujos + contraportada)
2) Amigo_Inservible_72_Cartas_A4_DobleCara.pdf (16 págs: edición completa ilustrada a doble cara)
3) Amigo_Inservible_Caras_y_1_Contracarta.pdf (9 págs: 8 hojas caras + 1 contraportada)
4) Amigo_Inservible_Modo_Calco_Para_Dibujar_A_Mano.pdf (16 págs: dibujos suaves al 18%)
5) Amigo_Inservible_Reglas_A4.pdf (2 págs: manual ilustrado de LAS REGLAS)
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
        ("Amigo_Inservible_72_Cartas_A4_SOLO_TEXTOS_Sin_Dibujos.pdf", f"{base_url}?printview=1&artmode=blank"),
        ("Amigo_Inservible_72_Cartas_A4_DobleCara.pdf", f"{base_url}?printview=1"),
        ("Amigo_Inservible_Caras_y_1_Contracarta.pdf", f"{base_url}?printview=1&duplex=singleback"),
        ("Amigo_Inservible_Modo_Calco_Para_Dibujar_A_Mano.pdf", f"{base_url}?printview=1&artmode=trace"),
        ("Amigo_Inservible_Reglas_A4.pdf", f"{base_url}?printrules=1"),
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
                "--virtual-time-budget=3500",
                f"--print-to-pdf={tmp_pdf}",
                url,
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            dest = OUT_DIR / filename
            shutil.copy2(tmp_pdf, dest)
            print(f"PDF generado: {dest.name} ({dest.stat().st_size // 1024} KB)")
    finally:
        httpd.shutdown()
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
