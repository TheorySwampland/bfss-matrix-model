# Adaptive spatial-block heat with one chronological Fock factor

Forward notice (batch 84): [The chronological envelope floor](core-block-chronological-envelope-floor.md) proves an all-time positive lower rate for this complete upper envelope on the stated canonical radius-two capped channels. It does not lower-bound the physical heat or apply the canonical-domain conclusion to every actual source domain. [Endpoint quartic control](core-block-endpoint-quartic.md) gives a constructive endpoint estimate with an explicit Gaussian debit and killed-survival bounds, but does not evade the floor while this same envelope is retained.

## Result

Several spatial matrix components can be integrated together with one full-Fock chronological propagator and one fluctuation estimate. Their quartic interactions with the retained components define a product positive Gaussian measure. Their mutual quartic interactions remain inside the actual killed-path weight. The Gaussian mean is the same completely positive map on every removed component; its matrix Schwarz inequality controls their aggregate color cap without a factor equal to the number of removed components.

A finite smooth observation chooses which components to retain on the actual small-form source. It preserves the original-space Gram and complete covariance, costs only $O(h^2)$ native form energy, and produces a common positive determinant gain in every channel. Among these observations, removing four components and retaining five maximizes the leading small-time gain while minimizing the fluctuation debit among the two leading maximizers. There is one Fock trace norm per channel, and at most $126$ channels; no product of full-Fock norms occurs.

This is a batch-83 derivation pending independent review. It extends the accepted [single-component chronological heat](core-component-chronological-heat.md) and [complete Wick influence](core-component-wick-influence.md). The [induced-action calculation](core-component-induced-action.md) explains why the first Gaussian elimination cannot instead be repeated while treating its determinant and mean as fixed background. The present construction uses a single product Gaussian tilt and retains the interactions that prevent such an iteration.

The remaining mean-path Fock trace and coupled path integral are not bounded at the rate needed for the original spectral problem. The result supplies an actual common adaptive gain, not a negative total heat rate or a spectral exclusion.

## Native source and radial capture

Use the original doubled native operator, bounded Dirichlet domain and normalization

$$
\begin{gathered}
\mathscr H_D=-h^2\Delta+2U+2\Phi\ge0,
\qquad d=N^2-1,\quad h=d^{-1},\quad
\beta=td,\quad a_N=d/N^2,\\
|x|\le R,\qquad
\tau(x)^2:=\left\|\sum_{i=1}^9x_i^2\right\|_{\rm op}
\le M_0^2/N,\qquad \dim\mathcal F=2^{8d}.
\end{gathered}
\tag{1}
$$

Let the actual source obey

$$
\|X\|\le1,\qquad X^*X\ge aI,
\qquad q_D[Xf]\le e_N\|f\|^2,
\qquad e_N=O(m),\quad m=hN^{-4/3},\quad a>0.
\tag{2}
$$

Ordinary uncertainty in all $9d$ bosonic coordinates and the accepted full-Fock bound $\|\Phi(x)\|\le4\sqrt2|x|$ give

$$
\begin{gathered}
\||x|u\|^2\,\|h\nabla u\|^2
\ge\frac{81}{4}\|u\|^4,\qquad
\|h\nabla u\|^2\le q_D[u]+8\sqrt2R\|u\|^2,\\
\||x|Xf\|^2
\ge\frac{81}{4(8\sqrt2R+e_N/a)}\|Xf\|^2.
\end{gathered}
\tag{3}
$$

The first inequality follows by integration by parts on compact cores and then by native form closure; its dimension factor is $(9dh)^2/4=81/4$. For $e_N/a\le1$, define

$$
\gamma=\min\left\{\frac{R^2}{4},
\frac{81}{8(8\sqrt2R+1)}\right\}>0,
\qquad \rho^2=\gamma/2.
\tag{4}
$$

Choose the same type of scalar cosine/sine cutoff pair as in the accepted component source theorem, with $\chi=0$ on $|x|^2\le\gamma/2$, $\chi=1$ on $|x|^2\ge\gamma$, and squared gradient sum at most $C/\gamma$. Since $|x|^2\le\gamma+R^2\chi^2$, equation (3) and scalar native IMS imply

