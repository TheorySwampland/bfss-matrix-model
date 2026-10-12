# Radial charge profile

## Result

The actual sixteen-charge equation admits a self-adjoint radial evolution form. On an interval where the angular norm $f(r)$ of the polar half-density is positive, write $\Phi=fv$, $\|v\|=1$, and retain the quantities

$$
h=f'/f,\qquad G=\|v'\|^2,\qquad W=2G-h'
\tag{1}
$$

from [Radial profile optimization](radial-profile-optimization.md). For every real unit charge label $\xi\in\mathbb R^{16}$ there are self-adjoint angular operators

$$
M_\xi(r)=\frac{A_\xi}{r}+r^2B_\xi,
\qquad \Phi'=M_\xi(r)\Phi,
\tag{2}
$$

with a common angular domain. Consequently

$$
\boxed{\begin{gathered}
\langle v,v'\rangle=0,\qquad
h=\langle v,M_\xi v\rangle,\qquad
G=\operatorname{Var}_v(M_\xi),\\
h'=\langle v,M_\xi'v\rangle+2G,
\qquad
W=-\langle v,M_\xi'v\rangle
=\frac{\langle A_\xi\rangle_v}{r^2}-2r\langle B_\xi\rangle_v.
\end{gathered}}
\tag{3}
$$

Polarizing in all real charge labels supplies 135 traceless symmetric angular constraints, of Spin(9) types $9\oplus126$. Their joint angular principal symbol has a nonzero common Clifford vacuum kernel at every nonzero angular covector. Thus they do not give an immediate elliptic angular coercivity estimate. This statement concerns the principal symbol, not a family of actual ground states.

There is a qualitative consequence specific to the nonconstant BFSS potential: $G$ cannot vanish identically on any open positive-profile interval. No quantitative lower bound in $N$ follows. The scalar average of (3) recovers the preceding radial Yukawa Ward identity exactly; it does not improve the $N^{1/3}$ estimate. The new matrix-specific target is control of the actual angular evolution subject to the full polarized constraints. This note records a twenty-fourth-batch derivation.

## Actual radial operator

