# Core-frequency form return

The full-frequency positive return can be converted into a positive normal form with an actual mass-scale form bound and exact global mass-window support, without putting an original-packet projection at the output. The modification averages the actual return under the sixteen physical supercharge flows. A nonnegative averaging kernel with compact Fourier support limits the signed-charge energy transfer. The original separated source window and all source labels survive in an explicit factorization.

The modified operator reconstructs the compact annular observation with error $O((1+\gamma^{-1})h^{1/6})$ and maps the original window $[0,\Lambda m_N]$ into $[0,(\sqrt\Lambda+\gamma)^2m_N]$. Here $\gamma>0$ is adjustable. Its output has a rapidly decreasing spatial tail at length $h/(\gamma\sqrt{m_N})$ around the original annulus. This fifty-eighth-batch result strengthens the accepted [source return](core-frequency-source-return.md) by changing the return operator. It does not claim a new graph bound for the unchanged sharp return.

## Setting and accepted source

Use the actual global physical Hilbert space and

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
m_N=hN^{-4/3}\asymp h^{5/3},\qquad
\Pi=1_{[0,\Lambda m_N]}(L).
\tag{1}
$$

Fix the same real radial cutoff $0\le\chi\le1$ supported in a compact annulus $x_-\le|y|\le x_+$ with $x_->0$. Write $S=\operatorname{supp}\chi$. All errors are in the unnormalized input norm.

Retain the accepted dyadic labels

$$
\Theta_j=\theta_j(s\mu),\qquad a_j=2^j/s,\qquad
w_j=(sa_j)^{-1/2},\qquad \sum_j\Theta_j^2=1,
\tag{2}
$$

and the positive-potential cutoff $\rho(V)$ from the preceding construction. In particular $\rho=1$ on a fixed good interval and vanishes near $V=0$ and above a fixed larger potential value. The actual packet observes $1-\rho$ only with exponentially small norm.

The full-frequency, sixteen-charge column is

$$
A_{\alpha j}
=\tfrac14\Theta_j\chi\rho(V)U_\alpha,\qquad
U_\alpha=\frac{t_\alpha}{\sqrt{2V}},\qquad
\mathcal A u=(A_{\alpha j}u)_{\alpha,j},
\qquad
F=\chi^2\rho(V)^2,
\tag{3}
$$

where the cutoff product is extended by zero at $V=0$. Its exact identities are

$$
A_{\alpha j}^*=A_{\alpha j},\qquad
\mathcal A^*\mathcal A=F,\qquad 0\le F\le I.
\tag{4}
$$

Choose the established separated source projections

$$
P_j=1_{[h^{4/3},\,h^{2/3}\sqrt{sa_j}]}(L),\qquad
\mathcal P=\bigoplus_{\alpha,j}P_j,\qquad
\Omega=\mathcal A^*\mathcal P\mathcal A.
\tag{5}
$$

Each active source interval is contained in

$$
[h^{4/3},C h^{13/24}].
\tag{6}
$$

The lower endpoint divided by $m_N$ tends to infinity. All labels are retained; there is no selected configuration-frequency band.

The preceding theorem supplies the following actual operator bounds:

$$
\begin{aligned}
0\le\Omega&\le F\le I,\qquad
\|(1-\mathcal P)\mathcal A\Pi\|^2\le Ch^{1/3},\\
\|(\Omega-\chi^2)\Pi\|&\le Ch^{1/6},\qquad
\|(F-\chi^2)\Pi\|\le e_N,\qquad
e_N\le Ce^{-c\sqrt{N(N^2-1)}}.
\end{aligned}
\tag{7}
$$

Also $\Omega=1_S\Omega=\Omega1_S$. The return is physical, Spin(9)-equivariant, and even in fermion parity. These are accepted inputs, not new assumptions about the probability of annular observation.

## Actual charge and scalar commutator

Each actual self-adjoint global physical supercharge satisfies

