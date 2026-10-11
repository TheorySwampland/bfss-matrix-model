# Radiation observability

Date: 2026-10-12. Status: exact results for specified BFSS normal models and exact local interaction identities; no absence theorem for the full BFSS Hamiltonian. This continues the [absence route](absence-route.md) without repeating its dilation or Mourre analysis.

## Result

There are two distinct observability questions in an exterior channel:

1. Does vanishing of the entire instantaneous fast-vacuum component imply that an eigen-equation solution is zero?
2. Does vanishing of its incoming and outgoing ground-channel amplitudes imply that the solution is zero?

The second assertion is substantially stronger. The calculations below give the following concrete boundary for a Rellich argument.

* The exact radial quadratic normal model of a regular singleton ray has nonzero, residual-gauge-neutral, square-integrable exterior solutions whose vacuum component vanishes identically. All radial squeeze couplings are retained.
* In the actual two-level radial-oscillator compression, the first assertion holds on square-integrable solutions, but the second fails. At every fixed $E>0$, for sufficiently large inner radius, there is an exact decaying exterior solution with a nonzero ground component and zero radiative amplitudes. A weighted Volterra contraction proves existence; this is not a formal WKB solution.
* Explicit quartic and Yukawa contractions in the BFSS Hamiltonian break particular dark sectors of the first model. They do not repair the implication from zero radiation to pointwise zero demonstrated false by the second model.

These are counterexamples to local proof mechanisms, not BFSS eigenstates. In particular, a Galerkin compression is not an invariant restriction of the full Hamiltonian. Matching the exterior solution to a regular interior solution remains indispensable.

## Singleton radial model

Choose a regular fully separated diagonal shape $(c_1^0,\ldots,c_N^0)$ with $\sum_a c_a^0=0$, and move along the ray $c_a(r)=rc_a^0$. Its trace-metric radial mass is $\mu=\sum_a|c_a^0|^2$. For each unordered root pair $p=(a,b)$, put

\[
\rho_p=|c_a^0-c_b^0|>0,
\qquad d_p=16,
\qquad M=\frac{N(N-1)}2.
\]

The sixteen real bosonic fast coordinates per pair are the eight complex transverse entries. On the fixed-direction fast fermion vacuum, the frozen quadratic Hamiltonian is

\[
H_{\rm quad}=-\frac1{2\mu}\partial_r^2+
\sum_{p=1}^M\left[
\frac12(-\Delta_{q_p}+\rho_p^2r^2|q_p|^2)
-\frac{d_p\rho_pr}{2}\right].
\tag{1}
\]

