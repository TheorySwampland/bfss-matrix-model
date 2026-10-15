# Polynomial control and the actual raw energy defect

## Result

Every fixed power of the normalized constraint preserves the bounded native form norm of the actual observed packet. Its action on the original observed charge is small. These bounds upgrade the conditional normal law from the [transverse-rigidity theorem](core-diffuse-transverse-rigidity.md) to convergence of every fixed moment, including the fourth moment.

On the branch where the common transverse source vanishes, a surviving raw transverse response obeys the same normal annihilation equation. It therefore has its own centered Gaussian mixture law. All real charge polarizations share this response's variance marginal, which is not identified with the variance marginal in the original packet. The actual energy pairing of the norm-small defect along the constraint phase family has the corresponding Gaussian kernel.

These statements describe a possible high-Hamiltonian-energy form defect; they do not remove it. No Hamiltonian energy-tail estimate is inferred from constraint moments or from the Gaussian law.

This sixty-first-batch note proves the new fixed-degree bootstrap and raw-defect statements. All constants below may depend on a fixed polynomial degree, a fixed phase interval and the fixed enclosing annuli, but not on rank.

## Actual interface

Retain the original global physical Hamiltonian or its native full Dirichlet realization, including every spin type and both fermion parities. Use the notation

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad \delta=hs,
\quad \mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\\
B=\Phi+2U,\quad Y=B/\sqrt h,\quad
\Pi=\mathbf1_{[0,\varepsilon]}(L),\quad
\varepsilon\le C_0h^{5/3},\quad u\in\operatorname{Ran}\Pi,\quad \|u\|=1,\\
w=G\chi u,\quad z=Yw,\quad r_\alpha=S_\alpha z,\quad
\mathsf R=(1+\mathsf A)^{-1}.
\end{gathered}
\tag{1}
$$

Every original or enclosing observation is a physical scalar cutoff on a fixed compact balanced annulus, with $0<x_-\le x\le\rho$ and $s\mu(y)\le M$. Its first weak derivatives are bounded by $Cs$. Write $\mathcal H_{\mathsf A}$ for the actual form space with norm squared $\|f\|^2+q_L[f]/h$. On compact physical inputs, every real polarization obeys $\|S_bf\|^2=|b|^2q_{\mathsf A}[f]$.

The [transverse-control theorem](core-diffuse-transverse-control.md) supplies the degree-zero estimates, uniformly over such observations $g$:

$$
\|g\Pi\|_{L^2\to\mathcal H_{\mathsf A}}\le C,
\qquad
\|gQ_\alpha\Pi\|_{L^2\to\mathcal H_{\mathsf A}}
\le Ch^{5/6}.
\tag{2}
$$

The second map uses the actual interior differential charge. Its form bound follows from
$Q_\alpha(gQ_\alpha u)=gLu+[Q_\alpha,g]Q_\alpha u$ and the common physical charge form. It does not require $Q_\alpha$ to preserve a native Dirichlet spectral interval.

Keep the coefficients and actual descendants from the preceding theorem:

$$
\begin{gathered}
a=6U/x^2,\quad \nu=\sqrt{2U}/x,\quad a=3\nu^2,
\quad \vartheta=3\nu U,\\
v=xG\chi Du/\sqrt h,\quad q=z+\nu v,\quad
\ell=\mathsf A\mathsf Rz+2\mathsf R(av),\quad
\rho_h=\|\mathsf R\ell\|+h^{1/8},\\
K_\alpha=[S_\alpha,Y],\quad
K^\perp_\alpha=K_\alpha+iaR_\alpha,\quad
k_\alpha=K^\perp_\alpha w,\quad
R_\alpha=c(E(y)e_\alpha),\quad P_\alpha=c(sb e_\alpha).
\end{gathered}
\tag{3}
$$

The symbol $b$ inside the potential coefficient is distinguished from a real polarization subscript. The radial derivative is $D=h\partial_x$ in half-density coordinates. The bounded nonnegative scalar $\vartheta$ is the spatial variance parameter. Its Euler derivative is $5\vartheta$.

The accepted actual relations include

