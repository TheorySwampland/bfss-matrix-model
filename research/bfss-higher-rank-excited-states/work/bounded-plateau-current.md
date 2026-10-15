# Bounded plateau current

Date: 2026-10-16. Batch: 051. Status: a bounded-coefficient regularization of the explicit positive two-vector plateau current, with a uniform positive form and the charge-source estimate needed to pass to a first moment. The unit [ENTRY](../ENTRY.md) was read in full. This supplies the regularization omitted from [the plateau construction](positive-cluster-plateau-current.md); it does not identify different Jacobi trees in the complete physical SU(4) cover. These deductions await independent review.

## Bounded family

Use the normalized convex potential $\overline\Phi_\varepsilon$ from the companion note, with $x,y\in\mathbb R^9$, $s=|x|$, $r=|y|$, $\rho=(s^2+r^2)^{1/2}$, and $N_\varepsilon=1+5C_0\varepsilon^5$. Shrink its one fixed parameter $\varepsilon$ further as specified below. Set

$$
F=(5\overline\Phi_\varepsilon)^{1/5},\qquad
h_N=(1+F/N)^{-4},\qquad
\Psi_N'(q)=\frac{q^4}{(1+q/N)^4},\qquad
\Phi_N=\Psi_N(F),\qquad
A_N=\tfrac12(\nabla\Phi_N\cdot p+p\cdot\nabla\Phi_N).
\tag{1}
$$

The additive constant of $\Psi_N$ is irrelevant. The function $F$ is convex: it is the Minkowski gauge of the convex sublevel set $\{5\overline\Phi_\varepsilon\le1\}$. Also $F\asymp\rho$. Since $\Psi_N'\ge0$ and $\Psi_N''\ge0$, every $\Phi_N$ is convex. Explicitly,

$$
\operatorname{Hess}\Phi_N
=\frac{4F^3h_N}{1+F/N}\,dF\otimes dF
+F^4h_N\operatorname{Hess}F\ge0.
\tag{2}
$$

For each fixed $N$, the coefficients of $A_N$ are bounded at infinity. On the entire deep cone $s\le\varepsilon r$ one has exactly

$$
F=r,\qquad
\nabla\Phi_N=\frac{r^4}{(1+r/N)^4}\,\widehat y.
\tag{3}
$$

Thus this is precisely the bounded outer-only family from [the exact child current](exact-child-outer-current.md), and it commutes with the entire internal $H_3$ on that cone. There is no residual $x$ derivative at finite $N$. The exchanged cone has the corresponding exact $x$ current. On the fine region, the complete $H_2$ remains a spectator. No removal of a child ground state or a child continuous spectral subspace is involved.

The central assertion is a uniform bound for the common weight $w=r^{-5}s^{-5}$:

$$
\boxed{
\mathcal R_w[\Phi_N]
:=-\frac{\operatorname{div}(\operatorname{Hess}\Phi_N\nabla w)}w
-\frac14\Delta^2\Phi_N
\ge c_\varepsilon h_N(r+s),\qquad N>0,
}
\tag{4}
$$

where $c_\varepsilon>0$. After the choice below, $c_\varepsilon=1/2$ is sufficient. The field may be modified smoothly in one fixed ball $\rho<R_0$; the resulting errors are bounded by a fixed unweighted form norm, uniformly in $N$.

## Fine-region polynomial

First omit the constant normalization and put $F_0=(s^5+r^5)^{1/5}$. Let $h=(1+F_0/L)^{-4}$ for any $L>0$. The vector field is

$$
(a,b)=h(s^4,r^4),\qquad t=\frac{F_0}{L+F_0}\in[0,1].
\tag{5}
$$

After the double radial half-density transformation, the common ground state is $(sr)^{-1}$ and the radial part of the free Hamiltonian is

$$
-\tfrac12(\partial_s^2+\partial_r^2)
+\frac{12-\Delta_{\omega_x}}{2s^2}
+\frac{12-\Delta_{\omega_y}}{2r^2}.
$$

The same scalar remainder in (4) is therefore

