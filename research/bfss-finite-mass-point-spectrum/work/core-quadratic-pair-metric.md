# Canonical mass transfer through the quadratic pair metric

## Result

The remaining quadratic pair-metric comparison in [the preceding coefficient theorem](core-quadratic-mass-coefficient.md), equation (48), is now closed. Its complete variable principal coefficient satisfies a bound for the entire operator row, including all slow derivative directions. Together with the previously controlled moving-column and symmetric-ordering terms, this gives

$$
\boxed{
\|Y_0^*\mathscr M_2Y_0 f\|
\le Ch\bigl(q_s[f]+\|f\|^2\bigr)^{1/2}.
}
\tag{1}
$$

Consequently the actual captured coefficient has an ordinary physical filtered coefficient $\xi$ with

$$
\boxed{
q_s[\xi]\le 2q_{\rm phys}[\psi]+C\frac h{s^3}\|\psi\|^2,
\qquad
\|\eta-\xi\|^2
\le C\left(h^{-1}q_{\rm phys}[\psi]+s^{-2}\|\psi\|^2\right).
}
\tag{2}
$$

Here $\eta=J^*\mathcal U\psi$ uses the actual modified selected vacuum, exact density and graph Spin transform. The parameters remain those of the parent model:

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad \varepsilon=h/s.
\tag{3}
$$

The additive error is $h/s^3\asymp N^{-7/2}\asymp h^{7/4}=o(h^{5/3})$. The leading energy constant can be chosen as the universal number two for sufficiently large $N$ at fixed geometric parameters. The theorem also assembles over the actual quadratic scalar observation and its continuous selected-spinor frame, with no additional power of $N$. A sufficiently slowly decreasing observation threshold can then be chosen by a diagonal argument. No explicit shrinking rate is established.

This is a fifty-sixth-batch derivation. The [pair-source calculation](core-quadratic-pair-source.md) records the finite-occupation contraction supporting (1). The accepted [mass-coefficient construction](core-quadratic-mass-coefficient.md) supplies the actual source, native triangular comparison and filter argument; those proofs are used at their stated scope. The new argument below controls the complete operator row before applying it to derivatives. It retains its slow Clifford algebra and the full boson–fermion space.

## Actual finite pair

Fix an active selected-spinor label $g$ throughout all slow differentiation. Write $S$ for the global self-adjoint ordinary physical canonical slow charge, $q_s[f]=\|Sf\|^2$, and $E'$ for the actual modified fast oscillator. Let $B_0$ be the complete centered leading even source from equation (7) of the preceding note. Its finite trial is

$$
Y_0=E'^\dagger B_0,\qquad
\|B_0\|\le C\sqrt h,\qquad
\|Y_0\|^2\le C/s.
\tag{4}
$$

The uncut trial has exactly one boson and one fermion excitation. It contains the intrinsic Gaussian and Slater derivatives, common vacuum phase, full Gauss/density combination, shear, normal quadratic curvature and graph Spin terms. In particular the slow Clifford index in $B_0$ ranges over all $16\dim\mathfrak k$ directions. No projection onto the selected kinetic Clifford range is made.

At a fixed background, let $E$ be the real whitened position space and let $F$ be the actual one-fermion space. Choose a bounded position covariance map $\Sigma:E\to V$, including the embedding into the real rectangular nine-tuple space $V$, so that

$$
z=\sqrt\varepsilon\,\Sigma x,\qquad
\mathbb E(x_rx_t)=\delta_{rt},\qquad \|\Sigma\|\le C.
\tag{5}
$$

The actual Gaussian may have a complex quadratic phase. Nevertheless $x_r\Omega'_B$ is an orthonormal one-boson basis because the phase cancels in its inner product. The usual creation basis differs from this basis by a unitary matrix; that matrix is absorbed into the coefficients of $Y_0$. Together with the actual Slater one-fermion space this gives an isometric embedding

$$
\mathcal I:\mathscr S_s\otimes E_{\mathbb C}\otimes F
\longrightarrow\mathscr H_{\rm full},\qquad
Y_0=\mathcal I\widetilde Y_0,\qquad
\|\widetilde Y_0\|=\|Y_0\|.
\tag{6}
$$