$$
\begin{gathered}
\|q\|_{\mathcal H_{\mathsf A}}+\sum_\alpha\|k_\alpha\|\le C,
\qquad \|q\|\le C\rho_h^{1/9},\\
e_\alpha=(P_\alpha+i\nu R_\alpha)w,
\qquad \|e_\alpha\|_{\mathcal H_{\mathsf A}}\le C\rho_h^{1/18},\\
k_\alpha=S_\alpha q+3\nu e_\alpha+O_{L^2}(h^{1/4}),\qquad
\left|q_{\mathsf A}[q]-\|k_\alpha\|^2\right|
\le C(\|e_\alpha\|+h^{1/4}).
\end{gathered}
\tag{4}
$$

Thus $\ell\to0$ implies $q\to0$ in norm. The question here is the remaining form energy in (4).

## Fixed-degree commutator

Let $\mathcal A(y)$ be the one-particle skew matrix, $D_j=-ih\partial_j$, $c_{\alpha j}=c(E_je_\alpha)$ and
$C_{k,j}=(-i\delta)^k c(\mathcal A^kE_je_\alpha)$.
The full coefficient identity from the [constraint-return theorem](core-diffuse-constraint-return.md) extends, with the same induction, to every fixed integer $k\ge1$:

$$
\begin{aligned}
\operatorname{ad}_B^kQ_\alpha
={}&\sum_jC_{k,j}D_j
+ih\sum_{t=0}^{k-1}\binom kt\sum_j
C_{t,j}\operatorname{ad}_\Phi^{k-1-t}(\partial_jB)
+\operatorname{ad}_\Phi^kP_\alpha.
\end{aligned}
\tag{5}
$$

This identity retains the differentiated coefficient in every order. The complete row and column estimates used there give, for fixed indices,

$$
\begin{gathered}
\|(C_{0,j})_j\|_{\rm row}\le Ch^{-1/2},\qquad
\|(C_{k,j})_j\|_{\rm row}\le C_kh^{k-1/2}\quad(k\ge1),\\
\|(\partial_jB)_j\|_{\rm col}\le C,\qquad
\|(\operatorname{ad}_\Phi^r\partial_j\Phi)_j\|_{\rm col}
\le C_rh^r\quad(r\ge0),\qquad
\|\operatorname{ad}_\Phi^kP_\alpha\|\le C_kh^k.
\end{gathered}
\tag{6}
$$

Indeed $\|\mathcal A^k\|_{\rm HS}\le\mu^{k-1}\|\mathcal A\|_{\rm HS}$ and $\delta\mu\le Ch$. For the derivative column, conjugation by $e^{it\Phi}$ preserves its full column norm; every quadratic Clifford coefficient has frequencies bounded by $2\delta\mu$. The fixed-order derivative estimate therefore controls that column without an extra sum over its entries. Also $\operatorname{ad}_\Phi^r\partial_jB=\operatorname{ad}_\Phi^r\partial_j\Phi$ for $r\ge1$.

Using $\|h\nabla f\|\le C(\|f\|+\sqrt{q_L[f]})$ in (5) proves

$$
\|\operatorname{ad}_B^kQ_\alpha f\|
\le C_kh^{k-1/2}(\|f\|+\sqrt{q_L[f]})
\quad(k\ge3).
\tag{7}
$$

For $k=2$, retain the sharper [second-response estimate](core-diffuse-second-response.md), of order $h^{7/4}\|f\|_{\mathcal H_{\mathsf A}}$. For $k=1$, use $[Q_\alpha,B]=hK_\alpha$ with $K_\alpha:\mathcal H_{\mathsf A}\to L^2$ bounded. Consequently

$$
\|\operatorname{ad}_Y^2S_\alpha f\|\le Ch^{1/4}\|f\|_{\mathcal H_{\mathsf A}},
\qquad
\|\operatorname{ad}_Y^kS_\alpha f\|
\le C_kh^{k/2-1}\|f\|_{\mathcal H_{\mathsf A}}
\quad(k\ge3).
\tag{8}
$$

For a scalar cutoff $g$ as above, the Clifford multiplier $[Q_\alpha,g]$ satisfies

$$
\|\operatorname{ad}_B^t[Q_\alpha,g]\|
\le C_ths\,h^t\qquad(t\ge0).
\tag{9}
$$

This is a multiplier estimate: repeated commutation acts by $\delta\mathcal A$ on its Clifford vector. No second derivative of $g$ appears.

## Polynomial bootstrap

For every fixed integer $m\ge0$ and every fixed observation $g$, the new estimate is