This retains the actual transverse frequencies and their supersymmetric zero-point cancellation. Its fast oscillator is the scalar-center common vacuum in the supplied [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:fast-line`, at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Equation (1) defines the model exactly: shape and direction derivatives, nonquadratic potentials, linear-in-fast-coordinate Yukawa terms, and the remaining slice terms have not been included. It is not an exact restriction to a ray of a multidimensional differential operator.

The choice of flat radial measure is convenient. Including a fixed radial inverse-square term, such as the scalar term from flattening a radial measure, does not change the two-level construction below.

Use $t_p=\sqrt{\rho_pr}\,q_p$ and the unitary oscillator normalization. In the fixed fast Hilbert space the operator becomes

\[
H_{\rm quad}=-\frac1{2\mu}
\left(\partial_r+\frac{D}{2r}\right)^2
+r\sum_p\rho_pN_p,
\quad
D=\sum_p\left(t_p\cdot\nabla_{t_p}+\frac{d_p}{2}\right),
\tag{2}
\]

where $N_p=(-\Delta_{t_p}+|t_p|^2-d_p)/2$. Thus the vacuum's radial variation has not been dropped. For one pair, with $s=d_p/2=8$, the normalized radial oscillator basis obeys

\[
D_p|n,\ell\rangle=
\sqrt{n(n+\ell+s-1)}\,|n-1,\ell\rangle
-\sqrt{(n+1)(n+\ell+s)}\,|n+1,\ell\rangle.
\tag{3}
\]

Here $N_p=2n+\ell$ and $\ell$ is its $O(16)$ harmonic degree. All radial levels mix, but each pair's harmonic degree is preserved.

## Exact dark exterior solution

Take degree $\ell=2$ for one pair and degree zero for the others. Residual torus neutrality does not remove this subspace. In complex transverse coordinates a concrete harmonic is

\[
P_2(q)=|Y_1|^2-|Y_2|^2.
\]

It is invariant under the root $U(1)$ action, and $\Delta P_2=0$. For a rectangular two-block pair the same statement holds with $|Y_i|^2$ replaced by $\operatorname{Tr}(Y_iY_i^\dagger)$. The fast fermion vacuum is neutral as well.

The restricted fiber energy is at least $\ell\rho_pr$. Choose $R$ so that $\ell\rho_pR>E$. Let $H_D$ be the exterior Dirichlet realization of (1) in this angular and fermion sector. Its form is bounded below by $\ell\rho_pR$, so $H_D-E$ has a bounded inverse. Choose nonzero smooth boundary data $h$ in this sector and a compact radial extension $\psi_0$ with trace $h$ at $r=R$. Then

\[
\psi=\psi_0-(H_D-E)^{-1}(H_{\rm quad}-E)\psi_0
\tag{4}
\]

is a nonzero exact $L^2$ exterior solution with trace $h$. Its instantaneous ground projection is identically zero. The weighted form identity gives

\[
e^{a r^{3/2}}\psi\in L^2,
\qquad a<\frac23\sqrt{2\mu\ell\rho_p}.
\]

This is a direct counterexample to pointwise vacuum observability for (1), retaining all squeeze couplings. It imposes no homogeneous condition on the inner trace and therefore supplies no global eigenvalue.

## Coupled ground component without radiation

The previous example uses an extra angular symmetry of the normal model. The following example removes that explanation: retain the common angular degree zero and compress (2) to the all-pair ground state $|0\rangle$ and the first radial excitation $|1\rangle$ of one chosen pair. Put

\[
S=\sum_p d_p/2=8M,
\qquad s=8,
\qquad a=\sqrt{s},
\qquad\rho=\rho_p.
\]

The exact matrix elements are

\[
PDP=a\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
PD^2P=-\begin{pmatrix}S&0\\0&S+2s+2\end{pmatrix}.
\]

In particular, $PD^2P$ must not be replaced by $(PDP)^2$: excursions into discarded oscillator levels contribute to its diagonal. The exact compression is

\[
H_2=
\begin{pmatrix}
-\frac1{2\mu}\partial_r^2+\frac{b_0}{r^2}&
-\frac{a}{2\mu r}\partial_r+\frac{a}{4\mu r^2}\\
\frac{a}{2\mu r}\partial_r-\frac{a}{4\mu r^2}&
-\frac1{2\mu}\partial_r^2+2\rho r+\frac{b_1}{r^2}
\end{pmatrix},
\tag{5}
\]

where $b_0=S/(8\mu)$ and $b_1=(S+2s+2)/(8\mu)$. For $N=5$, $M=10$ and $S=80$. The two off-diagonal entries are formal adjoints in $L^2(dr)$. The construction also works for any fixed real $b_0,b_1$, so fixed inverse-square radial corrections do not remove it.

Both retained oscillator states are root-gauge neutral. The ground state is coupled to the excited state. In fact, for an $L^2$ solution $(u,v)$, the condition $u\equiv0$ makes the first equation imply $v'=v/(2r)$, hence $v=C\sqrt r$ and $v=0$. Thus pointwise ground-component observability does hold for this model.

Nevertheless, for every $E>0$ and all sufficiently large $R$, there exists a nonzero exact exterior solution of $(H_2-E)(u,v)=0$ satisfying

\[
\begin{aligned}
v(r)&=w(r)\,[1+O(r^{-3/2})],\\
u(r)&=\frac{a}{r\kappa(r)}w(r)\,[1+o(1)],\\
w(r)&=\operatorname{Ai}\left((4\mu\rho)^{1/3}
\left(r-\frac{E}{2\rho}\right)\right),\\
\kappa(r)&=\sqrt{4\mu\rho r-2\mu E}.
\end{aligned}
\tag{6}
\]

In particular,

\[
\frac{u(r)}{v(r)}\sim\frac{a}{2\sqrt{\mu\rho}}r^{-3/2}.
\]

Both components decay as $\exp[-\frac43\sqrt{\mu\rho}\,r^{3/2}+O(r^{1/2})]$ up to powers. The ground component is nonzero, while both of its oscillatory scattering amplitudes are zero. The example has actual coupling and pointwise observability; absence of radiation still does not force vanishing.

### Existence by contraction

Here is a direct proof of the exact existence assertion, rather than only its asymptotic balance. Write $k=\sqrt{2\mu E}$ and $v=wz$. The first equation in (5) is

\[
u''+k^2u=
\frac{2\mu b_0}{r^2}u-\frac a r(wz)'
+\frac a{2r^2}wz.
\tag{7}
\]

For a rapidly decaying source define the terminal free Green operator

\[
(Tf)(r)=\int_r^\infty\frac{\sin k(t-r)}k f(t)\,dt.
\]

It satisfies $(\partial_r^2+k^2)Tf=f$ and contributes no free incoming or outgoing wave. The positive Airy solution satisfies, for large $r$,

\[
c\sqrt r\le-\frac{w'(r)}{w(r)}\le C\sqrt r,
\qquad
\frac{w(t)}{w(r)}\le e^{-c\sqrt r(t-r)}\quad(t\ge r).
\tag{8}
\]

Use the norms

\[
\|z\|_Z=\sup_{r\ge R}(|z(r)|+r|z'(r)|),
\quad
\|u\|_U=\sup_{r\ge R}
\left(r^{3/2}\frac{|u(r)|}{w(r)}
+r\frac{|u'(r)|}{w(r)}\right).
\]

Since $|\sin ks|/k\le s$, (8) gives a bounded map from $z$ to the contribution of the last two terms of (7), with $U$ norm at most $C\|z\|_Z$. The first term of (7), treated through $T$, has operator norm at most $CR^{-3}$ on $U$. Therefore (7) has a unique solution $u[z]$ in this terminal class and $\|u[z]\|_U\le C\|z\|_Z$ for large $R$.

Because $w''=(4\mu\rho r-2\mu E)w$, the second equation becomes

\[
(w^2z')'=w^2g[z],
\quad
g[z]=\frac{2\mu b_1}{r^2}z
+\frac a r\frac{u[z]'}w
-\frac a{2r^2}\frac{u[z]}w.
\tag{9}
\]

The preceding estimates imply $|g[z](r)|\le Cr^{-2}\|z\|_Z$. Impose $z(\infty)=1$ and no growing Airy component. Equation (9) is then equivalent to

\[
z(r)=1+(\mathcal Vz)(r),
\quad
(\mathcal Vz)(r)=\int_r^\infty w(s)^{-2}
\int_s^\infty w(t)^2g[z](t)\,dt\,ds.
\tag{10}
\]

Equation (8) gives

\[
|\mathcal Vz(r)|\le Cr^{-3/2}\|z\|_Z,
\qquad
|(\mathcal Vz)'(r)|\le Cr^{-5/2}\|z\|_Z.
\]

Thus $\|\mathcal V\|_{Z\to Z}\le CR^{-3/2}<1$ for large $R$. The fixed point proves an exact solution with $z=1+O(r^{-3/2})$. In (7), the endpoint region $t-r=O(\kappa(r)^{-1})$ dominates the terminal integral. Using $w'/w\sim-\kappa$, $z\to1$, and $\sin k(t-r)/k\sim t-r$ there gives the second line of (6). In particular $u$ is nonzero for large $r$.

This construction is not an eigenvalue calculation for a prescribed self-adjoint boundary condition at $R$. The inner Cauchy data are whatever the decaying branch supplies. Its purpose is to disprove a local assertion that all zero-radiation exterior solutions vanish.

## What the actual interaction changes

The exact full BFSS operator does not preserve either the fixed fast-fermion vacuum or all the accidental $O(16)$ sectors used in (4). Two explicit calculations locate the loss of protection. They use a single root with transverse coordinates $q=(x,y)\in\mathbb R^8\oplus\mathbb R^8$.

First, the one-root bosonic quartic is proportional to

\[
G=|x|^2|y|^2-(x\cdot y)^2.
\]

One has $\Delta G=14|q|^2$ and $\Delta|q|^4=72|q|^2$, so

\[
H_4=G-\frac7{36}|q|^4
\]

is a nonzero neutral degree-four harmonic. Multiplication by $G$ has a nonzero matrix element between the oscillator vacuum and $H_4$ times the vacuum: the angular integral is proportional to $\int H_4^2>0$. The dark degree-four sector of (1) is therefore broken by a term of the actual Hamiltonian. At a single two-block root, the cubic bosonic cross term vanishes because $[b,q]$ is off-block and $[q,q]$ block diagonal. In a generic all-singleton chart with at least three roots, root-triangle cubic terms are present.

Second, retain the actual single-root Yukawa structure, with its nonzero normalization absorbed into $\kappa_Y$:

\[
V_Y=i\kappa_Y\,\xi^T\gamma^i(y_i\theta_1-x_i\theta_2).
\]

Here $\xi$ is the slow Cartan fermion and $\theta_1,\theta_2$ are the two real root fermions. In the fixed mass convention

\[
\langle\Omega,\theta_{1\alpha}\theta_{2\beta}\Omega\rangle
=\frac i2(\gamma^e)_{\alpha\beta},
\]

the CAR give

\[
\langle\Omega,V_Y^2\Omega\rangle_f
=4\kappa_Y^2|q|^2
+\frac{i\kappa_Y^2}{2}\sum_{ij}
W_{ij}\,\xi^T\gamma^i\gamma^e\gamma^j\xi,
\quad W_{ij}=x_i y_j-x_j y_i.
\tag{11}
\]

Each $W_{ij}$ is neutral and harmonic of degree two. For the normalized frequency-$\omega$ bosonic vacuum $\phi_\omega$, Gaussian contraction gives

\[
P_0V_Y^2(W_{kl}\phi_\omega\Omega\otimes s_0)
=\phi_\omega\Omega\otimes
\frac{i\kappa_Y^2}{2\omega^2}
\xi^T\gamma^k\gamma^e\gamma^l\xi\,s_0,
\qquad k\ne l.
\tag{12}
\]

The right side is nonzero for appropriate slow Clifford vectors $s_0$. Reversing the fermion mass convention changes its sign, not the nonvanishing. This is a concrete two-step Yukawa exposure of a neutral normal-model dark mode. It is not an estimate of decay width or a proof about every closed-channel solution. In particular, matrix elements of $V_Y^2$ do not forbid cancellations between kinetic, quartic, and other Yukawa contributions in an eigen-equation solution.

## Consequence for the full operator

The exact point-spectrum problem concerns solutions regular in the core as well as square-integrable in every exterior channel. The present calculations show why a local Rellich argument based only on outgoing singleton amplitudes is insufficient at the level of the faithful radial normal operator. Even proving an algebraic cyclicity property for its ground-band coupling would not identify the vanishing radiation amplitude with a vanishing ground component: (5)–(10) separate these statements explicitly.

For the full BFSS operator, a global route can instead be stated in terms of Cauchy data on an artificial finite-radius interface. Let $\mathcal C_{\rm int}(E)$ be the traces of interior-regular solutions and $\mathcal C_{\rm ext}^{L^2}(E)$ the traces of solutions square-integrable in the full exterior. An eigenfunction requires a nonzero matching pair in their intersection, with normal derivatives oriented consistently. This formulation does not require either space to be the graph of a single-valued Dirichlet-to-Neumann operator at exceptional energies.

An actual negative answer at $N=5$ would follow from proving this intersection zero above a finite energy, or from an equivalent global identity. No such identity is supplied by the local interaction contractions above. The exact full-channel projection still includes shape derivatives, all root couplings, nonquadratic terms, the slow Clifford fiber, and cluster degeneration; no controlled replacement of that problem by (5) is claimed.

The new obstruction is therefore more precise than noninjectivity on arbitrary sources: there are exact solutions of a BFSS-derived, genuinely coupled closed-channel equation with zero radiation. The unproved issue is their global compatibility in the specified BFSS operator, not local elliptic unique continuation of a function already known to vanish on an open set.
