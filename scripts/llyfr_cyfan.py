"""Creu'r llyfr cyfan i'w lawrlwytho / Build the whole book for download.

    python scripts/llyfr_cyfan.py

Writes the complete book, with its cover, as PDF, EPUB, MOBI and Markdown into
_build/html/lawrlwytho, where the website's download button looks for them.
Run it after `jupyter-book build .`.

Needs pandoc, Calibre (ebook-convert) and Google Chrome, plus the Python
packages pypdf and Pillow.
"""
import html
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from urllib.parse import unquote

import yaml
from PIL import Image, ImageChops
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_build" / "html" / "lawrlwytho"
NAME = "meddyliwch-yn-python"
COVER = ROOT / "clawr" / "clawr.png"
STYLES = ROOT / "scripts"

SITE = "https://waubrey.github.io/think-python-cy/"
TITLE = "Meddyliwch yn Python"
SUBTITLE = "Sut i Feddwl fel Gwyddonydd Cyfrifiadurol"
AUTHOR = "Allen B. Downey"
TRANSLATOR = "Wayne Aubrey"
LICENCE = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
CREDITS = f"""\
Cyfieithiad Cymraeg o [*Think Python*, 3ydd argraffiad](https://allendowney.github.io/ThinkPython/index.html),
gan [Allen B. Downey](https://allendowney.com). Cyfieithwyd gan Wayne Aubrey.

Hawlfraint © 2024 Allen B. Downey. Trwydded testun:
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International]({LICENCE}).

Darllenwch y llyfr ar-lein: <{SITE}>
"""

FENCE = re.compile(r"^([ \t]*)(`{3,})(.*?)\n(.*?)^\1\2[ \t]*$\n?", re.S | re.M)
ROLE = re.compile(r"\{(term|ref)\}`([^`<]+?)(?:\s*<([^`>]+)>)?`")


def run(*cmd, **kwargs):
    """Run an external command, stopping the script if it fails.

    Args:
        *cmd: The program and its arguments. Each is converted to a string.
        **kwargs: Extra options passed on to ``subprocess.run``.

    Raises:
        subprocess.CalledProcessError: If the command exits with an error.
    """
    subprocess.run([str(c) for c in cmd], check=True, **kwargs)


def slug(term):
    """Return the link target used for a glossary term.

    Args:
        term: The Welsh headword, such as ``"tŵpl"``.

    Returns:
        An ASCII identifier, such as ``"term-twpl"``.
    """
    text = unicodedata.normalize("NFKD", term).encode("ascii", "ignore").decode()
    return "term-" + re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


# ---------------------------------------------------------------- the source


def chapter_files():
    """List the chapter files in book order, leaving out the glossary.

    Returns:
        The paths named in ``_toc.yml``, starting with the preface.
    """
    toc = yaml.safe_load((ROOT / "_toc.yml").read_text(encoding="utf-8"))
    files = [toc["root"]]
    files += [c["file"] for p in toc["parts"] for c in p["chapters"]]
    return [ROOT / f"{f}.md" for f in files if f != "glossary"]


def read_glossary():
    """Read the terms from ``glossary.md``.

    Returns:
        A list of ``(Welsh term, English equivalent)`` pairs, in file order.
    """
    text = (ROOT / "glossary.md").read_text(encoding="utf-8")
    body = re.search(r"```\{glossary\}\n(.*?)```", text, re.S)[1]
    entries = [e.split("\n") for e in body.strip().split("\n\n")]
    return [(e[0].strip(), " ".join(x.strip() for x in e[1:])) for e in entries]


def section_titles(files):
    """Map each section label to the heading that follows it.

    Args:
        files: The chapter files to search for ``(label)=`` lines.

    Returns:
        A dictionary of label to heading text. Labels that come before a
        paragraph rather than a heading are left out.
    """
    titles = {}
    for f in files:
        for m in re.finditer(
            r"^\(([\w-]+)\)=\n+#+ +(.+)$", f.read_text(encoding="utf-8"), re.M
        ):
            titles[m[1]] = m[2].strip()
    return titles


