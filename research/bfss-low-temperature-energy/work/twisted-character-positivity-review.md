# Focused review of rank-two twisted heat positivity

## Scope

This review independently checks the actual-Hamiltonian proof in [Rank-two scalar twisted heat positivity at large mass](twisted-character-positivity.md), from its theorem through equation (20), against the normalization in [the problem](../input/problem.md). The review covers the twisted oscillator covariance, the integrated Dyson estimate, the Clifford filtration, the static determinant, uniform control of the quartic correction, reality, the passage to all gauge elements, the charged-multiplicity consequence, and the coefficient at the involution.

The exact effective-character calculation beginning at equation (21), its Casimir identity, decomposition, scripts, and polynomial certificate are outside this review. The actual-Hamiltonian theorem does not depend on that calculation. This review also asserts no small-mass, large-rank, or low-temperature limit.

## Finding

The proof through equation (20) is valid as written in the reviewed report. No transcription or normalization error was found there. The earlier proposed Dyson constant required correction: entrywise domination of a mixed-color twisted covariance does not by itself justify the constant \((\sum_A\|B_A\|^2)^{1/2}\). Equation (9) of the saved report correctly uses the safe constant

\[
L=\sum_A\|B_A\|.
\]

This changes only a fixed coefficient and preserves the required \(m^{-n}\) scaling. With that correction incorporated, the argument establishes that for every fixed \(\beta>0\), the actual \(N=2\) ordinary ambient twisted heat character is strictly positive at every gauge element once the mass is sufficiently large.

## Oscillator covariance

The twisted scalar oscillator trace is positive because it integrates a positive scalar heat kernel along a twisted diagonal. The corresponding bridge measure is a centered real Gaussian probability measure. For each spatial label its covariance is, with a possible harmless inverse convention for the rotation,

\[
C_\theta(s,t)=\frac{1}{2Nm}\sum_{k\in\mathbb Z}
e^{-m|s-t+k\beta|}R_\theta^k.
\]

The covariance is real, with \(C_\theta(s,t)=C_\theta(t,s)^{\mathsf T}\). Orthogonality of \(R_\theta^k\) gives the entrywise bound used in equations (6)–(7). The scalar majorant has the exact integrated covariance

\[
\int_0^\beta\int_0^\beta C_+(s-t)\,ds\,dt
=\frac{\beta}{Nm^2}.
\]

For \(N=2\), the neutral oscillator and the rotating two-dimensional oscillator plane give respectively

\[
[2\sinh(\beta m/2)]^{-1},\qquad
[2(\cosh(\beta m)-\cos\theta)]^{-1}.
\]

Taking nine copies verifies equation (4), including its powers and strict positivity. At \(\theta=0\) it reduces to the ordinary 27-coordinate oscillator partition function. At \(\theta=\pi\) it reduces to the normalization stated after equation (20).

The equal-time covariance bound is \(C_+(0)=O_\beta(m^{-1})\), uniformly in \(\theta\). Since the scalar quartic potential is a fixed homogeneous degree-four polynomial, its squared one-time moment is \(O_\beta(m^{-4})\). Cauchy–Schwarz in time then proves \(\|\mathcal V\|_2=O_\beta(m^{-2})\). Independence at different times is not required.

## Dyson estimate

Expand \(|\operatorname{Tr}(A T_n)|^2\) on two ordered time simplices. The trace coefficients are bounded by

\[
D_F^2\|A\|^2\prod_{j=1}^{2n}\|B_{A_j}\|.
\]

Summing all coordinate labels is bounded by \(L^{2n}\). Wick's theorem leaves \((2n-1)!!\) pairings; bounding each covariance entry by \(C_+\) produces a pairing sum symmetric in all \(2n\) time variables. Its integral on the product of the two ordered simplices equals its full-cube integral divided by \((n!)^2\). Each pairing integrates to \((\beta/(Nm^2))^n\), proving exactly

\[
\|\operatorname{Tr}(A T_n)\|_2
\le D_F\|A\|\frac{\sqrt{(2n-1)!!}}{n!}
L^n\left(\frac{\beta}{Nm^2}\right)^{n/2}.
\]

The coefficient ratio \(\sqrt{2n+1}/(n+1)\) tends to zero, so the series converges for every fixed argument. For \(m\ge1\), factoring out \(m^{-k}\) bounds its tail from order \(k\) by a constant times \(m^{-k}\), uniformly in the twist. This justifies every use of the scalar \(L^2\) series in the report.

The corrected constant is necessary for this particular proof: taking absolute values of mixed-color covariance entries loses the diagonal pairing that would have yielded \(\sum_A\|B_A\|^2\). The saved report explains this point correctly.

## Clifford calculation

With \(c_\alpha=(\gamma_{1\alpha}+i\gamma_{2\alpha})/2\), the operator \(J=\mathsf n-8\) is a pure Clifford bilinear; subtracting eight removes its scalar part. For the chosen orientation,

