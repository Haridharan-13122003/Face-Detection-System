import markdown
import sys
import os

with open('Project_Documentation.md', 'r', encoding='utf-8') as f:
    text = f.read()

html = markdown.markdown(text, extensions=['tables'])

full_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ font-family: 'Segoe UI', Arial, sans-serif; line-height: 1.6; margin: 40px; color: #333; }}
h1 {{ color: #2c3e50; border-bottom: 2px solid #3f51b5; padding-bottom: 10px; margin-top: 0; }}
h2 {{ color: #3f51b5; border-bottom: 1px solid #eee; padding-bottom: 5px; margin-top: 30px; }}
h3 {{ color: #2c3e50; margin-top: 20px; }}
table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
th {{ background-color: #f5f7fa; font-weight: bold; color: #333; }}
code {{ background-color: #f8f9fa; padding: 2px 4px; border-radius: 4px; font-family: Consolas, monospace; color: #d63384; }}
pre {{ background-color: #f8f9fa; padding: 15px; border-radius: 4px; overflow-x: auto; border: 1px solid #eee; }}
hr {{ border: 0; height: 1px; background: #eee; margin: 30px 0; }}
ul {{ padding-left: 20px; }}
li {{ margin-bottom: 5px; }}
</style>
</head>
<body>
{html}
</body>
</html>
"""

with open('doc.html', 'w', encoding='utf-8') as f:
    f.write(full_html)
