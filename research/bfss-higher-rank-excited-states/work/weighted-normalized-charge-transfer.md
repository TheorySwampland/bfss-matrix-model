# Weighted normalized-charge transfer

Date: 2026-10-12. Status: an operator derivation for the actual free-center plus internal BFSS channel, conditional only on the stated weighted covariant charge defect. It uses one exact positive source energy and its finite Clifford orbit; no estimate on a whole source spectral band is assumed. The derivation is not independently reviewed.

## Result

Let $H\psi=E\psi$, $E>0$, and let $L_R$ be covariant channel extraction maps on dyadic annuli of radius $R\ge1$. Suppose the [weighted covariant charge defect](weighted-covariant-charge-defect.md) gives

\[
\sum_R R^2\|F_{\alpha,R}\zeta\|^2<\infty,
\qquad
F_{\alpha,R}=S_\alpha L_R-L_RQ_\alpha,
\tag{1}
\]

for every charge index and every vector $\zeta$ in the finite Clifford orbit of $\psi$. Suppose also that the defects are supported where the physical slow radius is at most $CR$, as holds for a local extraction with the annular cutoff included. Then normalized-charge transfer, finite Clifford words, and the exact superspin/color-conjugation projection all have errors $e_R$ satisfying both

\[
\boxed{
\sum_R R^2\|e_R\|^2<\infty,
\qquad
\sum_R\|\rho e_R\|^2<\infty,
\quad
\rho=\sqrt{1+|B|^2+|y|^2}.
}
\tag{2}
\]

Here $B$ is the internal block coordinate and $y$ is the relative center in orthonormal trace coordinates. The first estimate concerns the spectator annulus label. The second concerns the actual position after the nonlocal target projection and is proved separately below. In particular, the reassembled dyadic error has finite first spatial moment. No moment of the extracted state $L\psi$ is assumed.

The actual target is the $2+1$ channel, whose charges obey

\[
S_\alpha^2=K=h_2-\frac12\Delta_y,
\qquad y\in\mathbb R^9.
\]

The same proof applies to a free center of dimension $d>2$ and a nonnegative physical internal BFSS Hamiltonian. The existing [normalized-charge transfer](normalized-charge-transfer.md) supplies the unweighted Sylvester framework; the additional physical-weight step here uses the free center and the bounded commutator of an internal charge with a gauge-invariant Lipschitz multiplier.

## Finite source orbit

Put $m=\sqrt E$ and $c_\alpha=Q_\alpha H^{-1/2}$ on the positive source space. On the $E$ eigenspace,

\[
Q_\alpha=mc_\alpha,
\qquad \{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}.
\]

Let

\[
\mathcal V=\operatorname{span}\{c_I\psi:I\subset\{1,\ldots,16\}\}.
\]

This finite-dimensional space is invariant under every $c_\alpha$ and remains in the same exact eigenspace. The hypotheses needed are $L_R\zeta\in D(S_\alpha)$, square summability of $L_R\zeta$, and (1) on this space. It suffices to establish them on its finite spanning set. No ordinary-rotation orbit or full spectral band has to be added to the defect hypothesis.

In the direct sum over $R$, multiplication by the spectator label $R$ commutes with every target operator and symmetry used below. It is not the target position operator.

## Sylvester identity

Write $s_\alpha=\operatorname{sgn}(S_\alpha)$, with sign zero on the kernel, and define

\[
Y_{\alpha,R}=s_\alpha L_R-L_Rc_\alpha.
\]

The source energy is exactly $E$, so the Sylvester identity simplifies to

\[
(|S_\alpha|+m)Y_{\alpha,R}\zeta
=F_{\alpha,R}\zeta
-s_\alpha F_{\alpha,R}c_\alpha\zeta.
\tag{3}
\]

Consequently,

