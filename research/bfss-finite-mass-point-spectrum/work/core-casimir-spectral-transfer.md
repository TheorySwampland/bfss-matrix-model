# Casimir transfer into the original mass window

The original packet has much less low-Casimir mass than the fixed positive fraction proved in the preceding batch. A finite-band barrier for the complete Yukawa constraint shows that its Casimir observation is close to the identity in norm. This transfers original-mass spectral capture from a scalar low-radius image to the actual intermediate matrix image, with the balanced observation retained explicitly as an error. The argument does not require the matrix image to have original-mass-order form energy.

A separate representation calculation improves the actual Yukawa bandwidth from an estimate in $\sqrt{C_F}$ to the exact bound $|\Delta C_F|\le34N$. Coordinate-independent Casimir filters then have form cost $Ca^4/N^2$. At $a=bN^{-1/3}$, this balances the scalar radius cost and gives an actual original-mass-order form image with both low-radius spatial support and high-Casimir support. That image transfers into the complete native Dirichlet Hamiltonian on its actual low-radius region.

The sole accepted analytic input is [the preceding original-observation calculation](core-original-observation-cover.md), including its exact physical normalization, original-packet constraint, potential observation, and finite-band fiber identities. These are used at their established scope. The new statements below are sixty-third-batch deductions, pending independent review.

## Setting

Let $L$ be the actual global physical Hamiltonian or its native full Dirichlet realization on a domain $\mathcal D$. Use

$$
L=-h^2\Delta_y+2\Phi(y)+2U(y),\qquad
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},
$$

$$
m_N=hN^{-4/3},\qquad
\Pi=\mathbf1_{[0,\varepsilon]}(L),\qquad
0\le\varepsilon\le\Lambda_0m_N,\qquad
\tau_N=\frac h{\sqrt{m_N}}\asymp N^{-1/3}.
\tag{1}
$$

Here $\Lambda_0$ is fixed. The canonical normalization with kinetic coefficient $-h^2/2$ is $L/2$, so all mass cutoffs change only by that fixed factor. Fix a real radial cutoff $0\le\chi\le1$ in a compact annulus $x_-\le x=|y|\le x_+$, strictly interior to $\mathcal D$ when a boundary is present. Write

$$
\omega=y/x,\qquad
\rho=\left\|\sum_i\omega_i^2\right\|^{1/2},\qquad r=x\rho,
\qquad C_F=\sum_b(\rho_b^{\rm F})^2,\qquad K=C_F^{1/2}.
\tag{2}
$$

Take the same nonnegative squared radius partition

$$
H_a=\sin\theta(\rho/a),\qquad G_a=\cos\theta(\rho/a),
\qquad H_a^2+G_a^2=1,
\tag{3}
$$

where $0\le\theta\le\pi/2$, $\theta=0$ below one, and $\theta=\pi/2$ above two. The angle is smooth and flat at those endpoints. Choose a nondecreasing smooth $0\le\zeta\le1$, zero below $1/2$ and one above one, and put

$$
E_\kappa(y)=\zeta\!\left(\frac{r^2C_F}{\kappa N^2}\right).
\tag{4}
$$

The fixed positive $\kappa$ is chosen sufficiently small below. All observations retain physical equivariance, every Spin(9) type, and both parities. A representation polarization used in one proof does not impose a restriction on the actual spin module.

For $c_0/s\le a\le a_0\le1$, define a uniform error bound

$$
\delta_{N,a}^2
=C_\chi\left[
h\sqrt{sa}+e^{-c_\chi\sqrt N/a}
+e^{-c_\chi\sqrt{Nd}}
\right].
\tag{5}
$$

The constants may depend on the fixed $\kappa$, cutoff profiles, and annulus, but not on $a$ or $N$ in this range. In particular $\delta_{N,a}\to0$ uniformly for bounded $a$.

## A nearly complete Casimir observation

For every scalar $|g|\le1$ supported in $\rho\le2a$ and every $u\in\operatorname{Ran}\Pi$,

$$
\boxed{
\begin{aligned}
\|(1-E_\kappa)g\chi u\|
&\le\delta_{N,a}\|u\|,\\
0\le\|g\chi u\|^2-\|E_\kappa g\chi u\|^2
&\le\delta_{N,a}^2\|u\|^2.
\end{aligned}}
\tag{6}
$$

