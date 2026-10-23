# Free physical connected vertex bound

The connected quartic–quartic and Yukawa–Yukawa–quartic Wick terms have planar size after integration against the exact free singlet holonomy law. Their ordered time integrals are \(O(\tau N^2)\), uniformly for \(\tau\ge\log4\). The associated mixed contact operator also obeys

\[
\boxed{
\left\langle[T,[T,V]]\right\rangle_{N,q}
=\frac{1536}{5}(N^2-1)+O(qN^2),
\qquad N\ge2,\quad 0\le q\le\frac14.
}
\tag{1}
\]

The connected Wick estimates are conditional on holonomy before averaging. The covariance of their conditional means is a separate contribution to the physical logarithm; the exact separation is recorded below.

The [entry](../ENTRY.md) was read in full. The normalization is that of [free interaction coefficient](free-interaction-coefficient.md), and the color-count method extends the [thermal nested bound](free-yukawa-thermal-nested-bound.md). The only singular-propagator input is the [uniform free holonomy pair moment](free-holonomy-antipodal-moment.md). These deductions have not undergone independent review.

## Vertex and conditional trace

Put \(d=N^2-1\), normalize \(\operatorname{tr}(t^at^b)=\delta_{ab}\), and define the traceless matrix fields

\[
y_I=\frac{a_I+a_I^\dagger}{\sqrt2},
\qquad
p_I=\frac{a_I-a_I^\dagger}{i\sqrt2},
\qquad
\psi_\alpha=\sum_a\psi_\alpha^at^a.
\]

The physical interaction in oscillator variables is \(\sqrt gF+gV\), where

\[
\begin{aligned}
F&=\frac1{\sqrt N}\sum_{I,\alpha,\beta}
\Gamma^I_{\alpha\beta}
\operatorname{tr}(y_I\psi_\alpha\psi_\beta),\\
V&=-\frac1{4N}\sum_{I,J}\operatorname{tr}[y_I,y_J]^2\\
&=\frac1{2N}\sum_{I,J}
\left[\operatorname{tr}(y_I^2y_J^2)
-\operatorname{tr}(y_Iy_Jy_Iy_J)\right].
\end{aligned}
\tag{2}
\]

All matrix-entry boson coordinates at one time commute, which justifies the cyclic rearrangement in the last line. Each \(F\) term is a cubic single-trace vertex with coefficient \(N^{-1/2}\); each \(V\) term is a quartic single-trace vertex with coefficient of order \(N^{-1}\). The flavor counts and all remaining coefficients are independent of rank.

For \(q=e^{-\tau}\), let \(\langle\cdot\rangle_U\) be the normalized full boson–fermion trace with insertion \(q^QU_{\mathrm B}U_{\mathrm F}\). The physical free expectation is

\[
\langle O\rangle_{N,q}
=\mathbb E_{\mu_{N,q}}\langle O\rangle_U,
\qquad
d\mu_{N,q}
=\frac{\det(1+\operatorname{Ad}U)^8
\det(1-q\operatorname{Ad}U)^{-9}}
{\operatorname{Tr}(P_{\mathrm{phys}}q^Q)}\,dU.
\tag{3}
\]

This measure is positive. The conditional insertion functional need not be positive for general time-ordered or fermionic observables. The character-zero set is excluded when writing normalized conditional traces; the estimates below make their averaged insertions integrable across it.

Write \(\mathcal T_E\) for Euclidean time ordering, with later times on the left. Composite Yukawa vertices have even fermion parity, so permuting complete vertices in time ordering introduces no fermion sign. The field contractions inside a vertex product still carry their usual Wick signs.

## Ordered propagator

Diagonalize \(U\), and put \(z=e^{i(\theta_i-\theta_j)}\). Choose the convention \(Ua_{ij}U^{-1}=z a_{ij}\). For \(0\le\Delta=t-s\le\tau\), the root scalar in the ordered covariance of \(y_{ij}(t)\) and \(y_{ji}(s)\) is

