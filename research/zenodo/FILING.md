# Zenodo filing

The paper is `research/paper/andrews_curtis_census.tex` in the public repository pragyaangaur/Andrews-Curtis-Conjecture, and the PDF and source zip here are copies of it. `upload.py` creates a Zenodo draft with the metadata, uploads both files and prints the draft id and the reserved DOI. It does not publish. The token is read from `~/.zenodo-token`, which needs the scopes `deposit:write` and `deposit:actions`.

After the draft is checked on zenodo.org, it can be published there with the Publish button or with `python3 upload.py --publish ID`. The DOI should then be added to the public README and to the Proof Track entry 1 form field for a paper link.

The draft was created on 7 November 2026 as deposition 24035724, with reserved DOI 10.5281/zenodo.24035724. It was published the same day.
