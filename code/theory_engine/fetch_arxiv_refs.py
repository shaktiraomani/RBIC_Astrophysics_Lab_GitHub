"""Fetch verified arXiv metadata for 2025-2026 DESI DR2 & dynamical DE references."""
import urllib.request
import xml.etree.ElementTree as ET

IDS = ["2511.22512", "2512.07281", "2504.15222", "2510.21976", "2609.10567"]
URL = "http://export.arxiv.org/api/query?id_list=" + ",".join(IDS)

xml_data = urllib.request.urlopen(URL, timeout=25).read()
root = ET.fromstring(xml_data)
ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

bib_entries = []
for entry in root.findall("atom:entry", ns):
    eid = entry.find("atom:id", ns).text.split("/abs/")[-1].split("v")[0]
    title = " ".join(entry.find("atom:title", ns).text.split())
    authors = [a.find("atom:name", ns).text for a in entry.findall("atom:author", ns)]
    published = entry.find("atom:published", ns).text[:4]
    jref_el = entry.find("arxiv:journal_ref", ns)
    jref = jref_el.text if jref_el is not None else ""
    first_last = authors[0].split()[-1].lower()
    key = f"{first_last}{published}_{eid.replace('.', '')}"
    author_str = " and ".join(authors[:5]) + (" and others" if len(authors) > 5 else "")
    print(f"[{eid}] {title} ({published}) | {authors[0]} et al. ({len(authors)})")
    bib = (
        f"@article{{{key},\n"
        f"  author = {{{author_str}}},\n"
        f"  title = {{{{{title}}}}},\n"
        f"  year = {{{published}}},\n"
        f"  eprint = {{{eid}}},\n"
        f"  archivePrefix = {{arXiv}},\n"
        f"  primaryClass = {{astro-ph.CO}}"
    )
    if jref:
        bib += f",\n  journal = {{{jref}}}"
    bib += "\n}"
    bib_entries.append(bib)

out_path = r"D:\research\RBIC_Perturbations\references_2025_2026.bib"
with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n\n".join(bib_entries) + "\n")
print(f"\nSaved {len(bib_entries)} verified BibTeX entries to {out_path}")
