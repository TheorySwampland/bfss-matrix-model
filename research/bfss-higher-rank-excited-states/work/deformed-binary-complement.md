# Deformed binary complement

Date: 2026-10-14. Batch: 040. Status: a uniform local fixed-energy complementary inverse for the actual nested SU(3) sectorial form, with an unbounded SU(2) child and a fixed real covariant fast projection. The deduction uses the local balanced form and covariant-section estimates cited below and awaits independent review. The unit [entry](../ENTRY.md) was read in full. No global spectral conclusion is asserted.

## Result

Work in the intrinsic binary coordinate and exact density representation of [nested binary balanced form](nested-binary-balanced-form.md). Write $c\in\mathbb R^9$ for the outer center vector and $C(c)$ for its block-scalar matrix tuple, so $X=C(c)+B+Y$. The domain is

$$
\mathcal U=\{r=|c|>R_0,\quad |B|<\epsilon r,\quad |Y|<K\}.
\tag{1}
$$

The positive constant $K$ is fixed, and $\epsilon>0$ is fixed sufficiently small. The child coordinate $B$ has no fixed absolute bound. Boundary conditions are Dirichlet in this coordinate domain; in particular the slow boundary is defined over the center and child base, not by a sharp total ambient radius. Retain the full residual gauge equivariance and the complete slow Clifford module.

Let $q_\sigma$ be the actual local nested deformed form, including the exact physical density, on its common domain $\mathcal V$. Use the nonnegative reference form

$$
q_{\rm ref}=q_2^{\rm ung}+t_C+q_{\rm ext},
\tag{2}
$$

where the external form retains the complete frozen Gauss metric. Let $P$ be the orthogonal fiber projection onto the covariant fast section, compactly cut inside $|Y|<K$ and normalized. It acts as the identity on the slow Clifford module. Put $Q=1-P$ and $\mathscr H_Q=Q\mathscr H$.

The construction below proves that $P\mathcal V\subset\mathcal V$ with a uniform reference graph bound. Therefore

$$
\mathcal V_Q=\mathcal V\cap\mathscr H_Q=Q\mathcal V
\tag{3}
$$

is a closed form subspace, dense in $\mathscr H_Q$. Define $D_\sigma$ as the operator associated with the restriction of $q_\sigma$ to $\mathcal V_Q$. This is a form compression of the actual Hamiltonian. An operator expression $QH_\sigma Q$ with an unstated operator domain is not used.

There exist $\theta_0,a,c>0$, independent of an exhaustion of the child and of every angular or residual color representation, with the following property. Given a fixed real $M$, choose $R_0$ sufficiently large. For every $|\theta|\le\theta_0$, every $z$ with $\operatorname{Re}z\le M$, and every $u\in\mathcal V_Q$,

$$
\boxed{
\operatorname{Re}\bigl(q_{i\theta}[u]-z\|u\|^2\bigr)
\ge a\,q_{\rm ref}[u]+c\|r^{1/2}u\|^2.
}
\tag{4}
$$

Consequently $D_{i\theta}-z$ is invertible and

$$
\boxed{
\|(D_{i\theta}-z)^{-1}\|\le C/R_0,
\qquad
\|r^{1/2}(D_{i\theta}-z)^{-1}r^{1/2}\|\le C.
}
\tag{5}
$$

The second sandwich has its bounded form-extension meaning. On a compatible slow annulus $a_0R<r<a_1R$, the first estimate is $C/R$. There is also a full energy-space inverse, stated below. The parameter range is a fixed small angle, rather than the entire expected dilation wedge.

## Local input

The [nested binary form](nested-binary-balanced-form.md), equations (11), (21), (27), and (5), supplies

$$
\begin{aligned}
H_{\rm ext}(C(c)+B)&=\frac1{16}\sum_{\alpha=1}^{16}E_\alpha(C(c)+B)^2\ge0,\\
|q_0[u]-q_{\rm ref}[u]|&\le\delta\,q_{\rm ref}[u]+C_1\|u\|^2,\\
|q_\sigma[u]-q_0[u]|&\le L|\sigma|\bigl(q_0[u]+C_0\|u\|^2\bigr).
\end{aligned}
\tag{6}
$$