No derivative bound on $g$ is needed. The second line is stronger than what would follow merely by applying the triangle inequality to the first: both follow from a small low-Casimir spectral projection. This is an estimate on the original packet, with no low-energy assumption on an individual fiber or observed image.

To prove it, retain the actual multiplier relation

$$
\Phi+2U=x\mathcal C,\qquad
\mathcal C=f+2x^3V,\qquad U=x^4V.
\tag{7}
$$

The accepted weighted constraint and $\mu\le12a$ on the support of $g$ imply

$$
\|(\Phi+2U)g\chi u\|
\le C_\chi\sqrt h\,(sa)^{1/4}\|u\|.
\tag{8}
$$

Choose a fixed $u_*>0$ allowed by the accepted lower-potential observation. Up to an exponentially small original norm, $U\ge u_*$ on the annulus. The scalar characteristic function of this good potential event commutes with every matrix in (7), so it can be inserted in (8) without any differentiation. It suffices to prove the following pointwise inequality on that event and integrate it.

The accepted fiber estimates are

$$
|\langle v,\Phi v\rangle|
\le\frac{\sqrt{960}\,r}{N}\|v\|
\sqrt{\langle v,C_Fv\rangle},
$$

$$
\mathbf1_I(K)\Phi\mathbf1_J(K)=0
\quad\text{if }\operatorname{dist}(I,J)>W_N:=\sqrt{2N}.
\tag{9}
$$

Thus, with $P_t=\mathbf1_{[0,t]}(K)$,

$$
\|P_t\Phi P_t\|\le\frac{\sqrt{960}\,rt}{N},
\qquad P_t\Phi=P_t\Phi P_{t+W_N}.
\tag{10}
$$

These are operator statements for arbitrary fiber vectors. They impose no pointwise smallness hypothesis on the original packet.

At a fixed configuration, set

$$
k=\frac{\sqrt\kappa N}{r},\qquad
J=\left\lfloor\frac{k}{W_N}\right\rfloor.
$$

For all sufficiently large $N$, uniformly on the annulus, $J\ge1$. Choose $\kappa$ so small that

$$
q_*:=\frac{\sqrt{960\kappa}}{u_*}<\frac12.
\tag{11}
$$

For $t=k+jW_N$, $0\le j<J$, one has $t+W_N\le2k$. Apply $P_t$ to $R_w=(\Phi+2U)w$. Since $U$ is scalar and $U\ge u_*$, equations (10)--(11) give

$$
\|P_tw\|\le q_*\|P_{t+W_N}w\|
+\frac{\|R_w\|}{2u_*}.
$$

Iteration yields the actual finite-band barrier

$$
\boxed{
\|P_kw\|
\le q_*^J\|w\|+\frac{\|(\Phi+2U)w\|}{2u_*(1-q_*)}
\le Ce^{-c\sqrt N/r}\|w\|+C\|(\Phi+2U)w\|.
}
\tag{12}
$$

There is no factor equal to the number of bands in the residual term; the geometric series is bounded. On $\rho\le2a$, $r\le2x_+a$, so the first term has the exponential in (5). Integrating (12), using (8), and restoring the exponentially small bad-potential part proves

$$
\|\mathbf1_{[0,\kappa N^2/r^2]}(C_F)\,g\chi u\|^2
\le\delta_{N,a}^2\|u\|^2.
\tag{13}
$$

The projections in (13) are merely measurable fiber multipliers; no form regularity is asserted or needed for them. Since

$$
(1-E_\kappa)^2\le
1-E_\kappa^2\le
\mathbf1_{[0,\kappa N^2/r^2]}(C_F),
$$

equation (13) proves both lines of (6).

For $b_M=M/s$ and $2b_M\le a$, keep

$$
\mathsf B_M=G_{b_M},\qquad
\mathsf J_{M,a}=H_{b_M}G_a.
\tag{14}
$$

The preceding high-radius observation $\mathcal Z_a$ has
$\|\mathcal Z_au\|^2=\|H_a\chi u\|^2$ up to its exponentially small loss. Combining its exact scalar partition with (6) upgrades the preceding positive cover to