def clean_chapter(path, number, titles, glossary, plain):
    """Turn one MyST chapter into ordinary Markdown.

    Args:
        path: The chapter file.
        number: The chapter number, where 0 is the preface.
        titles: Section headings by label, from ``section_titles``.
        glossary: The set of Welsh terms in the glossary.
        plain: If true, return portable Markdown for the .md download.
            Otherwise return Pandoc Markdown, with technical terms linked
            to the glossary.

    Returns:
        The converted text of the chapter.

    Raises:
        SystemExit: If the chapter uses a term that is not in the glossary,
            or a directive that this script cannot convert.
    """
    text = path.read_text(encoding="utf-8")
    # The credit and licence at the foot of each chapter go at the front instead
    text = re.sub(r"\n---\n+\[Think Python: 3rd Edition\].*\Z", "\n", text, flags=re.S)

    def role(m):
        """Convert one ``{term}`` or ``{ref}`` role."""
        kind, shown, target = m[1], m[2].strip(), m[3]
        if kind == "ref":
            label = target or shown
            return f"[{shown if target else titles[label]}](#{label})"
        head = " ".join((target or shown).split())
        if head not in glossary:
            sys.exit(f"{path.name}: '{head}' is not in the glossary")
        return shown if plain else f"[{shown}](#{slug(head)}){{.term}}"

    def prose(part):
        """Convert the roles, labels and headings in text outside code blocks."""
        part = ROLE.sub(role, part)
        part = re.sub(r"\]\((section_\w+)\)", r"](#\1)", part)
        if plain:
            return re.sub(r"^\(([\w-]+)\)=\n+", r'<a id="\1"></a>\n\n', part, flags=re.M)
        part = re.sub(
            r"^\(([\w-]+)\)=\n+(#+ .+)$", r"\2 {#\1}", part, flags=re.M
        )
        # a label before a paragraph rather than a heading
        part = re.sub(r"^\(([\w-]+)\)=\n+", r"[]{#\1}", part, flags=re.M)
        if number == 0:  # the preface has no chapter or section numbers
            part = re.sub(r"^(#+ [^{\n]+)$", r"\1 {.unnumbered}", part, flags=re.M)
        return part

    def fence(m):
        """Convert one fenced block, leaving ordinary code unchanged."""
        info = m[3].strip()
        if info.startswith("{image}"):
            return ""  # only the cover, which has its own page
        if info.startswith("{note}"):
            note = prose(m[4]).strip()
            if plain:
                return "> " + note.replace("\n", "\n> ") + "\n"
            return f"::: note\n{note}\n:::\n"
        if info.startswith("{"):
            sys.exit(f"{path.name}: don't know how to convert {info}")
        return m[0]

    out, pos = [], 0
    for m in FENCE.finditer(text):
        out += [prose(text[pos : m.start()]), fence(m)]
        pos = m.end()
    out.append(prose(text[pos:]))
    text = "".join(out).strip() + "\n"

    anchor = f"pennod-{number}" if number else "rhagair"
    heading, rest = text.split("\n", 1)
    if plain:
        prefix = f"{number}. " if number else ""
        return f'<a id="{anchor}"></a>\n\n# {prefix}{heading[2:]}\n{rest}'
    extra = " .unnumbered" if number == 0 else ""
    heading = re.sub(r" \{.*\}$", "", heading)
    return f"{heading} {{#{anchor}{extra}}}\n{rest}"


def build_source(plain):
    """Convert every chapter and add the glossary at the end.

    Args:
        plain: Whether to make portable Markdown; see ``clean_chapter``.

    Returns:
        A list with the text of each chapter, then of the glossary.
    """
    files = chapter_files()
    titles = section_titles(files)
    entries = read_glossary()
    heads = {term for term, _ in entries}
    chapters = [
        clean_chapter(f, i, titles, heads, plain) for i, f in enumerate(files)
    ]
    ordered = sorted(entries, key=lambda e: slug(e[0]))
    if plain:
        rows = "\n".join(f"| {t} | {e} |" for t, e in ordered)
        chapters.append(
            '<a id="rhestr-termau"></a>\n\n# Rhestr Termau\n\n'
            f"| Cymraeg | English |\n| --- | --- |\n{rows}\n"
        )
        return chapters
    rows = "\n".join(f"[{t}]{{#{slug(t)}}}\n:   {e}\n" for t, e in ordered)
    chapters.append(f"# Rhestr Termau {{#rhestr-termau .unnumbered}}\n\n{rows}")
    return chapters


# --------------------------------------------------------------- the formats

READ = "markdown-implicit_figures"
META = [
    "--metadata", f"title={TITLE}",
    "--metadata", "lang=cy",
    "--metadata", "toc-title=Cynnwys",
]


def make_markdown(target):
    """Write the whole book as a single Markdown file.

    Args:
        target: The .md file to write.
    """
    chapters = build_source(plain=True)
    contents = []
    for c in chapters:
        anchor = re.search(r'<a id="([^"]+)"', c)[1]
        contents.append(f"- [{re.search(r'^# (.+)$', c, re.M)[1]}](#{anchor})")
    front = (
        f"![Clawr: {TITLE}]({SITE}lawrlwytho/clawr.png)\n\n"
        f"# {TITLE}\n\n**{SUBTITLE}**\n\n{CREDITS}\n"
        "## Cynnwys\n\n" + "\n".join(contents) + "\n"
    )
    target.write_text("\n\n".join([front, *chapters]), encoding="utf-8")