\[
G_\Delta(z)
=\frac12\left[
\frac{e^{-\Delta}}{1-qz^{-1}}
+\frac{qe^\Delta z}{1-qz}
\right].
\tag{4}
\]

The opposite matrix orientation replaces \(z\) by \(z^{-1}\). In particular,

\[
G_0(z)=\frac{1-q^2}{2|1-qz|^2},
\qquad
G_\tau(z)=zG_0(z).
\]

The latter identity keeps the holonomy in the thermal endpoint relation. Define

\[
w_\tau(s)
=\frac{e^{-s}+e^{-(\tau-s)}}{2(1-q)},
\qquad
b_q=\frac{1+q}{2(1-q)}.
\tag{5}
\]

The useful bounds and normalization are

\[
\boxed{
|G_s(z)|\le w_\tau(s)\le b_q\le\frac56,
\qquad
w_\tau(\tau-s)=w_\tau(s),
\qquad
\int_0^\tau w_\tau(s)\,ds=1,
}
\tag{6}
\]

valid for \(0<q\le1/4\). The upper bound follows because the convex function \(e^{-s}+qe^s\) is at most \(1+q\) between its two equal endpoint values. Periodic symmetry then gives

\[
\int_0^\tau w_\tau(|t-u|)\,dt=1
\quad\text{for every }u\in[0,\tau].
\tag{7}
\]

There is no free fermion time evolution. Its root covariance, with the two possible orientations, has scalar

\[
g_\pm(\delta)=\frac1{1+e^{\pm i\delta}},
\qquad
|g_\pm(\delta)|
=\frac12\left|\sec\frac\delta2\right|.
\tag{8}
\]

Every color propagator, bosonic or fermionic, retains the traceless correction:

\[
\mathcal P_f(ij;kl)
=\delta_{il}\delta_{jk}f(\theta_i-\theta_j)
-\frac{f(0)}N\delta_{ij}\delta_{kl}.
\tag{9}
\]

The scalar-subtraction coefficient has the same time envelope as the crossed coefficient. Thus the color expansion does not weaken the time estimates.

## Exact connected subtraction

The conditional one-point function

\[
v(U)=\langle V(t)\rangle_U
\tag{10}
\]

is independent of \(t\), because the free density and gauge insertion commute with the free Hamiltonian. Boson parity gives \(\langle F(t)\rangle_U=0\) and \(\langle\mathcal T_E F(t)V(s)\rangle_U=0\). Define

\[
\begin{aligned}
c_{VV}(t,s;U)
&=\langle\mathcal T_E V(t)V(s)\rangle_U-v(U)^2,\\
f_{FF}(t,s;U)
&=\langle\mathcal T_E F(t)F(s)\rangle_U,\\
c_{FFV}(t,s;u;U)
&=\langle\mathcal T_E F(t)F(s)V(u)\rangle_U
-f_{FF}(t,s;U)v(U).
\end{aligned}
\tag{11}
\]

These subtractions remove exactly the Wick diagrams disconnected on their labeled interaction vertices. For \(VV\), the only disconnected partition isolates the two quartic vertices. For \(FFV\), the only possible nonzero disconnected partition is the two Yukawa vertices together and the quartic vertex separately. Any component containing one \(F\) and no other \(F\) has an odd number of boson fields and vanishes. The product in the subtraction retains the time order of the two Yukawa insertions. These statements hold before Haar integration and do not use a physical boson–fermion factorization.

## Color and inverse moment

A connected \(VV\) contraction has two quartic vertices and four edges; a connected \(FFV\) contraction has two cubic vertices, one quartic vertex, and five edges. In each case the number of color faces for crossed propagators is at most four:

\[
\begin{array}{c|c|c|c|c}
\text{word}&\text{vertices}&\text{edges}&\text{faces}\le E-V+2&\text{vertex factor}\\ \hline
VV&2&4&4&N^{-2}\\
FFV&3&5&4&N^{-2}.
\end{array}
\tag{12}
\]

