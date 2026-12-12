import markdown,re,sys
md=open('INFORME.md').read()
# anexo: cuadro 1 completo con links
anexo=open('datos/tablas.md').read().replace('## Cuadro 1','## Anexo A – Cuadro 1 completo (tramos, horarios y links)').replace('## Cuadro 2','## Anexo B – Cuadro 2 (cálculo detallado)')
md=md+'\n\n<div class="pb"></div>\n\n'+anexo
html=markdown.markdown(md,extensions=['tables'])
css="""@page{size:A4 landscape;margin:11mm}
body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5px;color:#1f2937;line-height:1.4}
h1{font-size:20px;color:#0f3d6e;border-bottom:3px solid #e4572e;padding-bottom:4px}
h2{font-size:15px;color:#0f3d6e;margin-top:16px;border-left:5px solid #e4572e;padding-left:7px}
table{border-collapse:collapse;width:100%;margin:6px 0;font-size:9.3px}
th{background:#0f3d6e;color:#fff;text-align:left;padding:4px}
td{border:1px solid #d1d5db;padding:3px 4px;vertical-align:top}
tr:nth-child(even) td{background:#f3f6fa} tr{break-inside:avoid}
blockquote{background:#fff7ed;border-left:4px solid #f59e0b;margin:6px 0;padding:5px 9px}
a{color:#1d4ed8;word-break:break-all} code{font-size:9px}
.pb{page-break-before:always}"""
open('/tmp/claude-0/s/014409031616/scratchpad/informe.html','w').write(f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>Viaje FuelTech Velopark 2027</title><style>{css}</style></head><body>{html}</body></html>")