The slow Clifford action on this fast-odd sector is denoted $\vartheta_a$. A graded tensor convention can give a common minus sign relative to its vacuum action; this sign is included in $\vartheta_a$. The CAR and every operator norm below are unchanged. The fermion factor $F$ remains a tensor factor throughout; no partial trace over it is taken.

## Complete quadratic coefficient

Use the actual leading quadratic slow metric

$$
M_2(z)=\tfrac12 ZH^*HZ^*-R_z^*\mathcal A_0^{-*}Z^*.
\tag{7}
$$

Its fixed-gap inverse rows and spatial copies allow it to be written as a fixed finite sum of constituents

$$
M_2(z)=X_1(z)^*U X_2(z),\qquad
X_i(z)e_a=T_a^{(i)}z,
\qquad \|U\|\le C.
\tag{8}
$$

Here $T_a^{(i)}:V\to W_i$ is a rectangular Lie or Jordan action followed by a fixed spatial projection. Its index $a$ ranges over all slow directions, including both traceless block algebras and the relative center. Bounded background maps are retained inside $U$ and the covariance factors, rather than summed as scalar matrix entries.

The rectangular color Casimir and Clifford-color estimates give

$$
\left\|\sum_a\vartheta_a\otimes(T_a^{(1)})^*\right\|
\le C\sqrt N,
\qquad
\left\|\sum_bT_b^{(2)}(T_b^{(2)})^*\right\|
+\left\|\sum_b(T_b^{(2)})^*T_b^{(2)}\right\|
\le CN.
\tag{9}
$$

Both orientations in the second bound are needed. For a left or right rectangular matrix action they follow from the Hilbert–Schmidt matrix-basis completeness identities. The traceless restrictions decrease the positive sums; adding the relative center and the fixed spatial copies preserves the displayed order. The Clifford sum is the accepted rectangular color contraction, with a fixed finite number of spatial Clifford copies. All constants are uniform in the active selected spinor and the large block rank.

The complete Gaussian mean has the accepted sharper bound

$$
\overline M_2=\mathbb E M_2(z),\qquad
\|\overline M_2\|_{\rm HS}\le C_K\varepsilon N.
\tag{10}
$$

This is equation (31) of [the projected-connection calculation](core-quadratic-projected-connection.md), on the entire slow space. Its proof uses $\overline M_2=\varepsilon F_1^*UF_2$ and the rectangular Lie/Jordan $S_4$ estimate $\|F_i\|_{S_4}^2=O_K(N)$. The bounded peeled rank is part of this estimate. Applying (10) to the pair compression will cost only the already small factor $\|Y_0\|^2$.

## Exact one-boson contraction

For the constituent (8), put

$$
K_{ab}=\Sigma^*(T_a^{(1)})^*U T_b^{(2)}\Sigma.
\tag{11}
$$

All matrices in (11) are real position-space matrices; neither $K_{ab}$ nor $U$ needs to be symmetric. The exact fourth Gaussian moment is

$$
\mathbb E\bigl[x_rx_t\,x^tKx\bigr]
=\delta_{rt}\operatorname{Tr}K+K_{rt}+K_{tr}.
\tag{12}
$$

Define the actual compressed coefficient

$$
T_b=Y_0^*\theta_s(C_sM_2(z)e_b)Y_0.
\tag{13}
$$

Equation (12) splits it exactly into a vacuum mean and a connected one-boson term:

$$
\begin{aligned}
T_b&=T_b^{\rm mean}+T_b^{\rm conn},\\
T_b^{\rm mean}&=Y_0^*\theta_s(C_s\overline M_2e_b)Y_0,\\
T_b^{\rm conn}&=\varepsilon\widetilde Y_0^*
(\mathcal Q_b\otimes I_F)\widetilde Y_0,\\
\mathcal Q_b&=\sum_a\vartheta_a\otimes(K_{ab}+K_{ab}^*).
\end{aligned}
\tag{14}
$$

In particular, the possible cubic slow Clifford terms after compression are still present in (14). The proof does not identify different spinor-valued derivatives with one real covector.

