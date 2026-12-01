"""Gera a versão instalável (PWA) do SHAPE 30 em docs/ a partir de shape30/index.html.

Uso: python3 shape30/build.py
O GitHub Pages publica a pasta docs/ deste branch.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "shape30" / "index.html").read_text(encoding="utf-8")
head_part, body_part = src.split("<style>", 1)
body_part = "<style>" + body_part

# Na PWA, o próprio app reserva o espaço da barra de status e da barra de gestos do iPhone.
reset = """<style>
:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
body{margin:0}img{max-width:100%}[hidden]{display:none!important}
html{-webkit-user-select:none;user-select:none}input,textarea,.url{-webkit-user-select:text;user-select:text}
</style>"""

html = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{head_part.strip()}
<meta name="apple-mobile-web-app-title" content="SHAPE 30">
<meta name="mobile-web-app-capable" content="yes">
<meta name="description" content="Acompanhe 30 dias de treino com barra, paralelas, elásticos e bicicleta.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
{reset}
<script>window.SHAPE30_PWA = true;</script>
</head>
<body>
{body_part.strip()}
<script>
if ('serviceWorker' in navigator) {{
  window.addEventListener('load', function () {{ navigator.serviceWorker.register('sw.js').catch(function () {{}}); }});
}}
</script>
</body>
</html>
"""
(ROOT / "docs" / "index.html").write_text(html, encoding="utf-8")
print("docs/index.html gerado")