$$
\boxed{
\begin{aligned}
0\le\|\chi u\|^2
-\bigl(\|\mathcal Z_au\|^2+\|\mathsf B_M\chi u\|^2
+\|E_\kappa\mathsf J_{M,a}\chi u\|^2\bigr)
\le\bigl(\delta_{N,a}^2+Ce^{-c\sqrt{Nd}}\bigr)\|u\|^2.
\end{aligned}}
\tag{15}
$$

The error is on the original input norm. Equation (15) still does not select which branch has positive observation.

## Transfer at the original spectral window

Let

$$
Q_\Lambda=\mathbf1_{[0,\Lambda m_N]}(L)
$$

be a spectral projection of the same actual global or native Hamiltonian. The accepted scalar IMS estimate, with its whole-packet spectral term, gives

$$
q_L[G_a\chi u]\le
\left[\Lambda_0m_N\|G_a\chi\Pi\|^2
+C_\chi h^2(1+a^{-2})\right]\|u\|^2.
$$

Consequently, if

$$
B_{N,a}^2=
\Lambda_0\|G_a\chi\Pi\|^2
+C_\chi\tau_N^2(1+a^{-2}),
$$

then

$$
\|(1-Q_\Lambda)G_a\chi u\|
\le\Lambda^{-1/2}B_{N,a}\|u\|.
\tag{16}
$$

The quantity $B_{N,a}$ is bounded whenever $a\ge b\tau_N$ for a fixed $b>0$; the added scalar error tends to zero relative to $m_N$ when $a/\tau_N\to\infty$.

The balanced cutoff can be retained as an observation rather than paid for as a derivative. Indeed $(1-H_{b_M})^2\le G_{b_M}^2$, and $G_a=1$ on the support of $G_{b_M}$. Equations (6) and (14) imply

$$
\boxed{
\|E_\kappa\mathsf J_{M,a}\chi u-G_a\chi u\|
\le\|\mathsf B_M\chi u\|+\delta_{N,a}\|u\|.
}
\tag{17}
$$

This yields both the actual tail estimate and the captured norm estimate

$$
\boxed{
\begin{aligned}
\|(1-Q_\Lambda)E_\kappa\mathsf J_{M,a}\chi u\|
&\le\|\mathsf B_M\chi u\|
+\left(\delta_{N,a}+\frac{B_{N,a}}{\sqrt\Lambda}\right)\|u\|,\\
\|Q_\Lambda E_\kappa\mathsf J_{M,a}\chi u\|
&\ge\|G_a\chi u\|-\|\mathsf B_M\chi u\|
-\left(\delta_{N,a}+\frac{B_{N,a}}{\sqrt\Lambda}\right)\|u\|.
\end{aligned}}
\tag{18}
$$

In particular, on any sequence or subspace for which the balanced observation is small and the low-radius observation is bounded below, the actual intermediate matrix image has positive capture in a fixed enlarged original mass window. If the balanced observation tends to zero and $a\ge b\tau_N$, its high-energy norm can be made arbitrarily small by taking a sufficiently large fixed $\Lambda$ and then large $N$.

This conclusion uses norm closeness, not an original-mass-order bound on the mean energy of $E_\kappa\mathsf J_{M,a}\chi u$. A small high-energy tail may still carry a larger form energy. The earlier matrix form budget is therefore not contradicted or silently improved by (18).

For completeness, (18) can be joined to the actual high-radius spectral observation. Under the preceding high-frame hypotheses, including $Na^2>1296$, its scalar budget gives a constant $C_\chi$ such that

$$
\boxed{
\begin{aligned}
&\|Q_\Lambda\mathcal Z_au\|^2+\|\mathsf B_M\chi u\|^2
+\|Q_\Lambda E_\kappa\mathsf J_{M,a}\chi u\|^2\\
&\qquad\ge\frac14\|\chi u\|^2
-C_\chi\left[
\delta_{N,a}^2+
\frac{\Lambda_0+\tau_N^2(1+a^{-6})}{\Lambda}
+m_N^{-1}e^{-c\sqrt{Nd}}
\right]\|u\|^2.
\end{aligned}}
\tag{19}
$$

The projection on the continuous high column acts on each actual output. To obtain (19), the second line of (18) bounds $\|G_a\chi u\|$ by the sum of the captured intermediate norm, the balanced norm, and its stated error. Squaring and using the high-frame tail bound proves the result. If $a\gg h^{1/18}$, the polynomial high-frame error in (19) is $o(1)/\Lambda$. Positive original annular observation then forces one of the three displayed positive observations for sufficiently large fixed $\Lambda$.

