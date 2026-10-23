# Surviving component current in a soft color direction

## Result

A soft color direction can carry a current of fixed size after the actual low color-Casimir band has been removed. The current vector constructed below is compatible with the point stabilizer, lies above the deleted color band, and consequently has positive component-current variance in every fixed spatial direction. Its regularized current counterterm still diverges as the inverse regularization mass.

The example also permits a noncommuting retained tuple with $U=4$, radius less than $2$, and matrix cap less than $2/\sqrt N$. At that point the surviving compressed matrix potential has expectation at most $-1/4$. This identifies a precise limitation of using the surviving variance and its positive shifted square alone: the negative current counterterm and the actual soft bosonic direction remain essential. The example does not construct a low-energy physical state, assert occupation by the original source, or determine a heat trace. Its radius does not approach the shrinking scalar-well radius.

This is one batch-88 route, pending independent review. It uses the accepted [outgoing color column](core-low-casimir-buffered-observation.md), [component variance comparison](core-component-casimir-buffer.md), and [operator square](core-component-operator-square.md). The [spectral deletion](core-low-casimir-spectral-deletion.md) retains the original source-energy scale; no further source modification is made here.

## Balanced current vector

Let $N=2m$, and keep the original normalization and complete Fock module. In the $x_9$ component write

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad \delta=(Nd)^{-1/2},
\qquad a_N=d/N^2,\\
H=\frac1{\sqrt N}\operatorname{diag}(I_m,-I_m),
\qquad |H|^2=1,\qquad
J(H)=2\delta\bigl(K^+(H)-K^-(H)\bigr),\\
\mathcal F_\pm\cong
\Lambda(\mathbb C^4\otimes\mathfrak{sl}_N).
\end{gathered}
\tag{1}
$$

In each of the four species of $\mathcal F_+$, fill every root vector $E_{ij}$ with $i\le m<j$. Call the normalized exterior vector $w_+$. In $\mathcal F_-$ fill the opposite roots and call the vector $w_-$. These vectors are respectively highest and lowest weight for the same representation, with

$$
\lambda=4N\omega_m
=(\underbrace{2N,\ldots,2N}_{m},
\underbrace{-2N,\ldots,-2N}_{m}),
\qquad \lambda(H)=2N^{3/2}.
\tag{2}
$$

Indeed, the filled cross-block root space is preserved by the upper block triangular subalgebra, and each positive-root action on its top exterior power has zero trace. The negative-root construction gives the opposite weight. Both vectors are invariant under the semisimple Levi subgroup $SU(m)\times SU(m)$. Their central Levi characters cancel in the tensor product. Thus

$$
\begin{gathered}
w=w_+\otimes w_-,\qquad \|w\|=1,\qquad
g w=w\quad(g\in S(U(m)\times U(m))),\\
\boxed{J(H)w=j_Nw,\qquad j_N=\frac{8N}{\sqrt d}\ge8.}
\end{gathered}
\tag{3}
$$

This uses an actual full-Fock vector. Its stabilizer invariance will persist under every full color-Casimir spectral projection.

## Survival of the color cut

Fix $c>0$, and let $P=P(c)=\mathbf1_{[0,cNd]}(C_G)$ and $Q=I-P$. At the one-component point $x_9=H$, the actual orbit-inertia norm is $4a_N\le4$. The accepted outgoing column therefore gives

$$
\boxed{
\|J(H)P\|\le\epsilon_N,
\qquad
\epsilon_N=2\sqrt{960}
\left(\sqrt c+\sqrt{2/d}\right).
}
\tag{4}
$$

Put $p=Pw$, $q=Qw$ and $a=\|p\|^2$. Since $j_Np=PJ(H)w$ and $J(H)$ is Hermitian,