This is Euler's formula for the connected ribbon graph formed by the cyclic trace vertices. Self-contractions are included. Each use of the second term in (9) costs \(N^{-1}\) and can increase the face count by at most one: its edge transposition is replaced by the identity in the face permutation. Thus a term with \(s\) scalar subtractions still has net color factor at most \(N^{4+s}N^{-s}N^{-2}=N^2\).

No fermion propagator appears in \(VV\). A graph contributing to \(FFV\) has two fermion propagators. Set

\[
M_2=
\sup_{N\ge2}\sup_{0\le q\le1/4}
\mathbb E_{\mu_{N,q}}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^2<\infty.
\tag{13}
\]

For every fixed assignment of face labels, Cauchy–Schwarz bounds the expectation of its two inverse-cosine factors by \(M_2\). The pairs may coincide or share labels; equal labels give a bounded factor. Permutation invariance supplies the same bound for every distinct pair. This controls each index assignment before the at-most-\(N^2\) color sum is taken. A maximum over all eigenvalue pairs is never introduced.

There are finitely many flavor choices, cyclic vertex words, Wick pairings, and scalar-subtraction choices at these fixed orders. Their number is independent of rank. Therefore rank-independent constants \(A_V,A_M\) exist such that

\[
\begin{aligned}
\mathbb E_{\mu_{N,q}}|c_{VV}(t,s;U)|
&\le A_VN^2 b_q^3 w_\tau(|t-s|),\\
\mathbb E_{\mu_{N,q}}|c_{FFV}(t,s;u;U)|
&\le A_MM_2N^2 b_q
w_\tau(|t-u|)w_\tau(|s-u|).
\end{aligned}
\tag{14}
\]

Here is the time count giving these particular envelopes. A connected \(VV\) pairing has either two or four cross-vertex boson edges. If their number is \(k\), its envelope is \(b_q^{4-k}w_\tau(|t-s|)^k\), which is at most \(b_q^3w_\tau(|t-s|)\). In a connected \(FFV\) pairing, each of the two Yukawa boson legs must attach to the quartic vertex; pairing them with each other would isolate \(V\). The remaining two boson legs at \(V\) pair internally, yielding the second envelope in (14). The fermion factors have no time dependence.

The first line of (14) also holds pointwise in \(U\), with the same constant, because all its propagators are bosonic. At equal time the twisted position covariance is a real positive Gaussian covariance, so

\[
\boxed{
0\le \operatorname{Var}_U(V)
=c_{VV}(t,t;U)
\le A_Vb_q^4N^2\le A_VN^2.
}
\tag{15}
\]

## Time integral and physical covariance

Let \(\Delta_k(\tau)=\{0<t_k<\cdots<t_1<\tau\}\). Integrating (14), and using (7), proves

