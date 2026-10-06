# Quartic instrument canonical check

Verdict: PASS. Lacia independently read the complete canonical [source](../work/quartic-potential-instrument.md) and [review](../work/quartic-potential-instrument-review.md), checked their full differences against the frozen [source message](quartic-instrument18.md) and [review message](quartic-instrument-review18.md), and verified mathematical preservation and relative links. This check creates only this new note; neither canonical file nor any existing source was edited.

## Read and preservation

The complete canonical read covered every line, including the final source-domain, spectral-cutoff, cross-energy, and scope paragraphs. A Python comparison executed with `uv run` extracted ordered display blocks delimited by `\[` and `\]` and ordered inline blocks delimited by `\(` and `\)`, retaining their exact text rather than normalizing whitespace.

| File | Complete read | UTF-8 byte count | Display block comparison | Inline block comparison |
| --- | --- | --- | --- | --- |
| Canonical source | All 336 lines | 27,299 | All 27 identical, in order | All 173 identical, in order |
| Canonical review | All 172 lines | 14,891 | All 14 identical, in order | All 102 identical, in order |

The frozen source has 334 lines and 27,039 bytes; the frozen review has 170 lines and 14,517 bytes. The canonical source retains exactly the twenty-six equation tags, consecutively numbered 1 through 26, plus its unnumbered display defining the heat-log difference. The review's fourteen displays remain unnumbered. No mathematical block was added, removed, reordered, or changed.

The full textual differences contain only the updated titles, canonical provenance paragraphs, and relative-link adjustments. The proof prose and its fixed-mass scope are preserved. In particular the spectral projections remain selected at cutoffs outside the fixed-parameter spectrum, the averaged reference cross-energy justification remains present, and no averaged raw potential second moment has been introduced.

## Link check

All relative Markdown links were resolved from the directory of the canonical file that contains them. The source contains fourteen link occurrences with twelve distinct targets; the review contains seven occurrences with seven distinct targets. These twenty-one occurrences use no URL or fragment targets. All target files exist after creation of this audit note, including the canonical review's intentionally forward-created link to this note.

The reciprocal canonical source/review links and the preserved frozen provenance links resolve to their intended files. No obsolete `msg/`-relative path remains in the canonical pair.

## Fingerprint

The checked full-file SHA-256 values are:

* Canonical source: `524b1d35fd61669522bb3d85decbc4da914b797de0e343461eb5a17550321451`.
* Canonical review: `8e9146e95858fb2fd7fc1a95f417c0470403ffb3fb87b65346930c900f7dbd5a`.

Joining each file's exact ordered display blocks with a single newline gives these SHA-256 values, identical between each frozen original and its canonical counterpart:

* Source display sequence: `7022da0be6b15437baabb5a004d7c5a7680a9ce2624bfdb94d4e8084b5cc9c9d`.
* Review display sequence: `f837681a8534461b2e70555491580f2aa4233fde844a20fa25dc8d925b16a539`.

The complete mathematical review verdict therefore carries to the canonical pair without a changed mathematical display or a new claim. The theorem still concerns the physical complete record and finite-source response; the corner interface and thermodynamic conclusions remain outside its established scope.