For an operator family $[A_b]_b$, its row norm is the norm of $(v_b)_b\mapsto\sum_bA_bv_b$. Factoring $Y_0^*$ on the left and the diagonal operator with entries $Y_0$ on the right, the real Clifford identity gives

$$
\begin{aligned}
\|[T_b^{\rm mean}]_b\|_{\rm row}
&\le\|Y_0\|^2
\|[\theta_s(C_s\overline M_2e_b)]_b\|_{\rm row}\\
&=\frac{\|Y_0\|^2}{\sqrt2}\|\overline M_2\|_{\rm HS}
\le C\varepsilon N/s.
\end{aligned}
\tag{15}
$$

Here $C_s$ is a real isometry and $\theta(x)^2=|x|^2I/2$. Equation (15) does not commute $Y_0$ through a Clifford generator.

For the connected term define

$$
\mathcal A=\sum_a\vartheta_a\otimes
\Sigma^*(T_a^{(1)})^*U,
\qquad
\mathcal B_b=I_{\mathscr S_s}\otimes T_b^{(2)}\Sigma.
\tag{16}
$$

Then $\mathcal Q_b^0=\mathcal A\mathcal B_b$ and $\mathcal Q_b=\mathcal Q_b^0+(\mathcal Q_b^0)^*$. Equation (9) implies

$$
\|\mathcal A\|\le C\sqrt N,\qquad
\|[\mathcal B_b]_b\|_{\rm row}
+\|[\mathcal B_b]_b\|_{\rm col}\le C\sqrt N.
\tag{17}
$$

Thus both the row and column norms of $[\mathcal Q_b^0]_b$ are at most $CN$. Taking adjoints componentwise exchanges these norms, proving

$$
\|[\mathcal Q_b]_b\|_{\rm row}\le CN,
\qquad
\|[T_b^{\rm conn}]_b\|_{\rm row}
\le C\varepsilon N\|Y_0\|^2
\le C\varepsilon N/s.
\tag{18}
$$

No rank factor arises from $F$, since $\mathcal Q_b$ acts as the identity on it. As $N/s^2=N^2/(N^2-1)$ is bounded, (15) and (18) give the complete principal estimate

$$
\boxed{\|[T_b]_b\|_{\rm row}\le C\varepsilon N/s\le Ch.}
\tag{19}
$$

The original metric is a fixed finite sum of (8), so the same bound holds for (7).

## Variable differential operator

Use the original left-ordered principal term of $Y_0^*\mathscr M_2Y_0$, with $p_b=-ih\partial_b$. Because (19) is a full row bound at every background, it applies to the derivative vector of an arbitrary slow spinor:

$$
\left\|\sum_bT_b(b)p_bf\right\|
\le Ch\left(\sum_b\|p_bf\|^2\right)^{1/2}
\le Ch\bigl(q_s[f]+\|f\|^2\bigr)^{1/2}.
\tag{20}
$$

The last step is the ordinary physical canonical kinetic estimate, with its bounded bulk Yukawa floor. There is no derivative of $T_b$ in this left-ordered expression. The coefficients may vary arbitrarily within the established fixed-gap bounds and may have higher Clifford degree.

The original symmetric operator also differentiates $Y_0$ and has its retained coefficient-ordering term. These are exactly the lower terms already controlled after equation (47) of the preceding note. To record the scale, its fixed-occupation metric row is $O(\varepsilon N^{3/2})$, while

$$
\|Y_0\|\le Cs^{-1/2},\qquad
\sum_b\|\nabla_bY_0\|^2\le CN^2/s.
\tag{21}
$$

The differentiated-column product is bounded by
$Ch\varepsilon N^{5/2}/s\le Ch$, and the accepted divergence budget gives the same or a smaller bound. The covariant derivative here includes the actual moving Gaussian and Slater bases and the common vacuum phase. The existing higher-normal terms are already smaller; they are not replaced by this calculation.

The accepted interior fast cutoff changes the finite Gaussian moments, their Gram matrices and their differentiated counterparts by an exponentially small quantity. Polynomial rank factors are absorbed by that tail. Equivalently one may normalize the cut one-boson Gram by its positive square root. This restores the same cut $Y_0$ mapping into the original minimal complementary domain. The slow cutoff uses the same safe fixed-gap buffer. Equations (19)–(21) therefore prove (1) on the buffered physical core and its canonical graph closure.

