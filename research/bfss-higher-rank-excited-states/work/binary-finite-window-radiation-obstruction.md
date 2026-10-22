# Binary finite-window radiation obstruction

Date: 2026-10-23. Batch: 080. Status: an actual integrated-radiation upper bound for the complete physical quotient source at the now specified capture parameters. Even a complete absolutely continuous channel cannot nearly saturate this unfiltered source on the finite spectral windows quantified below. The conclusion follows from an explicit physical shell-dimension lower bound, a local spectral trace estimate and an oscillator tail bound. It is not evidence for a point eigenstate.

The unit [ENTRY](../ENTRY.md) was read in full. The accepted [numerical physical capture](su3-numerical-physical-capture.md) supplies

$$
I=[1/2,1],\qquad
\omega=2^{-3010},\qquad L=2^{27088},\qquad
\kappa_{\mathrm H}=2^{-18037}.
\tag{1}
$$

The exact source is the changed [physical range quotient](binary-physical-range-quotient.md), not the old radial contact source. Its complete physical rank is

$$
B_L(E)^*B_L(E)=I_r,\qquad
\operatorname{Ran}B_L(E)
=\mathscr P_L^\omega\ominus(H_3-E)\mathscr P_{L-4}^\omega,
\qquad r=D_L-D_{L-4}.
\tag{2}
$$

Every ordinary Spin(9) type and all 128 Majoranas are retained. The lower bound on $r$ below is specific to this complete space and is not asserted in one fixed ordinary type. No earlier moment, quotient or capture certificate was recalculated.

## Physical shell dimension

Write the nine traceless Hermitian color matrices as $A,B,C_1,\ldots,C_7$. The following construction supplies 64 algebraically independent real homogeneous gauge-invariant polynomials of degrees two, three and four.

For the first two matrices use the eight traces

$$
\operatorname{tr}A^2,\quad
\operatorname{tr}A^3,\quad
\operatorname{tr}B^2,\quad
\operatorname{tr}AB,\quad
\operatorname{tr}A^2B,\quad
\operatorname{tr}B^3,\quad
\operatorname{tr}AB^2,\quad
\operatorname{tr}A^2B^2.
\tag{3}
$$

On the real eight-coordinate slice

$$
A=\operatorname{diag}(a,b,-a-b),\qquad
B=\begin{pmatrix}
c&x&u+iv\\
x&d&y\\
u-iv&y&-c-d
\end{pmatrix},
\tag{4}
$$

evaluate at $(a,b,c,d,x,y,u,v)=(1,2,3,-1,1,2,1,1)$. In the order (3), the Jacobian with respect to these coordinates is

$$
\mathsf J=
\begin{pmatrix}
8&10&0&0&0&0&0&0\\
-24&-15&0&0&0&0&0&0\\
0&0&10&2&4&8&4&4\\
5&1&4&5&0&0&0&0\\
-6&-16&-8&-5&0&0&0&0\\
0&0&6&-12&24&-30&18&6\\
2&-4&-6&-16&6&-4&-4&-4\\
84&84&42&28&10&52&20&20
\end{pmatrix},
\qquad \det\mathsf J=-18432000\ne0.
\tag{5}
$$

Next define eight traceless Hermitian covariants

$$
\begin{aligned}
F_1&=A,&F_2&=B,\\
F_3&=3A^2-\operatorname{tr}(A^2)I_3,
&F_4&=3B^2-\operatorname{tr}(B^2)I_3,\\
F_5&=3(AB+BA)-2\operatorname{tr}(AB)I_3,
&F_6&=i[A,B],\\
F_7&=i[A^2,B],&F_8&=i[A,B^2].
\end{aligned}
\tag{6}
$$

At the same point their real trace Gram is