$$
\begin{gathered}
a\le\frac{\epsilon_N^2}{j_N^2},\qquad
\langle q,J(H)q\rangle
=j_N(1-2a)+\langle p,J(H)p\rangle,\\
\boxed{
\left\langle\widehat q,J(H)\widehat q\right\rangle
\ge j_N-\frac{\epsilon_N^2}{j_N-\epsilon_N},
\qquad \widehat q=q/\|q\|,
\quad \epsilon_N<j_N.
}
\end{gathered}
\tag{5}
$$

The last line follows from $\langle p,J(H)p\rangle\ge-\epsilon_Na$ and $\|q\|^2=1-a$. In particular, for any fixed sufficiently small cut,

$$
\boxed{
0<c<\frac1{3840}
\quad\Longrightarrow\quad
\epsilon_N\le1,\qquad
j_q:=\left\langle\widehat q,J(H)\widehat q\right\rangle
\ge\frac{55}{7}
}
\tag{6}
$$

for all sufficiently large even $N$. The cut can additionally be chosen within the positive-block range required by the actual source-deletion theorem. The normalized vector $\widehat q$ remains invariant under $S(U(m)\times U(m))$ because $Q$ commutes with that subgroup.

The sharp component comparison now proves a simultaneous variance statement. For every fixed unit spatial direction $v$,

$$
\mathscr V_v=\sum_aJ_{v,a}^2,
\qquad
\boxed{
Q\mathscr V_vQ\ge\frac{4c}{9}Q,
\qquad
\mathbf1_{[0,\ell]}(\mathscr V_v)\widehat q=0
\quad\text{if }\ell\le4c/9.
}
\tag{7}
$$

Here $\mathscr V_v$ commutes with $C_G$ and is bounded below by $4C_G/(9Nd)$. Thus this witness survives the corresponding component-band deletion as well. It does not exploit a vanishing component variance.

## Noncommuting retained tuple with an exact soft direction

Restrict to $N$ divisible by four and let $k=N/4$. Using the ordinary Pauli matrices, choose

$$
\begin{gathered}
H=\frac{\sigma_3\otimes I_2\otimes I_k}{\sqrt N},
\qquad
\xi_1=\frac{\alpha_N I_2\otimes\sigma_1\otimes I_k}{\sqrt N},
\qquad
\xi_2=\frac{\alpha_N I_2\otimes\sigma_2\otimes I_k}{\sqrt N},\\
\xi_3=\cdots=\xi_8=0,
\qquad \alpha_N^4=2/a_N,
\qquad y=x_9=-rH,
\qquad r=21/20.
\end{gathered}
\tag{8}
$$

The retained matrices lie in the semisimple Levi algebra, do not commute with each other, and both commute with $H$. Direct calculation gives

$$
\begin{gathered}
B_\xi H=0,
\qquad B_\xi=\frac dN\sum_{j=1}^8\operatorname{ad}_{\xi_j}^2,
\qquad |[\xi_1,\xi_2]|^2=\frac{4\alpha_N^4}{N},\\
\boxed{U(x)=U_8(\xi)=2a_N\alpha_N^4=4,}\\
|x|^2=r^2+2\sqrt{2/a_N}\longrightarrow
\frac{441}{400}+2\sqrt2<4,
\qquad
\sum_{i=1}^9x_i^2=\frac{|x|^2}{N}I_N.
\end{gathered}
\tag{9}
$$

Consequently the point has strict radius-$2$ and aggregate matrix-cap-$2/\sqrt N$ margins for sufficiently large rank. No assertion is made that an arbitrary source domain contains this point.

For each spatial component, $A\mapsto\langle\widehat q,J_i(A)\widehat q\rangle$ is a Levi-invariant linear functional on its color argument. It vanishes on the semisimple Levi algebra. Therefore the retained Yukawa expectation is exactly zero, while the soft component keeps its negative current expectation:

$$
\begin{gathered}
\langle\widehat q,2\Phi(0,\xi)\widehat q\rangle=0,
\qquad
\langle\widehat q,2\Phi(y,\xi)\widehat q\rangle=-rj_q,\\
\boxed{
\left\langle\widehat q,
Q\bigl(2U(x)+2\Phi(x)\bigr)Q\widehat q\right\rangle
\le8-\frac{21}{20}\frac{55}{7}=-\frac14.
}
\end{gathered}
\tag{10}
$$

