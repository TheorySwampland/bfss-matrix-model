# Core-frequency local return

There is an actual local spectral comparison between the global physical mass packet and the native full Dirichlet mass packet. Multiplication by a fixed compact interior cutoff sends the global packet into every fixed enlarged native mass window up to an $O(h^{1/6})$ norm error. The resulting positive observation defect is $O(h^{1/3})$. This compares original state directions and gives a local trace and coupled-source count interface.

The same closed-domain construction also supplies a positive bandlimited return entirely within the native Dirichlet realization. An explicitly normalized cosine average retains the original higher source intervals, all sixteen source charges, a strict native mass output window, and the annular observation. It uses a self-adjoint doubled charge as a proof device; the resulting source, input, and output use only the original Dirichlet Hamiltonian.

These are fifty-ninth-batch consequences of the accepted [full-frequency source](core-frequency-source-return.md) and [global positive normal form](core-frequency-form-return.md). The new leading estimate concerns a different pair of closed realizations. Neither a uniform bound for the native count nor a positive global annular probability is assumed to have been proved.

## Global and native realization

Write

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
m_N=hN^{-4/3}\asymp h^{5/3}.
\tag{1}
$$

Let $\mathcal H_g$ be the original global physical Gauss space, with its actual Hamiltonian $L_g$ and self-adjoint charges $Q_{g,\beta}$ satisfying $Q_{g,\beta}^2=L_g$. Retain the entire physical space, including all rotation types and both fermion parities.

Let $\mathcal O$ be a fixed bounded natural ball or annulus with the accepted native full Dirichlet realization. Its Hilbert space is $\mathcal H_D$, its Hamiltonian is $L_D$, and $\iota:\mathcal H_D\to\mathcal H_g$ denotes extension by zero as an $L^2$ isometry. This is not a claim that extension by zero preserves a maximal charge domain.

Choose a real gauge- and Spin(9)-invariant radial cutoff $0\le\chi\le1$ with support in a compact annulus strictly inside $\mathcal O$. Its distance from $\partial\mathcal O$ is positive and its derivative is fixed independently of rank. Put

$$
M_\chi=\iota^*\chi:\mathcal H_g\longrightarrow\mathcal H_D,
\qquad
\Pi_g=1_{[0,\Lambda m_N]}(L_g),\qquad
\Pi_D'=1_{[0,\Lambda'm_N]}(L_D),
\tag{2}
$$

where $0<\Lambda<\Lambda'$ are fixed. In particular $M_\chi^*M_\chi=\chi^2$ on $\mathcal H_g$.

Fix one charge label $\beta$ temporarily. Let $Q_{\min}$ be the closure of its actual differential expression on the smooth compact physical core in $\mathcal O$, and let $Q_{\max}=Q_{\min}^*$. The accepted Dirichlet form identity is

$$
L_D=Q_{\min}^*Q_{\min}.
\tag{3}
$$

The right side has the same closed form for every $\beta$. The minimal charge itself is not being declared self-adjoint.

## Scalar domain and doubled charge

The actual Cartesian principal coefficient gives, for a real bounded Lipschitz gauge-invariant scalar $f$,

$$
B_f=[Q,f]=-ih\,\Gamma_\beta\cdot\nabla f,\qquad
B_f^*B_f=h^2|\nabla f|^2I.
\tag{4}
$$

The Hermitian polynomial potential commutes with $f$. Multiplication by $f$ preserves both native first-order domains, and

$$
\begin{aligned}
Q_{\min}(fu)&=fQ_{\min}u+B_fu,
&&u\in\operatorname{Dom}Q_{\min},\\
Q_{\max}(fv)&=fQ_{\max}v+B_fv,
&&v\in\operatorname{Dom}Q_{\max}.
\end{aligned}
\tag{5}
$$

For the first identity, approximate $u$ in the minimal graph norm by compact physical core vectors and use boundedness of $f$ and $B_f$. For the second, test against that compact core, use the first product rule there, and apply the definition of the adjoint. Thus (5) has no hidden boundary trace term. Gauge-invariant multiplication and compact-group averaging preserve the physical core and the physical adjoint calculation.

The closed operator $Q_{\min}$ supplies the genuine self-adjoint block operator