\[
\left(\sum_R R^2\|Y_{\alpha,R}\zeta\|^2\right)^{1/2}
\le\frac1m\left[
\left(\sum_R R^2\|F_{\alpha,R}\zeta\|^2\right)^{1/2}
+\left(\sum_R R^2\|F_{\alpha,R}c_\alpha\zeta\|^2\right)^{1/2}
\right].
\tag{4}
\]

This needs no target spectral gap. If $P_0=\mathbf1_{\{0\}}(K)$, the exact zero-leakage relation is

\[
P_0L_R\zeta=-m^{-1}P_0F_{\alpha,R}c_\alpha\zeta,
\tag{5}
\]

which gives the corresponding spectator-weight estimate. For the actual channel, $P_0=0$: $K=h_2-\Delta_y/2\ge0$, and its zero form would force an $L^2$ vector to have zero free-center gradient. No nonzero such vector exists on $\mathbb R^9$. Thus the target normalized charges satisfy the Clifford algebra on the entire target Hilbert space despite its spectrum reaching zero.

## Exact mismatch multiplier

Fix one charge and split the source orbit with

\[
\pi_\sigma=\frac12(1+\sigma c_\alpha),\qquad \sigma\in\{+1,-1\}.
\]

For $\zeta_\sigma=\pi_\sigma\zeta$, set $u_R=L_R\zeta_\sigma$ and $f_R=F_{\alpha,R}\zeta_\sigma$. Then

\[
f_R=(S_\alpha-\sigma m)u_R.
\]

Let $D=|S_\alpha|=K^{1/2}$. The exact bounded functional-calculus identity is

\[
(s_\alpha-\sigma)u_R=M_\sigma f_R,
\qquad
M_\sigma=(1-\sigma s_\alpha)(D+m)^{-1},
\qquad \|M_\sigma\|\le\frac2m.
\tag{6}
\]

It follows by checking each spectral value of $S_\alpha$, including zero. In particular, it does not invert $S_\alpha-\sigma m$ on its resonant spectral subspace.

## Center position

Take the Fourier transform in $y\in\mathbb R^d$, leaving the entire internal Hilbert space as the coefficient space. For a fixed charge,

\[
S(\xi)=A+\sum_{j=1}^d\Gamma_j\xi_j,
\quad A^2=h_{\mathrm{int}},
\quad \{A,\Gamma_j\}=0,
\quad \{\Gamma_i,\Gamma_j\}=\delta_{ij}.
\]

These are the actual graded internal/free charge relations. Thus

\[
D(\xi)=\left(h_{\mathrm{int}}+\frac{|\xi|^2}{2}\right)^{1/2},
\qquad s(\xi)=S(\xi)D(\xi)^{-1}.
\]

For $\xi\ne0$, the internal operator has the uniform gap $D(\xi)\ge|\xi|/\sqrt2$. In operator norm,

\[
\partial_{\xi_j}s
=\Gamma_jD^{-1}-\frac{\xi_j}{2}SD^{-3},
\qquad
\|\nabla_\xi s\|\le\frac{C_d}{|\xi|}.
\tag{7}
\]

Differentiating (6), using $\partial_{\xi_j}D=(\xi_j/2)D^{-1}$, gives

\[
\|M_\sigma(\xi)\|\le\frac2m,
\qquad
\|\nabla_\xi M_\sigma(\xi)\|
\le\frac{C_d}{m|\xi|}.
\tag{8}
\]

These estimates are uniform over the spectrum of $h_{\mathrm{int}}$, including its zero mode and its continuum edge. The Hilbert-valued Hardy inequality in $d>2$ is

\[
\||\xi|^{-1}\widehat f\|
\le\frac2{d-2}\|\nabla_\xi\widehat f\|.
\tag{9}
\]

It follows from the scalar inequality by finite-component approximation and closure. Equations (7)–(9), the Fourier product rule, and density therefore imply