Here $\delta=C\epsilon^2+C_K/R_0$. After fixing sufficiently small $\epsilon$ and sufficiently large $R_0$, take $\delta\le1/4$. The constants in (6) and its fixed parameter disk are uniform for all larger $R_0$. The form $q_2^{\rm ung}$ is the complete nonnegative child form, as proved in [ungauged SU(2) balanced form](su2-ungauged-balanced-form.md), equations (2) and (4), including arbitrary spectator representations.

The [covariant fast-line construction](covariant-fast-moment.md), equations (6), (7), and (14), supplies a smooth even rank-one fast section with bounded prescribed finite oscillator moments and parameter derivatives. Its charge defect is controlled by the child commutator. The projection need not annihilate any external charge at a noncommuting child tuple. In particular, the positivity in the first line of (6) will never be replaced by an assertion that $H_{\rm ext}$ has an exact zero mode there.

All form comparisons below begin on the compact physical core. The definition of $\mathcal V$ is its closure in $q_{\rm ref}+\|\cdot\|^2$, identified with the actual local physical form domain by (6).

## Fixed covariant projection

Write the dimensionless child as $w=B/r$ and use the unitary fast dilation $t=\sqrt r\,Y$. The center direction is $e=c/r$. The covariant section in these coordinates will be denoted by $\widehat\chi(e,w,t)$. It takes values in the external fast Clifford module only. With 32 real fast coordinates, its physical unit section is

$$
\chi(c,B,Y)=r^8\widehat\chi(e,B/r,\sqrt r\,Y).
\tag{7}
$$

Choose a smooth invariant even cutoff $\beta(Y)$, equal to one for $|Y|<K/3$ and zero for $|Y|>2K/3$, and set

$$
\chi^{\rm cut}(c,B,Y)
=\frac{\beta(Y)\chi(c,B,Y)}{\|\beta\chi(c,B,\cdot)\|_f},
\qquad
Pu=\chi^{\rm cut}\langle\chi^{\rm cut},u\rangle_f.
\tag{8}
$$

The denominator is bounded away from zero uniformly for large $R_0$. Indeed the cutoff transition lies at $|t|\asymp\sqrt r$, and the available oscillator moments show that the omitted tail is smaller than any prescribed inverse power of $r$. The same assertion holds after the finite number of derivatives or charge applications used below, by choosing a sufficiently high finite moment order first.

Regard $P$ also as a projection on the entire fast plane, with its cut section extended by zero outside $|Y|<K$. Let $P_0(c)$ be the scalar-center vacuum projection on that plane. Smoothness at $w=0$ gives the pointwise fiber estimate

$$
\|P-P_0\|\le C\epsilon+C_mr^{-m}.
\tag{9}
$$

The powers here are independent of an exhaustion in $|B|$. The constant $C_m$ depends on the selected finite moment order and $K$.

Differentiation of (7) gives

$$
\|\partial_BP\|+\|\nabla_c^{\rm hor}P\|\le C/r.
\tag{10}
$$

For the center derivative, the radial fast-dilation generator acting on the known section costs $r^{-1}$, and the angular frame derivatives have the same size. These are bounds on bounded fiber commutators with the projection, not bounds on the full unbounded fast angular generators. One can keep $B$ in Cartesian coordinates: the moving transverse frame depends only on $c$, as in [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md). Its connection acts on fast variables, and the section's oscillator derivatives bound its commutator with $P$. A finite frame cover gives the same intrinsic estimate. No child orbital generator is replaced by a bounded spin multiplier.

## Uniform form-domain preservation

Let $S_{2,\alpha}$ be the sixteen ungauged child charges. On the compact physical core,

$$
q_2^{\rm ung}[u]=\frac1{16}\sum_\alpha\|S_{2,\alpha}u\|^2.
\tag{11}
$$

The potential and Clifford coefficients of these charges act only on child variables and the slow Clifford module. The projection in (8) acts on external fast Clifford variables and is even. Thus it commutes with these coefficients, including in the graded tensor factorization, and

$$
[S_{2,\alpha},P]
=\sum_j A_{\alpha j}\partial_{B_j}P,
\qquad
\|[S_{2,\alpha},P]\|\le C/r.
\tag{12}
$$