Set $d=N^2-1$, $D=9d$, and $a=(D-1)/2$. Use the CAR and charge normalization of [the radial spinor calculation](radial-spinor-energy.md#coefficient-convention). An ambient coordinate index $\mu=(i,A)$ includes spatial and color indices. For a real unit spinor $\xi$, put

$$
\Gamma_{iA}(\xi)=\sqrt2\,\theta^A(\gamma^i\xi),
\qquad
\{\Gamma_\mu(\xi),\Gamma_\nu(\xi)\}=2\delta_{\mu\nu}I,
\qquad C_\xi(n)=\sum_\mu n_\mu\Gamma_\mu(\xi).
\tag{4}
$$

The Clifford relation follows because the diagonal real spinor contraction of $\gamma^{ij}$ vanishes. Let

$$
U_\xi(n)=\theta(b_\xi(n)),
\qquad
b_\xi(n)^A=-\sum_{i<j}[n_i,n_j]^A\gamma^{ij}\xi.
\tag{5}
$$

Thus $Q_\xi=-i\Gamma(\xi)\cdot\nabla/\sqrt2+r^2U_\xi(n)$. The actual charge algebra gives

$$
C_\xi^2=I,\qquad U_\xi^*=U_\xi,\qquad
U_\xi^2=V(n)I,\qquad \{C_\xi,U_\xi\}=0.
\tag{6}
$$

The last relation is the same cubic Clifford cancellation used in the radial Ward identity. The quartic relation includes the Jacobi cancellation and applies to every real unit charge, not just the sixteen basis labels.

Define on the smooth spherical fermion core

$$
A_\xi=aI-C_\xi\Gamma(\xi)\cdot\nabla_S,
\qquad
B_\xi=-i\sqrt2\,C_\xi U_\xi.
\tag{7}
$$

The polar half-density conjugation gives exactly

$$
\widetilde Q_\xi
=-\frac{i}{\sqrt2}C_\xi
\left(\partial_r-\frac{A_\xi}{r}\right)+r^2U_\xi
=-\frac{i}{\sqrt2}C_\xi(\partial_r-M_\xi).
\tag{8}
$$

Since $Q_\xi\Omega_N=0$ for every real charge, (8) proves (2).

Both operators in (7) are Hermitian. For $A_\xi$, the expression $C_\xi\Gamma(\xi)\cdot\nabla_S$ is a sum of products of constant skew-Hermitian Clifford bivectors with commuting skew-adjoint angular rotation fields. They satisfy

$$
\boxed{\begin{gathered}
\{A_\xi,C_\xi\}=0,\qquad
A_\xi^2-A_\xi=-\Delta_S+a(a-1),\\
B_\xi^*=B_\xi,\qquad
\{B_\xi,C_\xi\}=0,\qquad B_\xi^2=2V(n)I.
\end{gathered}}
\tag{9}
$$

The first line gives equivalence of the graph norm of $A_\xi$ and the spherical $H^1$ norm. It also gives essential self-adjointness: a deficiency vector is smooth by the elliptic second-order identity, and symmetry then excludes a nonreal eigenvalue. Thus the self-adjoint domain is $H^1(S^{D-1};\mathcal F_N)$. The smooth bounded multiplier $B_\xi$ preserves a common domain for $M_\xi(r)$ on every compact radial interval. The actual state is smooth there, so the differentiations and second angular moments in (3) are defined.

For reference, the full spherical spectrum is

$$
\operatorname{spec}A_\xi
=\{\pm(a+\ell):\ell=0,1,2,\ldots\}.
\tag{10}
$$

A homogeneous Clifford-monogenic polynomial of degree $\ell$ supplies the eigenvalue $a+\ell$; multiplication by $C_\xi$ supplies its negative. The spherical harmonic decomposition into these two monogenic pieces is complete. In particular $\|A_\xi u\|\ge a\|u\|$, but there is no corresponding inequality $\langle A_\xi\rangle_u\ge a$. The negative branch cannot be discarded on the basis of (10).

The operators preserve the gauge-invariant angular subspace. A fixed charge label does not define a Spin(9)-invariant operator, so that singlet subspace must not be treated as a reducing subspace of $A_\xi$ merely because the actual state is a singlet.

On physical angular vectors, the same-charge square gives one further exact relation:

$$
\{A_\xi,B_\xi\}+2B_\xi=2F(n).
\tag{11}
$$

Indeed, using $\{C_\xi,M_\xi\}=0$ in (8) yields
$\widetilde Q_\xi^2=-\partial_r^2/2+(M_\xi'+M_\xi^2)/2$.
The powers $r^{-2}$ and $r^4$ agree by (9), and the coefficient of $r$ is (11). The physical restriction matters because the full ambient supercharge square can contain a Gauss term.

## Profile identity and its scalar average

Equation (2) gives

$$
v'=(M_\xi-h)v.
\tag{12}
$$

Taking its inner product with $v$ shows that the complex inner product $\langle v,v'\rangle$ vanishes, not only its real part: $M_\xi$ is Hermitian, while normalization and $h=f'/f$ determine its real expectation. Taking its norm and differentiating $h=\langle M_\xi\rangle_v$ prove (3).

For a real compact radial multiplier $\chi$, the exact optimized profile form therefore becomes

$$
\boxed{
s_\chi^2
=\frac12\|\chi'\Phi\|^2
-\int\chi(r)^2f(r)^2\langle M_\xi'(r)\rangle_v\,dr.
}
\tag{13}
$$

This is an actual matrix expectation. The large gap in $|A_\xi|$ does not fix the sign of its contribution because the expectation of $A_\xi$ can involve both spectral branches.

Let $\overline B=16^{-1}\sum_\alpha B_{e_\alpha}$. The definitions in (5)--(7) and the symmetrized radial multiplier of the earlier Ward identity give

$$
F_{\rm rad}(rn)=8r\,\overline B(n).
\tag{14}
$$

Averaging the two relations $h=\langle A_\xi\rangle/r+r^2\langle B_\xi\rangle$ and (3) over the sixteen basis charges thus gives

$$
\boxed{
W(r)=\frac{h(r)}r-\frac38
\langle v(r),F_{\rm rad}(r\cdot)v(r)\rangle.
}
\tag{15}
$$

Integrating the first term in (15) against $\chi^2f^2$ reproduces the complete cutoff identity in [Radial energy from negative weight](radial-negative-weight.md#actual-radial-response). Thus a bound obtained only by replacing $B_\xi$ or $F_{\rm rad}$ with its norm returns to the already established scalar comparison. The additional content lies in the angular evolution and its simultaneous constraints.

## Polarized constraint

Use basis labels $\alpha,\beta\in\{1,\ldots,16\}$, and abbreviate $C_\alpha=C_{e_\alpha}$, $\Gamma_\alpha=\Gamma(e_\alpha)$ and $U_\alpha=U_{e_\alpha}$. Define the symmetric operator matrices

$$
\begin{aligned}
A_{\alpha\beta}
&=a\delta_{\alpha\beta}I
-\frac12(C_\alpha\Gamma_\beta+C_\beta\Gamma_\alpha)\cdot\nabla_S,\\
B_{\alpha\beta}
&=-\frac{i}{\sqrt2}(C_\alpha U_\beta+C_\beta U_\alpha),\\
M_{\alpha\beta}(r)&=r^{-1}A_{\alpha\beta}+r^2B_{\alpha\beta},
\qquad \overline M=\frac1{16}\sum_\alpha M_{\alpha\alpha}.
\end{aligned}
\tag{16}
$$

Hermiticity follows by real polarization of (7). The charge equation for arbitrary real $\xi$, including nonunit labels, is

$$
\left(\sum_{\alpha,\beta}\xi_\alpha\xi_\beta M_{\alpha\beta}\right)\Phi
=|\xi|^2\Phi'.
\tag{17}
$$

Consequently

$$
\boxed{\begin{gathered}
\overline M\Phi=\Phi',\qquad
\mathcal K_{\alpha\beta}(r)\Phi=0,\\
\mathcal K_{\alpha\beta}
:=M_{\alpha\beta}-\delta_{\alpha\beta}\overline M.
\end{gathered}}
\tag{18}
$$

There are 135 traceless symmetric tensor components. They are not 135 independent differential constraints: the subsequent [compatibility calculation](radial-compatibility-curvature.md#dependence-of-the-polarized-constraint) expresses them through fifteen basis differences with variable Clifford coefficients. In a real gamma basis,
$\operatorname{Sym}^2(\mathbb R^{16})=\mathbf1\oplus\mathbf9\oplus\mathbf{126}$:
the traceless equations are equivalently the nine contractions with $\gamma^i$ and the 126 contractions with $\gamma^{ijkl}$. Singlet invariance alone does not make these operator equations automatic; a nontrivial tensor operator can map a singlet vector into its tensor type. The equations retain the full charge condition.

## Common principal vacuum

Fix $n\in S^{D-1}$ and a unit tangential covector $\eta$, identified with a real vector satisfying $n\cdot\eta=0$. In the real fermion coefficient space $\mathcal E=\mathfrak k\otimes\mathbb R^{16}$, define two frames

$$
e_\alpha^A=\sum_i n_i^A\gamma^ie_\alpha,
\qquad
p_\alpha^A=\sum_i\eta_i^A\gamma^ie_\alpha.
\tag{19}
$$

The symbol $e_\alpha$ on the right denotes the standard charge basis. The frame Gram matrices obey

$$
\langle e_\alpha,e_\beta\rangle
=\langle p_\alpha,p_\beta\rangle=\delta_{\alpha\beta},
\qquad
T_{\alpha\beta}:=\langle e_\alpha,p_\beta\rangle,
\qquad T^t=-T.
\tag{20}
$$

The symmetric part of the cross Gram matrix is exactly $(n\cdot\eta)I=0$. The two frames need not span a 32-dimensional space.

Extend the CAR coefficient map $\theta$ complex linearly and set

$$
q_\alpha^\pm=\theta(p_\alpha)\mp i\theta(e_\alpha).
\tag{21}
$$

Equation (20) gives $\{q_\alpha^\pm,q_\beta^\pm\}=0$ for every pair. Their coefficient span is therefore a complex isotropic subspace. Its dimension can be less than sixteen; no independence assumption is needed. Extend a basis of that isotropic subspace to a maximal isotropic basis of $\mathcal E_\mathbb C$. The ordinary fermion Fock construction then gives a nonzero common annihilator space

$$
\mathcal V_\pm(n,\eta)=\bigcap_\alpha\ker q_\alpha^\pm\ne\{0\}.
\tag{22}
$$

For a unit real charge $\xi$, the principal symbol of $A_\xi$ is

$$
\sigma_1(A_\xi)(n,\eta)
=-iC_\xi\Gamma(\xi)\cdot\eta
=-2i\theta(e_\xi)\theta(p_\xi).
\tag{23}
$$

If $\psi_\pm\in\mathcal V_\pm$, then $\theta(p_\xi)\psi_\pm=\pm i\theta(e_\xi)\psi_\pm$, and hence

$$
\sigma_1(A_\xi)(n,\eta)\psi_\pm=\pm\psi_\pm
\quad\text{for every real unit }\xi.
\tag{24}
$$

Polarizing (24) proves

$$
\boxed{
\sigma_1(\mathcal K_{\alpha\beta})(r,n,\eta)\psi_\pm=0
\quad\text{for all }\alpha,\beta.
}
\tag{25}
$$

Thus the full collection of 135 equations is not jointly elliptic in the angular variables. In particular it cannot supply an ambient angular estimate of the form
$\|u\|_{H^1}\le C_r(\sum_{\alpha,\beta}\|\mathcal K_{\alpha\beta}(r)u\|+\|u\|)$.
Localized high-frequency wave packets with coefficient in the symbol kernel violate such an estimate. At a covector horizontal to gauge and spatial rotation orbits, the principal symbols of those orbital constraints vanish as well. This last observation is only a principal-symbol statement; it constructs no global gauge-invariant singlet solution.

The same isotropic argument explains why the potential compatibility alone gives no improvement of its norm. At a point with $V(n)>0$, replace $p_\alpha$ in (19)--(24) by $b_{e_\alpha}(n)/\sqrt{2V(n)}$. The charge algebra makes this another orthonormal frame with skew cross Gram matrix. There are therefore nonzero pointwise vectors on which every $B_\xi$ has the same extreme eigenvalue $\pm\sqrt{2V(n)}$. These vectors are not being used as actual angular profiles or BFSS ground states. The construction remains valid when the relevant Gram matrix is degenerate.

## Forced profile variation and remaining target

For every unit $\xi$, the angular multiplication operator $B_\xi$ has no $L^2(S^{D-1};\mathcal F_N)$ eigenvector. Indeed, $B_\xi w=bw$ and (9) would imply

$$
(2V(n)-b^2)w(n)=0.
\tag{26}
$$

The restriction $V(n)$ is a nonconstant polynomial potential on the sphere: it vanishes at commuting tuples and is positive at suitable noncommuting tuples. Every level set has spherical measure zero. One elementary way to see this is to use the nonzero homogeneous polynomial $V(X)-c|X|^4$ and the fact that a nonzero polynomial has a Lebesgue-null zero set. Thus (26) forces $w=0$. In particular,

$$
\operatorname{Var}_{v(r)}(B_\xi)>0
\tag{27}
$$

at each radius where the normalized actual profile is defined. There is no uniform spectral variance gap: angular functions can be localized near a level set. Such arbitrary localized functions are not assertions about the actual state.

If $G=0$ on an open positive-profile interval, then $v$ is constant there. Multiplying (2) by $r$ and using two distinct radii gives

$$
A_\xi v+r^3B_\xi v=rh(r)v
\quad\Longrightarrow\quad B_\xi v=bv,
\tag{28}
$$

contradicting (26). Hence the actual angular and fermionic profile must vary on every such interval. This distinguishes it from the constant-profile scalar comparison, but supplies no lower bound on the size of that variation and no rank estimate for the optimized trial energy.

The remaining problem is quantitative and integrated: control $-\langle M_\xi'\rangle_v$, or equivalently the full profile variance and logarithmic curvature, along the actual solution of (18). The spectral gap of $|A_\xi|$, the existence of all 135 constraints, and pointwise Clifford compatibility do not by themselves provide that control. No $O(N^{-1})$ upper bound, conflicting lower bound, or positive point-spectrum conclusion is proved here.
