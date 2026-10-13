# Color spectral filter

Batch 36, 2026-10-14. This note derives a new observation estimate for the actual global low-energy spectral projector. It uses the color-Casimir form estimate established in [the companion note](core-color-casimir.md). The finite-band argument and the localization argument below are independent derivations; no restricted operator is substituted for the global Hamiltonian.

## Result

Write

\[
d=N^2-1,\qquad D=9d,\qquad H=K+r^4v+rF,
\qquad K=-a\Delta\quad(a=\tfrac12),
\]

on the physical Hilbert space, and let

\[
\mathcal C=\sum_{a<b}J_{ab}^2,
\qquad A=(\mathcal C+d^2)^{1/2}
\]

be the Casimir and its shifted square root for simultaneous color rotations of the nine coordinate vectors and sixteen fermion copies. This representation descends to \(SO(d)\). The Casimir commutes with the gauge action, \(K\), and \(r\).

The input from the companion note is, for \(N\geq3\),

\[
|\langle u,Fu\rangle|
\leq C\sqrt{N/d}\,\|u\|\,\|\mathcal C^{1/2}u\|,
\qquad \|F\|\leq C\sqrt{Nd},
\qquad 0\leq v\leq C.
\tag{1}
\]

Fix \(\rho>0\) and put

\[
R=\rho\sqrt d\,N^{-1/6}.
\tag{2}
\]

Choose a sufficiently small fixed \(\kappa=\kappa(\rho)>0\). For every \(b>0\), there are constants \(c_\rho>0\) and \(C_{\rho,b}\), independent of \(N\), such that

\[
\left\|
1_{\{r\leq R\}}
1_{\{\mathcal C\leq\kappa d^2/4\}}
1_{[0,b/(2N)]}(H)
\right\|^2
\leq C_{\rho,b}\exp(-c_\rho N^{3/2}),
\qquad N\geq3.
\tag{3}
\]

In particular, for every fixed integer \(m\geq1\), the squared norm in (3) is at most \(C_{m,\rho,b}N^{-3m}\). Any smaller global spectral window contained in \([0,b/(2N)]\) satisfies the same estimate.

The estimate retains both the complete physical Hamiltonian and its coupling to higher color representations. It observes the intersection of a radial region and a color cap. It does not bound the entire radial region without the color cap, establish compactness of the full low-energy projector, or decide the original positive point-spectrum question.

## Local coercivity

For a form-domain vector supported in \(r\leq2R\), Hardy's inequality gives

\[
\langle u,Ku\rangle
\geq \frac{a(D-2)^2}{4}\|r^{-1}u\|^2
\geq c_0\frac{d^2}{R^2}\|u\|^2.
\tag{4}
\]

If also \(u=1_{\{\mathcal C\leq\kappa d^2\}}u\), (1) applied to \(r^{1/2}u\) yields

\[
|\langle u,rFu\rangle|
\leq C\sqrt\kappa\sqrt{Nd}\,\langle u,ru\rangle
\leq C\sqrt\kappa R\sqrt{Nd}\,\|u\|^2.
\tag{5}
\]

Here \(r\) commutes with \(\mathcal C\) and \(F\). The ratio between the last coefficient and \(d^2/R^2\) is a constant times \(\sqrt\kappa\rho^3\). Taking \(\kappa\) sufficiently small in terms of \(\rho\), and using \(v\geq0\), proves

\[
\langle u,Hu\rangle\geq g\|u\|^2,
\qquad g=c_1d^2/R^2,
\tag{6}
\]

throughout the fixed larger region

\[
\{r\leq2R,\ \mathcal C\leq\kappa d^2\}.
\]

The eventual filters and all their buffers remain inside this same coercive region.

## Uniform spectral bandwidth

### Highest-weight observation

Let \(V_\lambda\) be an irreducible representation of \(SO(d)\), and let \(W\) be a finite-dimensional representation. If \(V_\mu\) occurs in \(V_\lambda\otimes W\), then \(\mu-\lambda\) is a weight of \(W\).