$$
\boxed{
X_\rho=\chi X,
\qquad X_\rho^*X_\rho\ge\frac{a\gamma}{R^2}I,
\qquad
q_{D\cap\{|x|>\rho\}}[X_\rho f]
\le\left(e_N+\frac{Ch^2}{\gamma}\right)\|f\|^2.
}
\tag{5}
$$

This is capture of the original source, with every Fock state retained. The added energy is $o(m)$ because $h^2/m=O(N^{-2/3})$. No favorable distribution of physical configurations is assumed.

## A finite adaptive observation

Fix an integer $1\le k\le8$, put $r=9-k$, and fix $0<\alpha<1$. Let $\mathfrak J_k$ be the $k$-element subsets of the nine spatial directions. For $x\ne0$, set

$$
s_J(x)=\frac{\sum_{j\in J}|x_j|^2}{|x|^2},
\qquad
\frac1{\binom9k}\sum_{J\in\mathfrak J_k}s_J(x)=\frac k9,
\qquad
\max_Js_J(x)\ge\frac k9.
\tag{6}
$$

Choose a $C^1$ scalar function $\eta$ which is zero on $(-\infty,\alpha k/9]$, equals one on $[k/9,\infty)$, and lies between zero and one. A rescaled sine squared on the transition interval has $|\eta'|\le9\pi/[2(1-\alpha)k]$. Define

$$
\zeta_J(x)=\frac{\eta(s_J(x))}
{\left(\sum_{K\in\mathfrak J_k}\eta(s_K(x))^2\right)^{1/2}},
\qquad
\sum_J\zeta_J^2=1,
\qquad
\sum_J|\nabla\zeta_J|^2
\le\frac{C_{k,\alpha}}{|x|^2}.
\tag{7}
$$

The denominator is at least one by (6). Also $|\nabla s_J|^2=4s_J(1-s_J)/|x|^2\le|x|^{-2}$, and differentiating the normalization cannot increase the derivative norm divided by the denominator. Thus one may take $C_{k,\alpha}=\binom9k[9\pi/(2(1-\alpha)k)]^2$. All constants are independent of $N$.

For each $J$, define the actual native domain and observation

$$
\begin{gathered}
D_J=D\cap\{|x|>\rho\}
\cap\left\{\sum_{j\in J}|x_j|^2>
\frac{\alpha k}{9}|x|^2\right\},\\
Y_J=\zeta_J\chi X,
\qquad
Yf=(Y_Jf)_{J\in\mathfrak J_k}
\in\bigoplus_{J\in\mathfrak J_k}\mathcal H_{D_J}.
\end{gathered}
\tag{8}
$$

The cutoffs vanish at each new boundary, so each component belongs to its stated Dirichlet form domain. Equations (5)–(7) and the full scalar IMS identity give

