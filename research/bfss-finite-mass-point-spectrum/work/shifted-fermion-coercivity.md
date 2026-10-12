# Shifted fermion coercivity

## Result

The cubic loss in [Selected Lie coercivity](selected-lie-coercivity.md) can be removed. The actual compressed $\mathfrak{so}(16)$ algebra supplies a quantitative uncertainty bound for the shifted perpendicular multipliers. A sharper operator-norm estimate for the selected three-form channel makes this bound strictly larger than the adverse cubic coupling. The argument works for every real three-form; it needs no additional geometric restriction on the actual cubic tensor.

Use the actual radial differential expression $\mathsf L$, its weighted target $\mathscr Y$, and its Hermitian integrated potential $V(r,n)$ from [The complete selected radial form](selected-radial-form.md). Write

$$
h_I=H_I/4,\qquad t=r^3,\qquad T=|\tau(n)|,
\qquad R_I=iZ_I/8,\qquad T_I=R_I+\mathcal P(R_I).
\tag{1}
$$

Here $R_I$ and $T_I$ are defined for both spatial grades two and three; $T$ without an index is the scalar norm of the cubic tensor. Put

$$
\begin{aligned}
q_I&=h_I &&(|I|=2),\\
q_I&=h_I+4t\tau_I &&(|I|=3),\\
\mathscr S(r,n)&=\frac{81}{16}\sum_{|I|=2}q_I^2
+\frac9{16}\sum_{|I|=3}q_I^2.
\end{aligned}
\tag{2}
$$

There is a numerical constant $C$, independent of rank, angle, radius and fermion multiplicity, such that the actual fiber potential obeys

$$
\boxed{
r^2V(r,n)\ \ge\ \frac1{400}\mathscr S(r,n)
+\frac14r^3|\tau(n)|-C.
}
\tag{3}
$$

Consequently, for every compact radial fiber function $\psi\in H^1_0(J;\mathcal F_N)$, $J\Subset(0,\infty)$,

$$
\boxed{
\begin{aligned}
\int\|\mathsf L\psi\|_{\mathscr Y}^2dr
\ge{}&\int\|\psi'\|^2dr
+\frac1{400}\int r^{-2}\langle\psi,\mathscr S\psi\rangle dr\\
&+\frac14\int r|\tau(n)|\|\psi\|^2dr
-C\int r^{-2}\|\psi\|^2dr.
\end{aligned}
}
\tag{4}
$$

As in the preceding note, the arbitrary radial fiber function is used in the differential expression obtained after the actual singlet substitution. Equality with the original selected trial rows is asserted for the actual singlet, not for an unrestricted nonsinglet spatial field. This is a new twenty-second-batch derivation, pending independent review. It establishes uniform radial coercivity; it does not establish an upper bound on the selected trial energy or decide Physics Atlas #70.

## Exact potential

The selected contraction is

$$
\mathsf V_I^*\mathsf V_J
=\delta_{IJ}+Q_{IJ},\qquad
Q_{IJ}=-\frac1{64}W_{[\gamma^I,\gamma^J]}.
\tag{5}
$$

Write $[\gamma^I,\gamma^J]=2\sum_Kf_{IJ}^{\ K}\gamma^K$. With the invariant inner product $\langle A,B\rangle=-\operatorname{tr}(AB)/16$, the 120 gamma matrices are orthonormal, $f_{IJK}$ is totally antisymmetric, and its entries are zero or $\pm1$. Since $W_I=-8iT_I$, equation (5) becomes

$$
Q_{IJ}=\frac i4\sum_Kf_{IJ}^{\ K}T_K.
\tag{6}
$$

