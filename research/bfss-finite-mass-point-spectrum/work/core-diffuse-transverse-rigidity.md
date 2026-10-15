# Actual rigidity at a vanishing transverse source

## Result

If the common transverse source from the [first-response theorem](core-diffuse-first-response.md) tends to zero, the actual mean, position, potential and constraint images enter one positive frequency branch. All sixteen spin endpoint defects vanish in the native form norm. The whole regularized transverse row then vanishes, including any possible component at zero scaled energy.

The same degeneration determines the normal constraint distribution. Its joint weak limit with the spatial variance is a centered Gaussian mixture, with the variance distribution retained. This conditional law follows from an actual annihilation equation and an exact integration identity; it is not inferred from the small second response alone.

The argument does not exclude the degenerate branch. A remaining raw transverse energy can be carried by the derivative of a vector whose norm tends to zero. No fourth-moment convergence or Hamiltonian phase-energy-tail estimate is obtained.

This sixtieth-batch note records new direct derivations and their stated limitations.

## Actual interface

Use the original global physical Hamiltonian or its native full Dirichlet realization, with all spin types and both fermion parities. Keep the original actual packet and descendants:

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad \delta=hs,\\
\mathsf A=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,\qquad
B=\Phi+2U,\qquad Y=B/\sqrt h,\qquad \mathsf R=(1+\mathsf A)^{-1},\\
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\quad
w=G\chi u,\quad z=Yw,\quad b_2=Y^2w,\\
v=xG\chi Du/\sqrt h,\qquad
f_\alpha=R_\alpha w,\qquad p_\alpha=P_\alpha w,\qquad
R_\alpha=c(E(y)e_\alpha),\quad P_\alpha=c(sb e_\alpha).
\end{gathered}
\tag{1}
$$

Here $D=h\partial_x$ in radial half-density coordinates. The letter $b$ inside $P_\alpha$ is the BFSS potential coefficient. All original and enclosing supports lie in fixed compact interior balanced annuli, with $0<x_-\le x\le\rho$ and $s\mu(y)\le M$. Scalar enclosing cutoffs have first weak derivatives bounded by $Cs$. Write $\mathcal H_{\mathsf A}$ for the actual form space with norm squared $\|g\|^2+q_L[g]/h$.

The accepted [position-energy theorem](core-diffuse-position-energy.md), [second-response theorem](core-diffuse-second-response.md) and first-response theorem give

