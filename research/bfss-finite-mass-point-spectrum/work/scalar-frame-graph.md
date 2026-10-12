# Scalar compatibility in the charge graph

## Result

The actual rank-three exterior coefficient has a scalar-frame compatibility defect with a three-halves center weight in the full canonical product-charge graph, locally in the same-cluster tube. This strengthens the weighted norm estimate in [continuous-child propagation, equation (38)](continuous-child-channel.md#recovery-of-the-original-coefficient). The proof uses the actual coefficient equation and the unprojected physical connection comparison, rather than a derivative estimate for the physical Gram operator. This is a new derivation in the eighteenth exploration batch, without a separate independent review.

Use the notation of [the full scalar product frame](two-core-second-jet.md#full-scalar-product-frame):

$$
D_{s,\alpha}=Q_{2,\alpha}+\Pi_2D_{c,\alpha},\qquad
T_\alpha=\operatorname{diag}(D_{s,\alpha}),\qquad
\mathsf V^*\mathsf V=1,\qquad P=\mathsf V\mathsf V^*.
\tag{1}
$$

Here $x$ is the full physical child coordinate, $\rho=|c|$, and $\mathsf V$ is the complete scalar label column evaluated at the block tuple $b(x,c)$. Its ordinary charge commutator and symmetric connection are

$$
L_\alpha=T_\alpha\mathsf V-\mathsf V D_{s,\alpha},\qquad
C_\alpha=L_\alpha\mathsf V^*+\mathsf V L_\alpha^*,\qquad
\mathsf V^*L_\alpha=0.
\tag{2}
$$

These are the actual extended scalar frame and its connection. In particular $\|L_\alpha\|\le C/\rho$ in the exterior, and all maps preserve the ordinary canonical charge domain. No global inverse of the physical Gram operator is introduced.

Let $F\Psi=(\eta_0,\eta)$ be the actual analyzed physical eigenmultiplet, with $H_3\Psi=\varepsilon\Psi$, $0<\varepsilon\le E$, and right Clifford involutions $\Gamma_\alpha$. Define

$$
u=\mathsf V^*\eta,\qquad z=(1-P)\eta,
\tag{3}
$$

$$
\begin{aligned}
g_\alpha&=s_{f,\alpha}+K_{f0,\alpha}\eta_0,\\
A_\alpha&=K_{ff,\alpha}-\widetilde W_{f,\alpha},\\
b_\alpha&=g_\alpha+(A_\alpha-C_\alpha)\eta.
\end{aligned}
\tag{4}
$$

The diagonal $\widetilde W$ equals the actual compressed diagonal on $\eta$. The complete source $s_f$ includes every root, radial, fast, band, normal, and discarded-vector term. Thus the established coefficient equation is exactly

$$
T_\alpha\eta=\sqrt\varepsilon\,\eta\Gamma_\alpha
 +b_\alpha+C_\alpha\eta.
\tag{5}
$$

Choose two nested smooth same-cluster tube cutoffs $\xi,\xi_+$, with $\xi_+=1$ on a neighborhood of the support of $\xi$, supported in $|x|\le a\rho$, $\rho\ge R_*$, where $a$ is sufficiently small and $R_*$ exceeds the fixed frame radius. They can be chosen with $|d\xi|+|d\xi_+|\le C/\rho$. All source and Gram estimates below are applied in a slightly larger tube, so their established input enlargements remain available. Put

$$
Z=\|\rho^{3/2}\xi_+z\|,\qquad
B_\alpha=\|\rho^{5/2}\xi_+b_\alpha\|.
\tag{6}
$$

The actual physical inputs prove that these numbers are finite and bounded by $C_{E,R_0}\|\Psi\|$. For $Z$, use the exact physical reconstruction and Gram comparison in continuous-child propagation, equations (35)--(38). For $B_\alpha$, use the complete source weight and the unprojected near-tube estimates (30f)--(30g) of [quadratic two-core comparison](two-core-second-jet.md#unprojected-near-tube-row). The core row $K_{f0}$ has compact center output and hence costs only a fixed bounded term. No child spectral projection is needed in either input.

Then

$$
\boxed{
\begin{aligned}
&\rho^{3/2}\xi z\in D(T_\alpha),\\
&\|T_\alpha(\rho^{3/2}\xi z)\|
 \le \sqrt E\,Z+C R_*^{-1}(B_\alpha+Z),\\
&\|\rho^{3/2}\xi Q_{2,\alpha}^{\oplus}z\|
 +\|\rho^{3/2}\xi\nabla_c z\|
 \le C\bigl[(1+\sqrt E)Z+R_*^{-1}B_\alpha\bigr].
\end{aligned}}
\tag{7}
$$

Constants also depend on the fixed tube profiles. If an inner transition is placed in a bounded center ball instead of the displayed exterior tube, its ordinary form norm is added to the right-hand side. All sixteen charges are covered, and right multiplet actions commute with every left map used here.

## Exact defect equation

Taking the adjoint of the first identity in (2) gives

$$
D_{s,\alpha}\mathsf V^*=\mathsf V^*T_\alpha-L_\alpha^*.
\tag{8}
$$

Since $L_\alpha^*\mathsf V=0$ and $\mathsf V^*C_\alpha=L_\alpha^*$, equations (5) and (8) give the exact synthesized equation

$$
D_{s,\alpha}u=\sqrt\varepsilon\,u\Gamma_\alpha
 +\mathsf V^*b_\alpha.
\tag{9}
$$

Subtract $T_\alpha\mathsf Vu=\mathsf V D_{s,\alpha}u+L_\alpha u$ from (5). The term $L_\alpha u$ cancels its copy in $C_\alpha\eta$, and $L_\alpha^*\eta=L_\alpha^*z$. Therefore

$$
\boxed{
T_\alpha z=\sqrt\varepsilon\,z\Gamma_\alpha
 +(1-P)b_\alpha+\mathsf V L_\alpha^*z.
}
\tag{10}
$$

The final term is retained. Dropping it would amount to treating the varying scalar range as a fixed reducing subspace. The identity first holds on the ordinary charge domain, where $\eta$, $u$, and $z$ lie by the actual analysis and bounded scalar commutators. It consequently holds distributionally on every further tube localization.

## Weighted closure

For $T>0$ let

$$
w_T(\rho)=\frac{\rho^{3/2}}{(1+\rho/T)^{3/2}}
\tag{11}
$$

on the exterior tube, with a harmless bounded smooth extension near zero. Each $w_T\xi$ and its first derivative are bounded, so $w_T\xi z$ is in the ordinary charge domain. The uniform bounds are $0\le w_T\le\rho^{3/2}$ and $|d(w_T\xi)|\le C\rho^{1/2}\xi_+$.

Multiply (10) by $w_T\xi$ and keep the Clifford commutator:

$$
\begin{aligned}
T_\alpha(w_T\xi z)
={}&\sqrt\varepsilon\,w_T\xi z\Gamma_\alpha
 +w_T\xi(1-P)b_\alpha\\
&+w_T\xi\mathsf V L_\alpha^*z
 +[T_\alpha,w_T\xi]z.
\end{aligned}
\tag{12}
$$

The projection $P$ is pointwise and commutes with the scalar weights. Its norm is one. Thus the second term has norm at most $R_*^{-1}B_\alpha$. The last two terms have norm at most $CR_*^{-1}Z$, by the bounded Clifford symbol and $\|L_\alpha\|\le C/\rho$. This proves the second bound in (7), uniformly in $T$.

The known weighted norm in (6) gives $w_T\xi z\to\rho^{3/2}\xi z$ strongly. Boundedness of (12) and weak closedness of the graph of the closed canonical charge place this limit in $D(T_\alpha)$ with the same bound. This uses no derivative of $b_\alpha$ or of the physical Gram kernel.

The exact canonical product algebra yields, on this ordinary domain,

$$
\|T_\alpha v\|^2
 =\|Q_{2,\alpha}^{\oplus}v\|^2
  +\tfrac12\|\nabla_c v\|^2.
\tag{13}
$$

Apply (13) to $v=\rho^{3/2}\xi z$ and subtract the bounded-symbol commutators with $\rho^{3/2}\xi$. They are bounded by $CR_*^{-1}Z$, exactly as in (12). This proves the final estimate in (7).

## Scope

The estimate controls the compatibility defect of the actual eigenstate coefficient in one fixed rank-three canonical product, in the proved same-cluster tube. It may be applied to the difference between that coefficient and its scalar synthesis before local child extraction or a center-current pairing. It is not an operator graph estimate for $\mathscr G_{ff}-P$ on arbitrary vectors, and gives no control of $(1-P)A\eta$ for an unrelated unbounded observable $A$. It does not identify the complete higher-rank forest with one scalar product, and by itself proves neither a full eigenstate moment nor an absence of positive point spectrum.
