# Late triangle odd column

Date: 2026-10-20. Batch 060. This note records a complete Cartan-contracted static quintic column at the symmetric late resonance. The two short-fermion placements have identical matrix coefficients, so their difference in the actual transported source vanishes. This is a selected-column identity, not a zero for the whole \(T_{111}\to P_{004}\) block.

The unit [ENTRY](../ENTRY.md) was reread in full. The new [certificate](late-triangle-odd-column.py) extends the Hamiltonian construction in [the static quintic note](late-triangle-static-quintic.md); it does not rerun that certificate. The [saved successful run](late-triangle-odd-column.txt) gives the exact prototype invocation, terminal excerpt, and archival scope.

## Complete static coefficient

Keep

$$
c_1=-\tfrac12e,\qquad c_2=\sqrt2\,u,\qquad c_3=\tfrac12e,
\qquad r_{12}=r_{23}=\tfrac32,\quad r_{13}=1,
\qquad z=(f_1+i f_2)/\sqrt2.
$$

The bosonic and fast-fermion conventions are unchanged from the preceding note. The new calculation also includes all 32 real diagonal Cartan generators. It uses an orthonormal color basis

$$
H_E=\frac{\operatorname{diag}(-1,0,1)}{\sqrt2},
\qquad
H_C=\frac{\operatorname{diag}(1,-2,1)}{\sqrt6},
\qquad
\theta_{aa,\mu}=\sum_{A=E,C}(H_A)_{aa}\eta_{A,\mu},
\qquad
\{\eta_{A,\mu},\eta_{B,\nu}\}=\delta_{AB}\delta_{\mu\nu}.
\tag{1}
$$

The full Yukawa sum now allows the third color index to equal either of the first two. Likewise, \(Q_{ab}=\sum_k\theta_{ak}^{t}\theta_{kb}\) includes \(k=a,b\) in the Gauss-spin term \(p_{{\rm spin},ab}=iQ_{ab}/d_{ab}\). Thus both two-Cartan-root contributions and mixed orbital/spin–Cartan Gauss contributions are retained before the brackets are taken. The normal-symbol bracket contracts a pair of real Cartan generators with \(1/2\) in each ordered Clifford product.

Write \(H_1=D+O\), where \(D\) preserves the fast energy and \(O\) changes it. In this calculation \(D\neq0\). Set

$$
[H_0,S_1]=-O,\qquad
K_2=H_2+[D,S_1]+\tfrac12[O,S_1].
$$

On the resonant energy-four block,

$$
b_{3,\mathrm{static}}
=P\left(
[H_2,S_1]
+\frac12[[D,S_1],S_1]
+\frac13[[O,S_1],S_1]
\right)P.
\tag{2}
$$

In particular, the retained diagonal \(D\) cannot be dropped. Formula (2) follows directly from the third-order Baker–Campbell–Hausdorff expansion. The terms containing the off-diagonal \(S_2\) cancel after compression because

$$
P[O,S_2]P=-P[[H_0,S_2],S_1]P
=P[K_{2,\mathrm{off}},S_1]P.
$$

Every coefficient is constructed in \(\mathbb Q(i,\sqrt2,\sqrt3)\). The calculation has 7,968 first-order monomials, split into 2,304 retained and 5,664 off-energy monomials, and 43,828 second-order monomials. It extracts fast degree five with no uncontracted Cartan generator. At this order, terms retaining a Cartan generator have insufficient fast degree to bridge the occupation distance five.

## Matrix identity

Define \(M_{12}\) and \(M_{23}\) as the coefficients of the normal monomials

$$
\begin{aligned}
&F^\dagger_{13,\lambda}C_{13,u}C_{31,z}
F_{12,\mu}A_{23,z},\\
&F^\dagger_{13,\lambda}C_{13,u}C_{31,z}
A_{12,z}F_{23,\mu},
\end{aligned}
\tag{3}
$$

