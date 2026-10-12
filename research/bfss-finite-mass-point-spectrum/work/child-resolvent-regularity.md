# Child resolvent regularity

## Result

The actual physical $SU(2)$ reduced resolvent has a continuous first energy derivative between sufficiently weighted spaces, including through its removed positive point energies. The proof uses the additional Hamiltonian-complement power from [Eigenstate fast source](eigenstate-fast-source.md), extended below to forced charge solutions. It then differentiates the resolvent through a bilinear identity; it never differentiates the comparison source.

The later [Child zero resolvent](child-zero-resolvent.md) extends the reduced charge resolvent to a common $C^1$ value at zero after also removing the stipulated ground state. Its Hamiltonian consequence is a uniformly bounded, norm-continuous threshold resolvent for $3/2<\sigma<2$, together with a sharper critical-weight inverse at zero itself. It does not assert a first Hamiltonian-energy derivative at zero; the $C^1$ Hamiltonian statement below remains a positive-energy statement.

Write $H=H_2=Q^2$ for one canonical physical self-adjoint supercharge. Put $L^2_a=\{u:\langle r\rangle^au\in L^2\}$, with the physical radius and measure. Fix compact intervals $I\Subset\operatorname{int}I_*\Subset(0,\infty)$. Let $P_*$ contain all actual Hamiltonian point eigenspaces with energy in $I_*$ and let $P_c=1-P_{\mathrm{pp}}$. The finite rank and Schwartz regularity of $P_*$, and reduced limiting absorption, are established in [Child continuum propagation](child-continuum-propagation.md).

For every $\sigma>3/2$ the following boundary maps are $C^1$ in operator norm on $I$:

$$
\boxed{
\lambda\longmapsto(H-\lambda\mp i0)^{-1}(1-P_*),\qquad
\lambda\longmapsto(H-\lambda\mp i0)^{-1}P_c,
\quad L^2_\sigma\longrightarrow L^2_{-\sigma}.
}
\tag{1}
$$

The functions and their first derivatives are uniformly bounded on $I$. In particular, for any bounded physical scalar cutoff $\chi$ of compact support,

$$
\boxed{
\|\chi[R_c(\lambda\pm i0)-R_c(\mu\pm i0)]\chi\|
\le C_{I,\chi}|\lambda-\mu|,
\qquad R_c(z)=(H-z)^{-1}P_c.
}
\tag{2}
$$

The same statement holds with two different bounded compact cutoffs. A tensor factor on which the child operator acts trivially changes none of the constants. No derivative of the physical forcing is required. The statements are for fixed rank two and positive energy intervals; they do not give uniform constants at zero, uniform rank bounds, or a global higher-rank continuum estimate. Written 2026-10-12, seventeenth batch.

## Forced physical equation

Fix a compact charge interval $K\Subset\mathbb R\setminus\{0\}$ whose squared energies lie inside $I_*$. Enlarge the fixed frame radius so that its complement gaps dominate all $|z|^2$ under consideration. First take $\operatorname{Im}z\ne0$ and an actual solution

$$
(Q-z)u=g,\qquad u\in D(Q).
\tag{3}
$$

For every physical form test $\phi\in D(Q)$, the exact weak Hamiltonian equation is

$$
q_H(\phi,u)-z^2\langle\phi,u\rangle
=\langle Q\phi,g\rangle+z\langle\phi,g\rangle.
\tag{4}
$$

Thus $(H-z^2)u=(Q+z)g$ is a form-dual identity. It asserts neither $g\in D(Q)$ nor $u\in D(H)$.

For a real smooth scalar weight $w$, the corresponding localized identity is

$$
\boxed{
(H-z^2)(wu)
=(Q+z)(wg)-[Q,w]g+[H,w]u.
}
\tag{5}
$$

The last commutator is used in divergence form:

$$
[H,w]u=f_0+\operatorname{div}_X F_1,
\qquad f_0=-\tfrac12\nabla_Xw\cdot\nabla_Xu,
\qquad F_1=-\tfrac12u\nabla_Xw.
\tag{6}
$$

The gradient is the full physical ambient gradient, transported exactly when working on a slice. In particular, no second derivative of a merely Lipschitz frame cutoff and no derivative of $g$ enters (4)--(6).

