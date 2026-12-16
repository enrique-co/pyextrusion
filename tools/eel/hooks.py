"""EEL presentation hooks: no scientific calculation or publication side effects."""
import os
import re
import html

def on_config(config):
    if config.extra.get("eel_preview") and os.environ.get("GITHUB_REF") == "refs/heads/main":
        raise RuntimeError("Private EEL preview: release approval and final PDFs required before deploying main.")
    return config

def on_page_content(html_content, page, config, files):
    if not page.meta.get("eel_article"):
        return html_content
    label = "Ver imagen a tamaño completo" if page.meta.get("eel_lang") == "es" else "View full-size image"
    def figure(match):
        img = match.group(1)
        src = re.search(r'\bsrc="([^"]+)"', img)
        alt = re.search(r'\balt="([^"]*)"', img)
        if not src or not alt or "GEO-01-" not in src.group(1):
            return match.group(0)
        return (f'<figure class="eel-figure"><a href="{src.group(1)}" target="_blank" rel="noopener">{img}</a>'
                f'<figcaption>{alt.group(1)}</figcaption><a class="eel-fullsize" href="{src.group(1)}" target="_blank" rel="noopener">{label}</a></figure>')
    return re.sub(r'<p>\s*(<img\b[^>]+/?>)\s*</p>', figure, html_content)

def on_post_page(output, page, config):
    lang = page.meta.get("eel_lang")
    if lang not in {"en", "es"}:
        return output
    # Material's UI stays English, while the article document declares its true language.
    return re.sub(r'(<html\b[^>]*?\blang=")[^"]+(")', lambda m: m.group(1)+lang+m.group(2), output, count=1)
