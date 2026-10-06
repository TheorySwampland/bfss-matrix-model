# Quartic corner canonical check

Verdict: PASS. Lacia independently read the complete canonical [variance source](../work/quartic-corner-variance.md) and [variance review](../work/quartic-corner-variance-review.md), inspected their full textual differences from the frozen [source derivation](quartic-corner-variance-derivation18.md) and [Poincaré calculation and review](quartic-corner-poincare-check18.md), and checked exact mathematical preservation, links, provenance, and scope. Only this new audit note was written; the canonical pair and all existing files were left unchanged.

## Complete read

| File | Lines read in full | UTF-8 bytes | Display blocks | Inline mathematics |
| --- | --- | --- | --- | --- |
| Canonical variance source | 255 | 13,477 | 28 | 110 |
| Frozen source derivation | 253 | 12,838 | 28 | 110 |
| Canonical variance review | 274 | 16,053 | 24 | 145 |
| Frozen Poincaré review | 272 | 15,686 | 24 | 145 |

The source read includes the response deformation and physical-support warning following equation (28). The review read includes the complete source-equation audit table, its radial-domain proof, and the closing distinction between invariant density matrices and physical singlet support.

## Exact preservation

A Python check executed with `uv run` extracted ordered display blocks delimited by `\[` and `\]` and ordered inline blocks delimited by `\(` and `\)`, preserving their exact contents, including whitespace. Every canonical block is identical to its corresponding frozen block. In total, all fifty-two displays and all 255 inline expressions are unchanged and in the same order.

The source retains exactly the consecutive equation tags 1 through 28. The review retains exactly the consecutive equation tags 1 through 24. No equation was added, removed, renumbered, reordered, or edited. The full textual differences contain only title changes, adjusted relative links, and new provenance paragraphs; the mathematical proof prose is otherwise unchanged.

The canonical file SHA-256 values are:

* Variance source: `0b652f8ad9539e89c60ee1770168552673acf3b0b7a82dbd012215b85138f08f`.
* Variance review: `5e134499809f06e23eb84606e29bd9416d94e451caaaf44065081da237c27f84`.

For exact ordered block sequences joined by a single newline, the identical frozen/canonical hashes are:

| Sequence | SHA-256 |
| --- | --- |
| Source display | `569b0d4e0e6705e3dd28a523945d88ea5f07f26bd07775bd99af47b35252ae39` |
| Source inline | `23d8520604a5adaeddb9366fe7d81537fe7921797a4ba2a00789c9956929a47e` |
| Review display | `ac1fdcbabfbfaadc67cf34131a2e1ea91fdd0ee04fad4b375d4d30be3ac9d785` |
| Review inline | `60f566cb2423feae5c16298087cbe4372969ed02d8edb013268960b45b2ad6c6` |

## Link and provenance

The canonical source contains eleven relative-link occurrences, all with distinct targets. The canonical review contains nine occurrences with eight distinct targets. All twenty occurrences resolve to existing files after creation of this audit note; none uses an external URL or a fragment. The review's deliberately forward-created audit link now resolves. The reciprocal canonical source/review links point to the canonical pair, while the original derivation and Poincaré review remain linked as provenance.

The new source provenance correctly keeps the [moment theorem](quartic-corner-moment18.md) and [moment review](quartic-corner-moment-review18.md), together with the [spike construction](quartic-corner-spike18.md) and [spike review](quartic-corner-spike-check18.md), as message dependencies. Their stated verdicts and scope agree with the canonical descriptions. They have not been silently promoted or incorporated into a stronger theorem.

## Scope

The canonical result remains the actual original-Gibbs variance upper bound of order \(N^3\) at fixed deletion, positive mass, and compact positive inverse temperature. The proposed order \(N^2\) variance bound remains equivalent to the unproved order \(N^4\) estimate for the traceless matrix response. The exact corner mean still retains its Gram contribution.

The added provenance explicitly distinguishes the physical spike family from the actual Gibbs state. The source and review continue to withhold a potential-pin transport or factorization claim, and the physical-support warning for fixed noncentral color deformations remains intact. No thermal limit or low-temperature coefficient is inferred.

## Independent corroboration

A second reader independently read both canonical files in full, compared all display and inline blocks and the complete textual differences, and checked the twenty link occurrences and preserved scope. Its counts and preservation verdict agree exactly. Its only pending link was this audit note before creation; the final link pass resolves it. The canonical pair passes preservation and integration without a source correction.
