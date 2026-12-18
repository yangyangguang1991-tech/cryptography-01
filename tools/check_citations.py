"""Reproduce the CRY-01 citation inventory from the released volume ZIP.

Usage: python -B check_citations.py [volume.zip] [--pdf]
The optional PDF annotation comparison requires pypdf.
Copyright (c) 2026 Yang-Guang Yang. MIT License.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import json
import re

SLUG = "cryptography-01"
REPOSITORY = "https://github.com/yangyangguang1991-tech/cryptography-01/"
BIB = re.compile(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}")
CITE = re.compile(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}")
LINK = re.compile(r"\\(?:href|url)\{(https?://[^}]+)\}")


def require(valid, reason):
    if not valid:
        raise ValueError(reason)


def targets(body):
    return [re.sub(r"\\([#_&])", r"\1", u) for u in LINK.findall(body)]


def pdf_targets(content):
    from pypdf import PdfReader
    found = set()
    for page in PdfReader(BytesIO(content)).pages:
        for annotation in page.get("/Annots", []):
            action = annotation.get_object().get("/A")
            if action:
                uri = action.get_object().get("/URI")
                if uri:
                    found.add(str(uri))
    return found


def run(source, check_pdf):
    with ZipFile(source) as archive:
        prefix = SLUG + "/" if SLUG + "/catalog.json" in archive.namelist() else ""
        names = archive.namelist()
        require(len(set(names)) == len(names), "Duplicate archive member")

        def read(path):
            return archive.read(prefix + path)

        report = json.loads(read("CITATION-AUDIT.json"))
        manifest = json.loads(read("SHA256SUMS.json"))
        require(sha256(read("CITATION-AUDIT.json")).hexdigest() ==
                manifest["CITATION-AUDIT.json"], "Citation index mismatch")
        catalog = {v["id"] for v in json.loads(read("catalog.json"))}
        require(set(report["entry_documents"]) == set(report["entry_comparisons"]) ==
                catalog and len(catalog) == 118, "Entry coverage")
        expected_paths = defaultdict(list)
        for entry in sorted(catalog):
            folder = "entries/" + entry + "/"
            record = json.loads(read(folder + "ENTRY.json"))
            items = [entry] + json.loads(read(folder + "record.json"))["technical_papers"]
            require(report["entry_documents"][entry] == items, entry)
            require(report["entry_comparisons"][entry]["prior_work"] ==
                    record["relation_to_prior_work"], entry)
            expected_paths[entry].append(folder + "article.tex")
            for key in items[1:]:
                expected_paths[key].append(folder + "papers/" + key + "/main.tex")
        require(set(expected_paths) == set(report["documents"]), "Document set")
        external = defaultdict(set)
        counts = Counter()
        for key, paths in sorted(expected_paths.items()):
            rec = report["documents"][key]
            require(paths == rec["local_paths"], key + " paths")
            for path in paths:
                tex = read(path)
                pdf = read(path[:-3] + "pdf")
                require(sha256(tex).hexdigest() == rec["sha256"], path)
                require(sha256(pdf).hexdigest() == rec["pdf_sha256"], path)
            text = tex.decode("utf-8-sig")
            uses = defaultdict(set)
            for match in CITE.finditer(text):
                for item in match[1].split(","):
                    uses[item.strip()].add(text.count("\n", 0, match.start()) + 1)
            items = list(BIB.finditer(text))
            require(len(items) == len(uses) and set(uses) == {m[1] for m in items},
                    key + " unmatched or duplicate keys")
            actual = {}
            for pos, match in enumerate(items):
                end = (items[pos + 1].start() if pos + 1 < len(items)
                       else text.index(r"\end{thebibliography}", match.end()))
                body = text[match.end():end]
                links = targets(body)
                require(links, key + " unlinked bibliography item")
                internal = [u for u in links if u.startswith(REPOSITORY)]
                kind = "internal" if internal else "external"
                if internal:
                    require(not re.search(r"\b(?:19|20)\d\d\b", body), key + " internal year")
                    for link in internal:
                        marker = "/main/"
                        require(marker in link and link.startswith((REPOSITORY + "blob/main/",
                                                                     REPOSITORY + "tree/main/")), link)
                        path = link.split(marker)[1]
                        if link.startswith(REPOSITORY + "tree/main/"):
                            require(any(name.startswith(path + "/") for name in manifest), link)
                        else:
                            require(path in manifest, link)
                counts[kind] += 1
                actual[match[1]] = dict(line=text.count("\n", 0, match.start()) + 1,
                                        cited_on_lines=sorted(uses[match[1]]),
                                        targets=links, kind=kind)
            require(rec["bibliography"] == actual, key + " bibliography lines")
            all_links = set(targets(text))
            if check_pdf:
                missing = all_links - pdf_targets(pdf)
                require(not missing, key + " missing PDF links " + str(missing))
            for link in all_links:
                if not link.startswith((REPOSITORY, "https://orcid.org/")):
                    external[link].add(key)
        require(set(external) == set(report["external"]), "External URL set")
        for u, docs in external.items():
            require(sorted(docs) == report["external"][u]["documents"], u)
        require(counts == report["counts"]["bibliography_items"], "Item counts")
        print(json.dumps(dict(status="PASS", entries=len(catalog),
                              documents=len(expected_paths), items=counts,
                              files_including_repeated_sources=sum(map(len, expected_paths.values())),
                              external_targets=len(external), pdf_annotations_checked=check_pdf),
                         indent=2))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=Path(__file__).resolve().with_name(
        "cry-01-v1.0.0.zip"))
    parser.add_argument("--pdf", action="store_true")
    options = parser.parse_args()
    run(options.source, options.pdf)