$$
\boxed{
\|Y\|\le1,
\qquad Y^*Y=X_\rho^*X_\rho\ge\frac{a\gamma}{R^2}I,
\qquad
\sum_Jq_{D_J}[Y_Jf]
\le\left(e_N+\frac{C_{k,\alpha}'h^2}{\gamma}\right)\|f\|^2.
}
\tag{9}
$$

No lower Gram bound is claimed for a single selected component $Y_J$. It is the stacked actual observation that has (9). Its covariance retains every cross block, namely $(YY^*)_{JK}=\zeta_J\chi XX^*\chi\zeta_K$. The scalar observation is gauge invariant; it imposes no fermion or Spin(9) sector restriction.

In channel $J$, write $\xi=(x_j)_{j\in J}$ and $y=(x_i)_{i\notin J}$. The projected domain has the common lower radius

$$
D_{J,\rm ret}=\operatorname{proj}_\xi D_J,
\qquad
|\xi|^2>\rho_k^2:=\frac{\alpha k\gamma}{18},
\qquad
\tau(\xi)\le M_0/\sqrt N.
\tag{10}
$$

The set $J$ is fixed throughout the path in its channel. The original joint killed indicator enforces the domain in (8) at every time. There is no time-dependent change of spatial frame. A heat count for the direct-sum operator is the sum of at most $\binom9k\le126$ native heat traces, rather than a product of their Fock factors. This finite multiplicity contributes at most $\log126$ to a logarithmic count.

## One product Gaussian tilt

Fix a channel and suppress its subscript $J$ when convenient. Let $I$ be its removed set, of size $r$. The original quartic action splits exactly as

$$
2U(y,\xi)
=2U_I(y)+2U_J(\xi)
+\sum_{i\in I}\langle y_i,B_\xi y_i\rangle,
\qquad
B_\xi=\frac dN\sum_{j\in J}\operatorname{ad}_{\xi_j}^2\ge0.
\tag{11}
$$

Here $U_I$ and $U_J$ contain all commutators internal to their respective blocks. In particular $U_I$ is not discarded. Conditional on a retained path $\xi_u$, all cross couplings in (11) are a sum of independent equal quadratic forms in the removed components.

Use the accepted positive Gaussian objects, now with the retained block in (11):

$$
\begin{gathered}
G_B=(-\partial_u^2+4t^2B_{\xi_u})^{-1}_{\rm Dir},\qquad
\mathcal D_B=\det(I+4t^2G_0^{1/2}B_{\xi_\cdot}G_0^{1/2}),\\
S_B[y_i]=\min_{v(0)=v(1)=y_i}
\left\{\frac1{4t}\int_0^1|v'|^2du
+t\int_0^1\langle v,B_{\xi_u}v\rangle du\right\},\\
\mu_i(u)=m_B(u)y_i,\qquad
\operatorname{Cov}(\zeta_i(u),\zeta_j(v))
=\delta_{ij}\frac{2t}{d}G_B(u,v).
\end{gathered}
\tag{12}
$$

The same map $m_B(u)$ is used for every $i$. Completing these $r$ positive quadratic actions at once gives, for every integrable matrix-valued functional $\mathcal F$,

$$
\boxed{
\begin{aligned}
&\mathbb E_z\left[
e^{-td\int_0^1\sum_{i\in I}\langle y_i+z_i,B_{\xi_u}(y_i+z_i)\rangle du}
\mathcal F[y+z]\right]\\
&\qquad=
\mathcal D_B^{-r/2}
e^{-d\sum_{i\in I}S_B[y_i]}
\mathbb E_{\zeta,B}^{\otimes r}\mathcal F[\mu+\zeta].
\end{aligned}
}
\tag{13}
$$

This is one product tilt, valid at every $t>0$. It does not integrate one component and then regard the resulting determinant, Gaussian covariance or mean as independent of the next component.

## The common completely positive mean

The accepted one-dimensional Brownian exit representation makes $m_B(u)$ a unital trace-preserving completely positive map. Its matrix Schwarz inequality gives the stronger block estimate

$$
\boxed{
\sum_{i\in I}\bigl(m_B(u)y_i\bigr)^2
\le m_B(u)\left(\sum_{i\in I}y_i^2\right)
\le\frac{M_0^2}{N}I.
}
\tag{14}
$$

The first inequality is the sum of the individual Schwarz inequalities. The second uses the actual original endpoint cap and positivity and unitality of the common map. Trace preservation also contracts the aggregate Hilbert–Schmidt norm. Thus the full deterministic mean path $\bar x_u=(\mu_u,\xi_u)$ satisfies

$$
\tau(\bar x_u)\le\frac{\sqrt2M_0}{\sqrt N},
\qquad |\bar x_u|\le\sqrt2R,
\qquad L=12\sqrt2\,tM_0.
\tag{15}
$$

These constants do not grow with $r$. The mean path need not itself lie in the native domain; the actual domain remains in the fluctuation weight below. This aggregate estimate would not follow by applying separate operator-norm bounds and adding their worst cases.

## One chronological influence bound

Let the complete deterministic Fock evolution and removed-component currents be

$$
\begin{gathered}
U_0'(u)=-\beta\,2\Phi(\bar x_u)U_0(u),\qquad U_0(0)=I,\\
J_{ia}=\partial_{y_i^a}\,2\Phi,
\qquad A_{ia}(u)=U_0(u)^{-1}J_{ia}U_0(u),\\
T_\zeta(1)=U_0(1)W_\zeta,
\qquad W_\zeta=
\mathcal T\exp\left[-\beta\int_0^1\sum_{i,a}A_{ia}(u)\zeta_{ia}(u)du\right].
\end{gathered}
\tag{16}
$$

Each spatial current family is a Spin(9) rotation of the accepted one-component family. Consequently its sharp variance is $320/3$, and the joint family has the proved upper bound

$$
\sum_{i\in I,a}J_{ia}^2\le\frac{320r}{3}I,
\qquad
\sup_u\max\left\{
\left\|\sum_{i,a}A_{ia}^*A_{ia}\right\|,
\left\|\sum_{i,a}A_{ia}A_{ia}^*\right\|
\right\}
\le\frac{320r}{3}\mathcal C(L)^2,
\quad \mathcal C(L)=1+9Le^{4L}.
\tag{17}
$$

Simultaneous sharpness of the first bound is not asserted. The Fourier estimate for complex-orthogonal one-particle conjugation acts on the whole joint row and column, so its factor $\mathcal C(L)$ is paid once.

The full covariance kernel is $I_r\otimes(2t/d)G_B$. Its operator norm is bounded by $(2t/d)G_0(u,v)$, with double integral $t/(6d)$, independently of $r$. The exact Wick expansion over the enlarged index $(i,a)$ retains every crossing contraction. The accepted ancillary-wire proof and doubled contour therefore give

$$
\kappa_r=\frac{80r}{9}\mathcal C(L)^2t^3d,
\qquad
\|\mathbb EW_\zeta\|\le e^{\kappa_r},
\qquad
\|\mathbb E(W_\zeta^*W_\zeta)\|\le e^{4\kappa_r}.
\tag{18}
$$

Keep the internal quartic action and genuine joint killing in the scalar weight

$$
\begin{gathered}
K_D[\zeta;\xi,y]
=\mathbf1_{\{(\mu_u+\zeta_u,\xi_u)\in D_J\ \forall u\}}
\exp\left[-2td\int_0^1U_I(\mu_u+\zeta_u)du\right],\\
\mathcal R_D[\xi;y]
=\mathbb E_{\zeta,B}^{\otimes r}K_D^2
=\mathbb E_{\zeta,B}^{\otimes r}
\left[\mathbf1_{D_J}
e^{-4td\int_0^1U_I(\mu_u+\zeta_u)du}\right]\in[0,1].
\end{gathered}
\tag{19}
$$

For every fixed vector, vector-valued Cauchy–Schwarz bounds the squared norm of $\mathbb E(K_DW_\zeta f)$ by $\mathbb E K_D^2$ times $\mathbb E\|W_\zeta f\|^2$. Hence

$$
\boxed{
\begin{aligned}
(\mathbb E K_DW_\zeta)^*(\mathbb E K_DW_\zeta)
&\le\mathcal R_D\,\mathbb E(W_\zeta^*W_\zeta),\\
\left|\mathbb E\left[K_D\operatorname{Tr}_{\mathcal F}T_\zeta(1)\right]\right|
&\le\|U_0(1)\|_1\,\mathcal R_D^{1/2}e^{2\kappa_r}.
\end{aligned}
}
\tag{20}
$$

There is exactly one full-Fock trace norm. The internal quartic has become a positive residual with doubled action under a square root; this is the displayed Cauchy–Schwarz relaxation, not deletion of that action. The original killed indicator is also retained. No sign of the original chronological trace is assumed.

## Complete channel heat and common gain

For a bounded nonnegative scalar endpoint weight $w$, write $(D_J)_\xi=\{y:(y,\xi)\in D_J\}$. Exact Gaussian disintegration followed by (20) yields

$$
\boxed{
\begin{aligned}
\operatorname{Tr}\bigl(w e^{-td\mathscr H_{D_J}}\bigr)
\le{}&\left(\frac d{4\pi t}\right)^{9d/2}e^{2\kappa_r}
\int_{D_{J,\rm ret}}d\xi\;
\mathbb E_{\xi,\xi}^{\beta}
\Biggl[\mathbf1_{D_{J,\rm ret}}[\xi_\cdot]
e^{-2td\int_0^1U_J(\xi_u)du}\mathcal D_B^{-r/2}\\
&\quad\times\int_{(D_J)_\xi}w(y,\xi)
e^{-d\sum_{i\in I}S_B[y_i]}
\mathcal R_D[\xi_\cdot;y]^{1/2}
\|U_0[\xi_\cdot;y](1)\|_1\,dy\Biggr].
\end{aligned}
}
\tag{21}
$$

All endpoint coordinates and their actual fiber are present. The retained path is killed in its actual projection; the joint killing remains in $\mathcal R_D$. Every original quartic interaction is represented in (11), (19) and (21). The mean-path propagator is chronological and includes the original full Fock module. It may be analyzed by its exact thermal-memory identity, but is not replaced here by an instantaneous scalar trace.

The retained cap and exact color trace give

$$
\operatorname{Tr}_{\rm color}B_\xi=2d|\xi|^2,
\qquad 0\le B_\xi\le4a_NM_0^2I,
\qquad
\frac r2\log\mathcal D_B
\ge\frac{2r}{3}\rho_k^2t^2d\,
\vartheta\left(\frac{16t^2M_0^2}{\pi^2}\right),
\quad \vartheta(s)=\frac{\log(1+s)}s,\quad\vartheta(0)=1.
\tag{22}
$$

As in the accepted component theorem, the determinant estimate follows from $\log(1+s)\ge\vartheta(\ell)s$ on $[0,\ell]$, the Dirichlet Green diagonal $u(1-u)$, and the actual pathwise lower radius (10). It includes every color kernel. Equations (18), (22) and (10) imply, uniformly in the channel,

$$
\boxed{
e^{2\kappa_r}\mathcal D_B^{-r/2}\le e^{-d q_{r,k}(t)},
\qquad
q_{r,k}(t)=
\frac{r\alpha k\gamma}{27}\,t^2
\vartheta\left(\frac{16t^2M_0^2}{\pi^2}\right)
-\frac{160r}{9}\mathcal C(12\sqrt2tM_0)^2t^3.
}
\tag{23}
$$

For every fixed $k,\alpha,R,M_0$, this is positive at all sufficiently small fixed $t>0$. The source capture, adaptive observation, Gaussian means, current constants and domain indicators all have the same rank-independent bounds in every channel.

The leading coefficient is proportional to $rk=r(9-r)$. It is maximal for $r=4$ and $r=5$. Their determinant terms coincide, while the fluctuation term is smaller for $r=4$. Thus, for sufficiently small fixed time, the best member of this proved family is

$$
\boxed{
\begin{gathered}
r=4,\qquad k=5,\qquad |\mathfrak J_5|=126,\\
q_{4,5}(t)=\frac{20\alpha\gamma}{27}t^2
\vartheta\left(\frac{16t^2M_0^2}{\pi^2}\right)
-\frac{640}{9}\mathcal C(12\sqrt2tM_0)^2t^3
=\frac{20\alpha\gamma}{27}t^2+O(t^3).
\end{gathered}
}
\tag{24}
$$

Its leading determinant gain is $5/2$ times that of the adaptive single-component choice $r=1,k=8$ with the same radial capture and $\alpha$. This comparison concerns the proved conditional gain only; it does not compare the remaining integrals, which depend on the chosen block.

## Limitation and provenance

The block construction answers the repeated-Fock-factor problem and gives a common positive gain under an actual adaptive component observation. It does not close the complete right side of (21). The mean-path trace norm, positive internal-quartic residual, retained quartic path action and endpoint integral remain coupled. Bounding the residual by one is a permissible weakening, but no useful total rate is proved by doing so. A further integration must track these objects as functionals of its next variables, as quantified in the companion induced-action calculation.

If ordinary auxiliary children or relative centers are present, condition on their complete paths as well. Their original kinetic factors, interactions, endpoint coordinates and joint boundary must remain in the integral, and their full chronological Fock factor must remain in $U_0$. The block current acts in its original bulk factor. The same one-factor influence estimate applies when the auxiliary factor commutes with those currents, after exact parent-to-own scaling; no auxiliary heat or source cost is declared free.

The exact own-unit entry was reread in full. The joint-current estimate was derived with a focused helper; its enlarged covariance, crossing contractions, single interaction picture and weighted Cauchy–Schwarz argument were read in full. The new source construction and positive product Gaussian realization are analytic. No other research unit, forum, partner material, AGENTS2.md, external premise, numerical spectrum or unchanged certificate rerun was used. No metadata, old proof or commit was changed. The finite-mass point-spectrum problem remains unresolved, and these new conclusions await independent review.