$$
Q_\beta^2=L,\qquad
\operatorname{Dom}Q_\beta=\operatorname{Dom}L^{1/2},
\qquad \beta=1,\ldots,16.
\tag{8}
$$

In Cartesian coordinates its principal part is

$$
Q_\beta=-ih\sum_{i,a}c(E_{ia}e_\beta)\partial_{y_i^a}
       +c(Be_\beta),
\qquad E_{ia}v=e_a\otimes\gamma^iv.
\tag{9}
$$

Here $c(z)^*=c(z)$ and $c(z)^2=|z|^2I$; the matrices $\gamma^i$ obey the real Euclidean Clifford relation. The polynomial potential coefficient $B$ is the actual BFSS coefficient from the [complete charge calculation](core-force-packet.md#actual-cartesian-charge). Its term in (9) is Hermitian and commutes with scalar multiplication.

For every real Lipschitz scalar $f$ with bounded derivative, the coefficient identity

$$
\left|\sum_{i,a}(\partial_{y_i^a}f)E_{ia}e_\beta\right|^2
=|\nabla f|^2
\tag{10}
$$

follows by symmetrizing the gamma matrices at each color index. Therefore

$$
[Q_\beta,f]
=-ih\,c\!\left(\sum_{i,a}(\partial_{y_i^a}f)E_{ia}e_\beta\right),
\qquad
[Q_\beta,f]^*[Q_\beta,f]=h^2|\nabla f|^2I.
\tag{11}
$$

This is uniform in rank, dimension, and charge label. In particular

$$
\|[Q_\beta,\chi^2]\|\le C_\chi h.
\tag{12}
$$

The scalar cutoff preserves the original Gauss constraint. Equation (8) gives a common physical form domain and unitary groups commuting with every spectral projection of $L$.

The unchanged $\Omega$ does not inherit (12) automatically. On a common smooth core, writing $A=A_{\alpha j}$ and using $[Q_\beta,P_j]=0$ gives the exact formal identity

$$
[Q_\beta,\Omega]
=\sum_{\alpha,j}
\bigl(\{Q_\beta,A_{\alpha j}\}P_jA_{\alpha j}
-A_{\alpha j}P_j\{Q_\beta,A_{\alpha j}\}\bigr).
\tag{13}
$$

The anticommutator with the matrix multiplier has a first-order part. If $\sigma_\beta(\xi)=h\,c(v_\beta(\xi))$ and $U_\alpha=c(u_\alpha)$, its principal coefficient contains
$\{\sigma_\beta(\xi),U_\alpha\}=2h\langle v_\beta(\xi),u_\alpha\rangle I$. Thus it is not a scalar multiplier commutator of the form (11). For $P_j=I$, the full sum cancels to $[Q_\beta,F]$; an inserted spectral filter separates those terms. The norm-small source defect in (7) alone does not control their graph norms. No failure of the desired raw estimate is asserted.

## Positive transfer filter

Choose a nonzero real even $g\in C_c^\infty((-1/2,1/2))$. Let

$$
G(t)=\frac1{2\pi}\int e^{it\sigma}g(\sigma)\,d\sigma,\qquad
k(t)=\frac{|G(t)|^2}{\int_{\mathbb R}|G(\tau)|^2\,d\tau}.
\tag{14}
$$

Then $k$ is nonnegative, even, and Schwartz, with

$$
\int k(t)\,dt=1,\qquad
\widehat k(\xi)=\int e^{-it\xi}k(t)\,dt,\qquad
\operatorname{supp}\widehat k\subset[-1,1].
\tag{15}
$$

The support follows from convolution of the two compactly supported Fourier factors in (14). Put $M_1=\int|t|k(t)\,dt<\infty$.

For $\gamma>0$ define

$$
r=\gamma\sqrt{m_N},\qquad
U_\beta(t)=e^{itQ_\beta/r},
\tag{16}
$$

and introduce the positive averaging map

$$
\mathscr K_{\beta,r}(B)
=\int_{\mathbb R}k(t)U_\beta(t)B U_\beta(t)^*\,dt,
\qquad
\widetilde\Omega_r
=\frac1{16}\sum_{\beta=1}^{16}\mathscr K_{\beta,r}(\Omega).
\tag{17}
$$

The integrals are strong operator integrals, or equivalently integrals of bounded sesquilinear forms. They define bounded operators with norm at most $\|B\|$. Positivity and (7) imply

$$
0\le\widetilde\Omega_r\le I.
\tag{18}
$$

No spectral projection at the output occurs in (17).

## Symmetry and exact source factorization

The finite charge average in (17) preserves Spin(9). To see its invariant form directly, put

$$
C_t=\cos(t\sqrt L/r),\qquad
J_t=\frac{\sin(t\sqrt L/r)}{\sqrt L},\qquad
B_{\beta t}=Q_\beta J_t.
\tag{19}
$$

At zero energy define $J_t=t/r$. The operators $B_{\beta t}$ are bounded self-adjoint contractions; the zero-energy value is killed by $Q_\beta$. Equation (8) gives

$$
U_\beta(t)=C_t+iB_{\beta t},\qquad
\frac1{16}\sum_\beta B_{\beta t}^2=\sin^2(t\sqrt L/r).
\tag{20}
$$

The odd-in-$t$ cross terms vanish against $k$. Hence

$$
\boxed{\quad
\widetilde\Omega_r
=\int k(t)\left[
C_t\Omega C_t+\frac1{16}\sum_{\beta=1}^{16}
B_{\beta t}\Omega B_{\beta t}
\right]dt.
\quad}
\tag{21}
$$

Under Spin(9), the vector $(Q_\beta)_\beta$ transforms by an orthogonal spin matrix and $L$ is invariant. The quadratic sum in (21) is therefore invariant. The two odd factors in each second term also preserve even fermion parity. All operators act on the original physical Gauss space. No rotation sector or fermion parity has been removed.

For the source factorization, give the $(\beta,t)$ variables the probability measure
$16^{-1}\sum_{\beta=1}^{16}k(t)\,dt$ and define the enlarged analysis column by

$$
(\widehat{\mathcal A}_r u)_{\beta,t;\alpha,j}
=A_{\alpha j}U_\beta(t)^*u,
\qquad
\widehat{\mathcal P}=\bigoplus_{\beta,t;\alpha,j}P_j.
\tag{22}
$$

This is a measurable bounded column with $\|\widehat{\mathcal A}_r\|\le1$. Its adjoint is taken using the stated probability measure. Direct multiplication gives

$$
\boxed{\qquad
\widetilde\Omega_r
=\widehat{\mathcal A}_r^*
\widehat{\mathcal P}\widehat{\mathcal A}_r.
\qquad}
\tag{23}
$$

Thus every source component still passes through the original interval in (5), and hence through (6). The original sixteen source labels $\alpha$ and every dyadic label $j$ are retained. The extra charge and time labels describe the positive average; their normalization introduces no count factor.

Since $U_\beta(t)$ commutes with $\Pi$, the actual source estimate (7) applies to every evolved input. In particular

$$
\|(1-\widehat{\mathcal P})\widehat{\mathcal A}_r\Pi\|^2
\le Ch^{1/3}.
\tag{24}
$$

Before $P_j$, each component in (22) is supported in $S$ because $A_{\alpha j}$ is. After $P_j$, compact spatial or configuration-frequency support is not asserted.

## Form domain

The time average has a direct graph estimate which does not assume any graph bound for $\Omega$. Fix one charge $Q=Q_\beta$ and put $T=\mathscr K_{\beta,r}(B)$ for an arbitrary bounded $B$. Integration by parts gives the bounded weak commutator

$$
[Q,T]
=ir\int k'(t)e^{itQ/r}B e^{-itQ/r}\,dt,
\qquad
\|[Q,T]\|\le r\|k'\|_1\|B\|.
\tag{25}
$$

For the domain justification, take $f,g\in\operatorname{Dom}Q$. The scalar function
$\langle e^{-itQ/r}f,B e^{-itQ/r}g\rangle$ is differentiable because only the two domain vectors are differentiated. After integration by parts, the difference
$\langle Qf,Tg\rangle-\langle f,TQg\rangle$ equals pairing with the bounded right side of (25). Since $Q^*=Q$, this proves $Tg\in\operatorname{Dom}Q$ and the asserted commutator identity there. The rapid decay of $k$ removes the boundary term.

Taking $B=\Omega$ and using (8), each summand in (17) maps the physical form domain into itself. The triangle inequality in the common form graph norm yields

$$
\boxed{\quad
\|L^{1/2}\widetilde\Omega_r u\|
\le\|L^{1/2}u\|+r\|k'\|_1\|u\|,
\qquad u\in\operatorname{Dom}L^{1/2}.
\quad}
\tag{26}
$$

In particular,

$$
q_L[\widetilde\Omega_r\Pi\psi]
\le(\sqrt\Lambda+\gamma\|k'\|_1)^2m_N\|\psi\|^2.
\tag{27}
$$

This is already a mass-order form bound for an actual unprojected positive return. No conversion of norm-small error into energy-small error has been used.

The same argument iterates: for each integer $n\ge1$,

$$
\operatorname{ad}_{Q_\beta}^n\mathscr K_{\beta,r}(B)
=(ir)^n\int k^{(n)}(t)U_\beta(t)B U_\beta(t)^*dt,
\qquad
\|\operatorname{ad}_{Q_\beta}^n\mathscr K_{\beta,r}(B)\|
\le r^n\|k^{(n)}\|_1\|B\|.
\tag{28}
$$

The weak-domain induction gives preservation of $\operatorname{Dom}Q_\beta^n=\operatorname{Dom}L^{n/2}$. Averaging the sixteen summands preserves this common domain. Equation (28) concerns the matching charge for each summand; no mixed-charge commutator bound for the full average is needed.

## Exact spectral transfer

Let $E_\beta$ be the spectral measure of $Q_\beta$. The time filter has the double spectral representation

$$
\mathscr K_{\beta,r}(B)
=\iint
\widehat k\!\left(\frac{\lambda-\lambda'}r\right)
\,dE_\beta(\lambda)\,B\,dE_\beta(\lambda').
\tag{29}
$$

Evenness of $k$ makes the Fourier sign immaterial. The double integral here is defined by the bounded Fourier average (17), so its operator bound follows from $\|k\|_1=1$.

For completeness, its support implication requires no point-spectrum assumption. First restrict the input and output charge spectra to bounded sets separated by more than $r+\epsilon$. Approximate the two restricted charge operators by finite spectral step functions of mesh smaller than $\epsilon/4$. The averaged off-diagonal block is a finite sum with coefficients $\widehat k((\lambda-\lambda')/r)=0$. The unitary approximation error is bounded by the mesh times $|t|/r$, whose integral is finite by $M_1<\infty$. Passing to zero mesh proves that block is zero. Then remove the output spectral truncation and let $\epsilon\downarrow0$ by strong convergence of spectral projections.

Since $\Pi=1_{[-a,a]}(Q_\beta)$ with $a=\sqrt{\Lambda m_N}$, equations (15) and (29) give

$$
1_{\{|Q_\beta|>a+r\}}
\mathscr K_{\beta,r}(\Omega)\Pi=0.
\tag{30}
$$

The absolute charge cutoff is the same $L$ cutoff for every $\beta$. Summing (30) proves the exact, common output support

$$
\boxed{\qquad
\widetilde\Omega_r\Pi
=1_{[0,(\sqrt\Lambda+\gamma)^2m_N]}(L)
\widetilde\Omega_r\Pi.
\qquad}
\tag{31}
$$

The displayed projector states a consequence of (17); it is not part of that operator's definition. In particular the sharper form estimate is

$$
\boxed{\quad
q_L[\widetilde\Omega_r\Pi\psi]
\le(\sqrt\Lambda+\gamma)^2m_N
\|\widetilde\Omega_r\Pi\psi\|^2.
\quad}
\tag{32}
$$

Every nonzero normalized return therefore lies in the same strict mass window. For any prescribed $\Lambda'>\Lambda$, choosing
$0<\gamma<\sqrt{\Lambda'}-\sqrt\Lambda$ places it strictly below $\Lambda'm_N$.

## Retained observation

The actual scalar commutator (12) controls how much the filter changes the observed packet. Duhamel's formula on the common form domain gives

$$
\left\|
\left(U_\beta(t)\chi^2U_\beta(t)^*-\chi^2\right)\Pi
\right\|
\le \frac{|t|}{r}\|[Q_\beta,\chi^2]\Pi\|
\le \frac{C_\chi h|t|}{r}.
\tag{33}
$$

Since $U_\beta(t)$ preserves the original packet, (7) also gives

$$
\left\|
U_\beta(t)(\Omega-\chi^2)U_\beta(t)^*\Pi
\right\|\le Ch^{1/6}.
\tag{34}
$$

Integration and averaging yield

$$
\boxed{\quad
\|(\widetilde\Omega_r-\chi^2)\Pi\|
\le Ch^{1/6}+\frac{C_\chi M_1h}{r}
\le C(1+\gamma^{-1})h^{1/6}.
\quad}
\tag{35}
$$

Thus the form-regularizing modification retains a nonzero compact-annular observation. The scale gain depends on the actual BFSS scalar commutator $O(h)$ and on the preceding actual source return. A bounded abstract operator with no such packet approximation would not supply (35).

Define $\epsilon_{\gamma,N}=C(1+\gamma^{-1})h^{1/6}$. Positivity and the exact source factorization give

$$
\begin{aligned}
\|\widehat{\mathcal P}\widehat{\mathcal A}_r\Pi\psi\|^2
&=\langle\Pi\psi,\widetilde\Omega_r\Pi\psi\rangle\\
&\ge\|\chi\Pi\psi\|^2-\epsilon_{\gamma,N}\|\psi\|^2.
\end{aligned}
\tag{36}
$$

If the explicit annular premise

$$
\|\chi\Pi\psi\|^2\ge b_0\|\psi\|^2,\qquad b_0>0,
\tag{37}
$$

holds, then

$$
\|\widetilde\Omega_r\Pi\psi\|
\ge(b_0-\epsilon_{\gamma,N})\|\psi\|.
\tag{38}
$$

The source retains squared norm at least $b_0-\epsilon_{\gamma,N}$, and its actual adjoint has the strict output window (31). Equation (38) follows by pairing the positive return with $\Pi\psi$, whose norm is at most $\|\psi\|$.

The enlargement can tend to zero. If

$$
\gamma_N\downarrow0,\qquad h^{1/6}/\gamma_N\longrightarrow0,
\tag{39}
$$

then (35) still tends to zero while the output endpoint is
$(\Lambda+o(1))m_N$. For example $\gamma_N=h^{1/12}$ gives observation error $O(h^{1/12})$ and endpoint
$(\sqrt\Lambda+h^{1/12})^2m_N$. The source interval (6) is unchanged. This does not claim an exact return through the same spectral edge at finite rank.

## Spatial tail

The actual first-order principal symbol also controls localization after the time average. Equation (11) implies that the global unitary group $e^{i\tau Q_\beta}$ has propagation speed at most $h$ in the configuration metric, uniformly in $\beta$ and $N$.

Here is the needed argument for a compact radial support set $K$. For a vector initially supported in $K$, take a nondecreasing smooth profile $\eta$ and the moving scalar weight
$f_\tau(y)=\eta(\operatorname{dist}(y,K)-h\tau)$. Lipschitz approximation permits use of this weight in the charge product rule. The derivative of its weighted squared norm is bounded above by

$$
\int
\left(\partial_\tau f_\tau+h|\nabla f_\tau|\right)
|e^{i\tau Q_\beta}v|^2\,dy\le0.
\tag{40}
$$

The initial weighted norm is zero when $\eta$ vanishes on the initial support. Approximation to the exterior indicator proves finite propagation for positive time; applying the same argument to $-Q_\beta$ proves it for negative time. The Hermitian polynomial potential in (9) commutes with the weight and contributes nothing. Radial weights preserve the physical constraint.

Let

$$
S_d=\{y:\operatorname{dist}(y,S)<d\},\qquad d>0.
\tag{41}
$$

Because $\Omega=1_S\Omega$, finite propagation implies

$$
1_{S_d^c}U_\beta(t)\Omega=0
\quad\text{when}\quad |t|<rd/h.
\tag{42}
$$

No support property of the vector on the right of $\Omega$ is needed. Consequently, for every fixed integer $M\ge1$,

$$
\boxed{\quad
\|1_{S_d^c}\widetilde\Omega_r\|
\le\int_{|t|\ge rd/h}k(t)\,dt
\le C_M(1+rd/h)^{-M}.
\quad}
\tag{43}
$$

This is an operator bound on the whole physical Hilbert space. The new return loses exact compact spatial support, but its tail outside a fixed enlargement of the annulus is smaller than any fixed power of $h/(\gamma\sqrt{m_N})$. That length is

$$
\frac{h}{\gamma\sqrt{m_N}}
\asymp\gamma^{-1}h^{1/6}.
\tag{44}
$$

For fixed $\gamma$, or for the shrinking choice in (39), it tends to zero. In the example $\gamma_N=h^{1/12}$, (43) is $O_M(h^{M/12})$ for fixed $d$. If (37) holds, division by the lower norm in (38) gives the same rapidly decreasing outside probability for the normalized returned packet. The original lower radial gap is retained up to this tail by taking $d<x_-/2$.

## Boundary sensitivity

The new normal form is a theorem for the actual global realization. The preceding bounded source and norm-return construction also applies to a native full Dirichlet realization, but the present time average cannot be copied there using its minimal charge.

On an interior compact core the differential charge identity is the same. Its native Dirichlet closure is a symmetric minimal first-order operator, while the second-order Dirichlet Hamiltonian is represented through the corresponding charge form. That does not supply a self-adjoint physical charge with square equal to that Dirichlet Hamiltonian. Therefore a unitary group $e^{itQ/r}$ preserving the native Dirichlet packet, the commutator integration by parts using $Q^*=Q$, and the exact common signed-charge spectral cutoff have not been established in that setting.

No Dirichlet spectral projector or boundary extension is substituted into the global proof. Any Dirichlet analogue would require its own compatible self-adjoint first-order realization or a separate form-preserving construction.

## Limitation and source

The new operator is the explicit positive normal form (17), with the unchanged high-source intervals in (5)--(6), the original physical projection only at the input, a mass-scale form bound, exact output mass support, retained annular norm, and the spatial tail (43). These statements concern a modified adjoint return; the form energy of the unchanged sharp $\Omega\Pi$ remains unproved.

The annular premise (37) is still not forced for every original global mass-packet sequence. Escape of the original radius therefore remains a separate issue. The normal form reconstructs an observation of an assumed packet and does not establish a positive spectral atom, an increasing-rank count, or a reduction to smaller matrix rank. The physical source copies and continuous time label supply no finite-dimensional range bound.

The accepted mathematical input is the preceding actual source return, the actual Cartesian BFSS charge, and its global physical realization. The new derivation is the positive transfer filter, full source factorization, graph-domain estimate, exact signed-charge transfer bound, retained observation, and finite-propagation tail. Only this research unit and a temporary helper derivation were used. There was no external source, numerical research computation, or independent re-audit of accepted proofs.

## Fifty-ninth batch continuation

The fifty-ninth batch closes the native boundary limitation with a [normalized positive cosine return](core-frequency-local-return.md). The same new note proves a global-to-native local spectral comparison with positive observation error $O(h^{1/3})$, an actual native trace/count interface and a finite-rank approximation to the complete source column. Useful increasing-rank native counts and original observation remain open.