For completeness, take a nonzero highest-weight vector of weight \(\mu\) in the tensor product and decompose it by weights in the first factor. Choose a maximal first-factor weight \(\eta\) with a nonzero component. For every simple raising operator, the component of its action at first-factor weight \(\eta+\alpha_i\) receives no contribution from raising the second factor, since the original vector has no component there. The first-factor component at \(\eta\) is consequently annihilated by every simple raising operator. In the irreducible representation \(V_\lambda\), the common kernel of these operators is the highest-weight line. Thus \(\eta=\lambda\), the projection onto the highest-weight line of the first factor is nonzero, and its second-factor weight is \(\mu-\lambda\).

For the natural representation \(V\), its weights are \(\pm e_i\), with an additional zero weight in odd dimension. Consequently, if \(W\) is a subrepresentation of \(V^{\otimes q}\), then

\[
\delta=\mu-\lambda,\qquad
|\delta|\leq q,\qquad \sum_i|\delta_i|\leq q.
\tag{7}
\]

### Casimir displacement

In the normalization \(\mathcal C=\sum J_{ab}^2\),

\[
c(\lambda)=\sum_{i=1}^{\lfloor d/2\rfloor}
\lambda_i(\lambda_i+d-2i)
=|\lambda|^2+2\varrho\cdot\lambda,
\qquad 2\varrho_i=d-2i.
\tag{8}
\]

Dominance gives \(c(\lambda)\geq|\lambda|^2\). In even dimension the final highest-weight coordinate may have either sign, but its coefficient in \(\varrho\) is zero. By (7),

\[
|c(\mu)-c(\lambda)|
\leq 2q\sqrt{c(\lambda)}+q^2+q(d-2).
\tag{9}
\]

Writing \(a(\lambda)=\sqrt{c(\lambda)+d^2}\), the denominator in the difference of square roots is at least both \(\sqrt{c(\lambda)}+d\) and \(2d\). Therefore

\[
|a(\mu)-a(\lambda)|
\leq2q+\frac{q^2}{2d}.
\tag{10}
\]

For \(N\geq3\), hence \(d\geq8\), a fixed bandwidth \(B=10\) suffices simultaneously for \(q\leq4\).

The orbit span of \(v\) under simultaneous color rotations is contained in a natural tensor power of degree four, and the orbit span of \(F\) is contained in \(\Lambda^3V\subset V^{\otimes3}\). Any radial scalar multiplier preserves this property. The equivariant map sending an orbit tensor and a state to the corresponding operator applied to that state shows that every nonzero representation block of either interaction obeys the preceding tensor-product selection rule. Thus every bounded radial truncation \(T\) of either interaction has

\[
1_I(A)T1_J(A)=0
\quad\text{if}\quad
\operatorname{dist}(I,J)>B.
\tag{11}
\]

The argument applies first on the full Hilbert space. Restricting its Casimir spectral projections and gauge-invariant interaction to the physical space preserves (11).

## Bounded commutator estimate

Here is an elementary operator-norm consequence of (11). Partition the spectrum of \(A\) into intervals of length \(B\), with projections

\[
P_k=1_{[kB,(k+1)B)}(A),
\quad A_0=B\sum_k kP_k,
\quad L=A-A_0,
\quad \|L\|\leq B.
\]

For a bounded operator satisfying (11),

\[
T=\sum_{h=-2}^{2}T_h,
\qquad T_h=\sum_kP_{k+h}TP_k,
\qquad \|T_h\|\leq\|T\|.
\tag{12}
\]

The sums defining each \(T_h\) converge strongly; their domain blocks and range blocks are mutually orthogonal. Moreover,

\[
[A_0,T_h]=hBT_h,
\]

so

\[
[A,[A,T_h]]
=h^2B^2T_h+2hB[L,T_h]+[L,[L,T_h]].
\]

It follows that

\[
\|[A,[A,T]]\|
\leq54B^2\|T\|.
\tag{13}
\]

These identities initially hold on the domain of \(A^2\) and give bounded extensions. The fixed block displacement in (12) also directly shows preservation of the necessary domains.

For a fixed real \(f\in C_c^\infty(\mathbb R)\), Fourier inversion and two Duhamel integrations imply

