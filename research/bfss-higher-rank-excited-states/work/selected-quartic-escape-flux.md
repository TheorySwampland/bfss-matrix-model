# Selected quartic escape flux

Date: 2026-10-16. Batch: 046. Status: every actual leading occupation, superspin, and carrier selection that is nonzero on the fixed high-angular compact profile has outgoing and incoming maximal-domain witnesses in its own normal quotient. Their flux is given by finite positive Gram integrals. This supplies new compact sources with nonzero selected deficiency projections; it does not determine the deficiency projections of the previously fixed compact column. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual [high-angular polynomial](high-angular-compact-core.md), the [leading selection and its commuting weight](completed-core-leakage-floor.md), the [equivariant escape tube](quartic-escape-equivariant-tube.md), and the complete [maximal-domain construction](quartic-escape-maximal-domain.md). The [compact-source flux argument](quartic-compact-source-defect.md) applies after the quotient witness is established below. No self-adjoint extension of the normal expression is chosen.

## Result

Let $\mathcal H$ be the complete inherited source-profile Hilbert space, including its finite ordinary carrier factor when needed, and let $\mathcal D$ be its compact smooth domain. Write

$$
S=\overline{K|_{\mathcal D}},\qquad
\phi(y)=\eta(|y|^2)P_\chi(y),\qquad
n=\|A\phi\|>0,
\tag{1}
$$

where $P_\chi$ is the actual homogeneous degree-twelve, $b$-dependent polynomial of ordinary source type $\Lambda=(10,10,10,0)$, and $A=A_0$ is any fixed choice among the actual leading frame selections. Normalization constants are included in $P_\chi$. The source retains canonical-conjugation sign minus and its prescribed half-return character. The selected Hilbert space and compact operator are

$$
\mathcal H_A=\overline{A\mathcal D},\qquad
K_A(A\psi)=AK\psi,\quad \psi\in\mathcal D,
\qquad S_A=\overline{K_A}.
\tag{2}
$$

This is the normal quotient actually used by the selected transfer. It is not being identified with an independently chosen projected differential realization.

There are smooth full-dimensional tube packets $u_+,u_-\in D(S^*)$ such that $Au_\pm\in D(S_A^*)$ and

$$
\boxed{
\langle Au_\pm,S_A^*Au_\pm\rangle
-\langle S_A^*Au_\pm,Au_\pm\rangle
=\mp\frac{i}{\sqrt{21}}\mathfrak g_A,
\qquad \mathfrak g_A>0.
}
\tag{3}
$$

The positive number $\mathfrak g_A$ is a finite integral of the actual principal Clifford matrices, the specified Haar selection, and a transverse polynomial jet. The construction gives arbitrarily large definite flux subspaces for either sign. Consequently

$$
\boxed{n_+(S_A)=n_-(S_A)=\infty.}
\tag{4}
$$

In particular, this conclusion applies to every selection that occurs in the fixed compact frame for sufficiently small $h$: its limiting norm $n$ is uniformly positive by the accepted selection bound. The proof first uses a finite jet of order at most twelve. A separate scalar-polynomial argument below shows that the fourth jet already works for this particular seed and makes its selected norm quantitative.

## Bundle action of the selection

Work on the associated normal bundle $G\times_K E$ over the breathing orbit, with

$$
E=V_2(s)\oplus V_3(c)\oplus V_1(a)
\oplus(V_2\otimes\mathbb R^6)(b).
$$

Physical group translation has the intrinsic form

$$
h:[g,y]\longmapsto[hg,y].
\tag{5}
$$

If a local section of $G\to G/K$ is used, the resulting change of normal coordinates is a transition element of $K$. Thus it preserves each displayed normal block. This statement concerns the associated bundle; it does not identify a physical rotation with a single constant body-frame matrix.

In the transported fermion frame, every leading charge is multiplication by a smooth fiber matrix $q_\alpha(g)$ independent of $y$. The selected map $A$ is a finite sum of products of these matrices and physical translations, integrated over a compact group and with the stated finite carrier projections. Each operation preserves normal polynomial degree. It also preserves the scalar class of polynomials depending only on $b$. Consequently