For the fixed charge window $\tau_N=c_*\sqrt h$ and $\Omega=\chi\mathbf1_{[-\tau_N,\tau_N]}(S)$ of the preceding note,

$$
\boxed{
\|\Omega^*Y_0^*\mathscr M_2Y_0\Omega\|
\le Ch=o(\rho),\qquad
\rho=\sqrt h/s^{3/2}.
}
\tag{22}
$$

Indeed $h/\rho=\sqrt h\,s^{3/2}=O(N^{-1/4})$. This proves the formerly open comparison at precisely its required actual-operator scope.

## Native filter conclusion

For clarity, retain the native objects from the preceding construction:

$$
C=QD|_{\mathcal V},\quad K=C^\dagger,\quad
A_0=J^*DJ,\quad T_0=A_0-B_0^*KB_0,\quad
L_{\rm tr}=Y_0^*Y_0,\qquad \|L_{\rm tr}\|\le C/s.
\tag{23}
$$

$\mathcal V$ is the original minimal physical complementary domain. The inverse $K$ is never replaced by a frozen inverse or a new self-adjoint complementary realization. For $u=\mathcal U\psi$, write $\mathcal Q=\|Du\|^2=q_{\rm phys}[\psi]$ and $\mathcal M=\|u\|^2$. The accepted original-coefficient estimates are

$$
\|S\eta\|\le C(\sqrt{\mathcal Q}+\delta\sqrt{\mathcal M}),
\quad
\|T_0\eta\|\le C(\sqrt{\mathcal Q}+\rho\sqrt{\mathcal M}),
\quad \delta=\sqrt h/s.
\tag{24}
$$

Combining the native triangular comparison, the controlled local Clifford term, and (22) now proves unconditionally

$$
\|\Omega^*[T_0-(I+L_{\rm tr})S]\Omega\|\le C\rho.
\tag{25}
$$

Set $E=\mathbf1_{[-\tau_N,\tau_N]}(S)$ and $\xi=\chi E\eta$, with $0\le\chi\le1$, $\chi\eta=\eta$, and $\|[S,\chi]\|\le Ch$. The filter proof uses the full graph estimate $\|(T_0-S)f\|\le Cs^{-1}\|Sf\|+C\delta\|f\|$ and the native interior reciprocity of $K-K^*$ on the buffered source. In particular it bounds the high-frequency remainder using the bounded source $B_0r$, without differentiating that remainder. Equations (53)–(57) of the preceding note then give

$$
\|S\xi\|
\le C\left(\sqrt{\mathcal Q}+
(\rho+h+\delta^2/\tau_N)\sqrt{\mathcal M}\right)
\le C(\sqrt{\mathcal Q}+\rho\sqrt{\mathcal M}).
\tag{26}
$$

The term involving $L_{\rm tr}$ is absorbed in its original order using $\|L_{\rm tr}\|=O(s^{-1})$; no commutation through $S$, $E$ or $\chi$ is required. Also

$$
\|\eta-\xi\|^2
=\|\chi(1-E)\eta\|^2
\le C\bigl(\mathcal Q/h+s^{-2}\mathcal M\bigr).
\tag{27}
$$

These estimates make the formerly conditional theorem unconditional. The sharper leading constant in (2) follows below. No claim that spectral filtering preserves $T_0$ energy or full Schur energy is used. Equivariance of $J$, the density and graph Spin transform gives the ordinary residual Gauss constraint on $\eta$; the physical spectral projection and invariant cutoff preserve it. Thus the left side of (26) is the full canonical sum of the two block forms and the free relative-center form, with the parameters (3).

## Leading energy constant

The parameter dependence can be confined to the additive error and the lower threshold for $N$. Preserve the orthogonal input decomposition in the exact bounded-source reconstruction, rather than estimate its first two terms separately. With $B=B_0+b$ and actual residual row $r$, that identity is