$$
\mathbb D_\beta=
\begin{pmatrix}
0&Q_{\min}^*\\
Q_{\min}&0
\end{pmatrix},
\qquad
\operatorname{Dom}\mathbb D_\beta
=\operatorname{Dom}Q_{\min}\oplus
 \operatorname{Dom}Q_{\min}^*.
\tag{6}
$$

Self-adjointness follows directly by testing the two components of its adjoint against the two graph domains. Its square has the ordered blocks

$$
\boxed{\qquad
\mathbb D_\beta^2=
\begin{pmatrix}
Q_{\min}^*Q_{\min}&0\\
0&Q_{\min}Q_{\min}^*
\end{pmatrix}
=
\begin{pmatrix}
L_D&0\\
0&L_{\rm p,\beta}
\end{pmatrix}.
\qquad}
\tag{7}
$$

The partner $L_{\rm p,\beta}$ is auxiliary. It is not identified with $L_D$ or used as a replacement physical spectrum. For $\mathbf f=\operatorname{diag}(f,f)$, (4)--(5) give

$$
[\mathbb D_\beta,\mathbf f]
=\begin{pmatrix}0&B_f\\B_f&0\end{pmatrix},
\qquad
\|[\mathbb D_\beta,\mathbf f]\|
\le h\|\nabla f\|_\infty.
\tag{8}
$$

Every even function of $\mathbb D_\beta$ is block diagonal. Its upper block is the corresponding function of $\sqrt{L_D}$, with no dependence on the auxiliary partner.

## Global-to-native spectral comparison

Define the compact interior map into the doubled space by

$$
J_\chi u
=\frac1{\sqrt2}
\begin{pmatrix}M_\chi u\\M_\chi u\end{pmatrix}.
\tag{9}
$$

For $u\in\operatorname{Dom}Q_{g,\beta}$, local ellipticity and the compact interior support of $\chi$ imply $M_\chi u\in\operatorname{Dom}Q_{\min}\subset\operatorname{Dom}Q_{\max}$. The actual expressions agree on this interior vector. Therefore

$$
\mathbb D_\beta J_\chi u-J_\chi Q_{g,\beta}u
=\frac1{\sqrt2}
\begin{pmatrix}\iota^*B_\chi u\\\iota^*B_\chi u\end{pmatrix}
=:R_\chi u,\qquad
\|R_\chi\|\le h\|\nabla\chi\|_\infty.
\tag{10}
$$

This is a bounded intertwining defect between two actual closed first-order realizations. The compact cutoff removes the boundary issue before the domains are compared.