$$
A\phi=\eta(|y|^2)\,AP_\chi,
\tag{6}
$$

where $AP_\chi$ is a homogeneous degree-twelve polynomial in the normal variables, with smooth base-dependent finite fiber coefficients, and is nonzero by (1).

Let $\mathcal M=K\cdot e$ be the compact pure-$b$ minimum orbit of dimension twelve. Its cone, its seventeen-dimensional perpendicular normal bundle, and the splitting into the twenty-five massive and seven flat variables are intrinsic:

$$
b=r\omega+z_b,\quad \omega\in\mathcal M,
\qquad x=(z_b,s,a)\in\mathbb R^{25},\qquad c\in\mathbb R^7.
\tag{7}
$$

The $K$ transition maps preserve the cone and these bundles. The inherited half-return sends the cone to itself and preserves the same splitting; canonical conjugation does so as well. All scalar cutoffs below are invariant under these maps. In particular, $A$ and $A^*$ commute with the intrinsic cone radius, tube cutoffs, and separate scalar radial functions of $x$ and $c$.

Use the exact tube half-density and massive dilation of the maximal-domain construction:

$$
x=r^{-1/2}w,\qquad
\mathcal T\text{ has amplitude }r^{-6}j^{-1/2}r^{25/4}.
\tag{8}
$$

The tube Jacobian $j$ is invariant under the same bundle maps. Multiplication by a charge matrix commutes with this scalar factor. Orthogonal bundle pullbacks commute with the dilation in (8), because they preserve its massive and flat summands. Hence the selected map in these tube coordinates,

$$
\widetilde A=\mathcal T^{-1}A\mathcal T,
\qquad
\widetilde W=\widetilde A^*\widetilde A,
\tag{9}
$$

acts on the transverse section and compact base variables, is independent of $r$, and preserves the common product measure. Here the source and target versions of $\mathcal T$ use the same scalar geometry and their respective finite fibers. The notation in (9) includes this distinction. These operators preserve transverse Schwartz sections with compact $c$ support. They commute with the massive dilation generator $A_w=(w\cdot D_w+D_w\cdot w)/2$.

This establishes the needed relation between the actual selection and the escape geometry. Merely knowing that $A$ commutes with radial functions of $|y|$ would not by itself establish (9).

## A finite surviving jet

Expand the selected polynomial in the true cone-normal directions:

$$
(AP_\chi)(r\omega+z_b)
=\sum_{j=0}^{12}r^{12-j}
J_j(AP_\chi)(\omega,z_b).
\tag{10}
$$

The unused $s,a,c$ arguments are suppressed, since this polynomial depends only on $b$. The expansion is exact. Every column of the unselected polynomial vanishes to order at least four on the rank-two cone. The bundle operations in $A$ preserve this vanishing ideal, so the terms $j<4$ in (10) vanish.

At least one $J_j(AP_\chi)$, $4\le j\le12$, is nonzero. Otherwise the polynomial would vanish on the open tubular neighborhood parametrized by $(r,\omega,z_b)$, and hence would vanish identically. This contradicts (6). Jet extraction is natural under the bundle rotations and commutes with the normal-independent fiber matrices. It therefore satisfies

$$
J_j(AP_\chi)=\widetilde A\,J_j(P_\chi).
\tag{11}
$$

Choose a nonzero smooth real bump $\rho(|c|^2)$ of compact support and set

$$
v_j(\omega,w,c)
=J_j(P_\chi)(\omega,w_b)e^{-|w|^2/2}\rho(|c|^2),
\qquad 4\le j\le12.
\tag{12}
$$

These are genuine inherited transverse sections. They retain the full finite isotropy, Clifford fiber, source covariance, and half-return gluing. Define the finite weighted Gram matrix

$$
\boxed{
\mathsf G_{jk}^{A}
=\int
\left\langle
J_j(AP_\chi)(\omega,w_b),
J_k(AP_\chi)(\omega,w_b)
\right\rangle
e^{-|w|^2}\rho(|c|^2)^2\,d\nu\,dw\,dc.
}
\tag{13}
$$