\[
\boxed{
\begin{aligned}
\int_{\Delta_2(\tau)}
\mathbb E_{\mu_{N,q}}|c_{VV}(t_1,t_2;U)|\,dt
&\le\frac{A_V}{2}\tau N^2,\\
\sum_{\text{three positions of }V}
\int_{\Delta_3(\tau)}
\mathbb E_{\mu_{N,q}}|c_{FFV}(t_F,t'_F;t_V;U)|\,dt
&\le\frac{A_MM_2}{2}\tau N^2.
\end{aligned}
}
\tag{16}
\]

The factors \(1/2\) follow from the symmetry between the two identical vertices. Equivalently, the first ordered integral is half its full time-square integral; the sum over three positions of \(V\) is half the full cube integral with two labeled \(F\)'s. Formula (16) retains all possible relative time positions.

For clarity, define the conditional second Yukawa coefficient and the two conditional connected integrals by

\[
\begin{aligned}
Y_2(U)&=\int_{\Delta_2(\tau)}f_{FF}(t_1,t_2;U)\,dt,\\
J_{VV}(U)&=\int_{\Delta_2(\tau)}c_{VV}(t_1,t_2;U)\,dt,\\
J_{FFV}(U)&=\sum_{\text{three positions of }V}
\int_{\Delta_3(\tau)}c_{FFV}(t_F,t'_F;t_V;U)\,dt.
\end{aligned}
\tag{17}
\]

The disconnected mixed integral is exactly \(\tau v(U)Y_2(U)\): insert the time of \(V\) anywhere in \([0,\tau]\) while keeping the two Yukawa times ordered. Consequently the \(VV\) and \(FFV\) portions of the physical logarithmic \(g^2\) coefficient are, respectively,

\[
\boxed{
\mathbb E_\mu J_{VV}
+\frac{\tau^2}{2}\operatorname{Var}_\mu(v),
\qquad
-\mathbb E_\mu J_{FFV}
-\tau\operatorname{Cov}_\mu(Y_2,v).
}
\tag{18}
\]

The covariance in (18) is the ordinary bilinear covariance \(\mathbb E(Y_2v)-\mathbb E(Y_2)\mathbb E(v)\), as appropriate for the coefficient expansion. Formula (18) identifies what remains after the conditional connected diagrams have been bounded. In particular, the exact equal-time total variance is

\[
\operatorname{Var}_{N,q}(V)
=\mathbb E_\mu\operatorname{Var}_U(V)
+\operatorname{Var}_\mu(v).
\tag{19}
\]

The [quartic holonomy mean bound](free-quartic-holonomy-mean.md) proves \(\operatorname{Var}_\mu(v)\le C_Vq^2N^2\) for \(0\le q\le1/32\). Together with (15), this establishes the actual physical estimate \(\operatorname{Var}_{N,q}(V)\le(A_V+C_Vq^2)N^2\) on that interval.

## Mixed contact

The displacement generator appearing in the exact mixed coefficient is

\[
T=\frac{C^\dagger-C}{\sqrt{2N}}
=-\frac i{\sqrt N}\sum_i p_iB_i,
\qquad
\mathcal B_V=[T,[T,V]].
\tag{20}
\]

It is convenient to retain the original two cubic \(p\psi\psi\) vertices and the quartic \(y\) vertex when counting contractions. Expand them by normal ordering relative to boson vacuum and the maximally mixed fermion state. Initial internal contractions in the quartic vertex are allowed and retain their original vertex label.

In each commutator the term with no cross-contraction cancels, because all three vertices have even fermion parity. The first bracket therefore attaches its cubic vertex to \(V\), and the second bracket attaches the other cubic vertex to this connected component. Every surviving completed graph is connected on the three original vertices, with five edges. The color count in the second line of (12) applies unchanged, including all scalar subtractions.

At equal time, the \(yy\), \(pp\), \(yp\), and \(py\) twisted covariances have root magnitudes at most \(b_q\); their differences from vacuum have magnitudes at most \(q/(1-q)\). For example,

\[
\begin{aligned}
\langle y_{ij}y_{ji}\rangle_U
&=\langle p_{ij}p_{ji}\rangle_U
=\frac12\left[\frac1{1-qz^{-1}}+\frac{qz}{1-qz}\right],\\
\langle p_{ij}y_{ji}\rangle_U
&=\frac1{2i}\left[\frac1{1-qz^{-1}}-\frac{qz}{1-qz}\right],
\end{aligned}
\tag{21}
\]

with the common traceless correction understood. There are at most two remaining fermion propagators, controlled by (13). The same finite graph count thus gives \(|\langle\mathcal B_V\rangle_{N,q}|\le A_BM_2N^2\), for a rank-independent constant \(A_B\).

There is a uniform occupation improvement. Let \((\mathcal B_V)_0\) be the boson-vacuum compression. In the normal-order expansion, diagrams with no residual boson covariance give precisely its expectation in the current fermion marginal \(\omega_{N,q}\). Every other diagram contains at least one residual boson covariance, of magnitude at most \(q/(1-q)\), including its scalar-subtraction part. The connected color count and the pair moment therefore prove

\[
\boxed{
\left|\langle\mathcal B_V\rangle_{N,q}
-\omega_{N,q}((\mathcal B_V)_0)\right|
\le A'_BM_2 qN^2,
\qquad 0\le q\le\frac14.
}
\tag{22}
\]

## Contact vacuum value

The normalization in (1) follows directly from the coordinate commutator. Write \(V_i=\partial_iV\) and \(V_{ij}=\partial_i\partial_jV\). Since \([p_i,y_j]=-i\delta_{ij}\),

\[
\mathcal B_V
=\frac1N\sum_{i,j}V_{ij}B_jB_i
+\frac iN\sum_{i,j}V_i p_j[B_j,B_i].
\tag{23}
\]

In the boson vacuum, \(\langle V_i p_j\rangle=i\langle V_{ij}\rangle/2\), by Gaussian integration by parts with variance \(1/2\). Its contraction with the antisymmetric commutator is zero. The quartic Hessian expectation in these scaled coordinates is

\[
\langle V_{ij}\rangle_{\mathrm{vac}}=8\delta_{ij}.
\tag{24}
\]

For example, contracting the color expression for \(V\) uses \(\sum_{b,c}f^{abc}f^{a'bc}=2N\delta_{aa'}\). For a given spatial flavor there are eight other flavors and two ordered placements in the quartic sum, each contributing \(\delta_{ij}/2\). Cross-flavor Hessian entries have vanishing vacuum expectation. This proves (24), and hence

\[
\boxed{(\mathcal B_V)_0=\frac8N S,\qquad S=\sum_iB_i^2.}
\tag{25}
\]

The exact flavor covariance and the free gauge-Casimir bound give

\[
\begin{aligned}
\omega_{N,q}((\mathcal B_V)_0)
&=\frac{1536}{5}d-\frac{24}{5N}C(q),\\
0\le C(q)&\le18Nd\frac q{(1-q)^2}.
\end{aligned}
\tag{26}
\]

Combining (22) and (26) proves (1). For example, the difference from the displayed vacuum value is at most

\[
\left(A'_BM_2+\frac{768}{5}\right)qN^2
\quad\text{for }0\le q\le\frac14,
\tag{27}
\]

where \(d\le N^2\) was used only in this final constant.

## Quartic charge and vacuum gain

Decompose the quartic operator by oscillator charge,

\[
V=\sum_{r\in\{-4,-2,0,2,4\}}V_r,
\qquad [Q,V_r]=rV_r,
\qquad V_r^\dagger=V_{-r}.
\tag{28}
\]

The charge projection is the normalized Fourier average of \(e^{i\varphi Q}Ve^{-i\varphi Q}\); its phases have modulus one and do not change the preceding color counts. The conditional mean of every nonzero charge vanishes, so \(\langle V_0\rangle_U=v(U)\).

Vacuum normal ordering gives

\[
V=9d+4\sum_i:y_i^2:+:V:,
\qquad
V_0=9d+4Q+(:V:)_0.
\tag{29}
\]

Here \(:V:\) is the fully normal-ordered quartic polynomial with its original coefficients. For example, \(\Delta V=16\sum_i y_i^2\) and \(\Delta^2V=288d\), so Wick's formula with covariance \(1/2\) gives (29). Every monomial of \(V_0-9d\) therefore contains at least one creator and one annihilator.

Consider the conditional connected variance of two such vertices. A contraction using only vacuum covariances cannot pair the annihilators of the rightmost normal-ordered monomial: its internal contractions have been removed, and a creator to its left has zero vacuum contraction with it. Every surviving complete contraction consequently contains a residual boson covariance. The disconnected diagrams cancel against the square of the conditional mean. Keeping the internal canonical contractions of (29) attached to their original quartic vertices, the connected color count remains \(E=4\), \(V=2\), with vertex factor \(N^{-2}\). Since each residual boson covariance is at most \(q/(1-q)\), this proves the pointwise estimate

\[
\left|\langle V_0^2\rangle_U-v(U)^2\right|
\le A_0qN^2,
\qquad 0\le q\le\frac14.
\tag{30}
\]

Conditional positivity is not needed here. Averaging (30), and then using the holonomy variance bound after (19), gives the actual positive-state result

\[
\boxed{
0\le\operatorname{Var}_{N,q}(V_0)\le C_0qN^2,
\qquad N\ge2,\quad 0\le q\le\frac1{32}.
}
\tag{31}
\]

The nonzero-charge commutators have a similar gain. The zero cross-contraction terms cancel in \([V_{-r},V_r]\), so every remaining graph connects its two original quartic vertices. The terms with no residual boson covariance give its vacuum scalar, while every other term contains a factor bounded by \(q/(1-q)\). Thus, for \(r=2,4\),

\[
\left|\langle[V_{-r},V_r]\rangle_{N,q}
-\|V_r|0_{\mathrm B}\rangle\|^2\right|
\le A_rqN^2,
\qquad 0\le q\le\frac14.
\tag{32}
\]

The vacuum constants are exact. Equation (29) gives \(V_2|0\rangle=2\sum_i(a_i^\dagger)^2|0\rangle\), whose squared norm is \(72d\). For the four-boson component, write

\[
V_4=\frac1{8N}\sum_{I<J}
f^{abe}f^{cde}
a_{Ia}^\dagger a_{Ic}^\dagger
a_{Jb}^\dagger a_{Jd}^\dagger.
\]

Different unordered flavor pairs are orthogonal. For each pair the four creator-annihilator Wick matchings have color contractions \(4N^2d,2N^2d,2N^2d,4N^2d\), respectively. The mixed contraction is \(\sum_{e,e'}\operatorname{tr}(T_eT_{e'}T_eT_{e'})=2N^2d\), by \(\sum_eT_eT_{e'}T_e=-NT_{e'}\). Multiplying their sum by \((8N)^{-2}\) and by the \(36\) unordered flavor pairs gives

\[
\|V_2|0\rangle\|^2=72d,
\qquad
\|V_4|0\rangle\|^2=\frac{27}{4}d.
\tag{33}
\]

It follows from (32) that

\[
\boxed{
\sum_{r=2,4}\frac1r\langle[V_{-r},V_r]\rangle_{N,q}
=\frac{603}{16}d+O(qN^2),
\qquad 0\le q\le\frac14.
}
\tag{34}
\]

The exact quartic-only logarithmic coefficient is

\[
a_{VV,N}(\tau)
=\frac{\tau^2}{2}\operatorname{Var}_{N,q}(V_0)
+\tau\sum_{r=2,4}\frac1r
\langle[V_{-r},V_r]\rangle_{N,q}.
\tag{35}
\]

To obtain (35), use charge conservation and \(\langle V_rV_{-r}\rangle=q^r\langle V_{-r}V_r\rangle\) in the ordered two-point integral. Each nonzero-charge pair has time integral \(\tau(1-q^r)/r\), which multiplies \(\langle V_{-r}V_r\rangle\). Combining (31) and (34) proves the uniform quartic vacuum form

\[
\boxed{
a_{VV,N}(\tau)
=\frac{603}{16}\tau d
+O\!\left(q(\tau^2+\tau)N^2\right),
\qquad q=e^{-\tau}\le\frac1{32}.
}
\tag{36}
\]

## Scope

The estimates preserve the prescribed free singlet state and all relative Euclidean time orders. They bound the conditional connected \(VV\) and \(FFV\) terms, the conditional equal-time quartic variance, and the full mixed contact term. The holonomy covariance in (18), or an equivalent physical covariance in a commutator representation, requires its own argument. These results do not establish a limit of the physical \(g^2\) coefficient, a uniform interacting remainder, or the fixed-mass planar limit.
