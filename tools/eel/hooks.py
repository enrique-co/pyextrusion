"""EEL presentation hooks: no scientific calculation or publication side effects."""

import os
import posixpath
import re

from mkdocs.utils import meta


def on_nav(nav, config, files):
    """Use MkDocs navigation order as the publication list, before pages render."""
    catalog = {}
    for entry in nav.pages:
        if not entry.file.src_uri.startswith("engineering-library/"):
            continue
        _, data = meta.get_data(entry.file.content_string)
        if data.get("eel_article"):
            data["category"] = entry.parent.title
            data["source"] = entry.file.src_uri
            catalog.setdefault(data["eel_lang"], []).append(data)
    config.extra["eel_catalog"] = catalog


def on_page_markdown(markdown, page, config, files):
    if "<!-- eel-articles -->" not in markdown:
        return markdown
    folder = posixpath.dirname(page.file.src_uri)
    cards = []
    for item in config.extra["eel_catalog"][page.meta["eel_lang"]]:
        article = posixpath.relpath(item["source"], folder)
        pdf = posixpath.relpath(item["eel_pdf"], folder)
        cards.append(f"""<div class="eel-card" markdown="1">

**{item["article_id"]}** · {item["category"]}

### [{item["title"]}]({article})

{item["description"]}

[PDF]({pdf})

</div>""")
    return markdown.replace("<!-- eel-articles -->", "\n\n".join(cards))


def on_config(config):
    if config.extra.get("eel_preview") and os.environ.get("GITHUB_REF") == "refs/heads/main":
        raise RuntimeError(
            "Private EEL preview: release approval and final PDFs required before deploying main."
        )
    return config


def on_page_content(html_content, page, config, files):
    if not page.meta.get("eel_article"):
        return html_content
    label = (
        "Ver imagen a tamaño completo"
        if page.meta.get("eel_lang") == "es"
        else "View full-size image"
    )
    prefix = f"{page.meta['article_id']}-{page.meta['eel_lang'].upper()}-fig"

    def figure(match):
        img = match.group(1)
        src = re.search(r'\bsrc="([^"]+)"', img)
        alt = re.search(r'\balt="([^"]*)"', img)
        if not src or not alt or not posixpath.basename(src.group(1)).startswith(prefix):
            return match.group(0)
        return (
            f'<figure class="eel-figure"><a href="{src.group(1)}" target="_blank" rel="noopener">{img}</a>'
            f'<figcaption>{alt.group(1)}</figcaption><a class="eel-fullsize" href="{src.group(1)}" target="_blank" rel="noopener">{label}</a></figure>'
        )

    return re.sub(r"<p>\s*(<img\b[^>]+/?>)\s*</p>", figure, html_content)


def on_post_page(output, page, config):
    lang = page.meta.get("eel_lang")
    if lang not in {"en", "es"}:
        return output
    # Material's UI stays English, while the article document declares its true language.
    return re.sub(
        r'(<html\b[^>]*?\blang=")[^"]+(")',
        lambda m: m.group(1) + lang + m.group(2),
        output,
        count=1,
    )