Here $d\nu$ is the inherited compact-base and minimum-orbit measure, with the original finite carrier normalization. The integral is equivalently $\langle\widetilde A v_j,\widetilde A v_k\rangle$. It is positive semidefinite, and

$$
\operatorname{tr}\mathsf G^A>0.
\tag{14}
$$

Equation (14) is a statement about this actual nonzero selection. It is not an inference from nonvanishing in the sum over superspins. Choosing a diagonal entry with positive value supplies the initial section needed for (3).

## The quotient adjoint

The accepted leading-selection calculation proves that

$$
W=A^*A,\qquad W\mathcal D\subset\mathcal D,
\qquad KW\psi=WK\psi\quad(\psi\in\mathcal D).
\tag{15}
$$

These facts imply that (2) is well defined and symmetric. Indeed $A\psi=0$ implies $W\psi=0$, hence $WK\psi=0$ and $AK\psi=0$; symmetry follows from $\langle A\xi,AK\psi\rangle=\langle AK\xi,A\psi\rangle$. The operator is densely defined in $\mathcal H_A$ and therefore has the closure $S_A$.

Since $W$ is bounded and commutes with $S$ on its compact core, it preserves $D(S)$ and commutes with $S$ there. Taking the adjoint identity gives

$$
W D(S^*)\subset D(S^*),\qquad S^*W=WS^*.
\tag{16}
$$

For any $u\in D(S^*)$ and $\psi\in\mathcal D$, the precise selected test identity is

$$
\begin{aligned}
\langle K_A A\psi,Au\rangle
&=\langle K\psi,Wu\rangle\\
&=\langle\psi,S^*Wu\rangle\\
&=\langle\psi,WS^*u\rangle
=\langle A\psi,AS^*u\rangle.
\end{aligned}
\tag{17}
$$

Consequently

$$
\boxed{Au\in D(S_A^*),\qquad S_A^*Au=AS^*u.}
\tag{18}
$$

This argument neither assumes that $W$ is a projection nor needs an inverse of $A$. It also avoids imposing an unproved domain on a pointwise projected differential expression.

## Selected transport and flux

Write $H_{\rm quad}$, $F(\omega)$, and $L_\omega(c)\cdot w$ for the complete twenty-five-mode quadratic operator, full Clifford matrix, and required spin-three forcing in the maximal-domain construction. In the tube expansion, the terms of order $r$ and $r^{1/2}$ are the ones displayed there. Combining (15) with the $r$-independent form (9) and comparing these coefficients gives

$$
[\widetilde W,H_{\rm quad}+F(\omega)]=0,
\qquad
[\widetilde W,L_\omega(c)\cdot w]=0.
\tag{19}
$$

For precision, perform the comparison on a fixed compactly supported transverse test section after the exact tube transformation and radial eikonal conjugation. All remaining terms have order at most one on such a test as $r\to\infty$. Divide the commutator first by $r$ and then, after the first coefficient vanishes, by $r^{1/2}$. The scalar radial derivatives and the dilation term commute with $\widetilde W$ by (9). This proves (19) on a transverse smooth core. The finite fiber matrices and compact pullbacks preserve that core and its Schwartz completion.

For a sign $\epsilon=\pm1$, solve

$$
i\partial_\tau v_\epsilon
=\left[
\epsilon\sqrt{21}\bigl(H_{\rm quad}+F(\omega)\bigr)
+\frac12A_w
+\epsilon\sqrt{21}e^{-\tau/2}L_\omega(c)\cdot w
\right]v_\epsilon,
\qquad \tau=\log r.
\tag{20}
$$

The case $\epsilon=+1$ is the accepted outgoing transport. The same proof applies to $\epsilon=-1$: completing the square changes the fixed chirp and oscillator sign, while the frequencies remain $\sqrt{21gh-1/4}$ and the linear forcing remains integrable. Its metaplectic flow and forced displacement therefore have the same uniform Schwartz bounds and preserve compact $c$ support. No sector-preserving antiunitary is needed for this second sign.

Equations (9) and (19) show that the transport preserves the selected inner products:

$$
\langle v_\epsilon(\tau),\widetilde W w_\epsilon(\tau)\rangle
=\langle v_\epsilon(\tau_0),\widetilde W w_\epsilon(\tau_0)\rangle.
\tag{21}
$$

Use either sign in the actual packet

$$
u_\epsilon
=\mathcal T\left[
\chi_0(r)\chi_{\rm tube}
e^{\epsilon i\varphi(r)}r^{-1}v_\epsilon(\log r)
\right],\qquad
\varphi(r)=\frac{2r^3}{3\sqrt{21}}.
\tag{22}
$$

The complete maximal-domain estimate remains valid, including all forty-five coordinates and the $r^{1/2}$ forcing:

$$
u_\epsilon\in D(S^*),\qquad
\|\mathbf1_{r>R}u_\epsilon\|
+\|\mathbf1_{r>R}S^*u_\epsilon\|
\le C R^{-1/2}.
\tag{23}
$$

Boundedness of $A$ and its commutation with the radial cutoffs give the corresponding selected tail bound.

Apply Green's identity to $u_{\epsilon,v}$ and $W u_{\epsilon,w}$. Its upper boundary term is the ordinary complete differential boundary form, so (18) identifies it with the selected quotient pairing. The common phase contributes

$$
-\frac{\epsilon i}{2}\varphi'(R)R^{-2}
\langle v_\epsilon(\log R),\widetilde Ww_\epsilon(\log R)\rangle.
$$

The transport, dilation, and amplitude terms are $O(R^{-3})$; the tube-cutoff errors vanish faster. Equations (21) and (23) therefore give the actual quotient identity

$$
\boxed{
\begin{aligned}
&\langle Au_{\epsilon,v},S_A^*Au_{\epsilon,w}\rangle
-\langle S_A^*Au_{\epsilon,v},Au_{\epsilon,w}\rangle\\
&\hspace{20mm}
=-\frac{\epsilon i}{\sqrt{21}}
\langle\widetilde A v(\tau_0),\widetilde A w(\tau_0)\rangle.
\end{aligned}
}
\tag{24}
$$

Taking $v=w=v_j$ with $\mathsf G_{jj}^A>0$ proves (3). Multiplying this initial section by independent smooth functions of $|c|^2$ in one fixed compact set preserves every symmetry. Because $\widetilde A$ commutes with these multipliers, their selected Gram matrix is strictly positive after choosing independent radial functions on an interval where $\rho\ne0$. Each finite family gives a definite boundary subspace of the same dimension. Using the two signs in (24) proves (4).

## Fourth-jet refinement

For this particular high-angular polynomial, the survival of the fourth jet can be shown directly. Let

$$
\mathcal R_+=\operatorname{span}_K p,
\qquad
p(b)=\det\bigl((b(z_i),b(z_j))_2\bigr)^2,
\qquad
\mathcal R_-=B_{\rm pol}\mathcal R_+,
\qquad (B_{\rm pol}q)(b)=q(-bR_6).
\tag{25}
$$

These are scalar polynomial spaces. The accepted raising calculation identifies them as inequivalent irreducible $K$ modules

$$
\mathcal R_\pm\cong
\mathbf1\boxtimes V_{(4,4,\pm4)}.
\tag{26}
$$

Every scalar polynomial coefficient of $P_\chi$ lies in $\mathcal R_+\oplus\mathcal R_-$. Lowering the coupled polynomial–fermion highest vector changes its scalar factor within $\mathcal R_+$, and the half-return supplies $\mathcal R_-$. Formula (5) shows that the physical pullbacks preserve this same scalar coefficient space. Multiplication by a normal-independent fermion matrix cannot change it. Thus all scalar coefficients of $AP_\chi$ remain in $\mathcal R_+\oplus\mathcal R_-$, even though their coupled fermion and ordinary representations change.

The scalar fourth-jet map is $K$ equivariant. It is nonzero on $\mathcal R_+$ by the explicit value

$$
p_\zeta(re+t\sqrt2\,W\otimes u_5)
=\frac{r^8t^4}{256}
\tag{27}
$$