respectively. The original long \(31\)-boson is a spectator. Put \(K=\gamma^{f_1}\gamma^{f_2}|_{S_-}\). Both complete \(8\times8\) matrices obey

$$
\boxed{M_{12}=M_{23}=-\frac34I_8+\frac{i}{4}K.}
\tag{4}
$$

The three terms of (2), separately for either placement, are

| Contribution | Exact matrix |
| --- | --- |
| \([H_2,S_1]\) | \(-7I_8/6\) |
| \(\frac12[[D,S_1],S_1]\) | \(-(I_8+iK)/36\) |
| \(\frac13[[O,S_1],S_1]\) | \(4I_8/9+5iK/18\) |

All entries of both matrices were computed, including the zero entries. The equality is therefore available before choosing or contracting a Cartan spinor.

## Actual source and detector

In the positive-cycle horizontal \(S_-\) coordinates, let

$$
D_\mu^\dagger
=F_{12,\mu}^\dagger C_{23,z}
-C_{12,z}F_{23,\mu}^\dagger.
$$

The actual normalized one-fast-fermion source columns are

$$
\begin{aligned}
S_{RC}
&=-\frac14\sum_{\mu,\nu}
[\gamma^u\gamma^z|_{S_-}]_{\mu\nu}
D_\mu^\dagger C_{31,z}\Omega\otimes c_{C_+,\nu},\\
S_{RE}
&=-\frac14\sum_{\mu,\nu}
[\gamma^z:S_+\to S_-]_{\mu\nu}
D_\mu^\dagger C_{31,z}\Omega\otimes c_{E_-,\nu}.
\end{aligned}
\tag{5}
$$

Here \(c_{C_+,\nu}\) and \(c_{E_-,\nu}\) replace the indicated Cartan highest boson by its physical odd spinor; the other three Cartan factors stay highest. The input matrices in (5) are not rotated a second time: the Hamiltonian already uses the horizontal short-root fermion frames.

The exact source coefficients are \(-x_Rx_C\) and \(-x_Rx_E\). Their leading terms are \(2\sqrt{3a_0}/v\) and \(2\sqrt{a_0}(\sqrt2-1)/v\). For the normalized detector

$$
\chi_{\lambda,\nu}
=\frac1{\sqrt2}
F^\dagger_{13,\lambda}C_{13,u}C_{31,z}^{\,2}
\Omega\otimes c_{C_+,\nu}
\tag{6}
$$

or its \(E_-\) version, (4) gives zero on either source in (5). The fixed Cartan factor isolates \(RC/CL\), or \(RE/EL\), in the positive-cycle exact transport. The \(CL/EL\) terms contain a long \(31\)-fermion, whereas (6) has its fermion on \(13\); they require seven external fast legs and cannot contribute at order three. The negative-cycle transport uses odd Cartan factors \(C_-\) and \(E_+\), orthogonal to the fixed factors in (6). Thus no omitted internal-transport component changes this selected-row zero.

The geometric exclusion is also complete for this detector. Its bosonic long trace annihilator \(Q_{13}=\sum_iA_{13,i}A_{31,i}\) gives zero because \(u\cdot z=0\). A long fermionic pair creator would supply two long fermions, incompatible with the detector’s single fermion and the input’s absence of a long fermion. The maximal geometric quintic terms retain precisely such a long pair; further contractions lower the external degree. This includes direct Gauss/frame terms and the maximal slow-Weyl terms.

Consequently these odd detector rows vanish on the exact internally transported source. Together with the physical-normalizer argument for the [first transverse jet](binary-late-transverse-jet.md), this closes two selected routes without asserting a zero for the full outgoing block.

## Run record

The successful exact prototype run is archived in the linked text record. Its durable copy has the same Hamiltonian and contraction algorithm, a portable helper path, explicit assertions for (4) and its three contributions, and compact output. It was not rerun after the instruction to freeze this batch. A future invocation is:

```sh
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-odd-column.py
```
