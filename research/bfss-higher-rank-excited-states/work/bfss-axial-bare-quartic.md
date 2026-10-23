# BFSS axial bare quartic

Date: 2026-10-23. Batch: 088. Status: the bare ordinary-degree-four Hamiltonian in an explicit exact canonical radial/Floquet chart, including its fast action and phase lift. The unit [ENTRY](../ENTRY.md) was reread fully. The [exact positive-kinetic factor](bfss-axial-cubic-factor.md) and [cubic canonical generator](bfss-axial-port-canonical-lift.md) are inputs. This bounded algebra calculation does not apply the cubic normal-form bracket or the final resonant orthogonal coordinate adjustment.

Let \(S=\langle W^2\rangle\). The five averaged \(Q^2P^2\) coefficients of the bare quartic, with no factorial convention in the displayed monomials, are

| Monomial | Coefficient multiplied by \(A^2\) |
| --- | --- |
| \(x^2P_s^2\) | \(0\) |
| \(x^2P_c^2\) | \(\dfrac7{12}\left(\dfrac13+\mu^2+\mu S\right)\) |
| \(xyP_sP_c\) | \(0\) |
| \(y^2P_s^2\) | \(0\) |
| \(y^2P_c^2\) | \(\dfrac S3+\dfrac{29\mu}{72}-\dfrac{31\mu^3}{120}\) |

These are bare contributions to the momentum-dependent weighted-six Hamiltonian. They are not the final canonical coefficients. In particular, the chart itself already carries a cubic configuration kernel term \(-qy^3/(60A^2)\) in the averaged \(q\)-projection, which must be included in the final orthogonal gauge correction.

## Exact canonical chart

Write \(u=\theta/\Omega\), where

$$
\Omega=\frac{\pi\sqrt2}{2K(1/2)},\qquad
q''=-2q^3,\qquad q'^2=1-q^4,\qquad q(0)=1.
$$

Primes denote \(u\) derivatives. The radial action and frequency are

$$
I=\frac{4A^3}{\Omega},\qquad
h_0(I)=3A^4,\qquad
\omega=h_0'(I)=\Omega A,\qquad
A_I=\frac{\Omega}{12A^2},\qquad
\omega_I=\frac{\Omega^2}{12A^2}.
\tag{1}
$$

Set

$$
W'=q^2-\mu,\quad W(0)=0,\qquad
g=-q'-qW,\qquad K_F=q^3-q'W.
$$

The cubic Floquet matrix is

$$
M_F(I,\theta)=
\begin{pmatrix}
q&g/A\\
Aq'&K_F
\end{pmatrix},
\qquad qK_F-q'g=1.
\tag{2}
$$

On a patch where \(q\ne0\), take exactly the type-2 generating function

$$
\mathcal S
=\theta_{\rm old} I
+\frac{Aq'}{2q}b^2+\frac{bP_c}{q}
-\frac{g}{2Aq}P_c^2+sP_s.
\tag{3}
$$

The functions \(q,g,K_F\) in (3) are evaluated at the old radial phase, while \(A=A(I)\) uses the new action. Let

$$
B=qy+\frac gA P_c,\qquad
p_*=Aq'y+K_FP_c,
\qquad
\mathscr E=\frac12(p_*^2+\mu P_c^2)+A^2q^2B^2.
\tag{4}
$$

After substituting \(b=B\), differentiation of (3) gives the regular quadratic functions

$$
\begin{aligned}
\mathcal F
&=\frac{\Omega}{24A^2}
\left(qq'y^2+\frac{2q'g}{A}yP_c+\frac{gK_F}{A^2}P_c^2\right),\\
\mathcal D&=-\frac{\mathscr E}{\Omega A}.
\end{aligned}
\tag{5}
$$

The exact implicit canonical map is

$$
\theta=\theta_{\rm old}+\mathcal F(I,\theta_{\rm old},y,P_c),
\qquad
I_{\rm old}=I+\mathcal D(I,\theta_{\rm old},y,P_c),
\qquad
(b,p_b)=(B,p_*),\qquad (s,p_s)=(x,P_s).
\tag{6}
$$

The radial physical variables are then reconstructed from \((I_{\rm old},\theta_{\rm old})\). Both functions in (5) and the matrix in (2) remain smooth through \(q=0\). Thus the apparent singularity of (3) does not affect (6).

There is also a global smooth exactness check. Denoting the quadratic part of (3) by \(\mathcal S_2\), one has

$$
\mathcal S_2-yP_c=\frac A{A_I}\mathcal F=3I\mathcal F.
$$

The old minus new Liouville forms consequently have the periodic primitive

$$
\mathcal S_2-I\mathcal F-yP_c=2I\mathcal F.
\tag{7}
$$

This specifies the nonlinear lift used here; an alternative higher-order canonical completion may change the bare quartic by a quartic canonical reexpression.

## Quartic expansion

Before changing phase, the ordinary quadratic oscillator energy satisfies the exact cancellation

$$
\omega\mathcal D+\frac12p_*^2+A^2q^2B^2
=-\frac\mu2P_c^2.
\tag{8}
$$

