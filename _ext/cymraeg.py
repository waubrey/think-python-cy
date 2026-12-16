"""Cyfieithiadau Cymraeg o labeli'r thema / Welsh labels for the book theme.

sphinx-book-theme has no Welsh translation, so load ours from
locales/cy/LC_MESSAGES/booktheme.po. (Sphinx itself loads sphinx.po.)
"""
from pathlib import Path

from babel.messages.mofile import write_mo
from babel.messages.pofile import read_po
from docutils.utils.smartquotes import smartchars

LOCALES = Path(__file__).resolve().parent.parent / "locales"


def setup(app):
    # docutils has no Welsh rules for curly quotes; use the same as English
    smartchars.quotes.setdefault("cy", smartchars.quotes["en"])

    folder = LOCALES / "cy" / "LC_MESSAGES"
    with open(folder / "booktheme.po", "rb") as po:
        catalog = read_po(po, locale="cy")
    with open(folder / "booktheme.mo", "wb") as mo:
        write_mo(mo, catalog)
    app.add_message_catalog("booktheme", str(LOCALES))
    return {"parallel_read_safe": True, "parallel_write_safe": True}