Choose once and for all

$$
\tfrac12<s<\tfrac34,\qquad
U_s=\|\langle r\rangle^{-s}u\|,
F_s=\|\langle r\rangle^{1-s}g\|,
M_s=U_s+F_s.
\tag{7}
$$

All bounds in the next section are uniform for $z$ in the fixed bounded charge neighborhood. Applying the charge product rule to $\langle r\rangle^{-s}u$ shows that this weighted vector has charge graph norm at most $CM_s$. Applying it once more with the additional factor $\langle r\rangle^{-1/2}$, and using the physical Yukawa lower bound $F\ge-Cr$, gives

$$
\int\langle r\rangle^{-2s-1}
\bigl(|\nabla_Xu|^2+V|u|^2\bigr)
\le CM_s^2.
\tag{8}
$$

These are estimates on the actual forced vector, not a presumed weighted regularity of an arbitrary radiation ansatz. Bounded radial truncations and charge graph approximation justify the product rules. The established radial locality of the frame also gives, for every actual extracted exterior coefficient $\eta$,

$$
\|B^{-s}\eta\|+\|B^{-s}\nabla_b\eta\|\le CM_s.
\tag{9}
$$

Here $B=|b|$ is the slow radius on an exterior component, bounded away from zero by the frame radius. At rank two the slow charge is the free Dirac operator and the common-band diagonal correction is exactly zero. The charge form therefore controls the full slow gradient in (9).

## Forced complement gain

The proof of the additional power must also include the discarded fast tail. In the root notation of [Eigenstate fast source](eigenstate-fast-source.md), use scalar multipliers

$$
m_{j,T}=\langle r\rangle^{-s}r_T^{1/2}a_j\vartheta(t_j),
\qquad r_T\uparrow r.
\tag{10}
$$

Test (4) by $m_{j,T}^2u$ and take real parts. The source is estimated by the charge product rule

$$
Q(m_{j,T}^2u)
=m_{j,T}Q(m_{j,T}u)+[Q,m_{j,T}]m_{j,T}u.
\tag{11}
$$

On this tail the physical potential obeys $V\ge cr^2$. It absorbs the bounded spectral parameter and the linear Yukawa loss, and controls both the physical gradient and $r m_{j,T}u$. The factors $m_{j,T}g$ in (11) are bounded by $F_s$. The root and radial derivative terms are bounded by $U_s$. The remaining fast derivative term is bounded by (8), since it is supported where $V\ge cr^2$. Cauchy--Schwarz and absorption therefore give, uniformly in $T$ and summed over the actual root labels,

$$
\sum_j\left[
\int r^{3-2s}a_j^2\mathbf1_{\{t_j\ge1/2\}}|u|^2
+\int r^{1-2s}a_j^2\mathbf1_{\operatorname{supp}d\zeta_j}
|\nabla_Xu|^2\right]\le CM_s^2.
\tag{12}
$$

Fatou gives the first term; subtraction of the controlled multiplier derivatives gives the second. The same proof covers slightly enlarged fixed fast shells. This controls the full removed tail, including the source created by its gate.

Now use the compact fast line $J_h$, projection $P_h=J_hJ_h^*$, and complement $Q_h=1-P_h$ from the cited note. Its exact restricted Hamiltonian form satisfies

$$
c[v]=q_H[v]\ge c_0\|B^{1/2}v\|^2,
\qquad
\|\nabla_Xv\|^2+\langle v,Vv\rangle\le Cc[v],
\quad Q_hv=v.
\tag{13}
$$

This is the full Hamiltonian complement on the fixed fast tube. The projection preserves the Friedrichs form domain; a Dirichlet self-adjoint charge is not being introduced.

For a localized forced vector write $u_j=J_h\eta_j+v_j$. Its Hamiltonian forcing consists of the localized version of $(Q+z)g$ and the exact commutators (6). The latter satisfy

$$
\sum_j\left(
\|B^{1/2-s}f_{0,j}\|^2+
\|B^{1-s}F_{1,j}\|^2\right)\le CM_s^2.
\tag{14}
$$

For root, radial, and band derivatives this follows from (8) and their $O(B^{-1})$ derivative budget. For the fixed fast gate it follows from (12). Scalar localization of $(Q+z)g$ also produces $-[Q,a]g$ as in (5); its coefficients are bounded on the fixed tube and its required weighted norm is bounded by $F_s$. Thus it is included in (14).