It follows directly from (11), without separately controlling the unweighted child kinetic and bosonic potential, that

$$
q_2^{\rm ung}[Pu]\le2q_2^{\rm ung}[u]+CR_0^{-2}\|u\|^2.
\tag{13}
$$

Similarly, applying (10) to the horizontal center derivative gives

$$
t_C[Pu]\le2t_C[u]+CR_0^{-2}\|u\|^2.
\tag{14}
$$

The estimate also applies to a center kinetic form represented by a finite sum of local frame squares. The scalar partition commutes with $P$, and its derivatives have size $O(r^{-1})$.

For the external term define

$$
\kappa(B)^2=\sum_{i<j}|[B_i,B_j]|^2.
\tag{15}
$$

The fast-charge defect from the covariant-section note and physical scaling imply, pointwise in the slow base,

$$
\|E_\alpha(C(c)+B)\chi^{\rm cut}\|_f
\le C r^{-3/2}\kappa(B)+C_mr^{-m}.
\tag{16}
$$

Indeed the normalized dimensionless commutator is $r^{-2}\kappa(B)$ and the physical fast charge has the prefactor $r^{1/2}$. Fast-cutoff derivatives contribute only the indicated tail error. Since $E_\alpha$ differentiates only fast variables, the first line of (6) gives

$$
q_{\rm ext}[Pu]
\le C\int r^{-3}\kappa(B)^2|u|^2+C_mR_0^{-m}\|u\|^2.
\tag{17}
$$

The weighted bosonic child potential in this expression is harmless. At each fixed center, the ungauged child form is nonnegative, including the arbitrary fast spectator space. Since $r^{-3}$ commutes with its derivatives, $V_B\asymp\kappa(B)^2$, and $|V_{F,2}(B)|\le C|B|\le C\epsilon r$,

$$
\begin{aligned}
\int r^{-3}\kappa(B)^2|u|^2
&\le C\int r^{-3}(T_B+V_B)[u]\\
&=C\int r^{-3}\bigl(q_2^{\rm ung}-V_{F,2}\bigr)[u]\\
&\le CR_0^{-3}q_2^{\rm ung}[u]
  +C\epsilon R_0^{-2}\|u\|^2.
\end{aligned}
\tag{18}
$$

The notation in the first two lines denotes weighted integrated forms. Equation (18) does not assert $T_B+V_B\le Cq_2^{\rm ung}$ without the decaying weight.

Combining (13), (14), (17), and (18) proves

$$
q_{\rm ref}[Pu]+\|Pu\|^2
\le C\bigl(q_{\rm ref}[u]+\|u\|^2\bigr).
\tag{19}
$$

Projection of a compact physical core vector is again smooth, retains compact slow support, and has fast support in $|Y|<2K/3$. Exact covariance preserves the physical gauge constraint. Hence $P$ maps the core into the core, and (19) passes to its completion. The same holds for $Q$.

Consequently $\mathcal V_Q$ in (3) is closed in the form norm. It is dense in $\mathscr H_Q$: apply $Q$ to an ambient core approximation in the Hilbert norm. Slow Dirichlet boundaries are preserved because the projection acts fiberwise over that base; its compact fast output has zero trace at the fast boundary. This establishes a uniform domain statement on the entire unbounded-child cone, rather than only a separate domain assertion on each compact annulus.

## Scalar fast comparison

Let $q_{f,0}$ be the scalar-center external supersymmetric oscillator on the full fast plane. Its combined bosonic and fast-fermion ground is the rank-one line $P_0$, and for a normalization-dependent $\nu>0$,

$$
q_{f,0}[v]\ge\nu r\|(1-P_0)v\|_f^2.
\tag{20}
$$

This bound holds on the full fast Clifford and oscillator Hilbert space. On the physical central-U(1)-neutral subspace the occupation parity improves the numerical gap, but no such improvement is needed here. The scalar oscillator and its neutral version are recorded in [actual threshold-relative complementary gap](actual-threshold-complement-gap.md), equations (5) and (6).