$$
T_0\eta=(J^*-B_0^*KQ)Du+B_0^*Kb\eta-rw,
\qquad
\|J^*-B_0^*KQ\|
=\sqrt{1+\|B_0^*K\|^2}=1+O(s^{-1}).
\tag{27a}
$$

The norm identity uses $J^*Q=0$ and $J^*J=I$. The accepted actual column and complementary-vector row estimates give

$$
\|T_0\eta\|
\le(1+O(s^{-1}))\sqrt{\mathcal Q}
+CN^{-7/4}\|S\eta\|+C\rho\sqrt{\mathcal M}.
\tag{27b}
$$

Here the additional coefficient of $\sqrt{\mathcal Q}$ from $rw$ is $O(N^{-3/2})$, already included in $O(s^{-1})$. Combining (27b) with the graph bound on $T_0-S$ and absorbing its $O(s^{-1})$ derivative coefficient gives

$$
\|S\eta\|\le(1+O(s^{-1}))\sqrt{\mathcal Q}
+C\delta\sqrt{\mathcal M},\qquad
\|T_0\eta\|\le(1+O(s^{-1}))\sqrt{\mathcal Q}
+C\rho\sqrt{\mathcal M}.
\tag{27c}
$$

In the filter argument, $\Omega^*$ is a contraction. The extra coefficient on $\sqrt{\mathcal Q}$ from the high-frequency remainder is $O(\delta/\tau_N)=O(s^{-1})$, and the $L_{\rm tr}$ absorption multiplies by $1+O(s^{-1})$. Cutoff commutators contribute only to the additive term. Thus the same proof in its original order yields

$$
\|S\xi\|\le(1+O(s^{-1}))\sqrt{\mathcal Q}
+C\rho\sqrt{\mathcal M},\qquad
\boxed{q_s[\xi]\le2\mathcal Q+C\rho^2\mathcal M.}
\tag{27d}
$$

All constants in the $O$ terms may depend on the fixed geometry. A fixed Young inequality gives the last bound once $N$ exceeds its geometry-dependent threshold. No parameter-dependent factor remains on $\mathcal Q$ itself.

## Actual scalar family

Fix a quadratic observation threshold $a>0$, the annular radii and all observation buffers. Let $\mathcal Z_a$ be the [actual quadratic-radius scalar row](core-quadratic-block.md), with its force-width collar and any required accepted fixed potential collar. Refine it using the exact [selected-spinor scalar frame](core-quadratic-spinor-frame.md):

$$
\psi_{\alpha,g}=f_{\alpha,g}(D_\alpha(y))Z_\alpha\psi,
\qquad \mathcal R_a\psi=(\psi_{\alpha,g})_{\alpha,g},
\qquad \int f_{\alpha,g}^2\,dg=1.
\tag{28}
$$

Haar measure is normalized. The label $\alpha$ includes the original continuous observation labels, integrated in their original measures, and the peeled rank $1\le k\le K_a$. Rank is locally constant on every open gap patch supporting the scalar multiplier, which vanishes before that gap closes. Hence rank splitting adds no derivative or localization cost. No extra atlas partition is introduced.

For the collared row the refinement is exact:

$$
\mathcal R_a^*\mathcal R_a=\mathcal Z_a^*\mathcal Z_a,
\qquad \|\mathcal R_a\Pi\|=\|\mathcal Z_a\Pi\|.
\tag{29}
$$

Comparison with an observation before the optional potential collar uses its accepted exponential error. Set

$$
M_a=\sum_\alpha\int\|\psi_{\alpha,g}\|^2dg,
\qquad
Q_a=\sum_\alpha\int q_{\rm phys}[\psi_{\alpha,g}]dg.
\tag{30}
$$

The frame obeys $\int|\nabla f_{\alpha,g}|^2dg\le C_a$, including its actual pullback. Every scalar observation and frame derivative is included in $Q_a$. On the actual full low spectral range, or the native full Dirichlet range, with cutoff $e_N\le C_0h^{5/3}$, the whole-row estimate is

$$
\boxed{
Q_a\le\left[e_N\|\mathcal R_a\Pi_{e_N}\|^2
+C_a h^2+e_a(N)\right]\|\psi\|^2,
\qquad \psi\in\operatorname{Ran}\Pi_{e_N}.
}
\tag{31}
$$