Use bounded increasing truncations of $m(B)=B^{1-s}$ in the complement test $m^2v$. Put $X=q_H[mv]^{1/2}$. Their derivatives obey $|dm|\le CB^{-s}$. Scalar IMS, the gap (13), and the bounded real part of $z^2$ give the left side $X^2-C\|B^{-s}v\|^2$, with the energy term absorbed by the chosen exterior radius. The direct forcing from (4) obeys

$$
\begin{aligned}
|\langle Q(m^2v),g_j\rangle|
&\le C\|B^{1-s}g_j\|X,\\
|z\langle m^2v,g_j\rangle|
&\le C\|B^{1/2-s}g_j\|X.
\end{aligned}
\tag{15}
$$

Indeed $Q(m^2v)=mQ(mv)+[Q,m]mv$, and the gap handles the second term. The divergence source is bounded by the square root of (14) times $X$. This is the place where the weak source requires a weighted norm of $g$, rather than $Qg$.

For completeness the mixed retained-complement terms close with the same weight. Define the complete column $\mathfrak B_{h,\alpha}=Q_hD_\alpha J_h$ and diagonal $A_{h,\alpha}=J_h^*D_\alpha J_h$. At rank two the curvature column is zero, and the actual column estimate reads

$$
\|B^{1-s}\mathfrak B_{h,\alpha}\eta\|_{\rm rms}
\le C\left(\|B^{-s}\eta\|
+\|B^{-s-1/2}\nabla_b\eta\|\right)\le CM_s.
\tag{16}
$$

The diagonal term has $\|B^{-s}A_{h,\alpha}\eta\|_{\rm rms}\le CM_s$. The complete normal row is bounded by $B^{-1}v+B^{-3/2}\nabla_bv$, with compact-line tails of arbitrarily higher order. Consequently

$$
\|B^sJ_h^*D_\alpha(m^2v)\|_{\rm rms}
\le CR^{-1/2}X.
\tag{17}
$$

For its zeroth-order part, $B^sB^{-1}m^2v=mv$, handled by the gap. For its derivative part, $B^{s-3/2}m\nabla_b(mv)=B^{-1/2}\nabla_b(mv)$. Derivatives of $m$ have smaller powers. The second mixed term is handled by
$Q_hD_\alpha(m^2v)=mQ_hD_\alpha(mv)+Q_h[D_\alpha,m]mv$ and (16). Averaging the exact charge-form decomposition over the sixteen charges is legitimate even though (3) uses one chosen charge: each physical charge has square $H$ and the Hamiltonian form is their common form.

The resulting inequality $X^2\le CM_sX+CM_s^2$ is uniform in the truncation. Closedness, the complement gap, and (13) yield

$$
\boxed{
\sum_j\left(
\|B^{3/2-s}v_j\|^2+
\|B^{1-s}\nabla_bv_j\|^2\right)\le CM_s^2.
}
\tag{18}
$$

The rank-two band has no bad transition: its commuting fast ground line is the exact common kernel. Transfer from the compact line to the original Gaussian line uses its arbitrarily decaying tail columns and (9). Combining (12) and (18), and retaining the exact frame contraction and core, proves

$$
\|\langle r\rangle^{3/2-s}d[u]\|
+\|\langle r\rangle^{3/2-s}(u-F^*Fu)\|
\le CM_s.
\tag{19}
$$

Here $d[u]$ is the full discarded frame vector. All core terms have compact physical support. The complete corrected coefficient source has weight $5/2-s$: the normal row uses the first term of (18), its derivative row uses the second, and the geometric connection uses (19) multiplied by its exact $O(r^{-1})$ bound. Original radial and angular frame derivatives are canceled by the exact symmetric connection, as in the eigenstate source calculation. No source term is discarded in this passage.

## Actual free comparison gain

Use exactly the maps of the continuum note,

$$
T=I^*F_f,\qquad J=T^*,\qquad
E=DT-TQ,\qquad W=1-JT.
\tag{20}
$$