The actual perpendicular relation from [The perpendicular fermion algebra](selected-perpendicular-algebra.md#exact-bracket-defect) is

$$
[h_I,h_J]=i\sum_Kf_{IJ}^{\ K}h_K+e_{IJ},
\qquad \|e_{IJ}\|\le2.
\tag{7}
$$

Every $h_I$ and $e_{IJ}$ commutes with every radial Clifford matrix. The error is uniformly bounded because the removed one-fermion radial subspace has rank 16. We use this actual relation directly; no exact total generator is substituted for $h_I$.

The exact integrated potential, with its bounded bracket remainder, is

$$
\boxed{
\begin{aligned}
r^2V={}&C_0+\mathscr S
-\frac92\sum_{|I|=2}\mathcal P(R_I)h_I
+3\sum_{|I|=3}T_Ih_I
-15t\sum_{|I|=3}\tau_IT_I+\mathcal E,\\
C_0={}&39\Pi_{44}+\frac{81}{2}(\Pi_{84}+\Pi_{128}),
\qquad \|\mathcal E\|\le9450.
\end{aligned}
}
\tag{8}
$$

Here is the finite contraction yielding the linear coefficients in (8). In the unshifted nondifferential row, the coefficients of $h_I$ are $a_2=-9/4$ and $a_3=3/4$, and the radial rotation contributes $-R_I$ on grade two. The quadratic $h$ contraction uses (6)--(7). For a fixed grade-two output, there are 14 ordered grade-two/grade-two brackets and 42 ordered grade-three/grade-three brackets. For a fixed grade-three output, there are 36 ordered mixed-grade brackets and 20 ordered grade-three/grade-three brackets. Thus the commutator part of the quadratic term is

$$
-\frac{189}{16}\sum_{|I|=2}T_Ih_I
+\frac{99}{16}\sum_{|I|=3}T_Ih_I+\mathcal E.
\tag{9}
$$

For example its grade-two coefficient is $-[14(81/16)+42(9/16)]/8=-189/16$. Its grade-three coefficient is $-[36(-27/16)+20(9/16)]/8=99/16$. The error estimate follows from $\|Q_{IJ}\|\le1$ and (7): the total nonzero ordered bracket counts are 504, 3192 and 3024 in the two/two, three/three and mixed sectors, respectively, giving

$$
\|\mathcal E\|
\le504\frac{81}{16}+3192\frac9{16}+3024\frac{27}{16}
=9450.
\tag{10}
$$

The cross term with the radial rotation is

$$
\frac92\sum_2R_Ih_I
+\frac{63}{8}\sum_2T_Ih_I
-\frac{27}{8}\sum_3T_Ih_I.
\tag{11}
$$

Indeed its diagonal Gram part is $-2a_2\sum_2R_Ih_I$, and its antisymmetric part is $-\sum_{I\in2,J}a_J[R_I,Q_{IJ}]h_J$. Spin(9) covariance gives $\sum_{I\in2}[R_I,Q_{IJ}]=(C_k/4)T_J$ on grade $k$, with $C_2=14$ and $C_3=18$. This proves (11).

Finally the integrated radial connection contributes $-9\sum_2T_Ih_I/16+3\sum_3T_Ih_I/16$ to the unshifted linear term. Adding it to (9)--(11) leaves exactly $-(9/2)\mathcal P(R_I)h_I$ on grade two and $3T_Ih_I$ on grade three. The bounded radial constant is $C_0$ in (8); it follows from $\sum_2R_I^2=18I$ and $\sum_2T_IR_I=14\Pi_{44}+15(\Pi_{84}+\Pi_{128})$. Only its rank-independent boundedness is needed below. The cubic coefficients are those of the exact integrated radial identity: $9t^2T^2+(9/2)t\sum_3\tau_Ih_I-15t\sum_3\tau_IT_I$. The first two terms complete the grade-three square in (2), proving (8).

In terms of the shifted variables, (8) takes the especially useful form

$$
r^2V=C_0+\mathscr S+\mathscr L(q)-27tT_\tau+\mathcal E,
\tag{12}
$$

where

$$
T_\tau=\sum_{|I|=3}\tau_IT_I,
\qquad
\mathscr L(q)=-\frac92\sum_2\mathcal P(R_I)q_I
+3\sum_3T_Iq_I.
\tag{13}
$$

This retains the full adverse cubic coefficient $-27tT_\tau$.

## Small selected three-form channel

For a real three-form $\tau$, set $\Gamma_\tau=\sum_3\tau_I\gamma^I$ and $R_\tau=\sum_3\tau_IR_I$. Let $\sigma_1\ge\cdots\ge\sigma_8\ge0$ be the skew singular values of the real antisymmetric $16\times16$ matrix $\Gamma_\tau$. Gamma orthogonality and radial CAR give

$$
\sum_{a=1}^8\sigma_a^2=8T^2,
\qquad
\boxed{\ \|R_\tau\|=\frac14\sum_{a=1}^8\sigma_a,\ }
\qquad
\frac{T}{\sqrt2}\le\|R_\tau\|\le2T.
\tag{14}
$$

For the middle identity, put $\Gamma_\tau$ in skew normal form in the full radial Clifford module. The eight commuting quadratic summands of $iC^t\Gamma_\tau C/8$ have eigenvalues $\pm\sigma_a/4$. The complete 256-dimensional module contains all sign choices. This fixes the normalization without a representation-dependent estimate.

The selected channel obeys the sharper bound

$$
\boxed{\quad \|\mathcal P(R_\tau)\|\le\frac{T}{10}.\quad}
\tag{15}
$$

On the $84$ branch, the exact three-form channel is $-R_{\tau,84,84}/20$, whose norm is at most $T/10$ by (14). It is zero on the $44$ diagonal and on off-diagonal branch blocks. On $128$, use the accepted gamma-traceless vector-spinor families $X_I,Y_I,B_I,W_I$ of [Selected response transfer, (14)--(18)](selected-response-transfer.md#exact-cartan-channel). Their normalization gives

$$
R_{\tau,128,128}=\frac{X_\tau-2Y_\tau}{2},
\qquad
\boxed{\quad
\mathcal P(R_\tau)|_{128}
=\frac{-41X_\tau+46Y_\tau}{2310}.
\quad}
\tag{16}
$$

The coefficients follow by substituting $R=\sqrt2B$ and $W=3(3X+2Y)/\sqrt{440}$ into the first column of the exact channel matrix. Before gamma-traceless compression, $X_\tau$ is $i\Gamma_\tau$ on each vector component. Hence $\|X_\tau\|\le\sqrt8T$. Each vector-index block of $Y_\tau$, up to the fixed convention sign, is $i\sum_k\tau_{ijk}\gamma^k$ and has norm $(\sum_k\tau_{ijk}^2)^{1/2}$. The scalar matrix of these block norms has Hilbert--Schmidt norm $\sqrt6T$, so

$$
\|Y_\tau\|\le\sqrt6T,
\qquad
\|\mathcal P(R_\tau)|_{128}\|
\le\frac{41\sqrt8+46\sqrt6}{2310}T
<\frac{T}{10}.
\tag{17}
$$

Compression does not increase these norms. Together with the other branch blocks, this proves (15). In particular,

$$
\|T_\tau\|\le\|R_\tau\|+T/10.
\tag{18}
$$

The small coefficient in (15), rather than mere unital-channel contractivity, will provide the uniform strict surplus.

## Shifted algebra uncertainty

We need an elementary uncertainty inequality that is uniform in the size of the fermion representation. Suppose Hermitian operators $h_I$ satisfy (7), and let $x\in\mathbb R^{120}$. Put $q_I=h_I-x_I$, $\mathscr S_0=\sum_Iq_I^2$, and define the real skew matrix

$$
K(x)_{IJ}=\sum_K f_{IJ}^{\ K}x_K.
\tag{19}
$$

For every fixed $0<\eta<1$, there is a numerical $C_\eta$ such that

$$
\boxed{\quad
\mathscr S_0\ge\frac\eta2\|K(x)\|_1-C_\eta.
\quad}
\tag{20}
$$

The norm on the right is the trace norm of the finite $120\times120$ skew matrix, not a trace over the physical fermion space.

To prove (20), orthogonally put $K(x)$ into $2\times2$ skew blocks with nonnegative frequencies $\kappa_a$. Apply the same real orthogonal change to the $q_I$. For each nonzero block, the nonnegative square $\|(q_{2a-1}+is_aq_{2a})u\|^2$, with the orientation $s_a$ chosen for that block, bounds its two real squares below by the correctly signed expectation of $-i[q_{2a-1},q_{2a}]$. Summing gives, for a unit vector $u$,

$$
\langle u,\mathscr S_0u\rangle
\ge\sum_a\kappa_a
-C_1\langle u,\mathscr S_0u\rangle^{1/2}-C_2.
\tag{21}
$$

The linear term comes from the $q_K$ part of (7); its coefficient is bounded uniformly over the orthogonal change because the fixed structure tensor has a finite Euclidean norm. The transformed error is bounded as well: it is a contraction of the 120-by-120 array $e_{IJ}$ with a real skew matrix of operator norm at most one. Since every $\|e_{IJ}\|\le2$, a finite universal bound suffices. No large generator acts on an error vector. Finally $\sum_a\kappa_a=\|K(x)\|_1/2$, and Young's inequality with coefficient $(1-\eta)/\eta$ proves (20). The proof also covers singular $K(x)$, with the remaining real squares retained as nonnegative; no continuity of a chosen skew eigenbasis is required.

Apply (20) with $x_I=0$ on grade two and $x_I=-4t\tau_I$ on grade three, so that its $q_I$ are exactly (2). In the orthonormal gamma basis, $K(x)$ is, up to sign, $2t\operatorname{ad}\Gamma_\tau$. Therefore

$$
\mathscr S_0\ge\eta t\|\operatorname{ad}\Gamma_\tau\|_1-C_\eta,
\qquad
\mathscr S\ge\frac9{16}\mathscr S_0.
\tag{22}
$$

All the actual compression errors remain in the bounded constant. In particular they do not introduce a factor of $t$ or of the rank.

## Adjoint trace comparison

The frequencies of $\operatorname{ad}\Gamma_\tau$ on the real Lie algebra $\mathfrak{so}(16)$ are $\sigma_a+\sigma_b$ and $\sigma_a-\sigma_b$, each represented by a two-dimensional real skew block, for $a<b$. One obtains this directly by applying the commutator with the skew normal form of $\Gamma_\tau$ to the real matrix units between two of its coordinate planes. The eight commuting plane rotations give zero modes. Thus

$$
\begin{aligned}
\|\operatorname{ad}\Gamma_\tau\|_1
&=2\sum_{a<b}\left(|\sigma_a+\sigma_b|+|\sigma_a-\sigma_b|\right)\\
&=4\sum_{a=1}^8(8-a)\sigma_a
\ge14\sum_{a=1}^8\sigma_a
=56\|R_\tau\|.
\end{aligned}
\tag{23}
$$

The inequality uses that the two sequences $(8-a)$ and $(\sigma_a)$ are both nonincreasing: their scalar product is at least the product of their averages times eight. Equivalently, sum the nonnegative terms $((8-a)-(8-b))(\sigma_a-\sigma_b)$ over $a<b$. Combining (22)--(23) yields the required uniform weighted uncertainty estimate

$$
\boxed{\quad
\mathscr S\ge\eta\frac{63}{2}t\|R_\tau\|-C_\eta,
\qquad 0<\eta<1.
\quad}
\tag{24}
$$

The large coefficient $63/2$ comes from the actual algebra normalization and the minimal positive square weight $9/16$. Even this isotropic lower estimate for the weighted sum is sufficient; its larger two-form coefficient is not needed for the final surplus.

## Strict surplus

The coefficients of $\mathscr L(q)$ in (13) are uniformly bounded radial matrices and commute with the actual $q_I$. The inequalities $\|R_I\|\le2$, $\|\mathcal P(R_I)\|\le2$ and $\|T_I\|\le4$ already suffice. Cauchy--Schwarz over the fixed 120 indices gives, for every $\varepsilon>0$,

$$
|\langle u,\mathscr L(q)u\rangle|
\le\varepsilon\langle u,\mathscr S u\rangle
+C_\varepsilon\|u\|^2.
\tag{25}
$$

Use $\varepsilon=1/400$ in (12), keep $\mathscr S/400$, and apply (24) to the remaining $199\mathscr S/200$ with $\eta=199/200$. Equations (18) and (24) give

$$
\begin{aligned}
r^2V
&\ge\frac1{400}\mathscr S
+t\left[(\beta-27)\|R_\tau\|-\frac{27}{10}T\right]-C,\\
\beta&=\frac{63}{2}\left(\frac{199}{200}\right)^2
=\frac{2494863}{80000}.
\end{aligned}
\tag{26}
$$

Finally (14) implies

$$
(\beta-27)\|R_\tau\|-\frac{27}{10}T
\ge\left(\frac{334863}{80000\sqrt2}-\frac{27}{10}\right)T
>\frac14T.
\tag{27}
$$

For an exact check of the last strict inequality, $(334863/80000)^2>3481/200=(59\sqrt2/20)^2$. This proves (3). The integrated identity $\int\|\mathsf L\psi\|^2=\int(\|\psi'\|^2+\langle\psi,V\psi\rangle)$ then proves (4).

The argument is uniform also as $T\to0$. At $T=0$ the uncertainty contribution is unnecessary; (25) and the positive squares give the inverse-radius lower bound directly. No angular exclusion or inverse power of $T$ occurs.

## Actual cutoff consequence

For the actual radially conjugated zero state and a real compact radial cutoff,

$$
\mathsf L(\chi\Phi)=\chi\mathsf L\Phi+\mathsf B\chi'\Phi,
\qquad \mathsf B^*\mathsf B=1.
\tag{28}
$$

Apply (4) to $\chi\Phi$ and integrate in angle. The same elementary cutoff estimate as in the preceding note now has no cubic loss:

$$
\boxed{
\|\chi\Phi'\|^2
\le4\sum_jj\,\ell_j(\chi)^2
+6\|\chi'\Phi\|^2
+2C\|\chi\Phi/r\|^2.
}
\tag{29}
$$

The positive shifted-fermion and cubic terms remain available in (4), before discarding them to obtain (29). In particular the cubic expectation itself satisfies

$$
\boxed{
\frac14\int\chi^2r|\tau(n)|\|\Phi(r,n)\|^2dr\,dn
\le2\sum_jj\,\ell_j(\chi)^2
+2\|\chi'\Phi\|^2+C\|\chi\Phi/r\|^2.
}
\tag{30}
$$

These inequalities concern the actual leading selected rows. Translating their leading norm into the complete selected trial energy retains the already recorded lower-order row and cutoff errors; those errors are not set to zero in (29)--(30).

## Scope

All matrix identities are actual multiplication identities at a fixed angle. The proof uses the rank-16 perpendicular compression error, exact selected channel coefficients and radial CAR. The scalar cubic tensor could be any real three-form: its additional origin $\tau_{ijk}(n)=\langle[n_i,n_j],n_k\rangle$ creates no obstruction and was not needed for the bound. A large-rank random model or an abstract descendant Gram assignment is not used.

The radial integration is performed first on smooth compact support and then extended to $H^1_0$ on an annulus. No free-endpoint boundary term is discarded. Uniformity in angle allows the actual cutoff corollary after angular integration. This controls the radial derivative and cubic magnitude from the selected leading norm with a rank-independent inverse-radius remainder. It supplies no reverse upper estimate forcing that selected norm to be small. The remaining upper variational and positive point-spectrum questions require the actual ground-state signed response and the full physical spectral argument.