$$
\boxed{
\|B^m g\Pi\|_{L^2\to\mathcal H_{\mathsf A}}
\le C_mh^{m/2},\qquad
\|B^m gQ_\alpha\Pi\|_{L^2\to\mathcal H_{\mathsf A}}
\le C_mh^{m/2+5/6}.
}
\tag{10}
$$

Here is a localization argument that closes the induction without absorbing an unknown norm at the same cutoff. For a chosen $m$, take a finite nested sequence $g_j$, with $g_{j+1}=1$ on a neighborhood of the support of $g_j$ and all supports balanced. Define the actual operator norms

$$
X_{m,j}=h^{-m/2}\|B^m g_j\Pi\|_{L^2\to\mathcal H_{\mathsf A}},
\qquad
Z_{m,j}=h^{-m/2-5/6}\max_\alpha
\|B^m g_jQ_\alpha\Pi\|_{L^2\to\mathcal H_{\mathsf A}}.
\tag{11}
$$

Taking a supremum over the original spectral subspace is essential. It allows $B^mg_jLu$ to be bounded by $\varepsilon h^{m/2}X_{m,j}$, since $L\Pi=\Pi L$ and $\|L\Pi\|\le\varepsilon$.

Assume (10) at all lower degrees, with enough additional enclosing cutoffs. Right ordering gives the exact finite identity

$$
Q_\alpha B^m
=B^mQ_\alpha+
\sum_{k=1}^m\binom mk
\operatorname{ad}_B^{k-1}[Q_\alpha,B]B^{m-k}.
\tag{12}
$$

Apply it first to $g_ju$, and then to $g_jQ_\alpha u$ with the aligned charge. In the latter case use
$Q_\alpha(g_jQ_\alpha u)=g_jLu+[Q_\alpha,g_j]Q_\alpha u$.
Move $B$ through the cutoff commutator using (9), retaining all resulting lower-degree terms. Equations (7)–(9) and the induction hypothesis yield

$$
\begin{aligned}
h^{-(m+1)/2}\|Q_\alpha B^mg_ju\|
&\le C_m\bigl(1+h^{1/4}X_{m,j+1}+h^{1/3}Z_{m,j+1}\bigr),\\
h^{-m/2-4/3}\|Q_\alpha B^mg_jQ_\alpha u\|
&\le C_m\bigl(1+h^{1/3}X_{m,j+1}+h^{1/4}Z_{m,j+1}\bigr).
\end{aligned}
\tag{13}
$$

For clarity, the first commutator in (12) has exactly the displayed charge scale. The second gains $h^{1/4}$, and every $k\ge3$ term gains $h^{k/2-1}$. In the second line, the $Lu$ term gains $h^{1/3}$ and the principal cutoff-charge term gains $h^{1/4}$. These are all bounded on the original spectral subspace; there is no spectral assumption on its charge image.

To recover the missing norm scale, use the exact physical anticommutator $\{Q_\alpha,P_\alpha\}=2B$. Pairing with $Bf$ and absorbing one term gives the local estimate

$$
\begin{aligned}
2\|Bf\|^2
&=\langle Q_\alpha Bf,P_\alpha f\rangle
+\langle P_\alpha Bf,Q_\alpha f\rangle,\\
\boxed{\ \|Bf\|^2
\le C\bigl(\|f\|\,\|Q_\alpha Bf\|+\|Q_\alpha f\|^2\bigr).\ }
\end{aligned}
\tag{14}
$$

The first equality uses an inner product linear in its second argument; its value is real. The multiplier $P_\alpha$ is uniformly bounded on the support. The identity extends from the compact physical core to the stated form inputs by approximation, since $B$ preserves that local form space.

Apply (14) to $f=B^{m-1}g_ju$ and $f=B^{m-1}g_jQ_\alpha u$. The lower-degree bounds and (13) give the norm scales $h^{m/2}$ and $h^{m/2+5/6}$. Combining norm and charge estimates, and using $\sqrt t\le1+t$, gives

$$
M_{m,j}\le C_m\bigl(1+h^{1/4}M_{m,j+1}\bigr),
\qquad M_{m,j}=X_{m,j}+Z_{m,j}.
\tag{15}
$$

The local boundedness of $B$ on $\mathcal H_{\mathsf A}$ gives the crude outer bound $M_{m,J}\le C_mh^{-m/2}$ from (2). Iterate (15) over any fixed $J>2m$ enclosing buffers. The last term is $O(h^{J/4-m/2})$, and the finite geometric sum is bounded. The base $m=0$ is (2); extra finite buffers can be reserved at each lower induction degree. This proves (10).

