# A further physical source and its vacuum constraint

## Result

The complete source from the [preceding finite gain](core-diffuse-source-bootstrap.md) has another actual weak Hamiltonian equation. A choice of its representative gives

$$
\boxed{
\begin{aligned}
\mathsf A k_\alpha^0&=b_{1,\alpha}+e_{1,\alpha},&
\mathsf A b_{1,\alpha}&=b_{2,\alpha}+e_{2,\alpha},\\
\|k_\alpha-k_\alpha^0\|&\le Ch^{3/4},&
\|b_{1,\alpha}\|_{\mathcal H_{\mathsf A}}&\le Ch^{-1/4},\\
\|e_{1,\alpha}\|_{\mathcal H_{\mathsf A}'}&\le Ch^{1/8},&
\|b_{2,\alpha}\|&\le Ch^{-1/4},\qquad
\|e_{2,\alpha}\|_{\mathcal H_{\mathsf A}'}\le C.
\end{aligned}
}
\tag{1}
$$

The second equation applies to the specified physical source $b_1$. It does not apply $\mathsf A$ to the first error $e_1$. Both errors retain their original form-dual meaning.

For the actual raw response and $\mathsf D_h=h^{1/8}\mathsf A$, (1) gives

$$
\boxed{
\|\mathbf1_{(T,\infty)}(\mathsf D_h)k_\alpha\|^2
\le \frac C{T^4}
+\frac{Ch^{3/8}}{T^3}
+\frac{Ch^{3/8}}T+Ch^{3/2},\qquad T\ge1.
}
\tag{2}
$$

Every weak limit of these actual spectral measures has bounded fourth moment. This is another finite gain, from $h^{1/6}\mathsf A$ to $h^{1/8}\mathsf A$. It does not prove an arbitrary sequence of gains, fixed-$\mathsf A$ tightness, or vanishing of the raw response.

There is also a new constraint on the actual next source. The vectors $\rho_{h,\alpha}=h^{1/4}b_{2,\alpha}$ are bounded. On every fixed finite $\mathsf D_h$ band they agree, up to a vanishing error, with $\mathsf D_h^2k_\alpha$. On the negative endpoint branch, these bands of the explicit source $\rho_h$ must therefore approach the selected active vacuum. The finite-frame calculation below removes the previously retained raw vacuum connection at cost $O(h)$, while retaining the inactive force and derivative terms.

This sixty-sixth-batch derivation is pending independent review.

## Physical interface

All operators use the original global physical realization, or its original native full Dirichlet realization. No auxiliary boundary Hamiltonian or charge-invariant Dirichlet spectral interval is introduced. Keep the full Clifford module, both fermion parities, and all Gauss terms. Write

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad\delta=hs,\\
L=-h^2\Delta+V,\quad V=2\Phi+2U,\quad
\Phi=\delta\mathcal J(\mathcal A(y)),\quad \mathsf A=L/h,\\
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\quad w=gu,\\
P_\alpha=c(sb e_\alpha),\quad R_\alpha=c(E(y)e_\alpha),\quad
W_\alpha=c(E(\nabla U)e_\alpha),\quad a=6U/x^2,\\
D_j=h\partial_j,\quad \pi_j=-ih\partial_j,\quad
B_j=(\partial_jb)e_\alpha,\quad\mathcal A_j=\partial_j\mathcal A,\\
T_0=\sqrt h\,s\,c(b(\pi)e_\alpha),\quad
T_1=\sum_jc(\mathcal A B_j)D_j,\quad
T_2=\sum_jc(\mathcal A_jb e_\alpha)D_j.
\end{gathered}
\tag{3}
$$

The actual scalar $g$ and all buffers are gauge invariant, supported in a fixed compact interior balanced annulus, with $0<x_-\le x\le\rho$, $s\|\mathcal A\|\le M$, and $|\nabla g|\le Cs$. The actual $g$ has only its accepted first weak derivative. An outer buffer is one on a neighborhood of the relevant inner support; a finite number of such buffers suffices throughout.

Set $\mathcal H_{\mathsf A}=D((1+\mathsf A)^{1/2})$, with its graph norm, and use its form dual. The actual representative is

$$
\begin{gathered}
(J_\alpha\psi)_j=\sqrt h(\partial_jP_\alpha)\psi,\quad
H_\alpha=J_\alpha^*(g h\nabla u),\quad r_\alpha=H_\alpha/\sqrt h,\\
k_\alpha^0=-r_\alpha-iW_\alpha w+iaR_\alpha w,\qquad
\|k_\alpha\|+\|k_\alpha^0\|\le C.
\end{gathered}
\tag{4}
$$

The accepted local estimates give, for an enclosing buffer $\zeta$,

$$
\begin{gathered}
\|\zeta T_i u\|_{\mathcal H_{\mathsf A}}\le Ch^{1/4},\qquad
\|\zeta[\mathsf A,T_i]u\|\le Ch^{1/4},\qquad i=0,1,2,\\
\|\mathsf Aw\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/4},\qquad
\|W_\alpha\|_{\mathcal H_{\mathsf A}\to\mathcal H_{\mathsf A}}
+\|W_\alpha\|_{\mathcal H_{\mathsf A}'\to\mathcal H_{\mathsf A}'}
\le Ch^{-1/8},\\
\|H_\alpha^{\rm out}\|\le C\sqrt h,\qquad
q_{\mathsf A}[H_\alpha^{\rm out}]\le Ch^{3/4},\qquad
H_\alpha^{\rm out}=J_\alpha^*(\zeta h\nabla u).
\end{gathered}
\tag{5}
$$

Localized $P_\alpha,R_\alpha,a$ are uniform form multipliers where used. For $P_\alpha$, this follows directly from $P_\alpha^2=2U$, $[\mathsf A,P_\alpha]=2K_\alpha$, the scalar form product identity, and the accepted bound
$\|K_\alpha f\|\le C\|f\|_{\mathcal H_{\mathsf A}}$.
In particular, $P_\alpha w$, $R_\alpha w$ and $K_\alpha w$ have bounded form, form and ordinary norm, respectively. The local identities hold on the compact physical core and extend by the indicated form bounds.

## Actual source representative

Define the complete multiplication coefficients

$$
\begin{gathered}
m=s\,Db_y(\nabla U)e_\alpha,\qquad
n=s\,\mathcal A E(\nabla U)e_\alpha,\\
\Gamma_j=\mathcal J(\mathcal A_j),\qquad
M_1=\frac1N\sum_jc(B_j)\Gamma_j,\\
C_\alpha=2M_1+2c(m)-2c(n)+32iR_\alpha,\\
\lambda_0=-4h^{-1/2},\qquad
\lambda_1=4is^2,\qquad \lambda_2=2is^2.
\end{gathered}
\tag{6}
$$

The first source in (1) is the specified vector

$$
\boxed{
b_{1,\alpha}
=\sum_{i=0}^2\lambda_i gT_i u+C_\alpha w-6aP_\alpha w.
}
\tag{7}
$$

Here $|\lambda_i|\le Ch^{-1/2}$. The preceding coefficient calculation gives

$$
\|\zeta C_\alpha u\|\le C,\qquad
\|\zeta C_\alpha u\|_{\mathcal H_{\mathsf A}}\le Ch^{-1/8},\qquad
\|\zeta[\mathsf A,C_\alpha]u\|\le Ch^{-1/4}.
\tag{8}
$$

For clarity, the last bound retains every multiplication commutator. For a Clifford-linear coefficient $c(m)$ or $c(n)$ it is the sum of the derivative row $-2c(\partial_jm)D_j$, the term $-hc(\Delta m)$, and $[2\Phi,c(m)]/h$, with the analogous terms for $n$. The actual derivative row is bounded by the variable-Clifford calculation of the preceding theorem. Its Laplacian and potential terms are bounded. For $M_1$, the derivative row has constant-coefficient Fourier symbol $O(s|\xi|)$, its Laplacian is zero, and the potential commutator is bounded by its finite Clifford degree. The $R_\alpha$ term uses $[\mathsf A,R_\alpha]=-2i\sqrt h S_\alpha+6iP_\alpha$, where $S_\alpha=Q_\alpha/\sqrt h$. Thus (8) is an actual local source estimate, not an estimate of a variable principal symbol alone.

The exact interior equations needed for (7) are

$$
\begin{aligned}
\mathsf A H_\alpha^{\rm out}
&=-\sqrt h\sum_j(\partial_jP_\alpha)(\partial_jV)u
+H_\alpha(Lu)/h+4T_0u-2i\sqrt h\,s^2T_1u,\\
\sum_j(\partial_jP_\alpha)(\partial_jV)&=2M_1+2c(m),\\
[\mathsf A,W_\alpha]u
&=-2s^2(T_1+T_2)u-32R_\alpha u-2ic(n)u,\\
\mathsf A(aR_\alpha w)
&=6iaP_\alpha w+aR_\alpha\mathsf Aw
-2i\sqrt h\,aS_\alpha w+[\mathsf A,a]R_\alpha w.
\end{aligned}
\tag{9}
$$

In the second line, $s\delta=1/N$ has been used. The Gauss cancellation is contained in the first identity, for the actual physical normalized-Jacobian contraction. Replacing it by an arbitrary covariant tensor contraction would not give this identity.

The force cutoff error is exactly

$$
E_{W,g}=[\mathsf A,W_\alpha](gu)-g[\mathsf A,W_\alpha]u
=-2h\,c(E(\operatorname{Hess}U\,\nabla g)e_\alpha)u,
\qquad \|E_{W,g}\|\le Ch^{3/4}.
\tag{10}
$$

Combining (9) with (4) gives $\mathsf A k_\alpha^0=b_{1,\alpha}+e_{1,\alpha}$, where the full weak remainder is

$$
\begin{aligned}
e_{1,\alpha}={}&-gH_\alpha(Lu)/h^{3/2}
-[\mathsf A,g]H_\alpha^{\rm out}/\sqrt h
-iW_\alpha\mathsf Aw-iE_{W,g}\\
&+iaR_\alpha\mathsf Aw
+2\sqrt h\,aS_\alpha w
+i[\mathsf A,a]R_\alpha w.
\end{aligned}
\tag{11}
$$

The $Lu$ term is moved entirely into this remainder. Homogeneity of the accepted normalized-Jacobian estimate, applied to the original spectral vector $Lu/\varepsilon$, gives
$\|gH_\alpha(Lu)/h^{3/2}\|_{\mathcal H_{\mathsf A}}\le Ch^{5/12}$.
There is no application of a charge to a native Dirichlet spectral projection.

For any fixed physical charge $S_\beta$, put $M_g=[S_\beta,g]$, so $\|M_g\|\le Ch^{1/4}$. The whole commutator in (11) is
$S_\beta M_gH_\alpha^{\rm out}+M_gS_\beta H_\alpha^{\rm out}$.
After division by $\sqrt h$, its first term has form-dual norm $O(h^{1/4})$, and its second has ordinary norm $O(h^{1/8})$, by (5). The $W_\alpha\mathsf A w$ term costs $h^{-1/8}h^{1/4}=h^{1/8}$. The remaining position terms have form-dual norm $O(h^{1/4})$ or better. Equations (7), (5) and (8) consequently give the first line of (1), with the stated bounds on $b_1$ and $e_1$.

## Second native source

The new step retains the ordinary local source of each $T_i$, rather than using only its returned form norm. Define

$$
\begin{gathered}
v_i=\zeta T_i u,\qquad
f_i=T_i(Lu/h)+[\mathsf A,T_i]u,\qquad i=0,1,2,\\
v_C=\zeta C_\alpha u,\qquad
f_C=C_\alpha(Lu/h)+[\mathsf A,C_\alpha]u.
\end{gathered}
\tag{12}
$$

The buffer is one near $g$ and its derivative. Local regularity for the original equation, with the already established outer $H^2$ estimate, defines these expressions as local $L^2$ vectors. The actual coefficient quantization from the preceding theorem gives

$$
\begin{gathered}
\|v_i\|+\|v_i\|_{\mathcal H_{\mathsf A}}\le Ch^{1/4},
\qquad \|g f_i\|\le Ch^{1/4},\\
\|v_C\|\le C,\qquad
\|v_C\|_{\mathcal H_{\mathsf A}}\le Ch^{-1/8},
\qquad \|g f_C\|\le Ch^{-1/4}.
\end{gathered}
\tag{13}
$$

For the first line, the $Lu$ contribution is bounded by $C\varepsilon h^{-3/4}\le Ch^{11/12}$, because $Lu/\varepsilon$ is still in the original spectral subspace. No third ordinary derivative of $u$ is required. Specifically, $[\mathsf A,T_0]$ has differential order at most two, and for $T_L=\sum_jc(L_j)D_j$ the complete identity is

$$
[\mathsf A,T_L]
=-2\sum_{j,l}c(\partial_lL_j)D_lD_j
-h\sum_jc(\Delta L_j)D_j
-2is\sum_jc(\mathcal A L_j)D_j
-\sum_jc(L_j)\partial_jV.
\tag{14}
$$

The two coefficient rows are $L_j=\mathcal A B_j$ and $L_j=\mathcal A_jb e_\alpha$. Their second-order terms are the actual left-quantized quadratic expressions with symbols $\mathcal A(\xi)Db_y(\xi)e_\alpha$ and $\mathcal A(y)b(\xi)e_\alpha$. The preceding quantization proof controls them, including their ordering corrections. Their Laplacian, full Yukawa commutator, force and cubic Gauss terms are all retained in (14). Thus this step reuses a proved finite local equation and does not posit an unproved higher-order induction.

On the original physical form domain, the whole scalar cutoff identity yields

$$
\begin{aligned}
\mathsf A(gT_i u)&=g f_i+M_gS_\beta v_i+S_\beta M_gv_i,\\
\mathsf A(C_\alpha w)&=g f_C+M_gS_\beta v_C+S_\beta M_gv_C.
\end{aligned}
\tag{15}
$$

In these formulas $S_\beta M_gv$ is understood as the continuous map from $L^2$ to the physical form dual, by pairing against $S_\beta$ on test vectors. It is not a claim that $M_gv$ belongs to the charge operator domain. All buffer-derivative terms vanish in the displayed interior identities because the outer buffer is constant near the inner support.

The other term in (7) obeys the exact weak identity

$$
\mathsf A(aP_\alpha w)
=2aK_\alpha w+aP_\alpha\mathsf Aw+[\mathsf A,a]P_\alpha w.
\tag{16}
$$

This gives the following explicit second source and its error:

$$
\boxed{
\begin{aligned}
b_{2,\alpha}={}&\sum_{i=0}^2\lambda_i
\bigl(g f_i+M_gS_\beta v_i\bigr)
+g f_C+M_gS_\beta v_C-12aK_\alpha w,\\
e_{2,\alpha}={}&\sum_{i=0}^2\lambda_i S_\beta M_gv_i
+S_\beta M_gv_C
-6aP_\alpha\mathsf Aw-6[\mathsf A,a]P_\alpha w.
\end{aligned}
}
\tag{17}
$$

Every term of $b_2$ is an actual physical $L^2$ vector. In particular,
$|\lambda_i|\|g f_i\|\le Ch^{-1/4}$,
$|\lambda_i|\|M_gS_\beta v_i\|\le C$,
and $\|M_gS_\beta v_C\|\le Ch^{1/8}$.
The complete multiplication source contributes $O(h^{-1/4})$ and $K_\alpha w$ is bounded. Hence $\|b_2\|\le Ch^{-1/4}$.

Each $S_\beta M_gv_i$ has form-dual norm at most $Ch^{1/2}$; multiplication by $\lambda_i$ leaves a bounded error. The $v_C$ term is $O(h^{1/4})$ in that dual. Uniform form multiplier bounds and the scalar commutator estimate give $O(h^{1/4})$ for the last two terms of $e_2$. This proves its bound in (1).

Equations (11) and (17) keep the two errors distinct. Neither $\mathsf A e_1$ nor a second derivative of the actual $g$ has been assigned a norm. Compact physical approximation, local regularity at fixed rank and these continuous form maps establish (1) in either allowed original realization.

## Spectral consequence

The spectral step only uses two weak equations. Let $A\ge0$, $f,b\in\mathcal H_A$, $c\in L^2$, and $e_1,e_2\in\mathcal H_A'$ satisfy $Af=b+e_1$ and $Ab=c+e_2$. Testing with vectors in a finite spectral interval gives

$$
\langle f,A^2\psi\rangle
=\langle c,\psi\rangle+e_2(\psi)+e_1(A\psi).
\tag{18}
$$

Here $A\psi\in\mathcal H_A$, so the last pairing is defined. This is a spectral-cutoff identity, not an operator-domain assertion about $A^2f$ or a derivative of $e_1$.

Applying the bounded spectral inverses on $(R,\infty)$, first on finite bands and then by monotone convergence, gives

$$
\|\mathbf1_{(R,\infty)}(A)f\|^2
\le \frac{C\|c\|^2}{R^4}
+\frac{C\|e_2\|_{\mathcal H_A'}^2}{R^3}
+\frac{C\|e_1\|_{\mathcal H_A'}^2}{R},\qquad R\ge1.
\tag{19}
$$

For example, the middle spectral multiplier has squared norm at most
$\sup_{\lambda>R}(1+\lambda)/\lambda^4\le2R^{-3}$; the last has squared norm at most $2R^{-1}$. Applying (19) to (1), and then using the ordinary difference between $k$ and $k^0$, gives

$$
\|\mathbf1_{(R,\infty)}(\mathsf A)k_\alpha\|^2
\le Ch^{-1/2}R^{-4}+CR^{-3}+Ch^{1/4}R^{-1}+Ch^{3/2}.
\tag{20}
$$

Taking $R=Th^{-1/8}$ proves (2).

For the fourth moment, put $\Lambda=Th^{-1/8}$. Equation (18), now on $[0,\Lambda]$, gives

$$
\begin{aligned}
\|\mathsf D_h^2\mathbf1_{[0,T]}(\mathsf D_h)k_\alpha^0\|
&\le h^{1/4}\|b_{2,\alpha}\|
+h^{1/4}\sqrt{1+\Lambda}\|e_{2,\alpha}\|_{\mathcal H_{\mathsf A}'}\\
&\quad+h^{1/4}\Lambda\sqrt{1+\Lambda}
\|e_{1,\alpha}\|_{\mathcal H_{\mathsf A}'}\\
&\le C+C(1+T)^{3/2}h^{3/16}.
\end{aligned}
\tag{21}
$$

The actual replacement $k^0\mapsto k$ adds at most $CT^2h^{3/4}$. For each fixed $T$, the error tends to zero. Applying this to bounded continuous truncations of $\lambda^4$ and then increasing $T$ proves the bounded fourth moment of every weak limit. It does not assert that the actual raw vector belongs to $D(\mathsf A^2)$.

The preceding scale concentrates at zero: for each fixed $\epsilon>0$,

$$
\|\mathbf1_{(\epsilon,\infty)}(h^{1/6}\mathsf A)k_\alpha\|^2
\le C\epsilon^{-4}h^{1/6}
+C\epsilon^{-3}h^{1/2}
+C\epsilon^{-1}h^{5/12}+Ch^{3/2}\longrightarrow0.
\tag{22}
$$

On $\ell\to0$, the already established escape from every fixed finite $\mathsf A$ band remains compatible with (2). The new limiting measure can have an atom at zero, corresponding to escape slower than $h^{-1/8}$.

## Finite-frame vacuum connection

This section additionally assumes the accepted negative endpoint, equivalently the common $\ell\to0$ branch on a fixed positive-potential patch. Put $\nu_o=\sqrt{2U}$ and define the active columns and annihilators by

$$
\begin{gathered}
U_i=E(y)e_i/x,\quad V_i=B_i^{\rm pot}/\nu_o,\quad
B_i^{\rm pot}=sb e_i,\quad H_F=I+iU^{\mathsf T}V\ge cI,\\
a_i=c(U_i)-ic(V_i),\quad
\beta_i=\tfrac12(H_F^{-1/2}a)_i=c(z_i),\qquad
\{\beta_i,\beta_j^*\}=\delta_{ij},\\
P_0=\prod_{i=1}^{16}(1-\beta_i^*\beta_i),\quad
\pi_{\rm in}=\text{orthogonal projection onto the inactive one-particle space}.
\end{gathered}
\tag{23}
$$

All definitions are localized inside a buffered patch where the displayed lower bound holds. The accepted actual vacuum representative $t_0=P_0\varphi w$ satisfies
$\|w-t_0\|_{\mathcal H_{\mathsf A}}=o(1)$ and
$\|k_\alpha-P_0\zeta k_\alpha\|=o(1)$.
The finite normalized frames obey $\|Dz_i\|_{\rm op}\le C$ and $\|DB_\alpha^{\rm pot}\|_{\rm op}\le C$. No rate is assumed for these two vanishing errors.

Let $C_{\alpha j}=c(DB_\alpha^{\rm pot}[e_j])$ and
$v_{i\alpha,j}^*=\{C_{\alpha j},\beta_i^*\}$.
The complete coordinate vector $v_{i\alpha}^*$ has bounded Euclidean norm. Since $C_{\alpha j}$ is Clifford linear, only the one-occupation part of $\partial_jP_0P_0$ can return to the vacuum. The exact CAR identities give

$$
\begin{aligned}
P_0C_{\alpha j}(\partial_jP_0)P_0
&=\sum_i v_{i\alpha,j}^*P_0\beta_i(\partial_jP_0)P_0\\
&=-\sum_i v_{i\alpha,j}^*P_0(\partial_j\beta_i)P_0,\\
\Gamma_\alpha:=-h\sum_jP_0C_{\alpha j}(\partial_jP_0)P_0
&=h\sum_i c(\pi_{\rm in}Dz_i[v_{i\alpha}^*])P_0,
\qquad \|\Gamma_\alpha\|\le Ch.
\end{aligned}
\tag{24}
$$

The final estimate uses sixteen actual directional derivatives. It does not multiply two full Hilbert–Schmidt coordinate columns. The same calculation with $C_{\alpha j}$ replaced by the constant charge row gives an $O(h)$ bound for the corresponding projected charge connection. This is a new finite-frame contraction estimate; the full connection was retained before this calculation.

Write $\nabla_j^{\rm vac}=P_0\partial_j$ on vacuum sections. Since $R_\alpha$ is active, its vacuum-to-vacuum block vanishes. The full raw operator $K_\alpha^\perp=K_\alpha+iaR_\alpha$ therefore has the exact projected expression

$$
\begin{aligned}
P_0K_\alpha^\perp t_0
={}&-h\sum_j c(\pi_{\rm in}DB_\alpha^{\rm pot}[e_j])
\nabla_j^{\rm vac}t_0
-i c(\pi_{\rm in}E(\nabla U)e_\alpha)t_0
+\Gamma_\alpha t_0,\\
k_\alpha
={}&-h\sum_j c(\pi_{\rm in}DB_\alpha^{\rm pot}[e_j])
\nabla_j^{\rm vac}t_0
-i c(\pi_{\rm in}E(\nabla U)e_\alpha)t_0+o_{L^2}(1).
\end{aligned}
\tag{25}
$$

The second line uses the actual vacuum approximation, the uniform local map $K_\alpha^\perp:\mathcal H_{\mathsf A}\to L^2$, and (24). Both the inactive derivative and the full projected force remain. Squaring the compressed charge introduces further even connection and curvature contractions; (24) does not bound those by $O(h)$. Nor does it remove the physical Gauss contribution from the derivative row.

## Vacuum constraint on the next source

The specified source from (17) defines an actual bounded physical vector

$$
\rho_{h,\alpha}=h^{1/4}b_{2,\alpha},\qquad \|\rho_{h,\alpha}\|\le C.
\tag{26}
$$

Keeping the vector $b_2$ in (21), instead of estimating it, proves the stronger band identity

$$
\boxed{
\left\|\mathbf1_{[0,T]}(\mathsf D_h)
\bigl(\mathsf D_h^2 k_\alpha-\rho_{h,\alpha}\bigr)\right\|
\le C(1+T)^{3/2}h^{3/16}+CT^2h^{3/4}.
}
\tag{27}
$$

The expression $\mathsf D_h^2k_\alpha$ here is only the bounded spectral truncation. Thus, for every continuous compactly supported real $F$ on $[0,\infty)$,

$$
\langle\rho_{h,\alpha},F(\mathsf D_h)\rho_{h,\alpha}\rangle
-\langle k_\alpha,\mathsf D_h^4F(\mathsf D_h)k_\alpha\rangle
\longrightarrow0.
\tag{28}
$$

This identifies the local spectral measure of a complete actual source, including its ordinary cutoff terms, with the fourth-moment measure of the raw response.

To record its vacuum content without introducing a new Hamiltonian, take the accepted buffered multiplier $\mathcal P=\zeta P_0$ that agrees with $P_0$ on the actual support. Its scaled form commutator obeys

$$
\|[\mathsf D_h,\mathcal P]\|_{\mathcal H_{\mathsf D_h}\to
\mathcal H_{\mathsf D_h}'}\le Ch^{3/32},\qquad
\|(1-\mathcal P)k_\alpha\|=o(1).
\tag{29}
$$

The resolvent identity consequently gives
$\|[(1+\mathsf D_h)^{-1},\mathcal P]\|\le Ch^{3/32}$.
Polynomial approximation in the resolvent proves
$\|[F(\mathsf D_h),\mathcal P]\|\to0$ for each continuous $F$ vanishing at infinity. Combining this with (27), using $\lambda^2F(\lambda)$ on its compact support, yields

$$
\boxed{
\|(1-\mathcal P)F(\mathsf D_h)\rho_{h,\alpha}\|\longrightarrow0,
\qquad F\in C_c([0,\infty)).
}
\tag{30}
$$

Thus the explicit third-source bands must satisfy the same active vacuum constraint as the actual raw defect. The conclusion is conditional only in this vacuum statement; (1)–(22) hold without the negative endpoint hypothesis.

The unresolved part is the inactive amplitude in (25), or an estimate that makes the corresponding source bands in (30) small. The available bounds do not supply it. In particular, neither the $O(h)$ raw connection nor the fourth-moment bound is a proof of fixed-energy tightness or of a vanishing mean angular response.

## Sixty-seventh-batch continuation

The [sixty-seventh-batch vacuum compatibility calculation](core-diffuse-vacuum-compatibility.md) proves physical-scale force tightness and a continuous full source on the form dual, allowing the actual vacuum replacement and five nonvacuum compatibility equations. Its zero-occupation component and fixed-scale raw Jacobian tail remain unresolved.