$$
\begin{gathered}
\|w\|_{\mathcal H_{\mathsf A}}+\|v\|_{\mathcal H_{\mathsf A}}
+\|z\|_{\mathcal H_{\mathsf A}}+\|b_2\|_{\mathcal H_{\mathsf A}}
+\sum_\alpha(\|f_\alpha\|_{\mathcal H_{\mathsf A}}
+\|p_\alpha\|_{\mathcal H_{\mathsf A}})\le C,\\
S_\alpha w=O_{L^2}(h^{1/4}),\qquad
YS_\alpha w=O_{L^2}(h^{1/4}),\\
S_\alpha f_\alpha=-2iv+O_{L^2}(h^{1/4}),\qquad
S_\alpha v=-3p_\alpha+O_{L^2}(h^{1/4}),\qquad
S_\alpha p_\alpha=2z+O_{L^2}(h^{1/4}),\\
\mathsf Af_\alpha-6ip_\alpha=O_{\mathcal H_{\mathsf A}'}(h^{1/4}),
\qquad \mathsf Av+6z=O_{\mathcal H_{\mathsf A}'}(h^{1/4}),\\
\|Bf_\alpha\|_{\mathcal H_{\mathsf A}}
+\|Bp_\alpha\|_{\mathcal H_{\mathsf A}}
+\|Bz\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.
\end{gathered}
\tag{2}
$$

Every charge identity in (2) is used on its actual input. In particular the form-dual relations do not assign an operator domain to $f_\alpha$ or $v$.

Introduce three distinct scalar coefficients:

$$
\boxed{
a=\frac{6U}{x^2},\qquad
\omega=\sqrt{12a}=\frac{6\sqrt{2U}}x,\qquad
\nu=\frac\omega6=\frac{\sqrt{2U}}x,
\qquad a=3\nu^2.
}
\tag{3}
$$

The letter $\omega$ here is a scalar frequency, not an angular coordinate. The coefficient $\nu$ is neither a resolvent-power index nor a phase parameter. On all actual supports, these are bounded nonnegative Lipschitz multipliers. Indeed $|\nabla\sqrt U|\le s\mu\le M$ almost everywhere there. A nonnegative bounded extension of $\omega$ to an enclosing balanced region can be chosen with $|\nabla\omega|\le Cs$. Use this extension only in global resolvent expressions; it agrees with (3) on every compact source below.

## A positive factor with controlled commutator

Define the common source and its bounded residual scale by

$$
\ell=\mathsf A\mathsf Rz+2\mathsf R(av),\qquad
\rho_h=\|\mathsf R\ell\|+h^{1/8}.
\tag{4}
$$

The first-response theorem supplies $\|\ell\|_{\mathcal H_{\mathsf A}}\le C$ and the actual bounded relation

$$
(I-\mathsf R)^2v-\mathsf R^2\omega^2v
=-6\mathsf R\ell+O_{L^2}(h^{1/4}).
\tag{5}
$$

No commutation of $\omega$ with $\mathsf A$ is assumed. The scalar form product rule instead gives the operator bounds

$$
\|[\mathsf R,\omega]\|\le Ch^{1/4},\qquad
\|[\mathsf R^{1/2},\omega]\|\le Ch^{1/8}.
\tag{6}
$$

For the second bound, use the spectral integral for $\sqrt{\mathsf R}$. If $\epsilon=\|[\mathsf R,\omega]\|$, split that integral at $t=\epsilon$. On the first part the commutator of $\mathsf R/(\mathsf R+t)$ is bounded by $2\|\omega\|$; on the second it is bounded by $\epsilon/t$. Integration against $t^{-1/2}$ gives $C\sqrt\epsilon$. This proof uses the actual bounded positive resolvent.

Set

$$
X=I-\mathsf R,\qquad Z=\mathsf R^{1/2}\omega\mathsf R^{1/2},\qquad
\mathcal P=X+Z,\qquad \mathcal D=X-Z.
\tag{7}
$$

Both $X$ and $Z$ are positive. Equations (5) and (6) imply
$\|(X^2-Z^2)v\|\le C\rho_h$ and $\|[X,Z]\|\le Ch^{1/4}$.
To remove the negative frequency branch, use
$-\mathcal P\le\mathcal D\le\mathcal P$ and
$\mathcal P\mathcal D=X^2-Z^2-[X,Z]$.
The form inequality factors $\mathcal D=\mathcal P^{1/2}C\mathcal P^{1/2}$ with a contraction $C$ on the support of $\mathcal P$; it follows first with a positive regularization and then by a limit. Consequently

$$
\|\mathcal Dv\|
\le\tau^{-1}\|\mathcal P\mathcal Dv\|
+\tau\|(\mathcal P+\tau)^{-1}\mathcal D\|\,\|v\|
\le C\bigl(\rho_h/\tau+\sqrt\tau\bigr),
\qquad \tau>0.
\tag{8}
$$

Optimizing $\tau$ proves a genuine positive-operator factor estimate, including at $U=0$:

$$
\|(I-\mathsf R-\mathsf R\omega)v\|
\le C\rho_h^{1/3}.
\tag{9}
$$

There is no division by $U$ or positive-frequency cutoff. Put
$q=z+\nu v$. Applying $\mathsf R$ to the weak source for $v$ in (2), and then using the actual form bound for $q$, gives

$$
\boxed{
\|\mathsf Rq\|\le C\rho_h^{1/3},\qquad
\|q\|\le C\rho_h^{1/9},\qquad
\|\mathsf Av-\omega v\|_{\mathcal H_{\mathsf A}'}
\le C\rho_h^{1/9}.
}
\tag{10}
$$

The middle estimate is the spectral interpolation inequality
$\|q\|^3\le\|\mathsf Rq\|\|q\|_{\mathcal H_{\mathsf A}}^2$.
Thus $\ell\to0$ forces a raw $L^2$ positive-branch relation. This conclusion comes from (6)–(8), not from replacing noncommuting coefficients by scalars.

## Actual spin endpoint

Define the bounded Clifford multiplier and its actual defect by

$$
\mathcal E_\alpha=P_\alpha+i\nu R_\alpha,\qquad
e_\alpha=\mathcal E_\alpha w=p_\alpha+i\nu f_\alpha,
\qquad \epsilon_h=\|q\|+h^{1/4}.
\tag{11}
$$

The same-charge identities in (2), together with $[S_\alpha,\nu]=O(\sqrt h)$ on the support, yield
$S_\alpha e_\alpha=2q+O_{L^2}(h^{1/4})$ and
$q_{\mathsf A}[e_\alpha]\le C\epsilon_h^2$.
A small form energy alone would not control the norm. Here the exact equal-norm relation and the actual weak position source supply the missing step:

$$
\begin{gathered}
\|p_\alpha\|^2=\|\nu f_\alpha\|^2=2\langle w,Uw\rangle,
\qquad
\|e_\alpha\|^2=2\operatorname{Re}\langle p_\alpha,e_\alpha\rangle,\\
|\langle p_\alpha,e_\alpha\rangle|
\le C\left(q_{\mathsf A}[e_\alpha]^{1/2}
+h^{1/4}\|e_\alpha\|_{\mathcal H_{\mathsf A}}\right).
\end{gathered}
\tag{12}
$$

The last line tests $\mathsf Af_\alpha-6ip_\alpha$ against $e_\alpha$, and uses the bounded form norm of $f_\alpha$. The already uniform form bound for $e_\alpha$ therefore proves

$$
\boxed{
\|e_\alpha\|_{\mathcal H_{\mathsf A}}
\le C\epsilon_h^{1/2}\le C\rho_h^{1/18},\qquad
\|Be_\alpha\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.
}
\tag{13}
$$

The second bound follows from the strong constraints in (2), the scalar product rule and $[B,\nu]=0$. No spectral gap was used in proving the first bound.

Let $C_\alpha=iR_\alpha P_\alpha$ and $q_0=x\sqrt{2U}$. The exact pointwise identity
$iR_\alpha\mathcal E_\alpha=C_\alpha-q_0$
shows that (13) is an actual endpoint statement, without dividing by $U$:

$$
\boxed{
\|(C_\alpha-q_0)w\|\le C\rho_h^{1/18},\qquad
\| (\textstyle\sum_\alpha C_\alpha-16q_0)w\|
\le C\rho_h^{1/18}.
}
\tag{14}
$$

The actual position source now also closes on the positive branch:
$\|\mathsf Af_\alpha-\omega f_\alpha\|_{\mathcal H_{\mathsf A}'}\le C\rho_h^{1/18}$.
Together with (6), (10), (13) and the native resolvent, this has the fixed-observable consequence

$$
\boxed{
\|(F(\mathsf A)-F(\omega))g\|\longrightarrow0,
\qquad g\in\{v,z,f_\alpha,p_\alpha\},
}
\tag{15}
$$

whenever $\ell\to0$, for every fixed bounded continuous $F$ on $[0,\infty)$.
For $g=v,f_\alpha$, first prove the assertion for $F(\lambda)=(1+\lambda)^{-1}$ by multiplying the form-dual source by $\mathsf R$ and using $[\mathsf R,\omega]=o(1)$. Polynomial approximation gives continuous functions of the resolvent. The uniform form bounds control the remaining high-energy norm tails, extending the statement to the stated $F$. For $z$ and $p_\alpha$, use $z+\nu v\to0$, $p_\alpha+i\nu f_\alpha\to0$ and $[\mathsf R,\nu]=o(1)$. Equation (15) concerns norm spectral localization, not convergence of unbounded energy observables.

## Entire regularized transverse row

Keep the first-response completion
$K^\perp_\alpha=[S_\alpha,Y]+iaR_\alpha$ and
$t^\perp_\alpha=\eta\mathsf R K^\perp_\alpha w$,
with the accepted enclosing buffers. Expanding only established actual charge relations gives

$$
\boxed{
K^\perp_\alpha w
=S_\alpha q+3\nu e_\alpha+O_{L^2}(h^{1/4}).
}
\tag{16}
$$

Indeed $S_\alpha(\nu v)=-3\nu p_\alpha+[S_\alpha,\nu]v+O(h^{1/4})$, while $a=3\nu^2$ and $YS_\alpha w=O(h^{1/4})$. Every error in (16) is in $L^2$. No derivative of a norm-small error is taken.

The native charge is a bounded map from the physical form space to $L^2$. Its form adjoint maps compact $L^2$ inputs to the form dual and agrees there with the interior differential charge. Thus $\mathsf R S_\alpha:L^2\to\mathcal H_{\mathsf A}$ is bounded in precisely the sense needed in (16). It follows that

$$
\boxed{
\|t^\perp_\alpha\|_{\mathcal H_{\mathsf A}}
\le C(\|q\|+\|e_\alpha\|+h^{1/4})
\le C\rho_h^{1/18}.
}
\tag{17}
$$

In particular $\ell\to0$ removes the entire regularized row, not just its form energy. In terms of the first-response Gram coefficients,

$$
\lambda_1=\lambda_2+(\lambda_1-\lambda_2)
\le C\bigl(\|\mathsf R\ell\|+h^{1/8}\bigr)^{1/9}
+Ch^{1/4},
\qquad \lambda_1-\lambda_2=\|\ell\|^2.
\tag{18}
$$

The last equality is the exact scalar formula defining the consecutive Gram coefficient; its comparison with the actual form Gram retains the previously stated $O(h^{1/4})$ error.

This gives a useful dichotomy at the regularized level. If that row stays nonzero in form norm, then $\|\ell\|$ stays bounded below along a subsequence. Its form Gram is then positive. The accepted uniform energy tail for $t^\perp$ allows a fixed positive interval of order $h$ to retain a nonzero component in every real polarization: the low part contributes at most $C\ell_0$ to form energy, and the high part at most $C/R_0$. This conclusion requires no mixed-current premise. It still does not turn a lower bound for the unweighted $\lambda_\perp$ into a lower bound for $\lambda_2$.

Testing (16) against $R_\beta w$ gives a direct current bound:

$$
|\langle R_\beta w,K^\perp_\alpha w\rangle|
\le C(\|q\|+\|e_\alpha\|+h^{1/4})
\le C\rho_h^{1/18}.
\tag{19}
$$

The derivative is moved onto the actual form vector $R_\beta w$. Hence the entire antisymmetric mixed-current matrix from the first-response theorem vanishes when $\ell\to0$. Orthogonality of the two- and three-gamma basis then also forces every scaled current expectation $\delta\langle J^{(2)}_{ij}\rangle$ and $\delta\langle H_{ijk}-8iT_{ijk}\rangle$ to vanish.

## Endpoint compatibility

Let $J=-i\sqrt h(y\cdot\nabla+9d/2)$. The accepted position estimate bounds $\|Jg\|^2$ by $C(q_{\mathsf A}[g]+\|g\|^2)$ on the fixed support, and $v=iJw+O(h^{1/4})$. Since $\mathcal E_\alpha$ has homogeneous degree two,

$$
[J,\mathcal E_\alpha]=-2i\sqrt h\,\mathcal E_\alpha,
\qquad
\mathcal E_\alpha v\longrightarrow0,
\qquad
\mathcal E_\alpha z\longrightarrow0
\quad\hbox{in }L^2
\tag{20}
$$

when $\ell\to0$. Apply the position estimate to $e_\alpha$ in (13) and then use $z+\nu v\to0$ to obtain the last two conclusions. Equality of all physical charge forms also gives the operator-level relations
$\{S_\alpha,\mathcal E_\beta\}w\to0$ in $L^2$ for every pair of spin labels. These conclusions impose no pointwise invariance of the one-particle normal space.

There is a simple pointwise reason that the endpoint is compatible with the retained constraint scale. Write $\mathcal A(y)$ for the one-particle skew matrix, and let $\mathcal V_y$ be the real span of the sixteen columns of $E(y)$ and of $b(y)$, of dimension at most $32$. Let $\Pi_{\rm spin}(y)$ project onto the common kernel of all $\mathcal E_\alpha(y)$. The full-fiber endpoint calculation in the position-energy theorem supplies this nonempty common kernel, including degenerate normal frames. Split
$\mathcal A=\mathcal A_{\rm out}+\mathcal A_{\rm touch}$,
where $\mathcal A_{\rm out}=(I-\Pi_{\mathcal V})\mathcal A(I-\Pi_{\mathcal V})$.
Then

$$
\operatorname{rank}\mathcal A_{\rm touch}\le64,
\qquad \|\mathcal A_{\rm touch}\|_1\le C\|\mathcal A\|,
\qquad
\boxed{\ \|[B,\Pi_{\rm spin}]\|\le C\delta\|\mathcal A\|\le Ch.\ }
\tag{21}
$$

The quadratic Clifford operator $\mathcal J(\mathcal A_{\rm out})$ commutes with every Clifford generator from $\mathcal V_y$, hence with the common kernel projection. The remaining quadratic lift is bounded by the nuclear norm in (21). This is only a pointwise matrix statement. It does not assert form regularity of $\Pi_{\rm spin}$, nor that a small endpoint defect uniformly controls $w-\Pi_{\rm spin}w$ when the normal frame degenerates. In particular the endpoint does not contradict $B=O(\sqrt h)$.

## Conditional constraint law

The positive-branch relation has a stronger consequence for the actual normal constraint distribution. Define

$$
\mathcal N=Y+i\nu J,\qquad
\widetilde q=\mathcal Nw=q+O_{L^2}(h^{1/4}),\qquad
\vartheta=3\nu U.
\tag{22}
$$

The nonnegative bounded scalar $\vartheta(y)$ is the variance parameter. It retains its spatial distribution and may vanish. On the actual support, with $\mathscr E=y\cdot\nabla$,

$$
\begin{gathered}
\mathcal N+\mathcal N^*=2Y-\sqrt h\,\nu,\qquad
[J,Y]=-i(\sqrt h\,Y+6U),\qquad
[J,\nu]=-i\sqrt h\,\nu,\\
\mathscr E\vartheta=5\vartheta,\qquad
[J,e^{itY}]=t(\sqrt h\,Y+6U)e^{itY}.
\end{gathered}
\tag{23}
$$

All identities are exact. The half-density constant in $J$ is retained. Use brackets $\langle T\rangle=\langle w,Tw\rangle$ in the rest of this section.

For a bounded scalar $G$ with bounded Euler derivative, commute $\mathcal N$ through $G e^{itY}$ and pair with $w$. The two terms containing $\mathcal Nw$ are bounded by $C\|\widetilde q\|\|G\|$. Equations (23) give the actual Stein identity

$$
\begin{aligned}
2\langle YG e^{itY}\rangle
={}&\sqrt h\langle\nu(G+\mathscr EG)e^{itY}\rangle
+it\sqrt h\langle\nu GY e^{itY}\rangle\\
&+6it\langle\nu UG e^{itY}\rangle
+O(\|\widetilde q\|\|G\|).
\end{aligned}
\tag{24}
$$

For completeness, the operator step is
$\langle\mathcal N^*F+F\mathcal N\rangle=O(\|\widetilde q\|\|F\|)$,
with $F=Ge^{itY}$, and
$\mathcal N^*F+F\mathcal N=(2Y-\sqrt h\,\nu)F-[\mathcal N,F]$.
Thus the sign and the $\sqrt h$ correction in (24) are fixed by the actual adjoint.

Fix $T<\infty$, $|t|\le T$, and a $C^1$ function $H$ on the bounded range of $\vartheta$. For $s$ between $0$ and $t$, put

$$
G_s=H(\vartheta)\exp\left(\frac{\vartheta(s^2-t^2)}2\right),
\qquad \phi(s)=\langle G_s e^{isY}\rangle.
\tag{25}
$$

In differentiating $\phi$, the term $s\vartheta G_s$ cancels the $6s\nu U G_s/2$ term in (24). What remains is

$$
\phi'(s)
=\frac{i\sqrt h}{2}\langle\nu(G_s+\mathscr EG_s)e^{isY}\rangle
-\frac{s\sqrt h}{2}\langle\nu G_sY e^{isY}\rangle
+O_{T,H}(\|\widetilde q\|).
\tag{26}
$$

The uniform bounds for $\vartheta$, $\mathscr E\vartheta$ and $\|Yw\|$ control every displayed term. Integrating from $0$ to $t$ proves

$$
\boxed{
\sup_{|t|\le T}
\left|\langle H(\vartheta)e^{itY}\rangle
-\langle H(\vartheta)e^{-\vartheta t^2/2}\rangle\right|
\le C_{T,H}\bigl(\sqrt h+\|\widetilde q\|\bigr)
\le C_{T,H}\rho_h^{1/9}.
}
\tag{27}
$$

This calculation uses compact support, the actual form bound for $J$, and the accepted form boundedness of $e^{isY}$ from the [constraint-return theorem](core-diffuse-constraint-return.md). Compact form approximation justifies the pairings and the derivative. It requires no higher charge form norm and no claim that a native Dirichlet charge preserves a spectral interval.

Uniform approximation extends (27), without its derivative-dependent quantitative constant, to every continuous $H$ on the bounded variance interval. Since $\vartheta$ is scalar, it commutes with $Y$. They therefore have an actual joint spectral law in the vector $w$. If $\liminf\|w\|>0$ and $\ell\to0$, each normalized joint weak limit has conditional law

$$
\boxed{
Y\mid\vartheta\ \sim\ \mathcal N(0,\vartheta).
}
\tag{28}
$$

The marginal law of $\vartheta$ is the limit of its actual spatial distribution; it is not replaced by a constant. The value $\vartheta=0$ gives the degenerate centered law. Tightness follows from the accepted bound for $\|Yw\|$, and (27) identifies the joint characteristic functions. Thus (28) is conditional on source degeneration and on nonzero observation for normalization. It is not an unconditional normal law for every diffuse packet.

As a direct second-moment check, (23) gives

$$
\|\widetilde q\|^2
=\|Yw\|^2+\|\nu Jw\|^2
-6\langle\nu U\rangle-2\sqrt h\langle\nu Y\rangle.
\tag{29}
$$

When $\ell\to0$, the two squared norms on the right differ by $o(1)$, so
$\|z\|^2=\|\nu Jw\|^2=\langle\vartheta\rangle+o(1)$.
Also $\langle Y\rangle\to0$. The retained bound $\|b_2\|^2=\langle Y^4\rangle\le C$ ensures uniform integrability for the first two moments. It does not establish fourth-moment convergence to the Gaussian mixture.

## Remaining raw energy

Equation (16) locates the precise unresolved part. All its terms are uniformly bounded in $L^2$, and therefore

$$
\boxed{
\left|q_{\mathsf A}[q]-\|K^\perp_\alpha w\|^2\right|
\le C(\|e_\alpha\|+h^{1/4}).
}
\tag{30}
$$

Consequently, on the degenerate branch, $q\to0$ in norm and the regularized transverse row disappears, while $q_{\mathsf A}[q]$ can still retain the unweighted coefficient $\lambda_\perp$. Such a remaining contribution is a high-energy form defect of a norm-small actual vector. None of (15), (27) or (28) controls that defect. In particular norm spectral localization of $z$ and the conditional Gaussian constraint law do not imply tightness of the Hamiltonian energy of the original phase family.

The actual vectors $w,z,b_2$ remain in their established native form spaces and retain their original constraints. No fourth-moment limit, new higher charge domain, uniform closeness to the pointwise spin projector, original observation lower bound, coupled output-band upper count or finite-mass point-spectrum conclusion is asserted.

## Provenance

The new derivation is the positive bounded factor argument (6)–(10), the equal-norm endpoint argument (11)–(14), the actual source decomposition (16), and the conditional Stein calculation (22)–(28). One existing helper checked the endpoint, native form-dual regularization, normal Clifford compatibility and Gaussian identity. Its role was new derivation within the same research unit; unchanged accepted inputs were not independently re-audited. No external source, numerical research calculation, additional helper, other research unit, linked partner derivation or excluded batch material was used.

## Subsequent development

The sixty-first batch proves every fixed constraint moment in native form norm, upgrades the conditional Gaussian law to moment convergence and derives the Gaussian energy kernel of the actual possible raw form defect. Hamiltonian spectral tightness remains unproved. See the [polynomial and defect theorem](core-diffuse-raw-energy-defect.md).