\[
\|[f(A/d),[T,f(A/d)]]\|
\leq\frac{54B^2}{d^2}
\left(\frac1{2\pi}\int_{\mathbb R}|t|\,|\widehat f(t)|\,dt\right)^2
\|T\|.
\tag{14}
\]

Indeed, the mixed double commutator with \(e^{itA/d}\) and \(e^{isA/d}\) is bounded by \(|ts|d^{-2}\|[A,[A,T]]\|\). Thus (14) is an operator-norm estimate, without replacing an operator-valued spectral multiplier by its scalar supremum.

There is also an exact localization statement. If \(f(A/d)\) is zero for \(A>db\), then

\[
D_f=[f(A/d),[T,f(A/d)]]
=P'D_fP',
\qquad P'=1_{(-\infty,db+B]}(A).
\tag{15}
\]

To see this, its spectral matrix has coefficient

\[
-\big(f(a/d)-f(a'/d)\big)^2T_{a,a'}.
\]

A nonzero coefficient has at least one endpoint below \(db\), and (11) puts the other within distance \(B\). Hence both endpoints are below \(db+B\). In particular, any larger filter identically one on \(P'\) can be inserted on both sides of \(D_f\).

## Nested localization

Fix \(m\geq1\), and let

\[
s_0=\sqrt{1+\kappa/4},\qquad
s_1=\sqrt{1+\kappa},\qquad
\Delta=s_1-s_0>0.
\]

For \(j=0,\ldots,m\), choose real smooth radial functions \(0\leq\chi_j\leq1\) that equal one for

\[
r\leq R\left(1+\frac{2j}{2m+3}\right)
\]

and vanish for

\[
r\geq R\left(1+\frac{2j+1}{2m+3}\right).
\]

Using a fixed smooth transition rescaled to the indicated radial width, their gradients are bounded by \(C(m+1)/R\), and \(\chi_{j+1}=1\) throughout the support of \(\chi_j\).

Choose \(0\leq f_j\leq1\) in \(C_c^\infty(\mathbb R)\) such that, on the relevant half-line \(s\geq1\),

\[
f_j(s)=1\quad\text{for}\quad
s\leq a_j=s_0+\frac{2j\Delta}{2m+3},
\]

\[
f_j(s)=0\quad\text{for}\quad
s\geq b_j=s_0+\frac{(2j+1)\Delta}{2m+3}.
\]

The Fourier seminorm in (14) can be controlled uniformly in the number of filters. Fix a smooth nondecreasing function \(\vartheta\) that is zero on \(({-\infty},0]\) and one on \([1,\infty)\), and a fixed smooth lower cutoff \(L\) that is zero for \(s\leq1/4\) and one for \(s\geq1/2\). Put

\[
w=\frac{\Delta}{2m+3},\qquad
U_j(s)=\vartheta\left(\frac{b_j-s}{w}\right),
\qquad f_j(s)=L(s)U_j(s).
\]

This gives exactly the required plateau and support, with \(f_j\) compactly supported. The derivative supports of \(L\) and \(U_j\) are disjoint, and the other factor equals one on each derivative support. Consequently

\[
f_j'=L'+U_j',
\qquad
\|\widehat{f_j'}\|_{L^1}
\leq\|\widehat{L'}\|_{L^1}
+w^{-1}\|\widehat{\vartheta'}\|_{L^1}.
\]

Since \(\widehat{f_j'}(t)=it\widehat f_j(t)\), this proves

\[
\frac1{2\pi}\int |t|\,|\widehat f_j(t)|\,dt
\leq C_\rho(m+1),
\tag{16a}
\]

with a constant independent of both \(m\) and \(j\). If

\[
d\geq B(2m+3)/\Delta,
\tag{16}
\]

then \(f_{j+1}(A/d)=1\) through the entire \(B\)-enlargement of the support of \(f_j(A/d)\). Put

\[
M_j=\chi_j(r)f_j(A/d).
\tag{17}
\]

Every \(M_j\) is a self-adjoint contraction, and its range lies in the coercive region of (6). Since both factors commute with \(r\) and \(K\) commutes with the color filter, the exact IMS identity reads

\[
\langle M_j\psi,HM_j\psi\rangle
=\operatorname{Re}\langle M_j\psi,M_jH\psi\rangle
+\langle\psi,\mathcal E_j\psi\rangle,
\tag{18}
\]

where

\[
\mathcal E_j
=a|\nabla\chi_j|^2f_j(A/d)^2
+\frac12[f_j(A/d),[\chi_j^2(r)(r^4v+rF),f_j(A/d)]].
\tag{19}
\]

The truncated interaction in (19) is bounded by

\[
\|\chi_j^2(r)(r^4v+rF)\|
\leq C(R^4+R\sqrt{Nd}).
\]

Consequently, (14) gives

\[
\|\mathcal E_j\|
\leq\varepsilon_m
:=C_\rho(m+1)^2\left(
R^{-2}+d^{-2}(R^4+R\sqrt{Nd})
\right).
\tag{20}
\]

Both terms in (19) are also exactly localized by the next cutoff:

\[
\mathcal E_j=M_{j+1}\mathcal E_jM_{j+1},
\qquad j<m.
\tag{21}
\]

For the radial term this follows from the radial support and the nested color supports. For the interaction term it follows from (15), (16), and the fact that the next radial cutoff is identically one on the support of \(\chi_j\). Therefore

\[
|\langle\psi,\mathcal E_j\psi\rangle|
\leq\varepsilon_m\|M_{j+1}\psi\|^2.
\tag{22}
\]

This is where the finite bandwidth is stronger than a global estimate of the localization error. Coupling to all other color representations remains present in (19), but its support is contained in the next filter.

## Global spectral estimate

Let

\[
\Pi=1_{[0,E]}(H),\qquad E=b/(2N),\qquad
\alpha_j=\|M_j\Pi\|.
\]

For \(\psi=\Pi h\), \(\|h\|=1\), spectral calculus gives

\[
\|M_jH\Pi h\|
=\|M_j\Pi H\Pi h\|
\leq E\alpha_j.
\tag{23}
\]

Equations (6), (18), and (22) thus imply

\[
g\|M_j\Pi h\|^2
\leq E\alpha_j\|M_j\Pi h\|
+\varepsilon_m\alpha_{j+1}^2.
\]

Taking the supremum over \(h\), rather than estimating the energy term separately for each vector, yields

\[
(g-E)\alpha_j^2\leq\varepsilon_m\alpha_{j+1}^2.
\tag{24}
\]

For all sufficiently large \(N\), \(g-E\geq g/2\). The ratio of (20) to this gap obeys

\[
\frac{\varepsilon_m}{g-E}
\leq C_\rho(m+1)^2
\left(
\frac1{d^2}
+\frac{R^6}{d^4}
+\frac{R^3\sqrt{Nd}}{d^4}
\right)
\]

\[
=C_\rho(m+1)^2
\left(
\frac1{d^2}
+\frac{\rho^6}{dN}
+\frac{\rho^3}{d^2}
\right)
\leq C_\rho(m+1)^2N^{-3}.
\tag{25}
\]

Iterating (24) for \(j=0,\ldots,m-1\), with \(\alpha_m\leq1\), gives

\[
\alpha_0^2\leq C_{m,\rho,b}N^{-3m}.
\]

The hard observation in (3) is unchanged when followed by \(M_0\), since \(M_0=1\) on its radial and color support. Its norm is therefore at most \(\alpha_0\). This proves the all-orders corollary for sufficiently large \(N\), subject to (16). Enlarging the constant covers the remaining finite set \(N\geq3\).

## Exponential optimization

All constants in (25), except the displayed factor \((m+1)^2\), are independent of the number of filters. The bound \(g-E\geq g/2\) requires only \(N\geq N_0(\rho,b)\). Choose a sufficiently small constant \(\eta_\rho>0\) and then set

\[
m=\lfloor\eta_\rho N^{3/2}\rfloor.
\]

For sufficiently large \(N\), this choice has \(m\geq1\), satisfies the bandwidth buffer (16), and gives

\[
\frac{\varepsilon_m}{g-E}
\leq C_\rho(m+1)^2N^{-3}\leq\frac12.
\]

Indeed, the buffer requires \(d\) to dominate a fixed multiple of \(m\); since \(d=N^2-1\), it holds at this choice of \(m\) for all sufficiently large \(N\). Iteration of (24) now yields

\[
\alpha_0^2\leq2^{-m}
\leq2\exp\big(-\eta_\rho(\log2)N^{3/2}\big).
\]

This proves (3), after enlarging the prefactor to cover the remaining finite range of \(N\). Thus the exponent constant can depend only on \(\rho\), while the prefactor and the threshold for the proof may also depend on \(b\).

## Radial Dirichlet domain

The same result holds for the actual physical Dirichlet Hamiltonian on any ball or annulus

\[
\Omega=\{r<r_+\}
\quad\text{or}\quad
\Omega=\{r_-<r<r_+\},
\qquad 0<r_-<r_+\leq2R.
\]

Write \(H_\Omega^{\mathrm D}\) for its Dirichlet realization on the full physical Hilbert space of this domain, and let

\[
\Pi_\Omega^{\mathrm D}
=1_{[0,b/(2N)]}(H_\Omega^{\mathrm D}).
\]

For the same fixed \(\rho,\kappa\),

\[
\left\|
1_{\{\mathcal C\leq\kappa d^2/4\}}
\Pi_\Omega^{\mathrm D}
\right\|^2
\leq C_{\rho,b}\exp(-c_\rho N^{3/2}).
\tag{26}
\]

The constant is uniform in the allowed inner and outer radii. This statement concerns the actual Dirichlet Hamiltonian, with no additional retained-space projection.

To prove it, extend Dirichlet form-domain vectors by zero to apply Hardy's inequality. Since \(r\leq2R\), (4)--(6) give the same gap \(g\) for every vector in the color cap \(\mathcal C\leq\kappa d^2\). Radial boundaries are invariant under simultaneous color rotations. Therefore the Casimir filters preserve the Dirichlet form and operator domains and commute strongly with the Dirichlet kinetic operator.

Use the color filters already constructed, but take \(M_j=f_j(A/d)\), without radial cutoffs. The interaction is bounded everywhere on \(\Omega\), and its color bandwidth is unchanged. The localization error becomes

\[
\mathcal E_j^{\mathrm D}
=\frac12[f_j(A/d),[r^4v+rF,f_j(A/d)]],
\]

\[
\mathcal E_j^{\mathrm D}
=M_{j+1}\mathcal E_j^{\mathrm D}M_{j+1},
\qquad
\|\mathcal E_j^{\mathrm D}\|
\leq C_\rho(m+1)^2d^{-2}(R^4+R\sqrt{Nd}).
\tag{27}
\]

There is no radial derivative term. The global spectral absorption argument (23)--(24), now for \(H_\Omega^{\mathrm D}\), gives the same nested contraction. Its error-to-gap ratio is bounded by

\[
C_\rho(m+1)^2
\left(\frac{\rho^6}{dN}+\frac{\rho^3}{d^2}\right)
\leq C_\rho(m+1)^2N^{-3}.
\]

The same choice \(m=\lfloor\eta_\rho N^{3/2}\rfloor\) and iteration prove (26); the all-orders polynomial bound follows as a corollary. No relation between \(\mathcal C\) and any separate retained-space projector is used or asserted.

## Domain

No global kinetic-energy moment of \(\Pi h\) is assumed. For fixed \(N\), the Hamiltonian is a finite matrix Schrödinger operator with smooth polynomial coefficients. A vector in a bounded spectral window lies in \(D(H)\), and local elliptic regularity gives \(H^2_{\mathrm{loc}}\) regularity. A compact smooth radial cutoff therefore places it in \(D(K)\). The bounded color filter strongly commutes with \(K\) and preserves radial support, so it preserves this localized kinetic domain. The polynomial interaction is bounded on that radial support. Thus \(M_j\Pi h\) belongs to the Hamiltonian domain, and the commutator identity can be proved first on compact smooth vectors and extended locally.

The only dimension-dependent interaction information used here is (1), its bounded radial truncation, and the tensor degrees three and four. The exponential conclusion uses a finite family of \(O_\rho(N^{3/2})\) smooth filters, always inside the same fixed radial region and Casimir cap, with the uniform Fourier seminorm control (16a).