def make_epub(source, target, extra=()):
    """Write the whole book as an EPUB.

    Args:
        source: The book as a Pandoc Markdown file.
        target: The .epub file to write.
        extra: Any further Pandoc options.
    """
    run(
        "pandoc", source, "-f", READ, "-t", "epub3", "-o", target, *META,
        "--metadata", f"subtitle={SUBTITLE}",
        "--metadata", f"author={AUTHOR}",
        "--metadata", f"contributor={TRANSLATOR} (cyfieithydd)",
        "--metadata", f"rights=CC BY-NC-SA 4.0 ({LICENCE})",
        "--metadata", f"identifier={SITE}",
        "--epub-cover-image", COVER, "--css", STYLES / "epub.css",
        "--number-sections", "--toc", "--toc-depth=2", "--split-level=1",
        "--mathml", *extra,
    )


def chrome(*args):
    """Run Google Chrome, or Chromium, without a window.

    Args:
        *args: Chrome options, followed by the address of the page to open.

    Raises:
        SystemExit: If Chrome is not installed.
        subprocess.CalledProcessError: If Chrome exits with an error.
        subprocess.TimeoutExpired: If Chrome takes more than five minutes.
    """
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chrome"):
        if path := shutil.which(name):
            break
    else:
        sys.exit("Google Chrome is needed to make the PDF")
    with tempfile.TemporaryDirectory() as profile:
        run(
            path, "--headless", "--disable-gpu", "--no-sandbox",
            f"--user-data-dir={profile}", "--hide-scrollbars", *args,
            stderr=subprocess.DEVNULL, timeout=300,
        )