$$
\bigl[\operatorname{tr}(F_jF_k)\bigr]_{j,k=1}^8
=\begin{pmatrix}
14&7&-54&-18&-114&0&0&0\\
7&28&-57&18&-36&0&0&0\\
-54&-57&294&-42&294&0&0&0\\
-18&18&-42&1176&588&0&0&0\\
-114&-36&294&588&1554&0&0&0\\
0&0&0&0&0&266&-322&-364\\
0&0&0&0&0&-322&474&268\\
0&0&0&0&0&-364&268&1660
\end{pmatrix},
\quad
\det=79602192875520000>0.
\tag{7}
$$

Thus the $F_k$ form a real basis of the traceless Hermitian color matrices at this point. Add the 56 real invariant polynomials

$$
\operatorname{tr}(C_jF_k(A,B)),
\qquad 1\le j\le7,\quad1\le k\le8.
\tag{8}
$$

At $C_1=\cdots=C_7=0$, the combined 64-variable Jacobian is block triangular: its first block is (5), and each of the seven remaining blocks is the invertible linear trace pairing with the basis (6). It has rank 64. Hence these 64 homogeneous real polynomials are algebraically independent. Equations (5) and (7) were evaluated once for this new construction using exact integer entries and rational elimination; no earlier invariant calculation was rerun.

Denote the invariants by $g_1,\ldots,g_{64}$, with degrees $d_j\in\{2,3,4\}$, and take $g_1=\operatorname{tr}A^2$. The polynomials

$$
z_j=g_j^{12/d_j}\qquad(1\le j\le64)
\tag{9}
$$

are algebraically independent and homogeneous of degree 12. At the specific degree in (1), $L\equiv4\pmod {12}$. Put $m=(L-4)/12$. The polynomials

$$
g_1^2 z_1^{\alpha_1}\cdots z_{64}^{\alpha_{64}},
\qquad |\alpha|=m,
\tag{10}
$$

are linearly independent and have exact degree $L$.

There is an actual constant color-singlet Clifford vector to multiply them by. Pair the 16 Majoranas for each color into eight complex fermionic species using a color-independent complex structure. The color group acts by its adjoint representation on the color index and preserves the resulting annihilator space. Its fermionic Fock vacuum is a color singlet. This choice need not be a Spin(9) singlet; the source contains all ordinary types.

Multiply (10) by that fixed vector and $e^{-\omega|X|^2/2}$, then take exact Hermite degree $L$. The projection preserves the physical gauge constraint. Its leading homogeneous polynomial is unchanged, so these projected vectors remain linearly independent. They lie directly in the shell $\mathscr P_L^\omega\ominus\mathscr P_{L-4}^\omega$. Therefore

$$
\boxed{
r=D_L-D_{L-4}
\ge {m+63\choose63}
\ge \frac{(L/24)^{63}}{63!}
\ge 2^{-693}L^{63}.
}
\tag{11}
$$

Here $m\ge L/24$ for $L\ge8$, $24^{63}<2^{315}$ and $63!<64^{63}=2^{378}$. This is a lower bound on the actual shell dimension. It is not obtained by subtracting separate lower bounds on $D_L$ and $D_{L-4}$. The exact range rank in (2) then transfers this shell bound to the quotient rank.

## Local physical spectral trace

Let $P_{[0,M]}=\mathbf1_{[0,M]}(H_3)$ in the physical Hilbert space and let $\chi_R=\mathbf1_{\{|X|\le R\}}$. The unscaled physical normalization is

$$
H_3=-\tfrac12\Delta_X+V_4(X)+V_F(X),
\qquad V_4\ge0,\qquad V_F(X)\ge-28|X|I,
\qquad d=72.
\tag{12}
$$

The full complex Clifford dimension is $F=2^{64}$. On an enclosing Dirichlet ball, the matrix Feynman--Kac product bound gives the diagonal heat-kernel estimate

$$
\operatorname{tr}_{\mathrm F}K_t(X,X)
\le F(2\pi t)^{-36}
e^{28t|X|}
\mathbb E\exp\!\left(28\int_0^t|b_s|\,ds\right),
\tag{13}
$$

