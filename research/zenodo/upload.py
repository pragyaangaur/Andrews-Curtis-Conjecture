#!/usr/bin/env python3
"""Create the Zenodo draft for the Andrews-Curtis census paper and upload the
two files. Nothing is published unless --publish is given. The API token is
read from ~/.zenodo-token and is never printed.

    python3 upload.py                create the draft and upload the files
    python3 upload.py --publish ID   publish the draft with this ID
"""
import json, os, sys, urllib.request

API = "https://zenodo.org/api"
HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN = open(os.path.expanduser("~/.zenodo-token")).read().strip()
REPO = "https://github.com/pragyaangaur/Andrews-Curtis-Conjecture"


def call(method, url, data=None, ctype="application/json"):
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + TOKEN)
    req.add_header("User-Agent", "zenodo-upload-script")
    if data is not None:
        req.add_header("Content-Type", ctype)
    with urllib.request.urlopen(req) as r:
        body = r.read()
        return json.loads(body) if body else {}


DESCRIPTION = """<p>We report a computational study of balanced two-generator presentations of the trivial group under Andrews-Curtis moves. The study does not prove or disprove the Andrews-Curtis conjecture, and the status of AK(3) is unchanged. It measures the neighbourhood of the conjecture and attaches a replayable certificate or an exhausted finite search to every statement.</p>
<p>We extend the canonical enumeration of Havas and Ramsay from total relator length 13 to 14 and classify every presentation with unimodular abelianisation up to that length. At length 14 the unimodular stratum has 57,765 presentations: 57,727 present the trivial group, 34 present SL(2,5) and 4 present infinite groups. All but 50 of the presentations of the trivial group are decided with explicit certificates, and the 50 lie in at most nine AC-classes, so there are at most 20 AC-classes at length 14. We enumerate the set of presentations reachable from AK(3) without exceeding total length 25 (2.9 billion orbits under a symmetry quotient) and find that it does not contain the standard presentation. A second hard class at length 13 is absent from every such box up to cap 24, and it is AC-equivalent to AK(3) exactly when AK(3) is AC-trivial. For the rows of total length at most 18 in the AC-19 dataset of Fagan et al. we determine the exact minimal peak of an AC-trivialisation for 51,766 of 57,115 rows.</p>
<p>We also describe a Lean 4 archive of 829 files whose axiom reports name only propext, Classical.choice and Quot.sound. It contains a proof that AK(n) presents the trivial group for every n, soundness theorems for two certificate formats, kernel-checked non-triviality witnesses and bounded negatives, and a classification of the Metzler presentations at k = 4. We list fifteen corrections to published statements, all minor.</p>
<p>Code, certificates, ledgers and Lean files: <a href="%s">%s</a>.</p>
<p>Use of AI: the computations, certificates, Lean proofs and reports were produced by a multi-agent system on Open Math OS, with GLM 5.3 as coordinator and DeepSeek V4.1 Flash agents as members and referees. The paper was drafted with Claude (Anthropic) from the campaign's reports. The author designed and directed the campaign, checked the paper, and is its sole author.</p>""" % (REPO, REPO)

METADATA = {
    "upload_type": "publication",
    "publication_type": "preprint",
    "title": "A measured neighbourhood of the Andrews-Curtis conjecture: the census to total length 14, the box around AK(3), exact peaks on AC-19, and a Lean 4 archive",
    "creators": [{"name": "Gaur, Pragyaan", "orcid": "0009-0009-4037-2478",
                  "affiliation": "National Institute of Technology Agartala"}],
    "description": DESCRIPTION,
    "version": "v1",
    "language": "eng",
    "access_right": "open",
    "license": "cc-by-4.0",
    "keywords": ["Andrews-Curtis conjecture", "balanced presentations",
                 "Akbulut-Kirby presentations", "combinatorial group theory",
                 "computational group theory", "Lean 4", "formal verification"],
    "related_identifiers": [
        {"relation": "isSupplementedBy", "identifier": REPO, "resource_type": "software"},
        {"relation": "references", "identifier": "10.1142/S0218196703001365",
         "resource_type": "publication-article"},
        {"relation": "references", "identifier": "10.1515/gcc-2019-2005",
         "resource_type": "publication-article"},
        {"relation": "references", "identifier": "arXiv:2606.21611",
         "resource_type": "publication-preprint"},
        {"relation": "references", "identifier": "arXiv:2607.23611",
         "resource_type": "publication-preprint"},
        {"relation": "references", "identifier": "arXiv:2408.15332",
         "resource_type": "publication-preprint"},
    ],
    "notes": "MSC 2020: 20F05 (primary), 57M20, 20-08, 68V15.",
}

FILES = ["Gaur_Andrews_Curtis_Census.pdf", "Gaur_Andrews_Curtis_Census_source.zip"]

if len(sys.argv) == 3 and sys.argv[1] == "--publish":
    r = call("POST", "%s/deposit/depositions/%s/actions/publish" % (API, sys.argv[2]))
    print("published:", r.get("doi"), r.get("links", {}).get("html"))
    sys.exit(0)

dep = call("POST", API + "/deposit/depositions", json.dumps({}).encode())
dep = call("PUT", "%s/deposit/depositions/%s" % (API, dep["id"]),
           json.dumps({"metadata": METADATA}).encode())
bucket = dep["links"]["bucket"]
for name in FILES:
    with open(os.path.join(HERE, name), "rb") as f:
        call("PUT", "%s/%s" % (bucket, name), f.read(), "application/octet-stream")
dep = call("GET", "%s/deposit/depositions/%s" % (API, dep["id"]))
print("draft id:", dep["id"])
print("reserved DOI:", dep["metadata"].get("prereserve_doi", {}).get("doi"))
print("files:", [(f["filename"], f["filesize"]) for f in dep.get("files", [])])
print("preview:", dep["links"].get("html"))