\[
\||y|sf\|\le C_d\||y|f\|,
\qquad
\||y|M_\sigma f\|\le\frac{C_d}{m}\||y|f\|.
\tag{10}
\]

The density argument may first exclude $\xi=0$; a point has zero $H^1$ capacity in $d>2$, and (9) controls the resulting cutoff term. Equation (10) is an actual position estimate, not a statement about the annulus label.

## Internal position

Individual internal coordinate multipliers need not preserve the gauge-singlet Hilbert space. Use instead the gauge-invariant bounded radial multipliers

\[
b_L(B)=\min\bigl(\sqrt{1+|B|^2},L\bigr),
\qquad |\nabla_Bb_L|\le1.
\]

Smooth approximations give the same bounds. They preserve the physical charge domain, and

\[
K_L(\xi):=[S(\xi),b_L]=[A,b_L],
\qquad \|K_L(\xi)\|\le\frac1{\sqrt2},
\tag{11}
\]

uniformly in $L,\xi$. Fix $\xi\ne0$ and put $a=|\xi|/\sqrt2$. Since $D\ge a$, the commutator version of the Sylvester identity gives

\[
D[s,b_L]+[s,b_L]D=K_L-sK_Ls,
\]

and its exponentially convergent solution gives

\[
\|[s(\xi),b_L]\|\le\frac{\|K_L\|}{a}.
\tag{12}
\]

To control the remaining factor in $M_\sigma$, use the exact Stieltjes formula

\[
g(D):=(D+m)^{-1}
=\frac1\pi\int_0^\infty
\frac{\sqrt t}{t+m^2}(S^2+t)^{-1}\,dt.
\tag{13}
\]

The resolvent commutator, initially as a form identity on the charge domain, is

\[
[(S^2+t)^{-1},b_L]
=-(S^2+t)^{-1}(SK_L+K_LS)(S^2+t)^{-1}.
\]

All displayed factors after expansion are bounded. Its norm is at most

\[
\frac{2\|K_L\|}{(a^2+t)^{3/2}}.
\]

Since $\sqrt t/(t+m^2)\le1/(2m)$ and $\int_0^\infty(a^2+t)^{-3/2}dt=2/a$, equation (13) yields

\[
\|[g(D),b_L]\|\le\frac{2\|K_L\|}{\pi ma}.
\]

Combining this with (12) and $M_\sigma=(1-\sigma s)g(D)$ gives

\[
\|[M_\sigma(\xi),b_L]\|
\le\frac{C\|K_L\|}{m|\xi|}.
\tag{14}
\]

The free-center Hardy inequality (9) controls this singularity. Thus, uniformly in $L$,

\[
\begin{aligned}
\|b_Lsf\|&\le\|b_Lf\|+C_d\||y|f\|,\\
\|b_LM_\sigma f\|&\le\frac2m\|b_Lf\|+
\frac{C_d}{m}\||y|f\|.
\end{aligned}
\]

Letting $L\to\infty$ and using (10) proves the full slow-position estimates

\[
\boxed{
\|\rho sf\|\le C_d\|\rho f\|,
\qquad
\|\rho M_\sigma f\|\le\frac{C_d}{m}\|\rho f\|.
}
\tag{15}
\]

Only the input $f$ in this estimate needs the displayed moment. In the application $f$ is the charge defect, whose moment comes from (1) and its local support, rather than the original eigenfunction or its extraction.

## Weighted projection

The defect support hypothesis gives

\[
\sum_R\|\rho F_{\alpha,R}\zeta\|^2
\le C\sum_R R^2\|F_{\alpha,R}\zeta\|^2<\infty.
\]

Apply (6) and (15) to the two source sign components. Together with (4), this proves (2) for every normalized-charge mismatch $Y_{\alpha,R}\zeta$.

For a finite Clifford word, use the exact telescoping identity