def add_math_images(text, tmp):
    """Replace the harder formulas with pictures.

    MOBI has no maths support. Displayed formulas and fractions become
    pictures, and simpler inline maths is left for Pandoc to convert.

    Args:
        text: The book as Pandoc Markdown.
        tmp: A temporary folder for the pictures.

    Returns:
        The text with those formulas replaced by image links.
    """
    done = {}

    def picture(m):
        """Return an image link for one formula, or the formula if it is simple."""
        tex = m[0]
        if not tex.startswith("$$") and "\\frac" not in tex:
            return tex
        if tex not in done:
            n = len(done)
            page, shot = tmp / f"math{n}.html", tmp / f"math{n}.png"
            page.write_text(
                '<meta charset="utf-8"><body style="margin:40px;font-size:20px">'
                + subprocess.run(
                    ["pandoc", "-f", READ, "-t", "html", "--mathml"],
                    input=tex, capture_output=True, text=True, check=True,
                ).stdout,
                encoding="utf-8",
            )
            chrome(
                f"--screenshot={shot}", "--window-size=900,300",
                "--force-device-scale-factor=2", page.as_uri(),
            )
            image = Image.open(shot).convert("RGB")
            blank = Image.new("RGB", image.size, "white")
            box = ImageChops.difference(image, blank).getbbox()
            image.crop(box).save(shot)
            done[tex] = (shot, (box[2] - box[0]) // 2)
        shot, width = done[tex]
        alt = "fformiwla"
        return f"![{alt}]({shot}){{width={width}px}}"

    parts, pos = [], 0
    math = re.compile(r"\$\$.+?\$\$|(?<![\\$])\$[^$\n]+\$", re.S)
    for m in FENCE.finditer(text):
        parts += [math.sub(picture, text[pos : m.start()]), m[0]]
        pos = m.end()
    parts.append(math.sub(picture, text[pos:]))
    return "".join(parts)


def make_mobi(text, target, tmp):
    """Write the whole book as a MOBI, by way of an EPUB.

    Args:
        text: The book as Pandoc Markdown.
        target: The .mobi file to write.
        tmp: A temporary folder for the files made along the way.
    """
    source, epub = tmp / "mobi.md", tmp / "mobi.epub"
    source.write_text(add_math_images(text, tmp), encoding="utf-8")
    make_epub(source, epub, extra=("--css", STYLES / "mobi.css"))
    run(
        "ebook-convert", epub, target, "--mobi-file-type", "both",
        "--no-inline-toc", "--language", "cy", "--authors", AUTHOR,
        stdout=subprocess.DEVNULL,
    )


def toc_pages(pdf):
    """Find the page that each internal link in a PDF leads to.

    Args:
        pdf: The PDF file to read.

    Returns:
        A dictionary of link target to page number, counting from 1.
    """
    reader = PdfReader(pdf)
    dests = reader.named_destinations
    pages = {}
    for page in reader.pages:
        for ref in page.get("/Annots") or []:
            link = ref.get_object()
            name = link.get("/Dest") or (link.get("/A") or {}).get("/D")
            if str(name) in dests:
                number = reader.get_destination_page_number(dests[str(name)])
                pages[unquote(str(name).lstrip("/"))] = number + 1
    return pages


def make_pdf(source, target, tmp):
    """Write the whole book as a PDF.

    The book is printed twice: once to find out which page each section
    falls on, then again with those page numbers in the contents.

    Args:
        source: The book as a Pandoc Markdown file.
        target: The .pdf file to write.
        tmp: A temporary folder for the files made along the way.

    Raises:
        SystemExit: If a contents entry has no page number, or if adding the
            numbers changes which page something is on.
    """
    page = tmp / "llyfr.html"
    shutil.copy(COVER, tmp / "clawr.png")
    credits = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "html"],
        input=CREDITS, capture_output=True, text=True, check=True,
    ).stdout
    front = tmp / "front.html"
    front.write_text(
        f'<section class="cover"><img src="clawr.png" alt="{TITLE}"></section>\n'
        f'<section class="title-page"><h1>{TITLE}</h1><p class="subtitle">'
        f'{SUBTITLE}</p><p class="author">{AUTHOR}</p><p class="translator">'
        f"Cyfieithiad Cymraeg gan {TRANSLATOR}</p>"
        f'<div class="credits">{credits}</div></section>\n',
        encoding="utf-8",
    )
    template = tmp / "template.html"
    template.write_text(
        '<!DOCTYPE html>\n<html lang="cy"><head><meta charset="utf-8">'
        "<title>$title$</title><style>$highlighting-css$</style>"
        "$for(css)$<link rel=\"stylesheet\" href=\"$css$\">$endfor$</head><body>"
        '$for(include-before)$$include-before$$endfor$<nav id="TOC">'
        "<h1>$toc-title$</h1>$toc$</nav>$body$</body></html>",
        encoding="utf-8",
    )
    run(
        "pandoc", source, "-f", READ, "-t", "html5", "-o", page, *META,
        "--standalone", "--embed-resources", "--template", template,
        "--css", STYLES / "pdf.css", "--include-before-body", front,
        "--resource-path", tmp, "--number-sections", "--toc", "--toc-depth=2",
        "--mathml",
    )
    text = page.read_text(encoding="utf-8")

    def print_pdf(numbers):
        """Print the book with the given page numbers in its contents."""
        def number(m):
            """Add the page number to one contents entry."""
            name = unquote(html.unescape(m[2]))
            page_number = numbers.get(name, "000")
            return (
                f'{m[1]}<span>{m[3]}</span>'
                f'<span class="page">{page_number}</span></a>'
            )

        start, end = text.index('<nav id="TOC">'), text.index("</nav>")
        toc = re.sub(r'(<a href="#([^"]+)"[^>]*>)(.*?)</a>', number, text[start:end], flags=re.S)
        page.write_text(text[:start] + toc + text[end:], encoding="utf-8")
        chrome(
            f"--print-to-pdf={target}", "--no-pdf-header-footer",
            "--generate-pdf-document-outline", page.as_uri(),
        )

    # Print once to find the page numbers, then again with them in the contents
    print_pdf({})
    pages = toc_pages(target)
    print_pdf(pages)
    if toc_pages(target) != pages:
        sys.exit("The page numbers in the PDF contents did not settle")
    missing = [x for x in re.findall(r'class="page">(\d+)<', page.read_text()) if x == "000"]
    if missing:
        sys.exit(f"{len(missing)} contents entries have no page number")


def main():
    """Make all four formats and report their sizes."""
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        text = "\n\n".join(build_source(plain=False))
        source = tmp / "llyfr.md"
        source.write_text(text, encoding="utf-8")
        title_page = f"# Am y Llyfr Hwn {{.unnumbered}}\n\n{CREDITS}\n\n"
        ebook = tmp / "ebook.md"
        ebook.write_text(title_page + text, encoding="utf-8")

        shutil.copy(COVER, OUT / "clawr.png")
        make_markdown(OUT / f"{NAME}.md")
        make_epub(ebook, OUT / f"{NAME}.epub")
        make_mobi(title_page + text, OUT / f"{NAME}.mobi", tmp)
        make_pdf(source, OUT / f"{NAME}.pdf", tmp)
    for f in sorted(OUT.iterdir()):
        print(f"{f.stat().st_size / 1e6:6.2f} MB  {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