Thus the actual original observation satisfies

$$
\boxed{
\|Y^mw\|_{\mathcal H_{\mathsf A}}\le C_m,\qquad
\|Y^mS_\alpha w\|\le C_mh^{1/4}
\quad\hbox{for every fixed }m\ge0.
}
\tag{16}
$$

For the second conclusion, expand $Q_\alpha w=(G\chi)Q_\alpha u+[Q_\alpha,G\chi]u$ and again use (9) and (10). This proof supplies no control of the growth of $C_m$ as $m\to\infty$, and hence no exponential-moment or analytic-vector assertion.

## Moment consequence

Right ordering in (12), now normalized by $Y$, and using (8) and (16), gives

$$
S_\alpha Y^mw
=mY^{m-1}r_\alpha+O_{L^2,m}(h^{1/4})\qquad(m\ge1).
\tag{17}
$$

When moving an iterated commutator past an additional $Y$, the order increases; the resulting finite terms are still bounded by (8). In particular every fixed $Y$ moment of $r_\alpha$ is bounded. The same is true of $k_\alpha$: use
$k_\alpha=r_\alpha-YS_\alpha w+iaR_\alpha w$ and the multiplier bounds
$\|\operatorname{ad}_Y^jR_\alpha\|\le C_jh^{j/2}$ for $j\ge1$. Therefore

$$
\|Y^mw\|+\sum_\alpha\|Y^mk_\alpha\|\le C_m
\qquad(m\ge0\text{ fixed}).
\tag{18}
$$

If $\ell\to0$, the preceding theorem already identifies the conditional joint weak law of $(\vartheta,Y)$ in $w$. Equation (16), with a higher fixed degree than the moment under consideration, supplies uniform integrability. Hence for every fixed integer $j\ge0$ and continuous $H$ on the bounded variance interval,

$$
\boxed{
\begin{aligned}
\langle w,H(\vartheta)Y^{2j+1}w\rangle&\longrightarrow0,\\
\langle w,H(\vartheta)Y^{2j}w\rangle
-(2j-1)!!\langle w,H(\vartheta)\vartheta^jw\rangle
&\longrightarrow0.
\end{aligned}
}
\tag{19}
$$

Set $(-1)!!=1$. The statement is unnormalized and remains valid if the observation tends to zero. Under a positive observation lower bound it yields the normalized moment law. In particular the fourth moment now equals $3\langle w,\vartheta^2w\rangle+o(1)$; that equality was not available from the old fourth-moment bound alone.

## Raw normal equation

The sharp first-commutator estimate in the transverse-control theorem gives, on each fixed balanced support,

$$
\boxed{
\|K^\perp_\alpha f\|^2
\le C\bigl(\|f\|^2+\|f\|\sqrt{q_{\mathsf A}[f]}
+\sqrt h\,q_{\mathsf A}[f]\bigr).
}
\tag{20}
$$

Indeed its unnormalized bound is
$\|[Q_\alpha,B]f\|^2\le C(h^2\|f\|^2+h^{3/2}\|f\|\sqrt{q_L[f]}+h^{3/2}q_L[f])$.
Divide by $h^2$ and add the bounded radial multiplier $iaR_\alpha$. A norm-small, form-bounded actual vector therefore has a small image under $K^\perp_\alpha$, even when its form energy need not vanish.

Put

$$
J=-i\sqrt h(y\cdot\nabla+9d/2),\qquad
\mathcal N=Y+i\nu J,\qquad \widetilde q=\mathcal Nw.
\tag{21}
$$

In radial half-density coordinates the exact cutoff correction is

$$
iJw-v=\sqrt h\left[x\partial_x(G\chi)+\tfrac12G\chi\right]u
=O_{\mathcal H_{\mathsf A}}(\sqrt h).
\tag{22}
$$

Here $G$ is homogeneous of degree zero. The scalar in brackets is another supported balanced observation with bounded size and first derivative $O(s)$. In particular $Jw$ and $\widetilde q$ are uniformly form bounded, and
$\|\widetilde q\|\le C\rho_h^{1/9}$.

Let $\mathcal C_\alpha=[Y,K_\alpha]$ and $W_\alpha=c(E(\nabla U)e_\alpha)$. The exact commutators from the [first-response theorem](core-diffuse-first-response.md) give