Neither $J$ nor the full frame synthesis is assumed to be isometric. The existing explicit overlap kernels in [Rank-two channel propagation](forest-channel-propagation.md) have Gram amplitude error $O(B^{-3/2})$, connection amplitude error $O(B^{-5/2})$, and mean coordinate translation $O(B^{-2})$. Their proofs, with radial weights inserted using their exact radial locality, give

$$
\begin{aligned}
\|B^{3/2-s}(G_{ff}-II^*)\eta\|
&\le C\bigl(\|B^{-s}\eta\|
+\|B^{-s-1/2}\nabla_b\eta\|\bigr),\\
\|B^{5/2-s}(K_{ff}-C_I)\eta\|
&\le C\bigl(\|B^{-s}\eta\|
+\|B^{-s-1/2}\nabla_b\eta\|\bigr).
\end{aligned}
\tag{21}
$$

For example, the translated Gram input is estimated by its actual $B^{-2}$ displacement, so multiplication by $B^{3/2-s}$ leaves $B^{-s-1/2}\nabla_b\eta$. The connection carries the extra factor $B^{-1}$. No improved cancellation beyond the already established kernels is needed.

The exact compatible-range and reconstruction identities, (19), and (21) now prove the forced-solution improvement

$$
\boxed{
\|\langle b\rangle^{5/2-s}Eu\|
+\|\langle r\rangle^{3/2-s}Wu\|
+\|Tu\|_{H^1_{-s}}
\le C_s\left(
\|u\|_{-s}+\|g\|_{1-s}\right).
}
\tag{22}
$$

This is an estimate for actual solutions of (3). The original all-form comparison has fewer powers, and is not being replaced by (22) on arbitrary vectors. At rank two the exact commuting diagonal is zero; there is no unestimated $B^{-1}$ diagonal term hidden on the right of the free equation.

We also need the actual synthesis Gram error

$$
\mathcal G=J^*J-1=I^*(G_{ff}-II^*)I.
\tag{23}
$$

Its annular bound follows from the same kernel calculation:

$$
\|\mathbf1_{A_L}\mathcal Gv\|
\le C\left(L^{-3/2}\|v\|_{\widetilde A_L}
+L^{-2}\|\nabla v\|_{\widetilde A_L}\right),
\quad L\gg R.
\tag{24}
$$

The bounded core portion is retained. Derivatives of $I$ have size $O(B^{-1})$ and are absorbed in the first term. Since $2s<3/2$, dyadic summation gives

$$
\boxed{\quad
\mathcal G:H^1_{-s}\longrightarrow L^2_s
\quad\text{bounded}.\quad}
\tag{25}
$$

## Free derivative lemma

Let $R_0(z)=(D-z)^{-1}$ be the free massless center charge resolvent on the constant-Weyl reducing subspace. For every $t>3/2$ and compact $K\Subset\mathbb R\setminus\{0\}$,

$$
\boxed{
\sup_{\operatorname{Re}z\in K,\ 0<|\operatorname{Im}z|\le\epsilon_0}
\|R_0'(z)\|_{L^2_t\to L^2_{-t}}<\infty,
\qquad R_0'(z)=R_0(z)^2.
}
\tag{26}
$$

The derivative has operator-norm continuous boundary values from either side. Here is a direct proof, so no differentiated limiting-absorption theorem for an interacting Dirac operator is being imported.

In Fourier space the free symbol has eigenvalues $\pm|p|/\sqrt2$ and smooth angular spectral projections. Localize to compact annuli containing the relevant nonzero energy shells. In the normal spectral coordinate $x=\pm|p|/\sqrt2$, physical inputs in $L^2_t$ become $H^t(\mathbb R_x;\mathcal Y)$ functions, where $\mathcal Y$ is the angular $L^2(S^8)$ spin space; smooth shell cutoffs and the radial Jacobian preserve this bound. For two inputs their scalar bilinear density $b(x)$ is compactly supported and satisfies

$$
\|b\|_{C^{1,\alpha}}
\le C\|f\|_t\|g\|_t,
\qquad 0<\alpha<\min(1,t-3/2),
\tag{27}
$$

by the Hilbert-valued one-dimensional Sobolev embedding. The singular derivative pairing is

