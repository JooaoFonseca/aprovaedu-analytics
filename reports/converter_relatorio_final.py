import markdown

with open('relatorio_final.md', encoding='utf-8') as f:
    texto_md = f.read()

corpo_html = markdown.markdown(texto_md, extensions=['tables'])

html_completo = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ font-family: Arial, sans-serif; max-width: 850px; margin: 2rem auto; line-height: 1.5; color: #222; }}
  img {{ max-width: 100%; display: block; margin: 1rem 0; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; }}
  th, td {{ border: 1px solid #ccc; padding: 6px 10px; text-align: left; }}
  th {{ background-color: #f0f0f0; }}
  h1, h2, h3 {{ color: #1a1a2e; }}
</style>
</head>
<body>
{corpo_html}
</body>
</html>"""

with open('relatorio_final.html', 'w', encoding='utf-8') as f:
    f.write(html_completo)

print('HTML gerado: relatorio_final.html')