$$
\begin{gathered}
[Y,K^\perp_\alpha]=\mathcal C_\alpha-2a\sqrt hP_\alpha,
\qquad [J,K^\perp_\alpha]=3\sqrt h(aR_\alpha-W_\alpha),\\
[\nu,K^\perp_\alpha]
=-\delta c(\mathcal A E(\nabla\nu)e_\alpha)=O_{L^2\to L^2}(h),\\
[\mathcal N,K^\perp_\alpha]w
=[Y,K^\perp_\alpha]w+i\nu[J,K^\perp_\alpha]w
+i[\nu,K^\perp_\alpha]Jw
=O_{L^2}(h^{1/4}).
\end{gathered}
\tag{23}
$$

The estimate uses $|\nabla\nu|\le C$, $\delta\|\mathcal A\|\le Ch$, the actual bound for $Jw$, and the second-response bound for $\mathcal C_\alpha$. At points where $U=0$, the scalar coefficient is interpreted through its Lipschitz weak derivative.

Apply (20) to $\widetilde q$, then commute using (23). This proves the new raw normal equation

$$
\boxed{
\|\mathcal N k_\alpha\|
\le\|K^\perp_\alpha\widetilde q\|+Ch^{1/4}
\le C\rho_h^{1/18}.
}
\tag{24}
$$

This identity needs no form norm for $k_\alpha$. Its domains can be verified directly. Equation (22) puts $Jw$ in the actual form space, so the distributional identity
$Jk_\alpha=K^\perp_\alpha Jw+[J,K^\perp_\alpha]w$ is in $L^2$ and is bounded. Equation (18) bounds $Yk_\alpha$. Thus $k_\alpha$ belongs to the graph domains of $J$ and $Y$, with uniform graph norms. The commuting calculation in (24) is consequently a valid $L^2$ identity by local approximation.

## Gaussian law of the response

The Stein argument needs only those two graph domains. For any supported vector $f$ with bounded $\|f\|+\|Jf\|+\|Yf\|$, put $d_f=\mathcal Nf$. The exact identities

$$
\mathcal N+\mathcal N^*=2Y-\sqrt h\nu,
\qquad [J,Y]=-i(\sqrt hY+6U),\qquad
[J,e^{itY}]=t(\sqrt hY+6U)e^{itY}
\tag{25}
$$

show that $e^{itY}f$ remains in the $J$ graph domain. Pairing
$\mathcal N^*F+F\mathcal N$ with $f$, for $F=H(\vartheta)e^{itY}$, and integrating the same characteristic-function differential identity as in the preceding theorem gives

$$
\sup_{|t|\le T}
\left|\langle f,H(\vartheta)e^{itY}f\rangle
-\langle f,H(\vartheta)e^{-\vartheta t^2/2}f\rangle\right|
\le C_{T,H}\bigl(\sqrt h+\|d_f\|\bigr)
\tag{26}
$$

for $H\in C^1$ on the variance interval and bounded graph norms as stated. Compact graph approximation justifies the integration. This uses no higher Hamiltonian form domain for $f$.

Apply (26) to arbitrary fixed complex linear combinations of the sixteen $k_\alpha$ and polarize. Equation (24) proves the matrix version

$$
\boxed{
\langle k_\alpha,H(\vartheta)e^{itY}k_\beta\rangle
-\langle k_\alpha,H(\vartheta)e^{-\vartheta t^2/2}k_\beta\rangle
=O_{T,H}(\rho_h^{1/18}).
}
\tag{27}
$$

Uniform approximation extends the qualitative limit to continuous $H$. Together with (18), it also proves the analogue of every fixed moment relation (19) for each pair $(k_\alpha,k_\beta)$. In particular, if some raw response remains nonzero and $\ell\to0$, its normalized joint weak limits satisfy $Y\mid\vartheta\sim\mathcal N(0,\vartheta)$, with the response's own variance marginal.

There is further real polarization information. For a fixed strictly positive $C^1$ scalar weight $H(\vartheta)$, apply the physical polarized charge form to $\sqrt{H(\vartheta)}q$. Since $[S_\alpha,\sqrt H(\vartheta)]=O(\sqrt h)$ on the support and $k_\alpha=S_\alpha q+o(1)$ on this branch, it follows that