where $b_s$ is a 72-dimensional Brownian bridge from zero to zero in time $t$. The killed-path indicator only reduces the bound. Ordered matrix exponentials need not commute: their norms are bounded by the product of the scalar factors from the lower bound in (12).

For a scalar $c\ge0$, Jensen's inequality and $b_s\sim N(0,\sigma_s^2I)$, $\sigma_s^2=s(t-s)/t\le t/4$, give

$$
\begin{aligned}
\mathbb E\exp\!\left(c\int_0^t|b_s|\,ds\right)
&\le\frac1t\int_0^t\mathbb E e^{ct|b_s|}\,ds\\
&\le2^{36}e^{c^2t^3/4}.
\end{aligned}
\tag{14}
$$

Indeed $a|z|\le |z|^2/(4\sigma^2)+a^2\sigma^2$ and $\mathbb E e^{|Z|^2/(4\sigma^2)}=2^{36}$ for this Gaussian. The endpoint cases follow by continuity.

The gauge projection commutes with the Dirichlet Hamiltonian on a gauge-invariant ball and with the radial cutoff $\chi_R$. Its insertion decreases the positive localized heat trace. Exhausting the enclosing balls gives the physical heat semigroup by form convergence; the compact physical form core and trace lower semicontinuity preserve the upper bound (13)--(14). Thus no pointwise estimate for a gauge-projected kernel, or exchange of a nonradial cutoff with the gauge projector, is required.

Since $P_{[0,M]}\le e^{tM}e^{-tH_3}$, choose

$$
t=(M+28R+1)^{-1},\qquad R\ge1,\quad M\ge0.
\tag{15}
$$

For $|X|\le R$, the exponent $t(M+28|X|)+196t^3$ is less than two. Use $e^2<8$, $(2\pi)^{-36}<1$, and the cube volume bound $\operatorname{vol}B_R\le(2R)^{72}$. The resulting actual local trace estimate is

$$
\boxed{
\operatorname{Tr}\bigl(\chi_RP_{[0,M]}\chi_R\bigr)
\le2^{175}R^{72}(M+28R+1)^{36}.
}
\tag{16}
$$

In particular, if $0\le M\le R$ then $M+28R+1\le30R<32R$, so

$$
\boxed{
\operatorname{Tr}\bigl(\chi_RP_{[0,M]}\chi_R\bigr)
\le2^{360}R^{108}.
}
\tag{17}
$$

The estimate retains the full physical spectral projection, including every point atom and threshold. Its deliberately coarse upper bound uses the unreduced Clifford heat trace and does not assert a finite global heat trace.

## Finite-window Gram bound

Let $B:\mathbb C^r\to\mathscr P_L^\omega$ be any isometry, including $B=B_L(E)$ for any real $E$. Its oscillator form bound gives

$$
\operatorname{Tr}\bigl(B^*(I-\chi_R)B\bigr)
\le\frac{2L+72}{\omega R^2}\,r.
\tag{18}
$$

For $P=P_{[0,M]}$, split $PB=P\chi_RB+P(I-\chi_R)B$ in Hilbert--Schmidt norm. Since $BB^*\le I$, $P\le I$ and $\chi_R$ is a projection,

$$
\begin{aligned}
\operatorname{Tr}(B^*PB)
&\le2\|P\chi_RB\|_{\mathrm{HS}}^2
+2\|P(I-\chi_R)B\|_{\mathrm{HS}}^2\\
&\le2\operatorname{Tr}(\chi_RP\chi_R)
+2\operatorname{Tr}\bigl(B^*(I-\chi_R)B\bigr).
\end{aligned}
\tag{19}
$$

This estimate applies to the actual $r$ source columns. It does not replace their tail by the trace of all $D_L$ oscillator columns.