The balanced term remains unprojected in (19); its separate dynamics have their own accepted scale. Projection by $Q_\Lambda$ does not preserve the precise spatial or Casimir support of an individual observed vector. The native construction below preserves the spatial domain explicitly at a narrower radius.

## Bandwidth in the actual fermion representation

As a color representation, the actual complex fermion module is

$$
\mathcal F_N\simeq
\bigwedge\!\left(\mathbb C^8\otimes\mathfrak{sl}_N(\mathbb C)\right).
\tag{20}
$$

Pairing the sixteen real adjoint fermions into eight complex families gives this exterior representation. The color action preserves the polarization. Its possible spin-lift scalar correction is half the trace of a one-particle color generator, which is zero. No Spin(9) invariance of this proof polarization is required.

Use traceless weight coordinates with roots $e_i-e_j$ of squared length two. Each root can occur at most eight times in an exterior weight of (20), and zero weights do not change its coordinates. Hence every weight, including each highest weight $\lambda$ occurring in $\mathcal F_N$, satisfies

$$
|\lambda_i|\le8(N-1).
\tag{21}
$$

The coefficients of $\Phi(y)=\sum_{i,b}y_i^bY_i^b$ form color-adjoint tensor operators. A nonzero block from color type $V_\lambda$ to $V_\mu$ therefore requires $V_\mu\subset V_\lambda\otimes\mathrm{ad}$. Since $\mathrm{ad}\subset\mathbb C^N\otimes(\mathbb C^N)^*$, the fundamental and dual tensor rules imply

$$
\mu-\lambda=0\quad\text{or}\quad e_i-e_j.
\tag{22}
$$

Here is the short partition argument for that rule. The fundamental tensor adds one box to a dominant generalized partition, giving $\lambda+e_i-N^{-1}\mathbf1$. Tensoring next with the dual removes a box, giving $\lambda+e_i-e_j$, and only dominant intermediate and final weights occur. Equivalently the dual is $\bigwedge^{N-1}\mathbb C^N$ followed by determinant removal: the vertical strip adds one box to every row except $j$, and determinant removal subtracts one from every row. This is the same two-step rule and includes $i=j$. It concerns the complete tensor product, so passing to its adjoint summand cannot introduce another difference.

In the actual color normalization, with $C_{\mathrm{ad}}=2N$,

$$
c(\lambda)=\langle\lambda,\lambda+2\varrho\rangle,\qquad
\varrho_i=(N+1-2i)/2.
$$

For $\mu=\lambda+e_i-e_j$,

$$
c(\mu)-c(\lambda)
=2(\lambda_i-\lambda_j)+2(\varrho_i-\varrho_j)+2.
$$

Equations (21)--(22) therefore prove the exact actual bandwidth

$$
\boxed{
\mathbf1_I(C_F)\Phi(y)\mathbf1_J(C_F)=0
\quad\text{if }\operatorname{dist}(I,J)>q_N:=34N.
}
\tag{23}
$$

Indeed the difference is at most $34(N-1)+2\le34N$. This bound includes every multiplicity and fermion sector. It uses the actual adjoint tensor character and actual Fock weight range, not just the weaker double-commutator Casimir identity.

If $B$ has bandwidth $q_N$ relative to $C_F$, the reproducing-kernel argument from the preceding batch, now with $C_F$ itself, gives

$$
\|[C_F,B]\|\le Cq_N\|B\|,\qquad
\|[C_F,[C_F,B]]\|\le Cq_N^2\|B\|.
\tag{24}
$$

These are dimension-free bounds: conjugating $B$ by $e^{itC_F}$ gives frequencies in $[-q_N,q_N]$, and the first two derivatives of a fixed rescaled Schwartz reproducing kernel have $L^1$ norms $Cq_N$ and $Cq_N^2$.

For a fixed smooth cutoff $F$ on the positive axis, extend it smoothly to the negative axis so that $F-1$ has compact support. Fourier inversion and Duhamel give

$$
\|[F(C_F/T),B]\|\le C_FT^{-1}\|[C_F,B]\|.
$$

The first commutator retains the same bandwidth. Applying this observation twice yields

