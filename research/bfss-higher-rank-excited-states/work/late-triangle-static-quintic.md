# Late triangle static quintic

Date: 2026-10-20. This is an exact selected coefficient calculation at the symmetric late resonance, with the original decorated short-pair source retained. It computes the purely-fast static part of the degree-five canonical tensor. It does not compute the whole \(T_{111}\to P_{004}\) block or establish a transition lower bound.

The unit [ENTRY](../ENTRY.md) was read in full. The Hamiltonian and frame conventions are those of [equilateral pair transfer](equilateral-pair-transfer.md) and [decorated splitting vertex](decorated-yukawa-vertex.md). The new [certificate](late-triangle-static-quintic.py) imports only the triality-matrix constructor from the latter certificate; it does not run its existing checks.

## Convention

Set the long frequency to one and use

$$
c_1=-\tfrac12 e,\qquad c_2=\sqrt2\,u,\qquad c_3=\tfrac12 e.
$$

Thus the short frequencies are \(r=3/2\), the long frequency is \(s=1\), and both \(T_{111}\) and \(P_{004}\) have energy four. The fixed-\(e\) scalar oscillator frame has positive in-plane scale \(\kappa_{12}=\kappa_{23}=3\), \(\kappa_{13}=1\). All eight transverse bosonic polarizations and all eight fermionic polarizations on every oriented root are retained. Put \(z=(f_1+i f_2)/\sqrt2\), so \(z\cdot z=0\) and \(\langle z,z\rangle=1\).

Write \(C_{ab,i},A_{ab,i}\) for bosonic creation and annihilation operators, and \(F^\dagger_{ab,\mu},F_{ab,\mu}\) for their fermionic counterparts. Normal monomials put fermionic creators before annihilators and order each group by the fixed root and spin index. In particular,

$$
F_{12,\mu}F_{23,\nu}
F^\dagger_{12,\alpha}F^\dagger_{23,\beta}\Omega
=-\delta_{\mu\alpha}\delta_{\nu\beta}\Omega.
\tag{1}
$$

For the positive cycle, ascending-root creators have chirality \(S_-\) at contact. Their transported spin frames are

$$
U_{12}=\sqrt{\tfrac23}I+\tfrac1{\sqrt3}\gamma^u\Gamma,
\qquad
U_{23}=\sqrt{\tfrac23}I-\tfrac1{\sqrt3}\gamma^u\Gamma,
\qquad U_{13}=I.
$$

Let \(J=\gamma^u\gamma^z|_{S_-}\). Then \(\|J\|_{\mathrm F}^2=8\). The original positive-cycle short source, with its common normalization and long spectator suppressed, is

$$
\Phi=
C_{12,u}C_{23,z}
+C_{12,z}C_{23,u}
-\frac12\sum_{\mu,\nu}J_{\mu\nu}
F^\dagger_{12,\mu}F^\dagger_{23,\nu}.
\tag{2}
$$

The sign in (2) agrees with the established splitting convention: the contact derivative of
\((U_{12}^{t}\gamma^z U_{23})|_{S_-}/\sqrt{2s}\)
is \(-(\frac1a+\frac1b)J/(2\sqrt{2s})\).

## Static Hamiltonian

The certificate retains the homogeneous fast-degree-three and fast-degree-four normal symbols

$$
H_1=C_3+Y+\operatorname{Tr}(p_0p_{\rm spin}),
\qquad
H_2=V_4+\frac12\operatorname{Tr}(p_{\rm orb}+p_{\rm spin})^2,
\tag{3}
$$

where \(C_3=V_3+\operatorname{Tr}(p_0p_{\rm orb})\). With \(d_{ab}=c_{a,e}-c_{b,e}\) and \(v_{ab}=c_{a,u}-c_{b,u}\),

$$
(p_0)_{ab}=-\frac{v_{ab}}{d_{ab}}p_{ab,u},\qquad
(p_{\rm orb})_{ab}=-\frac{\sum_i[t_i,p_i]_{{\rm mat},ab}}{d_{ab}},
\qquad
(p_{\rm spin})_{ab}=\frac{i}{d_{ab}}\sum_k\theta_{ak}^{t}\theta_{kb}.
\tag{4}
$$

The purely-fast Yukawa symbol is
\(Y=\sum_{a,b,c,i}t_{ab,i}\theta_{bc}^{t}\gamma^i\theta_{ca}\), with distinct color indices. Formula (3) includes mixed orbital–spin and four-fast-fermion terms. Clifford contractions internal to a normal product lower its fast degree and cannot contribute to the selected distance-five coefficient.

Every monomial of this purely-fast \(H_1\) has a nonzero fast-energy change. Define \(S_1\) monomialwise by \([H_0,S_1]=-H_1\). On the resonant energy-four block, the static third coefficient is

$$
b_{3,\rm static}
=P\left([H_2,S_1]+\frac13[[H_1,S_1],S_1]\right)P.
\tag{5}
$$

The second normal-form generator cancels out of this compression. At fast degree five, each commutator in (5) is evaluated by exactly one bosonic or fermionic contraction. This is the leading normal-symbol bracket, with the fermionic signs fixed by (1).

## Exact contraction

Extract the coefficient of \(C_{13,u}^{\,2}C_{31,z}\) after annihilating the short source. The existing long \(31\) quantum is a spectator. The two columns below are the two terms in (5).

| Short annihilator | \([H_2,S_1]\) | \(\frac13[[H_1,S_1],S_1]\) | Sum |
| --- | ---: | ---: | ---: |
| \(A_{12,u}A_{23,z}\) | \(-11/6\) | \(4/3\) | \(-1/2\) |
| \(A_{12,z}A_{23,u}\) | \(-11/6\) | \(4/3\) | \(-1/2\) |
| \(F_{12,\mu}F_{23,\nu}\) | \(-\overline{J_{\mu\nu}}/12\) | \(\overline{J_{\mu\nu}}/3\) | \(\overline{J_{\mu\nu}}/4\) |

The certificate verifies all 64 entries of the last row, including the zero entries. Applying (1) and the \(-J/2\) source coefficient gives

| Source contribution | Direct commutator | Nested commutator | Sum |
| --- | ---: | ---: | ---: |
| Both bosonic terms | \(-11/3\) | \(8/3\) | \(-1\) |
| Complete two-fermion term | \(-1/3\) | \(4/3\) | \(+1\) |
| Complete source \(\Phi\) | \(-4\) | \(4\) | \(0\) |

Thus the selected purely-fast static coefficient annihilates the original decorated short source exactly. Keeping only the bosonic source would give a false nonzero result.

## Verification and scope

Run:

```sh
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-static-quintic.py
```

Every coefficient is constructed directly in \(\mathbb Q(i,\sqrt2,\sqrt3)\); no floating-point reconstruction is used. The certificate checks the nonzero first-order denominators, homogeneous degrees, a Clifford commutator sign, both bosonic entries, the complete selected fermionic tensor, and the exact cancellation.

The [saved successful run](late-triangle-static-quintic.txt) records this invocation and its stdout. It was preserved from the completed run without rerunning the certificate.

The selected physical detector is proportional to
\((C_{13,z}^{\,2}C_{31,u}^{\,2}-C_{13,u}^{\,2}C_{31,z}^{\,2})\Omega\otimes c_4\).
The calculation above supplies its original short-pair component. The [late transfer note](binary-late-triangle-transfer.md) separately handles exact internal transport, the long-mode component, slow-Weyl and oscillator-frame terms, and Cartan-root terms. Those exclusions are required before upgrading the present static contraction to a statement about that transported detector row.