$$
\begin{aligned}
\mathcal R={}&12\left(\frac a{s^3}+\frac b{r^3}\right)
-\tfrac14(\partial_s^2+\partial_r^2)(a_s+b_r)\\
&+\frac{(a_s+b_r)_s}s+\frac{(a_s+b_r)_r}r
-\frac{2a_s}{s^2}-\frac{2b_r}{r^2}-\frac{2a_r}{sr}.
\end{aligned}
\tag{6}
$$

Define the homogeneous quantities

$$
\ell=s+r,\qquad
X=\frac{s^6+r^6}{F_0^5},\qquad
U=\frac{s^5r^5(s+r)}{F_0^{10}},\qquad
Z=\frac{s^3r^3}{F_0^5},\qquad
W=\frac{s^5r^5(s^3-r^3)^2}{F_0^{15}}.
\tag{7}
$$

Using $h'/h=-4t/F_0$, $h''/h=20t^2/F_0^2$, and $h'''/h=-120t^3/F_0^3$ in (6) gives

$$
\begin{aligned}
\mathcal R/h={}&P_0+P_1t+P_2t^2+P_3t^3,\\
P_0={}&10\ell,\\
P_1={}&12X+44U-8Z-36W,\\
P_2={}&-40X+40U-20Z-60W,\\
P_3={}&30X-30U-30W.
\end{aligned}
\tag{8}
$$

The Bernstein coefficients of this cubic, with the convention $\sum_{j=0}^3\binom3j b_jt^j(1-t)^{3-j}$, are

$$
\begin{aligned}
b_0&=10\ell,\\
b_1&=10\ell+4X+\tfrac{44}3U-\tfrac83Z-12W,\\
b_2&=10\ell-\tfrac{16}3X+\tfrac{128}3U-12Z-44W,\\
b_3&=10\ell+2X+54U-28Z-126W.
\end{aligned}
\tag{9}
$$

All four have a positive uniform lower bound. The required elementary inequalities are

$$
\frac\ell2\le X\le\ell,\qquad
0\le U,Z\le\frac\ell4,\qquad
0\le W\le U,\qquad
W\le U(1-4p),\quad p=U/\ell\in[0,1/4].
\tag{10}
$$

For example, $4s^3r^3\le(s+r)(s^5+r^5)$ is the four-term arithmetic-geometric mean inequality. The last inequality follows from

$$
\frac{(s^3-r^3)^2}{(s+r)(s^5+r^5)}
\le\frac{(s^5-r^5)^2}{(s^5+r^5)^2}.
$$

After setting $x=s/r$, the difference of the cross-multiplied sides factors as

$$
\begin{aligned}
&(x+1)(x^5-1)^2-(x^3-1)^2(x^5+1)\\
&\qquad=x(x-1)^2(x+1)
(x^6+x^5+4x^4+4x^3+4x^2+x+1)\ge0.
\end{aligned}
$$

Consequently $b_1\ge28\ell/3$, $b_2\ge4\ell/3$, and
$b_3\ge\ell(4-72p+504p^2)\ge10\ell/7$. Hence

$$
\boxed{\mathcal R\ge\tfrac43h(s+r).}
\tag{11}
$$

For the normalized potential in (1), the fine-region field is $N_\varepsilon^{-1}$ times (5), with $L=N_\varepsilon^{1/5}N$. Equation (11) therefore becomes $\mathcal R_w[\Phi_N]\ge4h_N(s+r)/(3N_\varepsilon)$.

## Plateau and transition

On an exact outer plateau, substitute $a(r)=r^4(1+r/N)^{-4}$ into the one-variable version of (6). Its remainder is

$$
\mathcal R_w[\Phi_N]
=rh_N\left(10+12t-40t^2+30t^3\right),
\qquad t=\frac r{N+r}.
\tag{12}
$$

The Bernstein coefficients are $(10,14,14/3,12)$, so this is at least $14rh_N/3$. The inactive factor $s^{-5}$ of $w$ contributes zero.

On the switching cone $1\le z=s/(\varepsilon r)\le2$, the normalized gauge is exactly

$$
F=r\left(\frac{1+5\varepsilon^5H(z)}{1+5C_0\varepsilon^5}\right)^{1/5}.
\tag{13}
$$

For every $j+k\le4$, differentiation gives

