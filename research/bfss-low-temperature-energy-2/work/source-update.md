# Source update

Checked on 2026-10-22. This is a focused update for possible new methods, not an exhaustive literature review or a proof that no resolution exists. The two local OpenAI manuscripts retain the authority specified by [input/README.md](../input/README.md); their proofs were not independently audited.

## Thermal bootstrap

[Sophia M. Adams, *Thermal Bootstrap of Large-N Matrix Models via Conic Optimization*, arXiv:2511.01209v2, 2026-02-15](https://arxiv.org/html/2511.01209v2), Sections 2–4, obtains thermal energy bounds for one- and two-matrix bosonic anharmonic systems using nonlinear KMS constraints and conic optimization. The two-matrix model includes a positive quadratic term. Section 2.2 explicitly distinguishes this calculation from the nine-boson, sixteen-fermion BFSS model.

This is a potential method for imposing more than first-moment virial constraints. It does not provide a full-sequence rank limit, scalar-regulator removal, or the low-temperature coefficient for the present full-singlet Hamiltonian. A numerical bootstrap applied directly at planar rank would also need an argument that all finite-rank accumulation states are covered and that the feasible energy interval collapses; assuming planar factorization at the outset would not establish it.

## BMN gravity branch

[Jorge E. Santos, *Blackened BPS: the end of the thermal BMN branch*, arXiv:2610.02305v1, 2026-10-01](https://arxiv.org/html/2610.02305v1), studies the strongly coupled BMN model through supergravity and a holographic renormalization prescription. It reports a branch endpoint near \(\mu/T=4\pi\), with thermodynamic quantities approaching the confined values continuously; dominance of that branch remains conditional in the stated interpretation.

The deformation, gravitational calculation and boundary counterterm prescription differ from the positive scalar form sum in this task. Therefore the new BMN branch result supplies neither a contradiction nor a direct proof of the required canonical limit. Its discussion reinforces the need to identify the thermal branch and deformation before transferring an equation of state.

## Direct BFSS bootstrap

[Henry W. Lin, *Bootstrap bounds on D0-brane quantum mechanics*, arXiv:2302.04416v2, 2023-04-30](https://arxiv.org/abs/2302.04416v2), derives correlation-function bounds, including finite-energy improvements to the virial bound and a nontrivial bound on matrix extent. The abstract and source version distinguish these correlation bounds from an exact thermal equation of state.

This motivates testing constraints on the mixed energy-radius response in [temperature-ratio.md](temperature-ratio.md). A lower bound on matrix extent by itself cannot prove the signed, integrable mass response required there. No such bound is imported from this paper.

## Outcome

None of these checked sources supplies the missing theorem for the specified operator and limit order. The main outputs of this batch therefore remain direct auxiliary derivations, with their unresolved BFSS premises stated explicitly. Search-result snippets, non-primary summaries and apparent date metadata were not used as research evidence.