$$
\int\frac{b(x)}{(x-z)^2}\,dx
=\int\frac{b'(x)}{x-z}\,dx.
\tag{28}
$$

The latter Cauchy transform has uniformly continuous same-side boundary values for bounded compactly supported $C^\alpha$ functions. Subtracting $b'(\operatorname{Re}z)$ near the pole gives an integrable $|x-\operatorname{Re}z|^{\alpha-1}$ bound; the constant part is evaluated explicitly. This also gives operator-norm boundary continuity in (26). Away from the localized shells the squared multiplier is uniformly bounded and analytic on $L^2$. The constant-Weyl restriction preserves all these bounds.

The undifferentiated free limiting-absorption input is the one already used in the continuum note, from Sections 3 and 5 of Erdoğan--Goldberg--Green, [Limiting absorption principle and Strichartz estimates for Dirac operators in two and higher dimensions](https://arxiv.org/html/1706.05257). Equations (27)--(28) supply the additional derivative assertion used here.

## Reduced resolvent derivative

Set $\Pi=1-P_*$. For $f\in L^2_\sigma$ and $\sigma>3/2$, write

$$
u_z^f=(Q-z)^{-1}\Pi f,\quad
v_z^f=Tu_z^f,\quad
w_z^f=Wu_z^f,\quad
h_z^f=T\Pi f+Eu_z^f.
\tag{29}
$$

Since $P_*$ has a finite Schwartz basis, it is bounded between every pair of polynomially weighted spaces. In particular, the actual source $g=\Pi f$ has all the weighted norms needed below, bounded by $C\|f\|_\sigma$. This explicitly includes the finite point subtraction forcing; $\Pi f$ is not presumed to have the compact support of $f$.

The previous reduced limiting-absorption theorem gives $\|u_z^f\|_{-s}\le C\|f\|_\sigma$. Apply (22). With

$$
t_0=\min(\sigma,5/2-s)>3/2,
\qquad a=3/2-s>s,
\tag{30}
$$

we obtain uniformly

$$
\|u_z^f\|_{-s}+\|v_z^f\|_{H^1_{-s}}
+\|h_z^f\|_{t_0}+\|w_z^f\|_a
\le C\|f\|_\sigma.
\tag{31}
$$

The exact comparison and reconstruction are

$$
v_z^f=R_0(z)h_z^f,\qquad u_z^f=Jv_z^f+w_z^f.
\tag{32}
$$

For nonreal $z$ these are ordinary $L^2$ equalities, so the following derivative identity is initially an ordinary Hilbert-space identity. Inner products are antilinear in the first argument. Projection commutation and $\Pi^2=\Pi$ give

$$
\begin{aligned}
\langle f,\partial_z[(Q-z)^{-1}\Pi]g\rangle
={}&\langle u_{\bar z}^f,u_z^g\rangle\\
={}&\langle h_{\bar z}^f,R_0'(z)h_z^g\rangle
+\langle v_{\bar z}^f,\mathcal Gv_z^g\rangle\\
&+\langle u_{\bar z}^f,w_z^g\rangle
+\langle w_{\bar z}^f,Jv_z^g\rangle.
\end{aligned}
\tag{33}
$$

The first term uses $R_0(\bar z)^*=R_0(z)$. The second is the actual Gram correction, and the last two are the exact reconstruction errors. In particular, (33) does not replace $J^*J$ by one.

Every term is uniformly bounded by $C\|f\|_\sigma\|g\|_\sigma$. For the free term use (26) with $t=t_0>3/2$. For the Gram term use (25). For the reconstruction terms use $a>s$ and the weighted boundedness of $J$. Consequently

$$
\boxed{
\sup_z\|\partial_z[(Q-z)^{-1}\Pi]\|_{L^2_\sigma\to L^2_{-\sigma}}
\le C_{K,\sigma}.
}
\tag{34}
$$

Integrating along line segments in either closed half-neighborhood, first off the real axis and then using the already established boundary continuity, proves local operator-norm Lipschitz continuity. This already supplies an exponent greater than one half without differentiating $h_z$ or $w_z$.

We can also pass to a continuous derivative. The previous norm limiting-absorption theorem gives $u_z$ continuously as an operator $L^2_\sigma\to L^2_{-s}$. Equation (3) and local charge ellipticity give local charge graph continuity. The radial-local comparison then gives $v_z$ continuously in $H^1_{-s}$ and $h_z,w_z$ continuously on each compact set. Combining these local convergences with (31) proves

$$
h_z\text{ continuous into }L^2_t\quad(3/2<t<t_0),
\qquad
w_z\text{ continuous into }L^2_{a'}\quad(s<a'<a),
\tag{35}
$$

in operator norm on the source space. For example, the tail above radius $L$ is at most $CL^{t-t_0}$ for $h_z$, uniformly in the source unit ball. Inside the ball use local graph continuity. The same argument applies to $w_z$. Each term of (33) therefore converges continuously in bilinear operator norm, using (26), (25), and (35). Integration of this continuous boundary derivative establishes a $C^1$ boundary map for the reduced charge resolvent. No Hölder modulus for its first derivative is asserted here.

## Hamiltonian and continuous projection

Choose the branch of $\sqrt z$ near a positive energy interval. The exact factorization is

$$
(H-z)^{-1}\Pi
=\frac1{2\sqrt z}
\left[(Q-\sqrt z)^{-1}\Pi-(Q+\sqrt z)^{-1}\Pi\right].
\tag{36}
$$

Both charge intervals stay away from zero and their point eigenspaces are included in $P_*$. The charge conclusion and the chain rule prove the first map in (1).

For the global continuous projection write $P_{\mathrm{out}}=P_{\mathrm{pp}}-P_*$. Then

$$
(H-z)^{-1}P_c
=(H-z)^{-1}\Pi-(H-z)^{-1}P_{\mathrm{out}}.
\tag{37}
$$

The second term is analytic across the entire interval $I$ as an $L^2$ operator, with uniformly bounded derivatives because the buffered point spectrum is at a positive distance. The embeddings $L^2_\sigma\subset L^2\subset L^2_{-\sigma}$ preserve these derivative bounds. Thus no global weighted boundedness of $P_c$ or $P_{\mathrm{pp}}$ is being assumed. This proves the second map in (1), including through positive point energies.

If $0\le\chi_L\le1$ is supported in $r\le cL$, $L\ge1$, multiplication gives $\|\chi_L\|_{L^2\to L^2_\sigma}\le C L^\sigma$. Hence for every $\delta>0$,

$$
\boxed{
\sup_{\lambda\in I}
\|\chi_L\partial_\lambda R_c(\lambda\pm i0)\chi_L\|
\le C_{I,\delta}L^{3+2\delta}.
}
\tag{38}
$$

This explicit upper bound is sufficient for fixed child cutoffs; it is not asserted to be optimal. The earlier undifferentiated $O(L)$ localized estimate remains available. Constants depend on the fixed buffer and the weighted seminorms of its finite point eigenspaces.

## Spectator multiplier consequence

Let $k$ be spectator momentum and choose a smooth compact momentum cutoff whose support satisfies $\lambda(k)=\varepsilon-|k|^2/2\in\operatorname{int}I$. For a fixed child cutoff define

$$
M_\pm(k)=\vartheta(k)\chi_LR_c(\lambda(k)\pm i0)\chi_L.
\tag{39}
$$

Equations (1) and (38) make $M_\pm$ a bounded, globally Lipschitz operator-valued multiplier after extension by zero using the cutoff. In particular it acts boundedly on the Hilbert-valued spectator space $H^{1/2}_k$:

$$
\|M_\pm f\|_{H^{1/2}_k}
\le C\bigl(\|M_\pm\|_\infty+
\sqrt{\|M_\pm\|_\infty\operatorname{Lip}(M_\pm)}\bigr)
\|f\|_{H^{1/2}_k}.
\tag{40}
$$

To check it directly, split the Gagliardo difference of $M(k)f(k)$ into $M(k)(f(k)-f(k'))$ and $(M(k)-M(k'))f(k')$. For the second term use $\|M(k)-M(k')\|\le\min(2\|M\|_\infty,\operatorname{Lip}(M)|k-k'|)$ and integrate the radial kernel. This also works after adjoining any ancillary Hilbert factor.

Under spectator Fourier transform, (40) supplies the corresponding half power of the center-position weight. It does not remove the fixed child localization, the positive-energy momentum window, or the constants associated with the actual finite point subtraction. Those are separate issues in a higher-rank channel equation.