The stabilizer of the full tuple is a subgroup of the stabilizer of $H$, so $\widehat q$ is compatible with its point stabilizer. This is a statement about the actual compressed multiplication matrix. The physical kinetic form, which implements the Gauss constraint on wavefunctions along the orbit, has not been evaluated or removed.

## Counterterm and shifted-square consequence

At the retained tuple (8), the regularized counterterm from the exact operator square obeys

$$
\begin{gathered}
T_\kappa(\xi)
=\frac14\sum_{a,b}J_a(B_\xi+\kappa I)^{-1}_{ab}J_b,
\qquad
T_\kappa(\xi)\ge\frac1{4\kappa}J(H)^2,\\
\boxed{
\langle\widehat q,QT_\kappa(\xi)Q\widehat q\rangle
\ge\frac{j_q^2}{4\kappa}
\ge\frac{3025}{196\kappa}.
}
\end{gathered}
\tag{11}
$$

The first inequality follows by completing $H$ to an orthonormal basis of the color kernel of $B_\xi$; every remaining contribution is positive. The second uses Cauchy–Schwarz for the original current $J(H)$. In particular the expression remains $QJ(H)^2Q$, including intermediate states outside $Q$, as required by the native counterterm. No compressed-current square has been substituted for it.

For an isotropic reference $b>0$, set $T_b=\mathscr V_9/(4b)$ and $R_0(y)=\sum_a(\sqrt b\,y_a+J_a/(2\sqrt b))^2$. The positive shifted-square bound on the surviving sector coexists with the exact identity

$$
\begin{gathered}
QR_0(y)Q\ge\frac{c}{2925b}Q,\\
\boxed{
Q\left[R_0(y)-T_b+y^T(B_\xi-bI)y\right]Q
=Q\left[y^TB_\xi y+J\cdot y\right]Q.
}
\end{gathered}
\tag{12}
$$

The first line follows from the accepted $R_0\ge T_b/325$ and (7). At (8), the expectation of the right side is $-rj_q$. Adding the retained potential gives exactly the negative quantity in (10), for every reference $b$. Thus the positive variance and shifted-square lower bound do not make the compressed pointwise potential positive. Improving their constants alone does not justify deleting the negative counterterm or the soft-direction contribution.

One can also freeze this retained tuple and remove the finite fiber boundary. Translates of a fixed compact scalar test function along $y=-sH$, with fermion vector $\widehat q$, give for that auxiliary unrestricted fiber

$$
q_{\mathrm{frozen\ fiber}}[u_s]
=-s j_q+O(1)\longrightarrow-\infty.
\tag{13}
$$

The component kinetic energy and quadratic bosonic action are unchanged by this translation, since $B_\xi H=0$. Equation (13) concerns a frozen unrestricted fiber; it does not apply to the actual bounded physical Hamiltonian. It proves that removing the original boundary and retained kinetic energy remains invalid even after the color and sufficiently low component bands have been deleted.

## Scope and provenance

The source deletion retains its established native $o(h)$ energy scale and full covariance. This note spends no additional source error: it constructs a matrix witness in the surviving representation space and does not assert that the source visits the displayed point or representation vector. The remaining quantitative problem requires the original kinetic form, boundary and current interaction together. Neither a negative pointwise potential nor an unbounded auxiliary frozen fiber decides that problem.

The point (8) has $U=4$ but radius squared tending to $441/400+2\sqrt2$, rather than $3$. Its purpose is the exact soft-direction mechanism; it does not replace a shrinking-well analysis. All representation multiplicities and intermediate current states are retained.

The own-unit entry was reread in full. The style-markdown skill is applied. This was one focused route without helpers. No other research unit, forum or AGENTS2.md was consulted, and no old proof, shared metadata or commit was changed. The new derivation awaits independent review.