$$
\|[F(C_F/T),[F(C_F/T),\Phi]]\|
\le C_F\min\{1,(q_N/T)^2\}\|\Phi\|.
\tag{25}
$$

## A fixed filter with mass-order form

Set

$$
R_a=2x_+a,\qquad
T_a=\frac{\kappa N^2}{R_a^2},\qquad
\mathsf F_a=\zeta(C_F/T_a).
\tag{26}
$$

This matrix is independent of $y$. On $\rho\le2a$, monotonicity gives $0\le E_\kappa\le\mathsf F_a\le1$. Consequently (6) implies

$$
\|(1-\mathsf F_a)g\chi u\|\le\delta_{N,a}\|u\|,
\qquad
0\le\|g\chi u\|^2-\|\mathsf F_ag\chi u\|^2
\le\delta_{N,a}^2\|u\|^2.
\tag{27}
$$

The actual output $\mathsf F_aG_a\chi u$ has spatial support $\rho\le2a$ and fermion support $C_F\ge T_a/2$. This fixed Casimir condition is weaker than the variable condition in (4) at very small $r$; no equality between the two supports is asserted.

There is no coordinate derivative of $\mathsf F_a$. From (23), (25), and $\|\Phi\|\le4\sqrt2x_+$,

$$
\|[\mathsf F_a,[\mathsf F_a,\Phi]]\|
\le C_{\kappa,\chi}\frac{a^4}{N^2}.
\tag{28}
$$

For the real scalar cutoff $g$, put $D=\mathsf F_ag\chi$. The exact matrix IMS identity in convention (1) is

$$
\begin{aligned}
q_L[Du]={}&\operatorname{Re}\langle Lu,D^2u\rangle
+h^2\sum_j\|\mathsf F_a\partial_j(g\chi)u\|^2\\
&-\langle g\chi u,[\mathsf F_a,[\mathsf F_a,\Phi]]g\chi u\rangle.
\end{aligned}
\tag{29}
$$

The coefficient of the last term is one because the potential is $2\Phi$. The first-derivative matrix commutator vanishes; this calculation does not discard a Clifford-valued principal symbol.

For $u=\Pi u$, the exact spectral term is bounded by $\varepsilon\|D\Pi\|^2\|u\|^2$. Using $g=G_a$ gives

$$
\boxed{
q_L[\mathsf F_aG_a\chi u]
\le\left[
\varepsilon\|\mathsf F_aG_a\chi\Pi\|^2
+C_{\kappa,\chi}\left(h^2(1+a^{-2})+\frac{a^4}{N^2}\right)
\right]\|u\|^2.
}
\tag{30}
$$

The spectral term belongs to the whole original map, not an individual image norm.

Now choose a fixed $b>0$ and

$$
a=bN^{-1/3}.
\tag{31}
$$

The two errors satisfy

$$
\frac{h^2a^{-2}}{m_N}=b^{-2}hN^2=O(b^{-2}),
\qquad
\frac{a^4N^{-2}}{m_N}=\frac{b^4}{hN^2}=O(b^4),
\qquad h^2=o(m_N).
\tag{32}
$$

Thus $\mathsf F_aG_a\chi\Pi$ is an actual original-mass-order form map, with near-complete Gram relative to $G_a\chi\Pi$ and the exact supports stated after (27). This is a fixed-enlargement result: $h^2/a^2=o(m_N)$ requires $a\gg N^{-1/3}$, whereas $a^4/N^2=o(m_N)$ requires $a\ll N^{-1/3}$. The present bounds do not make both errors little-o simultaneously.

## Continuous Casimir resolution

One can retain a Casimir label without losing the mass-order total budget. Fix real $f_0\in C_c^\infty((-1,1))$ with $\int f_0^2=1$, and define

$$
\ell=T_a/8,\qquad
\mathsf F_t=\ell^{-1/2}f_0((C_F-t)/\ell),
\qquad \int_{\mathbb R}\mathsf F_t^2\,dt=I.
\tag{33}
$$

All matrices are coordinate independent and preserve the actual physical form domain. Let

$$
\mathcal A_\ell(B)=\int\mathsf F_tB\mathsf F_t\,dt,\qquad
c_{f_0}(v)=\int f_0(z)f_0(z+v)\,dz.
$$

In a $C_F$ eigenbasis the exact action is

