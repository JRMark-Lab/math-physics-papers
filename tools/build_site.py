"""Write the abstract pages, index.html and sitemap.xml from tools/papers.json.

Run from any directory:  python -I tools/build_site.py
With --check, report files that are out of date and change nothing.
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://jrmark-lab.github.io/math-physics-papers/"
REPO = "https://github.com/JRMark-Lab/math-physics-papers"
AUTHOR, AUTHOR_INDEXED = "J. R. Ma", "Ma, J. R."
CSS = """body{font:17px/1.6 Georgia,serif;color:#1d2b3a;background:#fff;max-width:44rem;margin:2.5rem auto;padding:0 1.2rem}
h1{font-size:1.75rem;line-height:1.25;margin:.6rem 0}h2{font-size:1.15rem;margin:1.8rem 0 .4rem}
a{color:#0b6e63}.meta,.citation_author,nav,footer{font-family:system-ui,sans-serif;font-size:.92rem}
.citation_author{font-size:1.15rem;margin:.2rem 0}.meta,footer{color:#55636f}
pre{background:#f4f6f7;padding:.8rem;overflow-x:auto;font-size:.82rem}footer{margin-top:3rem;border-top:1px solid #d5dbe0;padding-top:.8rem}"""
e = html.escape


def page(title, head, body):
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{e(title)}</title>\n'
            f'{head}\n<style>{CSS}</style>\n</head>\n<body>\n{body}\n'
            f'<footer>AI-assisted research notes, not peer reviewed. Text under CC BY 4.0, scripts under MIT. '
            f'<a href="{REPO}/issues">Report an error</a></footer>\n</body>\n</html>\n')


def paper(p):
    url, pdf = SITE + p["dir"] + "/", SITE + p["dir"] + "/paper.pdf"
    text = " ".join(p["abstract"])
    tags = [("citation_title", p["title"]), ("citation_author", AUTHOR_INDEXED),
            ("citation_publication_date", p["date"].replace("-", "/")), ("citation_pdf_url", pdf),
            ("citation_abstract_html_url", url), ("citation_doi", p["doi"]), ("citation_technical_report_number", p["id"]),
            ("citation_language", "en"), ("citation_keywords", "; ".join(p["keywords"])), ("description", text)]
    og = [("og:type", "article"), ("og:title", p["title"]), ("og:description", text), ("og:url", url)]
    ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": p["title"], "name": p["title"],
          "author": {"@type": "Person", "name": AUTHOR}, "datePublished": p["date"], "version": p["version"],
          "abstract": text, "keywords": p["keywords"], "url": url, "identifier": [p["id"], "https://doi.org/" + p["doi"]], "sameAs": "https://doi.org/" + p["doi"],
          "license": "https://creativecommons.org/licenses/by/4.0/", "creativeWorkStatus": "Not peer reviewed",
          "encoding": {"@type": "MediaObject", "contentUrl": pdf, "encodingFormat": "application/pdf"}}
    head = "\n".join([f'<meta name="{k}" content="{e(v)}">' for k, v in tags]
                     + [f'<meta property="{k}" content="{e(v)}">' for k, v in og]
                     + [f'<link rel="canonical" href="{url}">', '<script type="application/ld+json">'
                        + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"])
    bib = (ROOT / p["dir"] / "cite.bib").read_text(encoding="utf-8").strip()
    body = (f'<nav><a href="{SITE}">Math &amp; Physics Papers</a></nav>\n<h1>{e(p["title"])}</h1>\n'
            f'<p class="citation_author">{AUTHOR}</p>\n'
            f'<p class="meta">{p["id"]} · {e(p["subject"])} · Version {p["version"]} · {p["date"]} · '
            f'AI-assisted, not peer reviewed · <a href="https://doi.org/{p["doi"]}">doi:{p["doi"]}</a></p>\n<h2>Abstract</h2>\n'
            + "\n".join(f"<p>{e(t)}</p>" for t in p["abstract"])
            + f'\n<p><a href="paper.pdf">PDF</a> · <a href="paper.tex">LaTeX source</a> · '
              f'<a href="checks/verify.py">Checks</a> · <a href="{REPO}/tree/main/{p["dir"]}">Versions and scope</a></p>\n'
              f'<h2>Keywords</h2>\n<p>{e(", ".join(p["keywords"]))}</p>\n<h2>Cite</h2>\n<pre>{e(bib)}</pre>')
    return page(f'{p["title"]} ({p["id"]})', head, body)


def index(ps):
    desc = ("AI-assisted research notes on matrix product states for gapped spin chains and on the "
            "communication cost of transforming four-party entangled states. Not peer reviewed.")
    items = "\n".join(f'<h2><a href="{p["dir"]}/">{e(p["title"])}</a></h2>\n<p class="meta">{p["id"]} · '
                      f'{e(p["subject"])} · {p["date"]} · {AUTHOR} · <a href="{p["dir"]}/paper.pdf">PDF</a></p>\n'
                      f'<p>{e(p["abstract"][0])}</p>' for p in ps)
    return page("Math & Physics Papers · JRMark-Lab",
                f'<meta name="description" content="{e(desc)}">\n<link rel="canonical" href="{SITE}">',
                f'<h1>Math &amp; Physics Papers</h1>\n<p>{e(desc)}</p>\n'
                f'<p><a href="{REPO}">Sources, checks and version history</a></p>\n'
                f'<p>Questions and comments are welcome. Please <a href="{REPO}/issues">open an issue</a>.</p>\n{items}')


def main():
    ps = json.loads((ROOT / "tools/papers.json").read_text(encoding="utf-8"))
    out = {"index.html": index(ps)}
    for p in ps:
        tex = (ROOT / p["dir"] / "paper.tex").read_text(encoding="utf-8")
        readme = (ROOT / p["dir"] / "README.md").read_text(encoding="utf-8")
        assert readme.startswith("# " + p["title"]), p["id"]
        assert "v" + p["version"] in tex and f'version {p["version"]}' in (ROOT / p["dir"] / "cite.bib").read_text(encoding="utf-8"), p["id"]
        assert (ROOT / p["dir"] / "paper.pdf").stat().st_size < 5_000_000, p["id"]
        out[p["dir"] + "/index.html"] = paper(p)
    urls = [(SITE, max(p["date"] for p in ps))] + [(SITE + p["dir"] + "/", p["date"]) for p in ps]
    out["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                          + "".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
    stale = [f for f, t in out.items() if not (ROOT / f).exists() or (ROOT / f).read_text(encoding="utf-8") != t]
    if "--check" in sys.argv:
        print("out of date: " + ", ".join(stale) if stale else "site is up to date")
        sys.exit(bool(stale))
    for f in stale:
        (ROOT / f).write_text(out[f], encoding="utf-8", newline="\n")
    print("wrote", len(stale), "files")


main()