Here $e_a(N)$ decays faster than every fixed power at fixed $a$. The spectral factor is the operator norm of the whole actual observation row. It is not replaced by $e_NM_a$ for an individual input vector. An individual observed output need not itself be a spectral vector.

All geometric constants used in (1)–(27) are uniform on these active labels: peeled rank, radius, quadratic gap, selected-symbol gap, corrected selected gap and Slater-graph buffer have one fixed-$a$ bound. A slow invariant cutoff $\chi_{\alpha,g}$ can be chosen with

$$
\chi_{\alpha,g}\eta_{\alpha,g}=\eta_{\alpha,g},\quad
\operatorname{supp}\chi_{\alpha,g}\Subset U_{\alpha,g},\quad
|\nabla\chi_{\alpha,g}|\le C_a.
\tag{32}
$$

To construct it, decrease each safe gap by a fixed factor and enlarge the radius by a fixed amount. The scalar bounds defining this neighborhood have uniform Hilbert–Schmidt directional Lipschitz constants. The inner support therefore has a fixed positive distance $\delta_a$ from its complement. A fixed profile of that distance gives (32). A radial probability mollifier, if desired, preserves the Lipschitz bound by averaging the first weak derivative. Use a fixed outer curvature threshold, not a cutoff at width $s^{-1}$.

This construction is residual-gauge invariant and covariant under spatial rotations and relabeling $g$. The Gaussian/Slater graph section and cutoff can be chosen measurably in the labels. Every slow derivative holds $g$ fixed.

## Common physical window

For a fixed rank $k$, let $H_{s,k}$ be the ordinary physical canonical slow Hamiltonian with the parent parameters (3). The physical Gauss identity gives the same closed quadratic form for every selected unit spinor, hence

$$
S_{k,g}^2=H_{s,k},\qquad
E_{k,N}:=\mathbf1_{[0,\tau_N^2]}(H_{s,k})
=\mathbf1_{[-\tau_N,\tau_N]}(S_{k,g}).
\tag{33}
$$

Thus the symmetric charge window is independent of $g$. Different ranks use their own canonical operators, the same width $\tau_N=c_*\sqrt h$, and the same inherited normalization. Define

$$
\boxed{
(\mathcal T_a\psi)_{\alpha,g}=\xi_{\alpha,g}
=\chi_{\alpha,g}E_{k(\alpha),N}
J_{\alpha,g}^*\mathcal U_{\alpha,g}\psi_{\alpha,g}.
}
\tag{34}
$$

This is a bounded linear family in the direct integral of the ordinary physical canonical spaces. Each factor is a contraction, so $\|\mathcal T_a\psi\|^2\le M_a$. Spectral calculus supplies graph membership and the cutoff restores compact interior slow support. The even vacuum, graph Spin transform and Hamiltonian window retain parity. Gauge equivariance, spatial covariance and Haar integration retain the original physical symmetry sectors as a row. No pointwise substitution $g=g(b)$ is made.

Integrating (2) with its uniform constants gives

$$
\boxed{
\sum_\alpha\int q_{s,k(\alpha)}^{h,s}[\xi_{\alpha,g}]dg
\le 2Q_a+F(a)\frac h{s^3}M_a.
}
\tag{35}
$$

Here $F(a)$ is finite for every fixed $a$, and the estimate holds for $N\ge N_a$. There is no cardinality factor from the continuous frame or the rank partition. With (31) and $M_a\le\|\psi\|^2$, this becomes

$$
\sum_\alpha\int q_{s,k(\alpha)}^{h,s}[\xi_{\alpha,g}]dg
\le\left[2e_N\|\mathcal R_a\Pi_{e_N}\|^2
+F(a)(h/s^3+h^2)+e_a(N)\right]\|\psi\|^2.
\tag{36}
$$

The exponential error has been relabeled after multiplication by fixed constants. This is a complete canonical coefficient-family estimate at the original mass scale, with a universal leading multiplier on the input cutoff.

## Norm capture