The dimensionless coefficients of $H_{\rm ext}/r$ depend smoothly on $(e,B/r)$ on a fixed slightly larger cone. Its kinetic metric differs from the scalar one by $O(\epsilon^2)$, its quadratic potential coefficients differ by $O(\epsilon)$, and its finite fast-fermion matrix differs by $O(\epsilon)$. The scalar uncancelled oscillator is controlled by its nonnegative combined form plus its scalar zero-point energy. Therefore, pointwise in the slow base,

$$
|q_{\rm ext}[v]-q_{f,0}[v]|
\le C\epsilon\bigl(q_{f,0}[v]+r\|v\|_f^2\bigr).
\tag{21}
$$

For vectors in the local Dirichlet domain, use zero extension to the full fast plane in this comparison. The auxiliary scalar projection need not preserve the Dirichlet domain; it is used only in the fiber inequality.

If $Pu=0$, then (9) implies pointwise in the slow base

$$
\|P_0u\|_f\le\rho(r)\|u\|_f,
\qquad
\rho(r)=C\epsilon+C_mr^{-m}.
\tag{22}
$$

Choose $\epsilon$ first so that $C\epsilon$ is small in (21) and (22), and then $R_0$ so that the tail term in $\rho$ is small. Combining (20)--(22) gives

$$
\begin{aligned}
q_{\rm ext}[u]
&\ge(1-C\epsilon)q_{f,0}[u]-C\epsilon\|r^{1/2}u\|^2\\
&\ge\int\bigl[(1-C\epsilon)\nu(1-\rho(r)^2)-C\epsilon\bigr]
 r\|u(c,B,\cdot)\|_f^2\,dc\,dB\\
&\ge\gamma\|r^{1/2}u\|^2
\end{aligned}
\tag{23}
$$

for some fixed $\gamma>0$. In particular,

$$
\boxed{q_{\rm ref}[u]\ge\gamma\|r^{1/2}u\|^2,
\qquad u\in\mathcal V_Q.}
\tag{24}
$$

The proof uses closeness to the scalar vacuum only to obtain a fixed positive excitation gap on the complement. It does not use a scalar Gaussian as a uniform replacement for the retained child-dependent external cancellation. In particular it introduces no retained vacuum error of size $|B|^2/r$.

## Actual real coercivity

By (6) and (24),

$$
q_0[u]\ge(1-\delta)q_{\rm ref}[u]-C_1\|u\|^2
\ge\bigl((1-\delta)\gamma R_0-C_1\bigr)\|u\|^2,
\qquad u\in\mathcal V_Q.
\tag{25}
$$

This is an estimate on the actual physical form compression. All internal potential, external curvature, kinetic mixing, gauge, and density corrections have already been retained in the nested comparison (6). The argument does not insert the principal oscillator in place of the actual Hamiltonian.

For later use, increasing $R_0$ once more gives

$$
q_0[u]\ge c_1 q_{\rm ref}[u]+c_2\|r^{1/2}u\|^2
\tag{26}
$$

with positive constants $c_1,c_2$. The complete nonnegative child form remains in the first term. No lower bound in a particular child angular sector and no internal excitation threshold are needed for this fixed-energy result.

## Complex coercivity

The projection $P$ and its complementary form domain are kept fixed as $\sigma$ varies. Restricting the already established common closed sectorial form to the closed form subspace $\mathcal V_Q$ gives a holomorphic common-domain family. No analytic deformation of the projection is required.

Choose $\theta_0$ inside the local parameter disk in (6) and so that $L\theta_0\le1/4$. Since $q_0$ is real,

$$
\begin{aligned}
\operatorname{Re}q_{i\theta}[u]
&\ge(1-L|\theta|)q_0[u]-L|\theta|C_0\|u\|^2\\
&\ge\frac9{16}q_{\rm ref}[u]-C_2\|u\|^2,
\qquad |\theta|\le\theta_0.
\end{aligned}
\tag{27}
$$

The constants are uniform for the previously chosen range of $R_0$. Put $b=9/16$. For $\operatorname{Re}z\le M$, choose

$$
R_0\ge\frac{2(C_2+\max(M,0))}{b\gamma}
\tag{28}
$$

in addition to the geometric, cutoff, and comparison lower bounds. Equations (24) and (27) yield