from the equivariant tube calculation; the polarization $\zeta$ has the same chirality and hence belongs to the same scalar module. The half-return preserves the cone, so the jet map is nonzero on $\mathcal R_-$ as well. Its kernel on each irreducible module is therefore zero. Since the two scalar modules are inequivalent, their jet images have zero intersection. Consequently

$$
J_4:\mathcal R_+\oplus\mathcal R_-
\longrightarrow\text{scalar transverse sections}
\quad\text{is injective}.
\tag{28}
$$

Tensoring this scalar injection with the entire fermion and finite source fibers preserves injectivity. In particular $J_4(AP_\chi)\ne0$ whenever $A\phi\ne0$. This assertion uses the scalar coefficient space, not irreducibility of a fermion-projected or selected coupled module.

There is also an exact positive norm factor. On the scalar space (26), both

$$
\|q\|_{\eta}^2
=\int_E|\eta(|y|^2)q(b)|^2\,dy
$$

and

$$
\|q\|_J^2
=\int_{\mathcal M}\int_{\mathbb R^{25}}\int_{\mathbb R^7}
|J_4q(\omega,w_b)|^2e^{-|w|^2}\rho(|c|^2)^2
\,dc\,dw\,d\omega
\tag{29}
$$

are invariant Hermitian forms. Schur's lemma makes their ratio constant on each irreducible summand; the half-return exchanges the summands and preserves both forms, so the constants agree. Set

$$
c_J=\frac{\|p\|_J^2}{\|p\|_\eta^2}>0.
\tag{30}
$$

The numerator and denominator are finite explicit scalar polynomial integrals. Equations (28)–(30), applied coefficientwise and integrated over the original compact base, give

$$
\boxed{
\mathsf G_{44}^A
=\|\widetilde A v_4\|^2
=c_J\|A\phi\|^2
=c_J n^2>0.
}
\tag{31}
$$

Thus the actual fourth-jet packet can be used in (22), with selected flux $c_Jn^2/\sqrt{21}$. If desired, multiplying the initial jet by $c_J^{-1/2}$ makes its selected Gram norm exactly $n^2$. The finite-jet proof preceding this refinement already establishes (3)–(4) without this sharper scalar identity.

## New selected compact source

Fix $\eta_0>0$ and take the outgoing witness $u=u_+$. Put

$$
\mathfrak f_A=\frac{\mathfrak g_A}{\sqrt{21}},\qquad
g_A=(S_A^*-i\eta_0)Au=A(K-i\eta_0)u.
\tag{32}
$$

The quotient flux-to-source identity gives

$$
\|P_{\ker(S_A^*+i\eta_0)}g_A\|
\ge\sqrt{2\eta_0\mathfrak f_A}.
\tag{33}
$$

For the same invariant radial cutoff as in the compact-source construction, define an actual compact preimage and its selected source by

$$
\psi_R=\zeta(r/R)(K-i\eta_0)u\in\mathcal D,
\qquad f_{A,R}=A\psi_R.
\tag{34}
$$

The existing tube cutoff and compact $c$ support make this preimage compact in all normal coordinates. Since $A$ commutes with $\zeta(r/R)$, (23) gives

$$
\delta_{A,R}:=\|g_A-f_{A,R}\|\le C_A R^{-1/2}.
$$

For every sufficiently large fixed $R$,

$$
\boxed{
\|P_{\ker(S_A^*+i\eta_0)}f_{A,R}\|
\ge\sqrt{2\eta_0\mathfrak f_A}-\delta_{A,R}>0.
}
\tag{35}
$$

The incoming witness supplies the opposite-sign version. Both are new selected compact sources with explicit compact preimages. Their physical transfers use the same fixed actual $A_h$ and the established compact-profile transfer; their nonzero limiting norms give admissible normalizations. These are statements within the selected superspin and carrier quotient.

The source in (34) is not $A\phi$, and (31) is an initial transverse norm identity rather than a deficiency pairing with $A\phi$. Therefore neither the nonzero selected jet nor (35) proves a nonzero deficiency projection of the previously fixed radial-bump polynomial column. The result also does not select a physical limiting generalized resolvent, establish multiple physical limits, give an on-shell radiation width, or prove an eigenvalue or resonance.