\[
U_F(g_\theta)=e^{i\theta J},\qquad
U_F(g_\pi)=(-1)^{\mathsf n}.
\]

The latter is a scalar phase times the product of all 32 color-1 and color-2 Majoranas. Clifford trace orthogonality therefore makes

\[
\operatorname{Tr}(U_*J^rB_{A_n}\cdots B_{A_1})=0
\quad\text{when }r+n<16.
\]

At equality, the 32 Majorana slots must contain precisely those 32 generators. Any color-3 Majorana consumes a slot without supplying a required generator, even if another color-3 Majorana later contracts with it. Thus only \(B_{I,3}\) can contribute. Interchanging two bilinears changes their product by a commutator of lower Clifford degree, whose trace with \(U_*\) vanishes at this order. This proves the time-order symmetrization used in the report.

The normalization \(f^{abc}=\sqrt2\epsilon^{abc}\) gives

\[
B_{I,3}=\frac{i}{\sqrt2}\gamma_1^{\mathsf T}\Gamma^I\gamma_2
=\sqrt2\,c^\dagger\Gamma^I c.
\]

The normal-ordering constant is zero because \(\operatorname{Tr}\Gamma^I=0\). The sixteen remaining color-3 Majoranas supply dimension \(2^8=256\); the full dimension is therefore \(256\cdot2^{16}=2^{24}\).

The integrated neutral coordinate has the exact law

\[
Y\sim\mathcal N\left(0,\frac{\beta}{2m^2}1_9\right)
\]

for every twist. Its covariance with the rotating plane vanishes. This exact independence from the angle is sufficient to evaluate the principal coefficient without differentiating the Gaussian measure.

## Principal polynomial

The eigenvalues of \(\sum_IY_I\Gamma^I\) are \(\pm|Y|\), each with multiplicity eight. Ordinary fermion trace, including the phase from \(J=\mathsf n-8\), yields

\[
\begin{aligned}
\operatorname{Tr}(U_*e^{i\delta J}e^{-\sum_IY_IB_{I,3}})
&=256e^{-8i\theta}
\det(1+e^{i\theta}e^{-\sqrt2Y_I\Gamma^I})\\
&=256[2(\cosh(\sqrt2|Y|)-\cos\delta)]^8,
\qquad \theta=\pi+\delta.
\end{aligned}
\]

This verifies both lines of equation (14); in particular, no sign or phase is missing. Its homogeneous degree-sixteen term is \(256(\delta^2+2|Y|^2)^8\). The Gaussian radial moment formula therefore gives exactly equation (15):

\[
P_{\beta,m}(\delta)
=256\sum_{k=0}^8\binom8k\delta^{16-2k}
\left(\frac{\beta}{m^2}\right)^k
\prod_{j=0}^{k-1}(9+2j).
\]

Every coefficient is positive. Since the empty product and each nonempty displayed product are at least one,

\[
P_{\beta,m}(\delta)
\ge256(\delta^2+\beta m^{-2})^8
\ge c_\beta(|\delta|+m^{-1})^{16}
\]

with \(c_\beta>0\). The lower bound in the saved report is thus correctly normalized.

## Remainder

Fix an initial neighborhood \(|\delta|\le\delta_0\) and set \(\rho=|\delta|+m^{-1}\). For each \(n\le16\), Taylor-expand \(e^{i\delta J}\) through order \(16-n\). Lower terms vanish pointwise by Clifford degree. The next-order operator remainder has norm at most \(C_n|\delta|^{17-n}\), uniformly in the fixed neighborhood. The Dyson estimate then bounds its expected contribution by \(C_{\beta,n}|\delta|^{17-n}m^{-n}\le C_{\beta,n}\rho^{17}\). The tail \(n\ge17\) is \(O_\beta(m^{-17})\). The retained terms give exactly the principal polynomial because only the neutral integrated coordinate enters. This proves equation (16).

A convenient equivalent form of the quartic argument is to combine equation (17) with the Dyson tail first:

\[
\|\operatorname{Tr}(U_F(g_\theta)\mathcal T)\|_2
\le C_\beta\rho^{16}.
\]

Indeed, the finite terms are bounded by \(C|\delta|^{16-n}m^{-n}\), and the \(n\ge17\) tail is \(O(m^{-17})\le O(\rho^{16})\) for \(m\ge1\). Hence

\[
\begin{aligned}
\left|\mathbb E_\theta[(e^{-\mathcal V}-1)
\operatorname{Tr}(U_F(g_\theta)\mathcal T)]\right|
&\le\|\mathcal V\|_2
\|\operatorname{Tr}(U_F(g_\theta)\mathcal T)\|_2\\
&\le C_\beta m^{-2}\rho^{16}.
\end{aligned}
\]

