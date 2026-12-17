"""Cyfieithiadau Cymraeg o labeli'r thema / Welsh labels for the book theme.

sphinx-book-theme has no Welsh translation, so load ours from
locales/cy/LC_MESSAGES/booktheme.po. (Sphinx itself loads sphinx.po.)

A few labels are written straight into the theme's templates and the copy
button's script, where a .po file cannot reach them. Those are replaced in the
finished pages at the end of the build.

Also adds the button that downloads the whole book. The files themselves are
made by scripts/llyfr_cyfan.py.
"""
import json
import re
from pathlib import Path

from babel.messages.mofile import write_mo
from babel.messages.pofile import read_po
from docutils.utils.smartquotes import smartchars
from sphinx.util import logging

logger = logging.getLogger(__name__)

LOCALES = Path(__file__).resolve().parent.parent / "locales"

# Fixed labels in the pages: English attribute -> Welsh attribute
PAGE_LABELS = {
    'title="Toggle primary sidebar"': 'title="Dangos neu guddio\'r prif far ochr"',
    'title="Toggle secondary sidebar"': 'title="Dangos neu guddio cynnwys y dudalen"',
    '<nav class="bd-links bd-docs-nav" aria-label="Main">':
        '<nav class="bd-links bd-docs-nav" aria-label="Prif ddewislen">',
    '<nav aria-label="Page">': '<nav aria-label="Cynnwys y dudalen">',
}

# The copy button on code blocks
COPY_LABELS = {
    "copy": "Copïo",
    "copy_to_clipboard": "Copïo i'r clipfwrdd",
    "copy_success": "Wedi'i gopïo!",
    "copy_failure": "Methwyd copïo",
}

# The whole-book download button: format -> icon
BOOK = "lawrlwytho/meddyliwch-yn-python"
BOOK_FORMATS = {
    ".pdf": "fas fa-file-pdf",
    ".epub": "fas fa-tablet-screen-button",
    ".mobi": "fas fa-tablet-screen-button",
    ".md": "fas fa-file",
}


def add_book_button(app, pagename, templatename, context, doctree):
    """Add a menu for downloading the whole book, beside the page's own."""
    if "header_buttons" not in context:
        return
    links = [
        {
            "type": "link",
            "url": context["pathto"](BOOK + suffix, 1),
            "text": suffix,
            "tooltip": f"Lawrlwytho'r llyfr cyfan ({suffix})",
            "icon": icon,
            "label": "download-book-button",
        }
        for suffix, icon in BOOK_FORMATS.items()
    ]
    context["header_buttons"].append(
        {
            "type": "group",
            "tooltip": "Lawrlwytho'r llyfr cyfan",
            "icon": "fas fa-book",
            "buttons": links,
            "label": "download-book-buttons",
        }
    )


def translate_output(app, exception):
    """Put the Welsh labels into the finished pages."""
    if exception or app.builder.format != "html":
        return
    outdir = Path(app.outdir)

    found = set()
    for page in outdir.rglob("*.html"):
        old = new = page.read_text(encoding="utf-8")
        for english, welsh in PAGE_LABELS.items():
            if english in new or welsh in new:
                found.add(english)
            new = new.replace(english, welsh)
        # Save the book files rather than opening them in a new tab
        new = re.sub(rf'(href="[^"]*{BOOK}\.\w+") target="_blank"', r"\1 download", new)
        if new != old:
            page.write_text(new, encoding="utf-8")
    for english in PAGE_LABELS.keys() - found:
        logger.warning("cymraeg: label not found in any page: %s", english)

    script = outdir / "_static" / "copybutton.js"
    start = "const messages = {\n"
    text = script.read_text(encoding="utf-8") if script.exists() else ""
    if "'cy': " in text:
        return
    if start not in text:
        logger.warning("cymraeg: could not translate the copy button")
        return
    labels = json.dumps(COPY_LABELS, ensure_ascii=False)
    script.write_text(
        text.replace(start, f"{start}  'cy': {labels},\n", 1), encoding="utf-8"
    )


def setup(app):
    # docutils has no Welsh rules for curly quotes; use the same as English
    smartchars.quotes.setdefault("cy", smartchars.quotes["en"])

    folder = LOCALES / "cy" / "LC_MESSAGES"
    with open(folder / "booktheme.po", "rb") as po:
        catalog = read_po(po, locale="cy")
    with open(folder / "booktheme.mo", "wb") as mo:
        write_mo(mo, catalog)
    app.add_message_catalog("booktheme", str(LOCALES))
    # after the theme has added its own buttons (priority 501)
    app.connect("html-page-context", add_book_button, priority=502)
    app.connect("build-finished", translate_output)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