$$
\boxed{
\operatorname{Re}\langle k_\alpha,H(\vartheta)k_\beta\rangle
=\delta_{\alpha\beta}\mu_h(H)+o(1),\qquad
\mu_h(H)=\langle k_1,H(\vartheta)k_1\rangle.
}
\tag{28}
$$

Adding a constant and then uniformly approximating extends (28) to every continuous real $H$. Thus every real polarization has the same variance measure, scaled by $|b|^2$. Its total mass is the raw coefficient $\lambda_\perp+o(1)$ from the first-response Gram. Equation (28) neither identifies that measure with $\langle w,H(\vartheta)w\rangle$ nor fixes the imaginary off-diagonal measure in (27).

## Actual defect phase kernel

The norm-small vector $q$ itself gives a useful actual realization of the remaining defect. Put $V_t=e^{itY}$. The accepted fixed-phase charge expansion and (8) yield

$$
S_\alpha V_tq
=V_t\bigl(S_\alpha q+itK_\alpha q+O_{L^2,T}(h^{1/4})\bigr)
=V_tk_\alpha+o_{L^2,T}(1)
\tag{29}
$$

on the branch $\ell\to0$. Indeed (20) makes $K_\alpha q\to0$, and (4) makes $S_\alpha q-k_\alpha\to0$. These vectors are in the native form domain; $V_t$ has the established bounded action on that compact form space.

With the sesquilinear form $q_{\mathsf A}(f,g)=\langle S_\alpha f,S_\alpha g\rangle$, equations (27) and (29) give, uniformly for $t,s$ in a fixed compact interval,

$$
\boxed{
q_{\mathsf A}(V_tq,V_sq)
=\langle k_\alpha,e^{i(s-t)Y}k_\alpha\rangle+o(1)
=\mu_h\!\left(e^{-\vartheta(s-t)^2/2}\right)+o(1).
}
\tag{30}
$$

In particular $\|V_tq\|=\|q\|\to0$, while its possible form defect has a phase-independent diagonal mass $\mu_h(1)$. Along any subsequence on which $\mu_h$ converges weakly to a finite positive measure $\mu$, its energy kernel is the centered Gaussian mixture
$\int e^{-\theta(s-t)^2/2}\,d\mu(\theta)$.
This is a statement about actual native form pairings, not a constructed substitute packet.

## Remaining boundary

The polynomial bootstrap controls every fixed moment of the constraint $Y$. The raw normal equation and (30) show that a surviving form defect can retain the same normal Gaussian behavior. None of these estimates gives tightness in the different spectral variable $\mathsf A=L/h$.

Indeed (4) still permits $q\to0$ with $q_{\mathsf A}[q]$ bounded away from zero. The regularized transverse row vanishes on this branch, as already proved, while the unregularized $k_\alpha$ may carry the remaining energy. The accepted buffer comparison also gives $\|\mathsf Rk_\alpha\|\to0$, hence $\|\mathbf1_{[0,E]}(\mathsf A)k_\alpha\|\to0$ for every fixed finite $E$: any surviving raw mass escapes every bounded scaled Hamiltonian interval. The present argument characterizes its variance measure and phase kernel but supplies no reason for that measure's total mass to vanish. It proves neither existence of such a nonzero defect nor its impossibility.

The unresolved next interface is a Hamiltonian form-compactness or transverse coercivity estimate that forces $\mu_h(1)\to0$, or retains raw transverse mass in a fixed positive Hamiltonian band. No original observation lower bound, uniform control as the polynomial degree grows, Hamiltonian phase-energy tail, coupled output-band upper count or finite-mass point-spectrum conclusion is asserted.

## Provenance

The new derivation is the finite-degree extension (5)–(9), the nested-cutoff operator-norm bootstrap (10)–(16), and the raw normal and defect-kernel argument (20)–(30). One existing helper developed and checked these new steps within the same research unit. No external source, numerical research calculation, additional helper, other research unit, linked partner derivation or excluded batch material was used. Unchanged accepted inputs were not independently re-audited.

## Sixty-second-batch continuation

The sixty-second-batch [Hamiltonian defect theorem](core-diffuse-hamiltonian-defect.md) proves an actual covariant-gradient energy tail and conditional physical descendant tails. It identifies the remaining high-energy mass of the constraint image with this raw response measure. The full physical Clifford contraction and its spectral mismatch remain.