The norm estimate can be kept at the squared-error scale. For any orthogonal projection $E$, $0\le\chi\le1$, and $\chi\eta=\eta$,

$$
\begin{aligned}
0\le\|\eta\|^2-\|\chi E\eta\|^2
&=\|(1-E)\eta\|^2
+\|(1-\chi^2)^{1/2}E\eta\|^2\\
&\le2\|(1-E)\eta\|^2.
\end{aligned}
\tag{37}
$$

The last inequality uses $(1-\chi^2)^{1/2}\eta=0$. Applying the intermediate bound (24) and the window (33), then integrating, gives

$$
0\le\sum_\alpha\int
(\|\eta_{\alpha,g}\|^2-\|\xi_{\alpha,g}\|^2)dg
\le C_a(h^{-1}Q_a+s^{-2}M_a).
\tag{38}
$$

The accepted actual vacuum capture, with its cut adjustment, is

$$
0\le M_a-\sum_\alpha\int\|\eta_{\alpha,g}\|^2dg
\le C_a(\lambda^{-1}Q_a+s^{-1}M_a)
+e_a(N)\|\psi\|^2.
\tag{39}
$$

Since $\lambda=hs\ge h$ for large $N$, the assembled conclusion is

$$
\boxed{
0\le M_a-\|\mathcal T_a\psi\|^2
\le C_a(h^{-1}Q_a+s^{-1}M_a)
+e_a(N)\|\psi\|^2.
}
\tag{40}
$$

In particular, comparison with the original observed high-frequency norm and (31) gives

$$
\boxed{
0\le\|H_a\chi_{\rm ann}\psi\|^2-\|\mathcal T_a\psi\|^2
\le C_a(s^{-1}+e_N/h+h)\|\psi\|^2
+e_a(N)\|\psi\|^2.
}
\tag{41}
$$

For $e_N=O(h^{5/3})$ this loss tends to zero. A positive lower bound on the original observed norm therefore passes to this canonical family. Such a lower bound remains an additional premise.

## Slowly shrinking observation

The universal leading constant permits an existence statement beyond a single fixed threshold. Fix the annulus and $C_0$, and choose any sequence $a_j\downarrow0$. For every $j$, the preceding estimates hold for all sufficiently large $N$, with fixed constants $F(a_j),C_{a_j}$ and fixed rank bound $K_{a_j}$. Since

$$
\frac{h/s^3}{h^{5/3}}\asymp h^{1/12}\longrightarrow0,
\qquad s^{-1}+C_0h^{2/3}+h\longrightarrow0,
\tag{41a}
$$

one can choose increasing thresholds $N_j$ such that, for every $N\ge N_j$, the additive term in (36), divided by $h^{5/3}$, and the norm loss in (41) are both at most $1/j$. Include every fixed-$a_j$ validity threshold in $N_j$ and, if desired, require $K_{a_j}/N_j\le1/j$. Define $a_N=a_j$ for $N_j\le N<N_{j+1}$. This sequence depends only on the fixed geometric data and $C_0$, not on the input vector.

For all $e_N\le C_0h^{5/3}$, the resulting actual family obeys uniformly on the corresponding physical spectral range

$$
\boxed{
\begin{aligned}
\sum_\alpha\int q_{s,k(\alpha)}^{h,s}
[(\mathcal T_{a_N}\psi)_{\alpha,g}]dg
&\le\left[2e_N\|\mathcal R_{a_N}\Pi_{e_N}\|^2
+o(h^{5/3})\right]\|\psi\|^2,\\
0\le\|H_{a_N}\chi_{\rm ann}\psi\|^2
-\|\mathcal T_{a_N}\psi\|^2
&\le o(1)\|\psi\|^2.
\end{aligned}
}
\tag{41b}
$$

In particular the leading energy is at most $2C_0h^{5/3}+o(h^{5/3})$ times the input norm squared. This is a canonical form-energy bound by a fixed multiple of the original mass scale along a sufficiently slow decreasing observation threshold; it does not assert spectral support of each output in that smaller window. It gives neither an explicit power law for $a_N$ nor an independent lower bound on $\|H_{a_N}\chi_{\rm ann}\psi\|$.

## Strict canonical mass window