$$
\left|\partial_s^j\partial_r^k(F-r)\right|
\le C_\theta\varepsilon^{5-j}r^{1-j-k}.
$$

Here and below the constants may depend on finitely many derivatives of the one fixed profile. Also $|\Psi_N^{(m)}(r)|\le C_m r^{5-m}(1+r/N)^{-4}$ for $1\le m\le4$, uniformly in $N$. Their dimensionless logarithmic derivatives are polynomials in $r/(N+r)$ with bounded coefficients. In (6), every $s$ derivative or division by $s$ costs at most $C/(\varepsilon r)$. There are at most four such costs. Therefore

$$
\left|\frac{\mathcal R_w[\Phi_N]}{rh_N}
-\left(10+12\tau-40\tau^2+30\tau^3\right)\right|
\le C_\theta^{\rm reg}\varepsilon,
\qquad \tau=\frac r{N+r}.
\tag{14}
$$

uniformly in $N$. The harmless replacement of $(1+r/N)^{-4}$ by $h_N$ is uniform because $F/r=1+O_\theta(\varepsilon^5)$.

This is a finite analytic derivative budget. One precise recipe for its constant is to evaluate (6), using (13), at $r=1$, $s=\varepsilon z$, and $N=(1-\tau)/\tau$, divide by $h_N$, and subtract $10+12\tau-40\tau^2+30\tau^3$. Divide the resulting expression by $\varepsilon$, and take its absolute supremum on $0\le\varepsilon\le1/4$, $1\le z\le2$, $0\le\tau\le1$. The chain-rule bounds above show that the expression extends continuously to both $\varepsilon=0$ and $\tau=1$, so this supremum is finite and uses only $H,H',\ldots,H^{(4)}$ and $C_0$. Add one to this supremum to define $C_\theta^{\rm reg}$. No numerical scan or infinite derivative control is required.

Choose $\varepsilon$ once, satisfying the companion note's budget and additionally $\varepsilon\le[2C_\theta^{\rm reg}]^{-1}$. Equations (12)–(14), their exchanged counterparts, and (11) prove (4), for example with $c_\varepsilon=1/2$. This may require a smaller parameter than the illustrative numerical value in the companion note. The same final parameter is used for the unregularized and bounded families.

## Source estimate

For a compact test outside the fixed inner ball, the common ground-state identity gives

$$
\begin{aligned}
\mathcal C_N[f]
&:=\langle f,i[T_x+T_y,A_N]f\rangle\\
&=\int w^2\operatorname{Hess}\Phi_N
\left(\nabla\frac fw,\nabla\frac{\overline f}w\right)
+\int\mathcal R_w[\Phi_N]|f|^2
\ge c\mathcal E_N[f],\\
\mathcal E_N[f]
&:=\int w^2\operatorname{Hess}\Phi_N
\left(\nabla\frac fw,\nabla\frac{\overline f}w\right)
+\int h_N\rho|f|^2.
\end{aligned}
\tag{15}
$$

The axis extension is the one used in the companion note: the field is exactly independent of the vanishing vector near every nonzero axis. Introduce an axis cutoff there and then remove it; its Hessian cutoff energy is zero for sufficiently small cutoff radius.

Let $K=B+T_x+T_y$, where $B\ge0$ is any complete internal operator with its product charge. In the fine SU(4) chart it is the full physical $H_2$. Use one product charge $S$ with $S^2=K$, and set $D_N=i[S,A_N]$. Since $A_N$ acts only on the centers, $D_N$ contains only center derivatives and $i[K,A_N]=i[T_x+T_y,A_N]$.

The uniform coefficient estimates needed for the source identity are

$$
\boxed{
\|\rho^{-5/2}A_Nf\|^2\le C_\varepsilon\mathcal E_N[f],\qquad
\|\rho^{-5/2}D_Nf\|^2
\le C_\varepsilon R_0^{-2}\mathcal E_N[f].
}
\tag{16}
$$

To verify the first inequality, the radial term in (2) yields