\[
s_{\alpha_1}\cdots s_{\alpha_n}L_R
-L_Rc_{\alpha_1}\cdots c_{\alpha_n}
=\sum_{j=1}^n
s_{\alpha_1}\cdots s_{\alpha_{j-1}}
Y_{\alpha_j,R}
c_{\alpha_{j+1}}\cdots c_{\alpha_n}.
\tag{16}
\]

The source descendants remain in $\mathcal V$. Every target sign is a contraction in the spectator-weight space and is bounded in the actual position space by (15). Hence (2) holds for each word. Constants may depend on the finite word length.

The Clifford implementation $V_s(g)$ of a rotation is a polynomial in the fixed finite Clifford basis, with coefficients uniformly bounded over $g\in\operatorname{Spin}(9)$; the same polynomial defines $V_c(g)$ on the source. Suppose $L_R$ exactly intertwines ordinary rotations $U,U_s$. Writing superspin as $W=UV_c^{-1}$ and $W_s=U_sV_s^{-1}$ gives

\[
(W_s(g)L_R-L_RW(g))\zeta
=U_s(g)\bigl(V_s(g)^{-1}L_R-L_RV_c(g)^{-1}\bigr)\zeta.
\tag{17}
\]

Ordinary target rotations preserve $\rho$ and the spectator index. Equation (17) therefore transfers the two weighted estimates uniformly in $g$, using only the finite Clifford orbit of $\zeta$. Haar integration gives them for

\[
P_\lambda^{W_s}L_R\zeta-L_RP_\lambda^W\zeta
\]

at every fixed label $\lambda$. The character-integral argument alone gives no uniform bound in growing $\lambda$. The subsequent [uniform Clifford transfer](uniform-clifford-transfer.md) makes the unweighted and spectator-weighted estimates uniform over all labels, with complete-charge-orbit squared error at most $E^{-1}\sum_\alpha\|F_{\alpha,R}\|_{\mathrm{orbit}}^2$. The actual-position estimate proved here remains a fixed-label statement; unweighted projector contractivity is not substituted for a weighted bound. If $L_R$ also exactly intertwines color conjugation, its projector transfers exactly and can be included without an additional defect. Color conjugation preserves the physical slow radius.

In particular, for a source vector in the exact joint sector, the error

\[
e_R=(P_{\lambda,\chi}^{W_s}-1)L_R\psi
\]

satisfies both estimates in (2).

## Dyadic reconstruction

The two weights in (2) have different meanings and neither is substituted for the other after projection. Nevertheless, their combination gives an actual first moment after summing the dyadic errors. Write

\[
A_0^2=\sum_R R^2\|e_R\|^2,
\qquad B_0^2=\sum_R\|\rho e_R\|^2.
\]

For dyadic $R$, $\sum_RR^{-1}<\infty$. Cauchy–Schwarz and interpolation give

\[
\begin{aligned}
\sum_R\|\rho^{1/2}e_R\|
&\le\sum_R R^{-1/2}
\bigl(R\|e_R\|\,\|\rho e_R\|\bigr)^{1/2}\\
&\le\left(\sum_RR^{-1}\right)^{1/2}(A_0B_0)^{1/2}<\infty.
\end{aligned}
\tag{18}
\]

Thus the sum converges absolutely in $D(\rho^{1/2})$: the reconstructed projection mismatch has finite first spatial moment even though the individual nonlocal projections have lost annular support. The same conclusion holds for finitely many chart labels and for bounded scalar reconstruction cutoffs. It does not claim a second moment for the reconstructed sum, nor any moment for the full extracted channel coefficient itself.

## Scope

The weighted defect (1), its slow support, and ordinary rotation/color covariance are the only extraction inputs. The actual free-center structure and internal charge commutator prove the physical-weight passage. The result removes a weighted normalized-charge projection obstruction; it does not provide the still-needed slow channel equation, threshold inverse-square bound, or radiation-cancellation estimate. No new positive BFSS eigenvalue or absence theorem follows from this transfer alone.