The right side is independent of the old phase. Therefore substituting
\(\theta_{\rm old}=\theta-\mathcal F+\cdots\) produces no additional quartic phase term from this complete quadratic expression. Applying the phase shift separately to only one term would miss this cancellation.

Expand the radial energy and the radial factor in \(r^2b^2\):

$$
\begin{aligned}
h_0(I+\mathcal D)
&=h_0(I)+\omega\mathcal D+\frac12\omega_I\mathcal D^2+\cdots,\\
A(I+\mathcal D)^2q^2B^2
&=A^2q^2B^2+2AA_I\mathcal D\,q^2B^2+\cdots.
\end{aligned}
\tag{9}
$$

The physical cubic potential contributes at ordinary degree three; its corrections from the quadratic fast lift start at degree five. The bare quartic is consequently

$$
\boxed{
H_{4,\rm bare}
=\frac{x^4}{16}+\frac7{12}x^2B^2+\frac14B^4
+\frac{\mathscr E^2}{24A^4}
-\frac{\mathscr E\,q^2B^2}{6A^2}.
}
\tag{10}
$$

All functions in (10) are now evaluated at the new phase. Formula (10) is regular over the whole period. Its final two terms are the fast action/phase incidence absent from direct substitution into the physical quartic potential alone.

For another compact form, put \(T_*=(p_*^2+\mu P_c^2)/2\) and \(U_*=A^2q^2B^2\). The fast contribution in (10) is

$$
\frac{(T_*+U_*)(T_*-3U_*)}{24A^4}.
\tag{11}
$$

There is no \(P_s\) dependence in (10), because the shear frame and its generating function are exactly the identity. This proves the three vanishing entries in the table without averaging.

## Coefficient average

The pointwise coefficient of \(x^2P_c^2\) is \(7g^2/(12A^2)\). The identities

$$
\langle q^2W^2\rangle=\mu\langle W^2\rangle,\qquad
2\langle qq'W\rangle=-\frac13+\mu^2
$$

give

$$
\langle g^2\rangle=\frac13+\mu^2+\mu S.
\tag{12}
$$

The pointwise coefficient of \(y^2P_c^2\), multiplied by \(48A^2\), can be written

$$
\begin{aligned}
N={}&(3-5q^4)K_F^2-8q^3q'gK_F
+(70q^2-34q^6)g^2+(1-3q^4)\mu\\
={}&(3+54q^4-21q^8)W^2
+(126q^3-42q^7)q'W\\
&+21q^{10}-93q^6+70q^2+\mu(1-3q^4).
\end{aligned}
\tag{13}
$$

To average it, use

$$
\langle q^6\rangle=\frac35\mu,\qquad
\langle q^8\rangle=\frac5{21},\qquad
\langle q^{10}\rangle=\frac7{15}\mu,
$$

and the integration-by-parts rule

$$
\langle q^nq'W\rangle
=-\frac{\langle q^{n+3}\rangle-\mu\langle q^{n+1}\rangle}{n+1}.
\tag{14}
$$

Writing \(S_j=\langle q^jW^2\rangle\), the needed weighted averages reduce to

$$
S_4=\frac S3+\frac\mu{15}-\frac{\mu^3}{3},
\qquad
S_8=\frac57S_4+\frac\mu{315}-\frac{\mu^3}{35}.
\tag{15}
$$

These follow from \((q q')'=1-3q^4\) and
\((q^5q')'=5q^4-7q^8\). Substitution into (13) yields

$$
\frac{\langle N\rangle}{48}
=\frac S3+\frac{29\mu}{72}-\frac{31\mu^3}{120},
\tag{16}
$$

which proves the remaining table entry.

The [new exact symbolic source](bfss-axial-bare-quartic.py) extracts all five monomials directly from (10), reduces \(q'^2=1-q^4\), and performs the rational moment reduction (13)–(16). Its single execution passed all exact identities. No Fourier evaluation, old source, or trajectory was run.

## Cubic gauge already present in the frame

At \(P_c=0\), the phase shift in (5) gives

$$
b=qy-\frac{qq'^2}{24A^2}y^3+\cdots.
\tag{17}
$$

The \(q\)-kernel coefficient of this cubic correction is

$$
-\frac{\langle q^2q'^2\rangle}{24\mu A^2}y^3
=-\frac{y^3}{60A^2},
\tag{18}
$$

because \(\langle q^2q'^2\rangle=\mu-\langle q^6\rangle=2\mu/5\). Thus the eventual orthogonal gauge change must include the frame contribution

$$
y_{\rm new}=y_{\rm old}-\frac{y_{\rm old}^3}{60A^2},
\tag{19}
$$

together with its cotangent momentum change. In isolation, this contribution reexpresses the leading negative kinetic term by adding
\(\mu y^2P_c^2/(20A^2)\), and reexpresses \(3y^4/4\) by adding \(y^6/(20A^2)\). The full orthogonal correction must combine (18) with the kernel components induced by the cubic and quartic normal-form transformations.

This note leaves that combination and the cubic-bracket average to the main calculation. Formula (10), the table, and (18) fix the bare chart data needed for it.