Let $\mathbb H_{s,N}$ be the nonnegative direct-integral canonical Hamiltonian on the output family in (34), with fiber operator $H_{s,k(\alpha)}$ and the inherited parent parameters. Use the exact original mass scale

$$
m_N=hN^{-4/3},\qquad
\frac{m_N}{h^{5/3}}=(1-N^{-2})^{2/3}\longrightarrow1.
\tag{41c}
$$

For fixed $A>0$, define the additional canonical spectral compression

$$
\mathcal Y_{A,N}
=\mathbf1_{[0,A m_N]}(\mathbb H_{s,N})
\mathcal T_{a_N}\Pi_{e_N}.
\tag{41d}
$$

Its output has strict spectral support in $[0,A m_N]$. Spectral calculus gives
$\|(1-\mathbf1_{[0,A m_N]}(\mathbb H_{s,N}))\mathcal T_{a_N}\psi\|^2
\le (A m_N)^{-1}q_{\mathbb H_s}[\mathcal T_{a_N}\psi]$.
Consequently (41b) implies, for $\psi\in\operatorname{Ran}\Pi_{e_N}$,

$$
\boxed{
\begin{aligned}
\|\mathcal Y_{A,N}\psi\|^2
&\ge\|H_{a_N}\chi_{\rm ann}\psi\|^2
-\frac{2e_N}{A m_N}
\|\mathcal R_{a_N}\Pi_{e_N}\|^2\|\psi\|^2
-o(1)\|\psi\|^2,\\
q_{\mathbb H_s}[\mathcal Y_{A,N}\psi]
&\le\left[2e_N\|\mathcal R_{a_N}\Pi_{e_N}\|^2
+o(m_N)\right]\|\psi\|^2.
\end{aligned}
}
\tag{41e}
$$

The exact factor $e_N/m_N$ is retained, so no replacement of the original mass normalization is hidden in this statement. If the observed norm has a fixed positive lower bound, choosing a sufficiently large fixed $A$ retains positive norm. That observation premise is still required. The extra spectral projection preserves ordinary physical Gauss and the canonical symmetry representation, but may lose compact slow support and support inside the geometric gap patch. No such spatial support is asserted for $\mathcal Y_{A,N}\psi$, and strict canonical spectral support does not imply a point-spectrum atom.

## Scope and source

The complete fixed-channel quadratic transfer and its actual fixed-$a$ scalar-family assembly are closed at the mass scale by the new row estimate (19). The proof retains actual variable coefficients, the native complementary inverse, Gaussian phase, Slater polarization, full Gauss/density terms and graph Spin rotation. The parent parameters are unchanged. A single real selected charge gives the full canonical physical form after the ordinary Gauss constraint is established; no common fast kernel of sixteen charges is required.

The result does not supply a positive observed high-frequency norm, an explicit uniform rate as $a\to0$, or a mass theorem after independently renormalizing the child ranks or radii. The shrinking statement is only the sufficiently slow diagonal choice above. Filtering and the safe cutoff can weaken sharper original support properties; the theorem claims only the support and form properties stated above. It does not establish a positive point-spectrum atom or resolve the original finite-mass accumulation question.

The unit ENTRY was read in full. Two existing helpers were reused for the complete pair-row contraction and the actual scalar-family assembly; neither spawned further agents. Their full derivations were read before synthesis. The root and spinor-budget source derivation is recorded in the linked new pair-source note. The accepted earlier interfaces were used without independent re-audits.

No external literature, numerical research computation, other research unit, partner-local or partner-linked source, excluded batch-30 material, or forum exchange was used. This task edited only this new note. Textual formula and local-link checks are separate from mathematical validation; this direct derivation remains subject to independent review.

## Fifty-seventh-batch continuation

The [corrected capture theorem](core-quadratic-vacuum-compatibility.md) retains the actual pair lift before the final coefficient filter. Its simultaneous spinor capture gives a complete weighted block-curvature moment on the original paid physical support, with error $C_a(Q_a/\lambda+s^{-2}M_a)$. The canonical mass theorem above remains unchanged; the new spatial conclusion is not assigned to the final filtered coefficient.