Put $a=\sqrt{\Lambda m_N}$ and $b=\sqrt{\Lambda'm_N}$. The input charge on $\operatorname{Ran}\Pi_g$ lies in $[-a,a]$. On the positive output subspace $1_{(b,\infty)}(\mathbb D_\beta)$, the operator $X_+=1_{(b,\infty)}(\mathbb D_\beta)J_\chi\Pi_g$ solves

$$
\mathbb D_+X_+-X_+Q_{\rm in}
=1_{(b,\infty)}(\mathbb D_\beta)R_\chi\Pi_g.
\tag{11}
$$

The signed spectra have distance at least $b-a$. The convergent semigroup integral

$$
X_+
=\int_0^\infty
e^{-t(\mathbb D_+-a)}
\bigl(1_{(b,\infty)}(\mathbb D_\beta)R_\chi\Pi_g\bigr)
e^{t(Q_{\rm in}-a)}\,dt
\tag{12}
$$

gives $\|X_+\|\le\|R_\chi\|/(b-a)$. The identical argument for $-\mathbb D_\beta$ and $-Q_{g,\beta}$ treats the negative output. Orthogonality of the two outputs gives a factor $\sqrt2$. Taking the first component of (9), and using the upper block in (7), yields

$$
\boxed{
\|(1-\Pi_D')M_\chi\Pi_g\|
\le \varepsilon_N,\qquad
\varepsilon_N=
\frac{2h\|\nabla\chi\|_\infty}
{(\sqrt{\Lambda'}-\sqrt\Lambda)\sqrt{m_N}}
=O_{\chi,\Lambda,\Lambda'}(h^{1/6}).
}
\tag{13}
$$

Only the original native Hamiltonian appears in this conclusion. The choice of charge in the proof does not compress the physical state space or choose a spin sector.

Define the original annular observation and the native mass analysis by

$$
C_g=\Pi_g\chi^2\Pi_g,\qquad
Y=\Pi_D'M_\chi\Pi_g.
\tag{14}
$$

The defect has an exact positive factorization:

$$
\boxed{
0\le C_g-Y^*Y
=\bigl((1-\Pi_D')M_\chi\Pi_g\bigr)^*
 \bigl((1-\Pi_D')M_\chi\Pi_g\bigr)
\le\varepsilon_N^2\Pi_g.
}
\tag{15}
$$

This is an $O(h^{1/3})$ positive comparison of the global local observation with an actual native mass window. It is stronger than the scalar-energy Markov estimate, which would leave a fixed leakage at a fixed enlargement.

## Local trace and state count

At each fixed rank, $L_D$ has compact resolvent on the full physical Gauss space. On a bounded ball or annulus its matrix potential is bounded at that rank, its closed form has the native $H_0^1$ domain, and the finite-dimensional fermion fiber and the Rellich embedding give compactness. Restriction to the closed gauge-invariant subspace preserves this compact embedding. No uniform-in-rank estimate follows from this fixed-rank fact.

Set

$$
\mathfrak n_D(N,\Lambda')
=\operatorname{rank}\Pi_D'<\infty,\qquad
\mathfrak t_D(\chi;\Lambda')
=\operatorname{Tr}_{\mathcal H_D}
\bigl(\Pi_D'\chi_D^2\Pi_D'\bigr)
\le\mathfrak n_D(N,\Lambda'),
\tag{16}
$$

where $\chi_D$ is the native scalar cutoff. Since $YY^*\le\Pi_D'\chi_D^2\Pi_D'$, (15) gives, for every finite-rank orthogonal $E\le\Pi_g$,

$$
\boxed{\quad
\operatorname{Tr}(EC_gE)
\le\mathfrak t_D(\chi;\Lambda')
+\varepsilon_N^2\operatorname{rank}E.
\quad}
\tag{17}
$$

In particular, if $u_1,\ldots,u_n$ are orthonormal original global packet vectors and each satisfies $\|\chi u_i\|^2\ge b_0$, then

$$
(b_0-\varepsilon_N^2)n
\le\mathfrak t_D(\chi;\Lambda')
\le\mathfrak n_D(N,\Lambda').
\tag{18}
$$

These are independent original input states. No family of related images of one state is counted as independent.

A stronger dimension statement holds on a uniformly observed closed subspace. If $E\le\Pi_g$ is an orthogonal projection and

$$
E\chi^2E\ge b_0E,\qquad b_0>\varepsilon_N^2,
\tag{19}
$$

then $Y$ restricted to $\operatorname{Ran}E$ is bounded below by $\sqrt{b_0-\varepsilon_N^2}$. It is therefore injective into the finite-dimensional original native range, giving

$$
\boxed{\qquad
\dim\operatorname{Ran}E\le\mathfrak n_D(N,\Lambda').
\qquad}
\tag{20}
$$

Equivalently, every spectral observation subspace $1_{[b_0,\infty)}(C_g)\mathcal H_g$ with $b_0>\varepsilon_N^2$ has this dimension bound.

There is also a precise conditional coercivity consequence. If the actual native mass window is empty, $\Pi_D'=0$, then (15) gives

$$
\boxed{\qquad
\|\chi\Pi_g\|^2\le\varepsilon_N^2
=O_{\chi,\Lambda,\Lambda'}(h^{1/3}).
\qquad}
\tag{21}
$$

Thus a native gap at the enlarged mass threshold would force vanishing annular probability of the original global packet. Such a gap is an additional unresolved input; it is not obtained from the comparison itself.

## Coupled higher-source range

Use the preceding accepted global source with this same $\chi$:

$$
A_{\alpha j}^{g}
=\tfrac14\Theta_j\chi\rho(V)U_\alpha,\qquad
P_j^{g}
=1_{[h^{4/3},\,h^{2/3}\sqrt{sa_j}]}(L_g),\qquad
X=\left(P_j^{g}A_{\alpha j}^{g}\Pi_g\right)_{\alpha,j}.
\tag{22}
$$

All sixteen charges and all dyadic labels remain in one coupled column. Every source component has energy in $[h^{4/3},C h^{13/24}]$, above every fixed original mass window for large rank. The output of $Y$ instead lies in the native mass interval $[0,\Lambda'm_N]$.

The accepted positive source defect says

$$
0\le C_g-X^*X\le\eta_N\Pi_g,\qquad
\eta_N=Ch^{1/3}+e_N.
\tag{23}
$$

Indeed the exact return satisfies $\Omega_g\le\chi^2\rho^2\le\chi^2$, and the compressed error is of the displayed order. Combining (15) and (23) yields the actual coupled Gram comparison

$$
\boxed{
-\eta_N\Pi_g
\le X^*X-Y^*Y
\le\varepsilon_N^2\Pi_g.
}
\tag{24}
$$

Its operator norm is at most $\max(\eta_N,\varepsilon_N^2)$. The two columns retain their distinct realizations and energy windows; they are compared through the original input directions.

Since $Y$ has rank at most $\mathfrak n_D(N,\Lambda')$, the upper inequality in (24) gives

$$
\boxed{\quad
\operatorname{rank}1_{(\varepsilon_N^2,\infty)}(X^*X)
\le\mathfrak n_D(N,\Lambda').
\quad}
\tag{25}
$$

To see this directly, a subspace of dimension larger than $\operatorname{rank}Y$ contains a nonzero vector in $\ker Y$. On that vector (24) bounds the squared source norm by $\varepsilon_N^2$ times the original norm. Such a vector cannot belong to the strict spectral subspace in (25). No separate image in the source row is counted.

Likewise for every finite-rank $E\le\Pi_g$,

$$
\operatorname{Tr}(EX^*XE)
\le\mathfrak t_D(\chi;\Lambda')
+\varepsilon_N^2\operatorname{rank}E.
\tag{26}
$$

There is an approximation of the actual source column, not only its Gram operator. Let $P_Y$ be the orthogonal projection onto $\operatorname{Ran}Y^*$, which has rank at most $\mathfrak n_D(N,\Lambda')$. On $\ker Y$ the upper bound in (24) gives $\|Xv\|\le\varepsilon_N\|v\|$. Hence

$$
\boxed{
\|X-XP_Y\|\le\varepsilon_N,\qquad
\operatorname{rank}(XP_Y)\le\mathfrak n_D(N,\Lambda').
}
\tag{27}
$$

This finite-rank approximation retains every source row and its high-energy interval. The source-label count is absent.

Equations (17), (24), and (27) leave the actual native quantities in (16) to be estimated. At the enlarged mass threshold they are quantitative finite-rank approximations with errors $O(h^{1/3})$ for the observations and $O(h^{1/6})$ for the complete source column. At a fixed rank, allowing the native output threshold to tend to infinity in the exact bound (13) gives errors tending to zero, proving compactness of the local observation and the coupled source column. This fixed-rank compactness is not a bound uniform in increasing matrix rank.

## Native positive cosine return

The doubled charge also resolves the boundary limitation of the preceding positive time filter. The final construction below acts only on $\mathcal H_D$.

Choose a nonzero real even nonnegative $g\in C_c^\infty((-1/2,1/2))$, and let $k$ be the normalized squared absolute value of its inverse Fourier transform. Then

$$
k\ge0,\quad k(-t)=k(t),\quad k\in\mathcal S(\mathbb R),
\quad \int k=1,\quad
0\le\widehat k\le1,\quad
\operatorname{supp}\widehat k\subset[-1,1].
\tag{28}
$$

The nonnegativity of $\widehat k$ follows because it is a positive constant times $g*g$. This additional choice is useful for the normalization.

Put $r=\gamma\sqrt{m_N}$, with $\gamma>0$, and define native spectral functions

$$
C_t=\cos(t\sqrt{L_D}/r),\qquad
H_r=\int k(t)C_t^2dt
=\frac{I+\widehat k(2\sqrt{L_D}/r)}2.
\tag{29}
$$

Then $\tfrac12 I\le H_r\le I$. Let

$$
\phi(z)=\left(\frac{1+\widehat k(2z)}2\right)^{-1/2},
\qquad
\Phi_r=\phi(\sqrt{L_D}/r)=H_r^{-1/2},
\qquad J_t=C_t\Phi_r.
\tag{30}
$$

The function $\phi$ is smooth and even, $1\le\phi\le\sqrt2$, and $\phi-\sqrt2$ is compactly supported and smooth. In particular there is no inverse singularity at zero energy. The exact identity

$$
\int k(t)J_t^2dt=I
\tag{31}
$$

makes the normalized map

$$
\mathscr N_r(B)=\int k(t)J_tBJ_tdt
=\Phi_r\left(\int k(t)C_tBC_tdt\right)\Phi_r
\tag{32}
$$

positive and unital on the original native space. Thus it takes positive contractions to positive contractions.

Use the accepted native return, with the same complete multiplier column as in (22) but the actual native source projectors:

$$
P_j^D
=1_{[h^{4/3},\,h^{2/3}\sqrt{sa_j}]}(L_D),\qquad
\Omega_D=\mathcal A_D^*\mathcal P_D\mathcal A_D,
\qquad
\Pi_D=1_{[0,\Lambda m_N]}(L_D).
\tag{33}
$$

The preceding source theorem gives

$$
0\le\Omega_D\le I,\qquad
\|(\Omega_D-\chi_D^2)\Pi_D\|\le Ch^{1/6},\qquad
\|(1-\mathcal P_D)\mathcal A_D\Pi_D\|^2\le Ch^{1/3}.
\tag{34}
$$

Define the new native return by

$$
\boxed{\qquad
\Omega_{D,r}=\mathscr N_r(\Omega_D).
\qquad}
\tag{35}
$$

It is a positive contraction. No native mass projector occurs at its output in this definition. The original all-charge $\Omega_D$ and the spectral functions of $L_D$ preserve Spin(9) and fermion parity, so the new return preserves those symmetries as well.

Its complete source column, with time measure $k(t)dt$, is

$$
(\mathcal B_r u)_{t;\alpha,j}
=A_{\alpha j}^D J_tu,\qquad
\widehat{\mathcal P}_D=\bigoplus_{t;\alpha,j}P_j^D,
\qquad
\Omega_{D,r}=\mathcal B_r^*
\widehat{\mathcal P}_D\mathcal B_r.
\tag{36}
$$

Since $\mathcal A_D^*\mathcal A_D\le I$, (31) gives $\|\mathcal B_r\|\le1$. Since $J_t$ commutes with $\Pi_D$, integration of the last estimate in (34) gives

$$
\|(1-\widehat{\mathcal P}_D)\mathcal B_r\Pi_D\|^2
\le Ch^{1/3}.
\tag{37}
$$

Every source projector in (36) is the original $P_j^D$. No partner state or partner spectrum occurs in the analysis column, its adjoint, or its final output. The preprojected source remains supported in $\operatorname{supp}\chi$ because $A_{\alpha j}^D$ is; no spatial or configuration-frequency support is claimed after $P_j^D$.

## Native commutator and observation

The block identity (8) and the self-adjointness of $\mathbb D_\beta$ give

$$
\|[e^{it\mathbb D_\beta/r},\mathbf f]\|
\le h|t|r^{-1}\|\nabla f\|_\infty.
\tag{38}
$$

Taking the upper block of the even part yields the actual native estimate

$$
\|[C_t,f]\|\le h|t|r^{-1}\|\nabla f\|_\infty.
\tag{39}
$$

Write $a=\phi-\sqrt2\in C_c^\infty(\mathbb R)$. Fourier inversion of $a(\mathbb D_\beta/r)$, followed by (38), gives

$$
\|[\Phi_r,f]\|
\le C_\phi(h/r)\|\nabla f\|_\infty.
\tag{40}
$$

The constant is a fixed first absolute Fourier moment of $a$. Again only the upper even block is taken. Equations (39)--(40) do not require a self-adjoint native minimal charge or a commutation of that charge with $L_D$.

Let $\mathcal J_r u=(J_tu)_t$ in the time direct integral. Equation (31) says that $\mathcal J_r$ is an isometry and $\mathscr N_r(B)=\mathcal J_r^*\operatorname{diag}_t(B)\mathcal J_r$. Because every $J_t$ preserves the native packet, (34) gives

$$
\|\mathscr N_r(\Omega_D-\chi_D^2)\Pi_D\|
\le Ch^{1/6}.
\tag{41}
$$

For a scalar $f$, the exact normalization gives

$$
\mathscr N_r(f)-f
=\int k(t)J_t[f,J_t]dt.
\tag{42}
$$

Equations (39)--(40), $\|J_t\|\le\sqrt2$, and the finite moments of $k$ bound this by $C(h/r)\|\nabla f\|_\infty$. Taking $f=\chi_D^2$ yields

$$
\boxed{\quad
\|(\Omega_{D,r}-\chi_D^2)\Pi_D\|
\le Ch^{1/6}+C_\chi h/r
\le C(1+\gamma^{-1})h^{1/6}.
\quad}
\tag{43}
$$

This is a norm return in the original native realization, with no output packet projection.

If $\|\chi_D\Pi_D\psi\|^2\ge b_0\|\psi\|^2$, positivity, (36), and (43) give a source squared norm at least
$[b_0-C(1+\gamma^{-1})h^{1/6}]\|\psi\|^2$ and a returned norm at least
$[b_0-C(1+\gamma^{-1})h^{1/6}]\|\psi\|$. The observation premise is explicit.

## Strict native output

In the nonnegative spectral variables $a,b$ of $\sqrt{L_D}$, the unnormalized cosine map in (32) has transfer multiplier

$$
\frac12\left[
\widehat k((a-b)/r)+\widehat k((a+b)/r)
\right].
\tag{44}
$$

If $|a-b|>r$, both terms vanish. The positive normalization by $\Phi_r$ is diagonal in the same spectral variables and does not enlarge this transfer support. Hence

$$
\boxed{\qquad
\Omega_{D,r}\Pi_D
=1_{[0,(\sqrt\Lambda+\gamma)^2m_N]}(L_D)
\Omega_{D,r}\Pi_D.
\qquad}
\tag{45}
$$

For bounded $\Omega_D$, the spectral statement follows by restricting to finite spectral intervals, approximating the two cosine functions by finite spectral step functions, and using (44). The norm error is bounded by the mesh times $r^{-1}\int|t|k(t)dt$. Removing the output truncation by strong convergence proves (45), including any continuous spectral component. No eigenbasis or spectral-label count is needed.

The output therefore lies in the actual native Dirichlet form domain, indeed in every power domain of $L_D$, and

$$
\boxed{\quad
q_{L_D}[\Omega_{D,r}\Pi_D\psi]
\le(\sqrt\Lambda+\gamma)^2m_N
\|\Omega_{D,r}\Pi_D\psi\|^2.
\quad}
\tag{46}
$$

The projector in (45) records a consequence of the cosine map. It is not an extra factor inserted into (35). The source retains its separate native high-energy interval $[h^{4/3},C h^{13/24}]$.

For any fixed target $\Lambda'>\Lambda$, take $0<\gamma<\sqrt{\Lambda'}-\sqrt\Lambda$. As in the global construction, one may also choose $\gamma_N\downarrow0$ with $h^{1/6}/\gamma_N\to0$. For example $\gamma_N=h^{1/12}$ gives return error $O(h^{1/12})$ and exact output endpoint $(\sqrt\Lambda+h^{1/12})^2m_N=(\Lambda+o(1))m_N$. No same-edge assertion is made at finite rank.

## Native spatial tail and boundary

The doubled charge propagates at speed at most $h$. For a closed gauge-invariant support set $K\subset\mathcal O$, use the diagonal moving scalar cutoff
$f_\tau(y)=\eta(\operatorname{dist}(y,K)-h\tau)$, where $\eta$ is nondecreasing and vanishes on the negative half-line. The domain rule (5) permits the weak energy identity for $v_\tau=e^{i\tau\mathbb D_\beta}v$:

$$
\frac d{d\tau}
\langle v_\tau,\operatorname{diag}(f_\tau,f_\tau)v_\tau\rangle
\le
\int_{\mathcal O}
(\partial_\tau f_\tau+h|\nabla f_\tau|)|v_\tau|^2
\le0.
\tag{47}
$$

For initial support in $K$, the weighted norm starts at zero. Lipschitz approximation and density give finite propagation for arbitrary supported physical $L^2$ data. Negative times use $-\mathbb D_\beta$. The scalar domain is preserved even when the wave reaches the native boundary: (47) is the weak identity for the actual self-adjoint block operator, so no boundary flux term has been discarded. The Hermitian potential commutes with the scalar weight.

Taking the upper even block proves

$$
1_E C_t1_F=0
\quad\text{if}\quad
\operatorname{dist}(E,F)>h|t|/r,
\tag{48}
$$

for gauge-invariant support sets inside $\mathcal O$. All spatial sets used here are annular neighborhoods, so their scalar multipliers preserve the physical constraint.

Let $K=\operatorname{supp}\chi$ and $K_d=\{y\in\mathcal O:\operatorname{dist}(y,K)<d\}$. The accepted native return has $1_K\Omega_D=\Omega_D$. From (48) and the Schwartz tail of $k$,

$$
\left\|1_{K_d^c}\int k(t)C_t\Omega_D C_tdt\right\|
\le C_M(1+rd/h)^{-M}
\qquad(M>0).
\tag{49}
$$

The function $a=\phi-\sqrt2$ has a Schwartz Fourier transform. Fourier inversion and (48) likewise imply

$$
\|1_E\Phi_r1_F\|
\le C_M\left(1+\frac{r\,\operatorname{dist}(E,F)}h\right)^{-M}
\tag{50}
$$

for gauge-invariant sets with positive separation. The constant identity part of $\Phi_r$ vanishes between the two disjoint sets. Split the left normalization across $K_{d/2}$ and its complement, use (49)--(50), and bound the right normalization by $\sqrt2$. This gives

$$
\boxed{\qquad
\|1_{K_d^c}\Omega_{D,r}\|
\le C_M(1+rd/h)^{-M}.
\qquad}
\tag{51}
$$

The return therefore has a rapidly decreasing tail at length
$h/r\asymp\gamma^{-1}h^{1/6}$ while keeping the exact native output window (45). It is not asserted to remain exactly compactly supported. If $d$ is smaller than the fixed distance to the original boundary and smaller than half the inner radial gap, the returned observation remains away from both boundaries up to this tail. Under a positive observed norm, the normalized return has the corresponding outside probability bound.

The local comparison (13) has a separate and essential boundary premise: $\chi$ is compactly supported inside the native domain. Without it, $M_\chi u$ need not belong to the minimal charge domain and the intertwining relation (10) has not been proved. With it, the boundary defect is exactly absent and the only bounded defect is the actual scalar derivative $B_\chi$.

The normalized cosine construction uses only the original native even spectral functions and original native source projectors. It does not turn $Q_{\min}$ itself into a self-adjoint charge, identify $Q_{\min}Q_{\min}^*$ with $L_D$, or send a final state into the partner space.

## Remaining interface and source

The new quantitative interface is (15): the global annular observation is within $O(h^{1/3})$, as a positive operator, of analysis into a fixed enlarged actual native mass window. It gives the local trace estimate (17), the observed-state dimension bound (20), the conditional gap consequence (21), and the complete-source finite-rank approximation (27). Their unresolved quantity is the rank-dependent native trace or count in (16).

The native positive return (35) separately closes the boundary limitation of the preceding global form return, while retaining the full high-energy source and the actual Dirichlet output form domain. Its positivity, norm reconstruction, strict mass support, and spatial tail are obtained without an output spectral projection.

None of these estimates forces a positive annular probability for every original global packet, proves a useful uniform native count, or creates a positive spectral atom. The global radial escape issue and the increasing-rank point-spectrum question remain open. Energy separation of the source and output is not treated as a contradiction, and related source images are never counted as independent states.

The accepted inputs are the actual source theorem, the actual Cartesian scalar charge commutator, and the global and native physical realizations. The new derivation is the minimal/maximal domain comparison, doubled-charge intertwiner, positive local Gram estimate, local trace and coupled-range consequence, and normalized native cosine return. Only this research unit and a temporary helper derivation were used. There was no external source, numerical research computation, or independent re-audit of accepted proofs.

## Sixtieth-batch continuation

The [sixtieth-batch native count](core-frequency-native-count.md) adds the actual coupled source-window trace inequality and a full-fiber increasing-rank count bound. It also proves fixed-rank stabilization to the finite global kernel dimension for canonical $0<L<49/8$, with operator-norm convergence of zero-extended Dirichlet projections. The original observation deficit and critical cluster constant are retained.