Let $P_{\mathrm{rad}}$ be any reducing physical channel projection with $P_{\mathrm{rad}}\le P_{\mathrm{ac}}(H_3)$, and let $\mathcal J\subset[0,M]$ be a spectral integration window. The actual integrated Gram is

$$
G_{\mathcal J}(E)
=B_L(E)^*P_{\mathrm{rad}}\mathbf1_{\mathcal J}(H_3)B_L(E)
=\int_{\mathcal J}
[\Gamma_{\mathrm{rad}}B_L(E)](e)^*
[\Gamma_{\mathrm{rad}}B_L(E)](e)\,de.
\tag{20}
$$

It is bounded above by $B_L(E)^*P_{[0,M]}B_L(E)$. Equations (16), (18) and (19) yield

$$
\boxed{
\frac{\operatorname{Tr}G_{\mathcal J}(E)}r
\le\frac{2(2L+72)}{\omega R^2}
+\frac{2^{176}R^{72}(M+28R+1)^{36}}r.
}
\tag{21}
$$

This is an upper bound on the actual radiation, independent of how many channels have been constructed. In particular it also holds with $P_{\mathrm{rad}}$ replaced by the entire absolutely continuous projection.

## Specified capture parameters

Use (1) and set

$$
R=2^{15054}.
\tag{22}
$$

Since $2L+72\le4L$, the first term in (21) is at most $2^{-7}$. Equations (11), (17) and (19) give, for every $\mathcal J\subset[0,2^{15054}]$,

$$
\frac{2^{361}R^{108}}r
\le2^{361+108\cdot15054+693-63\cdot27088}
=2^{-79658}.
\tag{23}
$$

Therefore the actual complete quotient satisfies

$$
\boxed{
\frac{\operatorname{Tr}G_{\mathcal J}(E)}r
\le2^{-7}+2^{-79658}<\frac1{64},
\qquad \mathcal J\subset[0,2^{15054}].
}
\tag{24}
$$

A larger window can be handled directly with (16). For $M\le2^{17000}$ one has $M+28R+1\le2^{17001}$, and the second term in (21) is at most

$$
2^{176+72\cdot15054+36\cdot17001+693-63\cdot27088}
=2^{-9751}.
\tag{25}
$$

Thus the same strict upper bound $1/64$ on the normalized trace holds for every window $\mathcal J\subset[0,2^{17000}]$.

In particular,

$$
\boxed{
\lambda_{\min}(G_{\mathcal J}(E))<\frac1{64}
<1-\kappa_{\mathrm H},
\qquad \mathcal J\subset[0,2^{17000}].
}
\tag{26}
$$

More than $31r/32$ of its eigenvalues are at most $1/2$, by the trace bound and positivity. These conclusions hold uniformly in the source energy $E$, including the entire capture band. They do not depend on the quotient singular floor or on energy-grid continuity.

## Consequence for observation

The finite-window lower-Gram test of [quotient radiation Gram](binary-quotient-radiation-gram.md) cannot pass for this unfiltered complete source on any of the windows covered by (26), even with zero numerical error and the full absolutely continuous projection. The obstruction persists after correcting the older single-sector channel mismatch: it is a mismatch between the complete oscillator source and the spectral energies being observed.

This does not bound the Gram integrated over all energies by $1/64$. Source mass beyond the specified window remains, and the full integrated Gram could be much larger. Nor does a large finite-window deficit imply a physical eigenstate; it includes source mass at irrelevant energies. The complete source was designed to guarantee a tiny lower capture fraction for every possible target eigenstate, not to place each source column in the target band.

An energy-adapted source $T(E)=f(H_3)B_L(E)$, with $f=1$ on the target band, preserves the point-capture identity while suppressing these irrelevant columns. Its natural comparison is the residual positive matrix $T^*(I-P_{\mathrm{rad}})T$, relative to $T^*T$, rather than radiation saturation against $I_r$. Establishing an actual small residual remains necessary. This note supplies the quantitative reason for that change of observation and does not itself estimate the filtered residual.