$$
\operatorname{Re}\bigl(q_{i\theta}[u]-z\|u\|^2\bigr)
\ge\frac b2q_{\rm ref}[u]
\ge\frac b4q_{\rm ref}[u]
   +\frac{b\gamma}4\|r^{1/2}u\|^2.
\tag{29}
$$

This proves (4). It is a direct numerical-range estimate for the complex form. The real-part direction already works for these sufficiently small fixed angles; an additional phase rotation is unnecessary. Holomorphic dependence alone would not imply (29).

## Energy inverse

Let $A_Q$ be the positive self-adjoint operator in $\mathscr H_Q$ associated with the restricted reference form $q_{\rm ref}|_{\mathcal V_Q}$. By (24), $A_Q\ge\gamma R_0$. Equip $\mathcal V_Q$ with the equivalent norm $\|A_Q^{1/2}u\|$.

The form $q_{i\theta}-z\langle\cdot,\cdot\rangle$ is bounded on this energy space for each $z$, and (29) is uniformly coercive there for $\operatorname{Re}z\le M$. The complex Lax--Milgram argument therefore gives a bijection from $\mathcal V_Q$ to its antidual with uniform inverse norm. Its restriction to Hilbert-space data is the resolvent of the associated sectorial operator. In particular,

$$
\boxed{
\|A_Q^{1/2}(D_{i\theta}-z)^{-1}A_Q^{1/2}\|
\le C.
}
\tag{30}
$$

Here and below each initially unbounded sandwich denotes the bounded extension defined by the form inverse. More explicitly, $A_Q^{1/2}$ on the right maps Hilbert-space data to the energy antidual, the inverse maps that antidual to $\mathcal V_Q$, and the left factor maps $\mathcal V_Q$ back to $\mathscr H_Q$.

For unweighted Hilbert-space data, (29) and $q_{\rm ref}\ge\gamma R_0\|\cdot\|^2$ give

$$
\begin{aligned}
\|(D_{i\theta}-z)^{-1}\|&\le C R_0^{-1},\\
\|A_Q^{1/2}(D_{i\theta}-z)^{-1}\|&\le C R_0^{-1/2}.
\end{aligned}
\tag{31}
$$

Since $P$ acts fiberwise over the slow base, multiplication by $r^{1/2}$ commutes with $P$ and $Q$. Equation (24) shows that it maps $\mathcal V_Q$ boundedly to $\mathscr H_Q$. Its adjoint thus defines the corresponding map from $\mathscr H_Q$ to the energy antidual. Consequently (30) gives

$$
\begin{aligned}
\|r^{1/2}(D_{i\theta}-z)^{-1}r^{1/2}\|&\le C,\\
\|A_Q^{1/2}(D_{i\theta}-z)^{-1}r^{1/2}\|&\le C,\\
\|r^{1/2}(D_{i\theta}-z)^{-1}A_Q^{1/2}\|&\le C.
\end{aligned}
\tag{32}
$$

These statements are useful when mixed blocks are controlled as maps between the retained and complementary energy spaces. The form inverse itself supplies no estimate on those mixed blocks.

All arguments also apply on a compatible slow-center annulus $a_0R<r<a_1R$, keeping the same child cone and fixed fast width. Projection preserves the added slow Dirichlet boundary. Replacing the lower bound $r\ge R_0$ by $r\ge a_0R$ in (31) gives the claimed $O(R^{-1})$ complementary resolvent, with constants independent of the unbounded child range allowed on that annulus.

## Scope

This result supplies the actual local complementary block for a fixed real covariant Feshbach splitting of the nested deformed form. The child angular momentum, including arbitrary spectator color, remains in its complete nonnegative form. No exact common fast kernel, child singlet hypothesis, fixed-child compact exhaustion, or child spectral gap is used.

The fixed real projection is an admissible holomorphic block decomposition because the full form family already has a common domain. If a later construction requires a moving analytic projection, its domain and transfer bounds need to be proved separately; they are not prerequisites for the fixed-projection result here.

The binary cone and fixed fast width still have artificial boundaries. This note does not remove them, estimate the retained block or mixed block, construct a global parametrix, identify the deformed essential spectrum, or exclude an embedded eigenvalue. Its small fixed-angle coercivity does not establish the full anticipated dilation wedge.