$$
\rho^{-5}\frac{(\Psi_N')^2}{\Psi_N''}
=\frac{F^5}{4\rho^5}h_N(1+F/N)\le C.
$$

This controls $\rho^{-5/2}\nabla\Phi_N\cdot\nabla(f/w)$ by the first term of $\mathcal E_N$. The divergence and the derivative of $w$ contribute at most $C_\varepsilon\rho^3h_N$, whose squared weighted norm is bounded by the mass term. On a plateau only the active radial derivative of $w$ occurs; in a transition or the fine region the two radii are comparable with constants depending on the fixed $\varepsilon$.

For the second inequality, write $M_N=\operatorname{Hess}\Phi_N\ge0$. The finite angular derivative budget gives
$M_N^2\le C_\varepsilon\rho^3h_NM_N$ and $|\nabla M_N|\le C_\varepsilon\rho^2h_N$. These bound respectively the first-order and zero-order coefficients of $D_N$. The remaining factor is $\rho^{-2}\le R_0^{-2}$ relative to (15). A fixed smooth inner modification adds $C_{R_0,\varepsilon}\|f\|_{D(K^{1/2})}^2$ to the right sides of (15)–(16), uniformly in $N$.

Suppose a finite coefficient family obeys the complete two-column charge equations

$$
Sf_I=h_I+F_I,\qquad Sh_I=Ef_I+G_I,\qquad
h_I=\pm\sqrt E f_{I'},\qquad G_I=\pm\sqrt E F_{I'},
\qquad 0<E\le M.
\tag{17}
$$

The weak identity from the exact child current is unchanged:

$$
\mathcal C_N[f_I]
=2\operatorname{Re}i\left(
\langle G_I,A_Nf_I\rangle-\langle A_Nh_I,F_I\rangle\right)
+2\operatorname{Re}\langle F_I,D_Nf_I\rangle.
\tag{18}
$$

At fixed $N$, all pairings use only the existing product form graph. The regularization $(1+\eta K)^{-m}$ commutes with $S$ and is uniformly bounded on the center-weighted source space, by the contraction semigroup of $B$ and the free eighteen-dimensional heat kernel. It justifies (18) without assigning $SF_I$ or $A_NF_I$ a norm. Equations (15)–(18) and Young's inequality imply

$$
\sup_N\sum_I\mathcal E_N[f_I]
\le C_{\varepsilon,M,R_0}\sum_I
\left(\|\langle\rho\rangle^{5/2}F_I\|^2
+\|f_I\|_{D(K^{1/2})}^2\right).
\tag{19}
$$

Since $h_N\uparrow1$, Fatou's lemma yields the complete product first-moment estimate

$$
\boxed{
\sum_I\|\rho^{1/2}f_I\|^2
\le C_{\varepsilon,M,R_0}\sum_I
\left(\|\langle\rho\rangle^{5/2}F_I\|^2
+\|f_I\|_{D(K^{1/2})}^2\right).
}
\tag{20}
$$

The constant has no inverse power of $E$ and no separation from an internal threshold. Pointwise convergence also retains the corresponding nonnegative derivative form with $\operatorname{Hess}\overline\Phi_\varepsilon$. It controls only the outer center on an exact coarse plateau, as required.

## Physical use and boundary

The bounded family preserves the exact deep $H_3$ current and acts on the complete $H_2$ fine graph. Its symbols satisfy $|\partial^j\nabla\Phi_N|\le C_{\varepsilon,j}\rho^{4-j}$ for $j\le3$, uniformly in $N$. Hence the cubic dyadic comparison budget from the [actual refinement neck](su4-refinement-neck-current.md) and the [exact outer current](exact-child-outer-current.md) is not worsened by this regularization. An $O(R^{-3/2})$ full-form coefficient difference still has a quadratic current cost $O(n_R^2)$ when a common row or an exactly block-diagonal comparison removes the linear cross term.

For the actual extracted eigenvector, the bulk $5/2$ source can therefore be paired against this bounded current before taking $N\to\infty$. Ordinary conic cutoff sources still require their actual matched Hamiltonian or covariant matrix identity; (19) does not assert that each separate conic source has a $5/2$ norm. The physical coarse-complement projection switch and compatibility among distinct Jacobi trees are separate inputs. This note resolves the bounded-current positivity and source-domain step for the specified two-vector transition, and makes no unrestricted global SU(4) first-moment claim.