$$
(\mathcal A_\ell(B))_{cc'}
=c_{f_0}((c-c')/\ell)B_{cc'}.
$$

Equivalently,

$$
\mathcal A_\ell(B)
=\int e^{i\tau C_F/\ell}Be^{-i\tau C_F/\ell}\,d\nu(\tau),
\qquad
d\nu(\tau)=\frac{|\widehat f_0(\tau)|^2}{2\pi}\,d\tau.
\tag{34}
$$

The measure is an even probability measure, with second moment $\|f_0'\|_2^2$. Its first moment vanishes. Second-order Duhamel expansion and (24) therefore give

$$
\|\mathcal A_\ell(\Phi)-\Phi\|
\le\frac{\|f_0'\|_2^2}{2\ell^2}
\|[C_F,[C_F,\Phi]]\|
\le C_{f_0,\kappa,\chi}\frac{a^4}{N^2}.
\tag{35}
$$

The exact full-column form identity is

$$
\boxed{
\int q_L[\mathsf F_tw]\,dt
=q_L[w]+2\langle w,(\mathcal A_\ell(\Phi)-\Phi)w\rangle.
}
\tag{36}
$$

Its kinetic and scalar-potential terms are unchanged by (33). The matrix defect has no automatic favorable sign: its finite-fiber trace is zero, so a nonzero defect cannot be semidefinite. The improvement in (35) comes from the actual bandwidth, not from assigning a cancellation sign to the squared partition.

For $w=G_a\chi u$, scalar IMS and (35)--(36) give

$$
\int q_L[\mathsf F_tG_a\chi u]\,dt
\le\left[
\varepsilon\|G_a\chi\Pi\|^2
+C_{f_0,\kappa,\chi}
\left(h^2(1+a^{-2})+\frac{a^4}{N^2}\right)
\right]\|u\|^2.
\tag{37}
$$

Retain only the labels

$$
\mathcal I_a=[3T_a/8,\infty),\qquad
\mathcal Y_{a,t}=\mathsf F_tG_a\chi,\quad t\in\mathcal I_a.
\tag{38}
$$

Every retained output has

$$
\rho\le2a,\qquad C_F\ge t-\ell\ge T_a/4.
\tag{39}
$$

If $c\ge T_a/2$, every nonzero $\mathsf F_t(c)$ has $t\ge3T_a/8$. Hence

$$
\int_{\mathcal I_a}\mathsf F_t^2\,dt
\ge\mathbf1_{[T_a/2,\infty)}(C_F)\ge\mathsf F_a^2.
$$

Equations (27) and (37), and nonnegativity of the actual output form when dropping the other labels, imply at (31)

$$
\boxed{
\begin{aligned}
0\le\|G_a\chi u\|^2
-\int_{\mathcal I_a}\|\mathcal Y_{a,t}u\|^2\,dt
&\le\delta_{N,a}^2\|u\|^2,\\
\int_{\mathcal I_a}q_L[\mathcal Y_{a,t}u]\,dt
&\le C_{b,\Lambda_0,\chi,\kappa,f_0}m_N\|u\|^2.
\end{aligned}}
\tag{40}
$$

There is no balanced-radius inner cutoff in (30) or (40). Adding $H_{M/s}$ as a form localization would restore its separate derivative cost. The wider-radius norm transfer in (17)--(19) handles that cutoff in a different way.

## Native low-radius transfer

The original realization and a new native subdomain realization must be distinguished. Choose a fixed open radial interval $(x_0,x_1)$ containing $\operatorname{supp}\chi$ with positive margin. Define the actual invariant open set

$$
\Omega_a=
\mathcal D\cap\{x_0<|y|<x_1,\ \rho(y)<2a\},
\tag{41}
$$

omitting $\mathcal D$ in the global case. Let $L_{\Omega_a}^{\rm D}$ be the full physical Dirichlet realization of the same differential Hamiltonian on this set, extended by zero when compared with the original Hilbert space. It retains all fermion components and all Spin(9) types. There is no compression to a Casimir eigenspace.

Every raw output $\mathsf F_aG_a\chi u$ and $\mathcal Y_{a,t}u$ belongs to the physical form domain of $L_{\Omega_a}^{\rm D}$. To justify the new boundary trace, $G_a$ is flat and zero at $\rho=2a$, while $\rho$ is Lipschitz. Cutting it off at $\rho<2a-\epsilon$ converges in the form norm as $\epsilon\downarrow0$; the cutoff derivative is absorbed by the vanishing of $G_a$ and its first derivative there. The radial cutoff already has positive margin, and the original Dirichlet trace is retained. This argument is at each fixed $N$ and requires no uniform boundary regularity for the level set.

Extension by zero identifies the native and original forms on these raw outputs:

$$
q_{L_{\Omega_a}^{\rm D}}[z]=q_L[z].
\tag{42}
$$

Their nonnegativity follows from the original physical form. No self-adjoint Dirichlet supercharge is introduced.

Set

$$
Q_{\Omega_a,\Lambda}
=\mathbf1_{[0,\Lambda m_N]}(L_{\Omega_a}^{\rm D}).
\tag{43}
$$

At $a=bN^{-1/3}$, equations (27), (30), and (40)--(42) give the actual native positive observations

$$
\boxed{
\begin{aligned}
\|Q_{\Omega_a,\Lambda}\mathsf F_aG_a\chi u\|^2
&\ge\|G_a\chi u\|^2
-\left(\delta_{N,a}^2+\frac{C_b}{\Lambda}\right)\|u\|^2,\\
\int_{\mathcal I_a}
\|Q_{\Omega_a,\Lambda}\mathcal Y_{a,t}u\|^2\,dt
&\ge\|G_a\chi u\|^2
-\left(\delta_{N,a}^2+\frac{C_b'}{\Lambda}\right)\|u\|^2.
\end{aligned}}
\tag{44}
$$

The constants include the fixed input cutoff $\Lambda_0$ and the displayed fixed profiles. The same estimates hold with $Q_{\Omega_a,\Lambda}$ replaced by $Q_\Lambda$ of the original realization, because the raw form bounds are the same.

These two transfers have different support conclusions. Projection by the original $Q_\Lambda$ need not preserve either exact support in (39). Projection by $Q_{\Omega_a,\Lambda}$ preserves the spatial domain $\Omega_a$ by its native Dirichlet realization, but can mix Casimir labels through the Yukawa term. The high-Casimir support in (39) belongs to the actual raw source of that transfer. Neither projection is claimed to preserve it exactly.

If a finite-dimensional subspace $W\subset\operatorname{Ran}\Pi$ satisfies $\|G_a\chi u\|\ge\gamma\|u\|$ for all $u\in W$, choosing fixed $\Lambda>2C_b/\gamma^2$ and then large $N$ makes the first map in (44) injective on $W$. Therefore the concrete native count reduction is

$$
\dim W\le
\operatorname{rank}\mathbf1_{[0,\Lambda m_N]}(L_{\Omega_a}^{\rm D}).
\tag{45}
$$

The right side is finite for each fixed $N$: the domain is bounded, the fermion module is finite, and the full Dirichlet form has compact resolvent. No bound uniform in $N$ is claimed. Equation (45) is a reduction to an actual native low-radius problem, not its solution.

## Scope

There are two distinct completed transfers. For $a\gtrsim N^{-1/3}$, the original constraint and the finite-band barrier make the variable Casimir observation nearly the identity on the actual low-radius packet. Equations (18)--(19) then retain original-mass spectral observation on the intermediate branch whenever the balanced observation is small, without assuming a low form energy for that matrix image. At the narrower critical scale $a=bN^{-1/3}$, the actual $34N$ bandwidth gives the stronger raw mass-order form image (30) and the labelled version (40), with the native spatial transfer (44).

Neither result proves that the low-radius branch has positive norm. Applying the preceding high quadratic block frame at the critical scale would cost $h^2a^{-6}\asymp N^{-2}$, above $m_N\asymp N^{-10/3}$. The high block normal form has not been extended to that scale. The broad norm transfer also does not establish a uniform native count or exclude a spectral atom.

All original-packet statements here require the actual $\Pi$ and interior annular observation in (1)--(2). A low-radius coefficient or target space obtained from another block reduction is not automatically such a packet; its operator, domain, trace, and error budget must first be matched to these hypotheses. No claim about an arbitrary reduced bulk vector is included.

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation uses the native spectral equation to obtain exponentially accurate norm and graph Casimir filtering at fixed quadratic radius, with physical angular and count bounds. See the [new derivation](core-casimir-native-dynamics.md).