This also verifies the termwise argument printed before equation (18). For \(m\ge1\), \(m^{-2}\le\rho\), so the quartic error is absorbed into the displayed \(O_\beta(\rho^{17})\) bound.

The constants can be fixed on the initial neighborhood before choosing a smaller neighborhood. The principal lower bound then dominates the \(O(\rho^{17})\) error by choosing that smaller neighborhood and afterwards taking \(m\) sufficiently large. Thus the proof is uniform even when \(|\delta|\) and \(m^{-1}\) approach zero at different rates.

## Reality and global consequence

Gauge invariance makes the character a class function, and every \(SU(2)\) element is conjugate to its inverse. Therefore

\[
\overline{\Phi(g)}=\Phi(g^{-1})=\Phi(g).
\]

This establishes reality independently of the local positivity argument. Outside the chosen neighborhood of \(\pi\), equation (19) has a positive minimum. The Dyson estimate and parity give an \(O_\beta(m^{-2})\) difference from the free character, uniformly in the angle; the quartic correction is of the same or smaller order. This proves strict positivity there as well. Every \(SU(2)\) conjugacy class is represented in the stated angle interval.

For the multiplicity convention used in the report, Haar projection gives

\[
Z_j=\int_{SU(2)}\overline{\chi_j(g)}\Phi(g)\,dg,
\qquad Z_{\rm singlet}=\int_{SU(2)}\Phi(g)\,dg.
\]

Pointwise positivity and \(|\chi_j(g)|\le2j+1\) therefore imply equation (2). This convention is the multiplicity heat trace, rather than the total trace on the whole isotypic subspace.

## Involution coefficient

At \(\delta=0\), all terms below Dyson order sixteen vanish pointwise. At order sixteen, the trace is exactly

\[
\operatorname{Tr}(U_*T_{16})=2^{16}|Y|^{16}.
\]

Odd Dyson terms have zero expectation, including after multiplication by the even scalar quartic weight. Thus the pure fermionic tail begins at order eighteen, and the quartic correction to the leading term is \(O_\beta(m^{-18})\).

Independent exact integer multiplication gives

\[
9\cdot11\cdot13\cdot15\cdot17\cdot19\cdot21\cdot23
=3011753745,
\qquad 256\cdot3011753745=771008958720.
\]

Consequently,

\[
\frac{\Phi_{2,m,\beta}(g_\pi)}{Z_{\rm osc}(\pi)}
=771008958720\,\frac{\beta^8}{m^{16}}
+O_\beta(m^{-18}),
\]

which verifies equation (20), including its coefficient and remainder order.

## Conclusion

The actual-character proof through equation (20) passes this focused review. The saved version already incorporates the necessary safe-\(L\) correction. No additional correction to that proof is requested. The established result has fixed rank two and fixed positive inverse temperature, with an unspecified sufficiently large scalar mass; no uniformity in rank or temperature, or implication for the prescribed small-mass planar limit, follows from this review.

## Promotion record

Canonical promotion on 2026-10-07 preserves the full mathematical content of [the source investigation](../msg/twisted-character19.md) and [the sole independent review](../msg/twisted-character-review19.md). The independent review above covers the actual-Hamiltonian proof through equation (20) only. Separately, the research lead read equations (21)–(24) in full, independently derived the Casimir identity, audited the exact decomposition and positivity certificate, and ran both scripts successfully. These separate checks are not attributed to the focused reviewer.

After the descriptive file renaming, both standard-library scripts were rerun from the unit root with `uv run work/twisted-character-decomposition.py` and `uv run work/twisted-character-certificate.py`; all exact assertions passed. The following SHA-256 values identify the promoted main proof and reproducible artifact. The review itself is omitted from its own hash table to avoid self-reference.

| File | SHA-256 |
| --- | --- |
| [twisted-character-positivity.md](twisted-character-positivity.md) | `7dca64b80be50a6e858b501809960c3451f0777bf1b1276dc69185e5bf81e1cb` |
| [twisted-character-decomposition.py](twisted-character-decomposition.py) | `6d3ab7b414fb1bd49178a4cfb4c893a33368d7d669a2417ab60a3ae0e07d7c44` |
| [twisted-character-decomposition.json](twisted-character-decomposition.json) | `2af49dd7490b1aece5d73ea02f5e6103d61743956821eac9b8094ac405a2ca5b` |
| [twisted-character-certificate.py](twisted-character-certificate.py) | `3c0ea8b6e904bd5740864b7f5b28c67b59adbe5f71ed2434ae7a4b64df0fae34` |
| [twisted-character-polynomial.json](twisted-character-polynomial.json) | `bdaee221405ec07056c1d7bff527c411d4dc226596306ab468a8b9024ab4b11b` |
| [twisted-character-certificate.json](twisted-character-certificate.json) | `d2cb96782dc6cda383e52aa194f2efcf904a86f7179ce78ad1532bd1aa2e4393` |
