# Physical source in the Schur dilation identity

## Result

The exact Schur lift extends continuously from slow $H^1_0$ to the physical form domain. Therefore the dilation test $A_sa$ is admissible for the actual interior $H^2$ amplitudes already constructed; no third derivative is needed. Combined with the new [covariant regularity estimate](covariant-regularity.md), this gives the concrete source estimate

$$
\boxed{
\left|2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a]\right|
\le C\left(\frac{R_c}{\sqrt N}+N\right)\|f\|,
}
\tag{1}
$$

for a localized physical state $\psi$ satisfying $q[\psi]=O(N^{-1})$, $(H_\Omega-\varepsilon)\psi=f$, $\varepsilon=O(N^{-1})$, $\|f\|=O(N^{-1})$, and the far-field hypotheses below. Here $R_c=\sup_\Omega|c|$. This controls the actual Schur forcing, including the eliminated fast component.

A longitudinal radial cutoff at radius $R\asymp R_c\gg N^{3/2}$ supplies the required $o(N^{-1})$ forcing when its outer shell has vanishing mass and $o(N^{-1})$ localized charge energy. The estimate uses only that shell, retains every fast level, and assumes no global position moment. It does not supply the other cutoffs needed to confine the state to a bounded separated scalar chart. Their commutators must still be controlled. A complete sufficient local exclusion criterion, including a retained norm and the [boundary estimate](boundary-flux.md), appears below.

There are two additional results. The combined physical charge source has a first-derivative cancellation, with an exactly vanishing vacuum-to-vacuum dilation defect. Also, a complete homogeneous angular partition cancels the common ordinary-dilation forcing exactly. Neither identity permits replacing the exact Schur lift by the original physical state without accounting for their difference.

## Setting

Use the notation and accepted constructions of [schur-dilation.md](schur-dilation.md), [eigenstate-schur.md](eigenstate-schur.md), and [channel-coercivity.md](channel-coercivity.md). Inner products are conjugate-linear in their first argument. The slow domain $\Omega$ is bounded and separated; its entire neutral fast fiber is retained. Let

$$
\begin{gathered}
P=J_0J_0^*,\quad Q=1-P,\quad C=QH_\Omega Q,
\quad C\ge a_0K_s+\Delta Q,\\
\Delta\asymp\rho,\quad 0\le\varepsilon<\Delta,
\quad\gamma=\Delta-\varepsilon,
\quad R_\varepsilon=(C-\varepsilon)^{-1},\\
Z_\varepsilon=J_0-R_\varepsilon QH_\Omega J_0,
\qquad n_s=9(N-1),
\qquad A_s=-i(c\cdot\nabla_c+n_s/2).
\end{gathered}
\tag{2}
$$

The charge $D$ is used as a closed form map, $q(v,w)=\langle Dv,Dw\rangle$. No self-adjoint Dirichlet charge is required. The already proved first vacuum-column bound is

$$
\|DJ_0b\|\le F(b):=
C\bigl[(1+c_0)\|\nabla b\|+b_0\|b\|\bigr],
\quad
c_0=C\kappa^{1/2}N^3\rho^{-3/2},
\quad b_0=C\kappa N^4\rho^{-1}+c_0N/\rho.
\tag{3}
$$

For a physical multiplier $\eta$ and an exact normalized eigenvector $H\Psi=\varepsilon\Psi$, write

$$
\psi=\eta\Psi,\quad a=J_0^*\psi,\quad
f=(H_\Omega-\varepsilon)\psi,
\quad
\alpha_\eta^2=\frac12\int|\nabla_X\eta|^2|\Psi|^2.
\tag{4}
$$

The exact IMS identity holds for every Hamiltonian eigenvector. For the form-dual estimate in the same display, choose in addition a signed eigenvector of the global charge, $D\Psi=\lambda\Psi$ with $\lambda^2=\varepsilon$:

$$
q[\psi]=\varepsilon\|\psi\|^2+\alpha_\eta^2,
\qquad
|f(v)|\le\alpha_\eta\bigl(\|Dv\|+\sqrt\varepsilon\|v\|\bigr).
\tag{5}
$$

The pointwise charge-eigenvector relation is needed for the cutoff-weighted term in the second bound; the global equality $\|D\Psi\|^2=\varepsilon\|\Psi\|^2$ alone does not supply it. The strong-source conclusions below explicitly require $f\in L^2$ and do not require this charge-eigenvector choice.

## Variational lift and dilation test

For $b\in H^1_0(\Omega)$ put $x=J_0b$. Riesz representation on the closed-block form space supplies $u_b\in Q\mathcal H$ such that

$$
q(v,x)=\langle C^{1/2}v,u_b\rangle,
\qquad \|u_b\|\le\|Dx\|.
\tag{6}
$$

Define

$$
w_b=C^{1/2}(C-\varepsilon)^{-1}u_b,
\qquad Z_\varepsilon b=x-w_b.
\tag{7}
$$

This agrees with the existing lift on the smooth core and solves its defining $Q$-stationarity equation. Expanding the form and using the spectral theorem gives

$$
\begin{aligned}
q[Z_\varepsilon b]
&=q[x]-\|u_b\|^2
+\varepsilon^2\|(C-\varepsilon)^{-1}u_b\|^2,\\
\|DZ_\varepsilon b\|
&\le\max(1,\varepsilon/\gamma)\,F(b),\\
\|Z_\varepsilon b\|^2
&\le\|b\|^2+\frac{\Delta}{\gamma^2}F(b)^2.
\end{aligned}
\tag{8}
$$

For the last line use $x\perp w_b$ and $\sup_{s\ge\Delta}s/(s-\varepsilon)^2=\Delta/\gamma^2$. In particular, $Z_\varepsilon:H^1_0\to D(q)$ is continuous. If $\varepsilon\le\Delta/2$, its form norm is no larger than the undressed vacuum-column form norm.

Suppose $a\in H^2$ has slow support in the interior of $\Omega$. With $V_t=e^{itA_s}$, put

$$
A_{s,t}a=\frac{V_ta-V_{-t}a}{2it}.
\tag{9}
$$

For small $t$, the transported supports remain inside $\Omega$, and $A_{s,t}a\to A_sa$ in $H^1_0$. Equations (5) and (8) imply $g[A_{s,t}a]\to g[A_sa]$, where $g[b]=f(Z_\varepsilon b)$. Thus the available two derivatives suffice for the exact reduced equation to accept the dilation test.

This argument does not claim uniform $H^2$ control of $A_{s,t}a$. The finite-column derivative also avoids a third derivative directly. If $r=r_\varepsilon$ and $U_t=e^{itA_d}$, the established column derivative $\delta r=i(rA_s-A_dr)$ obeys

$$
rV_ta-U_tra
=\int_0^tU_{t-s}(\delta r)V_sa\,ds.
\tag{10}
$$

Its right side is continuous for $a\in H^2$ because $\delta r:H^2\to L^2$ is bounded by the existing residual budget. Consequently $rA_{s,t}a-A_{d,t}ra\to-i\delta r\,a$ in $L^2$: the apparent third derivatives cancel before the limit.

Define the fixed-domain boundary functional at this regularity by

$$
\mathcal B_\Omega[a]
=\dot s_\varepsilon[a]
-\lim_{t\to0}i\bigl(s_\varepsilon[a,A_{s,t}a]
-s_\varepsilon[A_{s,t}a,a]\bigr).
\tag{11}
$$

The limit exists by the continuous reduced equation. The exact mass identity therefore extends to the actual $H^2$ amplitude:

$$
\boxed{
2\varepsilon\|Z_\varepsilon a\|^2+\mathfrak d_\varepsilon[a]
=\mathcal B_\Omega[a]
+2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a].
}
\tag{12}
$$

This is a definition and extension of the existing boundary functional, not a proof that it vanishes. It requires no weighted normal trace. The separate boundary analysis controls this same functional.

## Source norm

Let $n=\|a\|$, $G_1=\|\nabla a\|$, and $G_2=\|\nabla^2a\|$. Define

$$
B_0=R_cG_1+\frac{n_s}{2}n,
\qquad
B_1=R_cG_2+\left(1+\frac{n_s}{2}\right)G_1.
\tag{13}
$$

Then $\|A_sa\|\le B_0$ and $\|\nabla A_sa\|\le B_1$. The variational estimate immediately proves the form-dual bound

$$
|g[A_sa]|
\le\alpha_\eta\left\{
\left[\max(1,\varepsilon/\gamma)
+\frac{\sqrt{\varepsilon\Delta}}\gamma\right]
C[(1+c_0)B_1+b_0B_0]
+\sqrt\varepsilon B_0\right\}.
\tag{14}
$$

With only the earlier coarse $G_2=O(\kappa N^2\rho)$, this is at most $C\alpha_\eta\kappa^2N^{5/2}\rho^2$. Such a growing separation weight is not controlled by ordinary $L^2$ exhaustion; the precise limitation is recorded below.

For $f\in L^2$ there is a stronger estimate that uses the norm rather than the charge of the test. By (8),

$$
\begin{aligned}
\mathcal L(a):={}&B_0+n\\
&+\frac{\sqrt\Delta}{\gamma}
C\bigl[(1+c_0)(B_1+G_1)+b_0(B_0+n)\bigr],\\
\boxed{
\left|2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a]\right|
\le2\|f\|\mathcal L(a).
}
\end{aligned}
\tag{15}
$$

This controls the exact source $g[b]=\langle Z_\varepsilon b,f\rangle$; no replacement of $Z_\varepsilon a$ by $\psi$ occurs.

For completeness, the input from [covariant-regularity.md](covariant-regularity.md) is the actual-state estimate

$$
\begin{gathered}
\delta=C\frac{L_{N,\kappa}(\rho)+\kappa^2N^8+1}{\rho^2},
\qquad A=C\frac{\kappa^2N^6}{\rho},
\qquad Q_\delta=q[\psi]+\delta\|\psi\|^2,\\
G_2\le C\left[
\|H_\Omega\psi\|
+(\sqrt\delta+\sqrt{n_s}A)\sqrt{Q_\delta}
\right].
\end{gathered}
\tag{16}
$$

The state has compact slow support, belongs to $D(H_\Omega)$, and satisfies the hypotheses of that theorem. If $\kappa=O(N^k)$, $\rho=N^p$, $k\ge1$, and $p>2k+7$, then $q[\psi]=O(N^{-1})$ and $\|f\|=O(N^{-1})$ yield $G_1=O(N^{-1/2})$ and $G_2=O(N^{-1})$. In this regime $c_0=O(1)$, $b_0/\sqrt\rho=O(1)$, and $\gamma\asymp\Delta\asymp\rho$. Equations (13)–(15) give (1). A sufficient quantitative source condition is therefore

$$
\boxed{
(\sqrt N R_c+N^2)\,\|f\|\longrightarrow0.
}
\tag{17}
$$

It is an absolute condition for normalized physical eigenvectors. It is expressed in a physical commutator norm rather than in the unknown reduced functional $g[A_sa]$.

## Longitudinal shell

Let $e$ be the diagonalized matrix direction. In the density-flattened exact slice, the longitudinal coordinate $c_e$ has kinetic term $-\Delta_{c_e}/2$, and the missing momentum has no $p_{c_e}$ component. Hence a scalar longitudinal multiplier obeys the exact identity

$$
\boxed{
[H,\eta(c_e)]
=-\nabla_{c_e}\eta\cdot\nabla_{c_e}
-\frac12\Delta_{c_e}\eta.
}
\tag{18}
$$

The density convention matters: before flattening, the radial gauge Jacobian produces a Vandermonde drift. Its conjugation cancels in (18). The identity is unitary-equivalent to the physical commutator.

Write $S=\operatorname{supp}\nabla\eta\cup\operatorname{supp}\Delta\eta$. Let $\theta$ be a physical cutoff equal to one on a neighborhood of $S$, with support in a chart where the full-form estimate

$$
H\ge\frac12K_s-\frac{L_{N,\kappa}(\rho)}{\rho^2}
\tag{19}
$$

holds. Define

$$
m_\theta=\|\theta\Psi\|^2,
\qquad
j_S=\int_S|\nabla_{c_e}\Psi|^2,
\qquad
\alpha_\theta^2=\frac12\int|\nabla_X\theta|^2|\Psi|^2.
\tag{20}
$$

All norms and derivatives in (20), except the displayed ambient cutoff gradient, use the flattened slice. The form identity (5) and (19) give

$$
\boxed{
j_S\le4\left[
\left(\varepsilon+\frac{L_{N,\kappa}(\rho)}{\rho^2}\right)m_\theta
+\alpha_\theta^2
\right].
}
\tag{21}
$$

No global slow kinetic energy or position moment has been assumed. In particular, with $\ell_1=\|\nabla\eta\|_\infty$ and $h_2=\|\Delta\eta\|_\infty$,

$$
\|[H,\eta]\Psi\|
\le\ell_1\sqrt{j_S}+\frac{h_2}{2}\sqrt{m_\theta}.
\tag{22}
$$

For $\eta_R(c_e)=\chi(|c_e|/R)$, with a fixed smooth profile whose derivative is supported away from zero, the longitudinal dimension is $N-1$, so

$$
\ell_1\le C/R,\qquad h_2\le CN/R^2,
\qquad
\|f_{\rm long}\|
\le C\left(R^{-1}\sqrt{j_S}+NR^{-2}\sqrt{m_\theta}\right).
\tag{23}
$$

Suppose $R_c\asymp R$, $R/N^{3/2}\to\infty$, and $m_\theta$ stays bounded. Multiplying (23) by the factor in (17) gives

$$
(\sqrt N R_c+N^2)\|f_{\rm long}\|
\le C\left[\sqrt{Nj_S}
+\frac{N^{3/2}}R\sqrt{m_\theta}\right](1+o(1)).
\tag{24}
$$

Consequently the following entirely local shell conditions are sufficient:

$$
\boxed{
m_\theta=o(1),\qquad
\alpha_\theta^2=o(N^{-1}),\qquad
L_{N,\kappa}(\rho)/\rho^2=o(N^{-1}).
}
\tag{25}
$$

They give $j_S=o(N^{-1})$ by (21), and hence (17) for the longitudinal source by (24). The last condition already holds in the displayed polynomial far-field regime. Small IMS error alone would not suffice if the cutoff shell carried a fixed fraction of the eigenvector: its longitudinal energy can then remain of order $\varepsilon$.

A purely longitudinal multiplier does not compactify $c_\perp$ or enforce bounded pair ratios. For a practical product $\eta_R\zeta$, the exact forcing splits as

$$
[H,\eta_R\zeta]\Psi
=\zeta[H,\eta_R]\Psi
+\eta_R[H,\zeta]\Psi
-\nabla_X\eta_R\cdot\nabla_X\zeta\,\Psi.
\tag{26}
$$

The first term is controlled by (23). The last two constitute the remaining chart source. They must obey (17) separately, or be treated by an independently justified cancellation. A fixed angular or collision cutoff is not removed by the longitudinal estimate.

## Joint local exclusion criterion

Consider exact normalized eigenvectors with $\varepsilon_N\in[\alpha/(2N),\beta/(2N)]$, where $\alpha>0$. Suppose physical cutoffs and scalar charts satisfy all of the following concrete conditions:

* $\psi_N=\eta_N\Psi_N\in D(H_{\Omega_N})$ has interior slow support, $\|\psi_N\|\ge c>0$, $\alpha_{\eta_N}^2=O(N^{-1})$, and $f_N=[H,\eta_N]\Psi_N\in L^2$.
* The accepted full-fast-space coercivity and regularity hypotheses hold uniformly, with $\kappa=O(N^k)$, $\rho=N^p$, $k\ge1$, and $p>2k+7$. The energy-scale derivative estimate (16), substituted into the exact defect budget as carried out in [local-mass-exclusion.md](local-mass-exclusion.md), gives $\mathfrak d_\varepsilon[a]=o(N^{-1})$. The earlier sufficient exponent $p>(5k+17)/2$ used the coarse Hessian and is no longer needed here.
* The physical source satisfies (17). It is enough for its longitudinal part to obey (23)–(25), with $R\asymp R_c\gg N^{3/2}$, and for the explicit remaining terms in (26) to satisfy (17).
* The slow boundary collar obeys the quantitative condition below.

The boundary theorem of [boundary-flux.md](boundary-flux.md) uses $h=r_\varepsilon a$ and a cutoff $\xi=1$ near $\operatorname{supp}h$. Let $\ell=\operatorname{dist}(\operatorname{supp}(1-\xi),\operatorname{supp}h)>0$, $B_1=\|\nabla\xi\|_\infty$, $B_2=\|\nabla^2\xi\|_\infty$, and

$$
\begin{gathered}
\beta_Q=2(1+C_0/\Delta),\qquad
\Lambda=(2\Delta)^{-1}+4\beta_Q/\rho^4,\\
\omega=\min\{(8\Lambda)^{-1/2},\rho^2/8\},\qquad
\mathcal T=1+N\kappa\rho+R_c+B_1+B_2+\omega.
\end{gathered}
\tag{27}
$$

Its sufficient collar condition is

$$
\boxed{
N\mathcal T^{12}e^{-\omega\ell}\|r_\varepsilon a\|^2\longrightarrow0.
}
\tag{28}
$$

In particular, a fixed positive slow collar with polynomial geometric parameters satisfies this condition in the stated far field. The theorem yields $\mathcal B_\Omega[a]=o(N^{-1})$ without assuming a normal trace or $H^3$ regularity of $a$.

These hypotheses are incompatible with the exact mass identity (12). Indeed, (17) gives its source term $o(N^{-1})$. The boundary condition and established defect give the same scale for the other terms. Moreover

$$
\psi_N-Z_\varepsilon a_N=R_\varepsilon Qf_N,
\qquad
\|\psi_N-Z_\varepsilon a_N\|\le\gamma^{-1}\|f_N\|=o(1),
\tag{29}
$$

so $\|Z_\varepsilon a_N\|\ge c-o(1)$. The left mass term is at least $\alpha(c-o(1))^2/N$, a contradiction.

This is a conditional local exclusion theorem with explicit cutoff, shell, boundary, and retained-norm hypotheses. The remaining global problem is to produce such a norm-retaining family from arbitrary putative BFSS eigenvectors, including the natural-scale core, collision region, proper-block channel, and transverse angular source. None is eliminated by merely choosing a larger longitudinal radius.

## Combined physical charge source

There is a separate cancellation that can improve a physical source estimate before taking its Schur reduction. On an energy eigenspace choose a signed eigenvector of one global charge, $D\Psi=\lambda\Psi$, $\lambda^2=\varepsilon$. Put $k=[D,\eta]\Psi$. Then

$$
D\psi=\lambda\psi+k,\qquad f=(D+\lambda)k,
\qquad\operatorname{Re}\langle\psi,k\rangle=0.
$$

For an admissible self-adjoint generator $A$,

$$
\langle A\psi,f\rangle
=2\lambda\langle A\psi,k\rangle
+\langle[D,A]\psi,k\rangle+\langle Ak,k\rangle,
\qquad
\operatorname{Re}\langle\psi,f\rangle=\|k\|^2.
$$

The last term in the first identity is real. With $C_A=[D,A]+iD$, the $-iD$ part cancels the complete IMS term, giving

$$
\boxed{
S_{\rm phys}:=2\operatorname{Im}\langle A\psi,f\rangle
-2\operatorname{Re}\langle\psi,f\rangle
=4\lambda\operatorname{Im}\langle A\psi,k\rangle
+2\operatorname{Im}\langle C_A\psi,k\rangle.
}
\tag{30}
$$

For the corrected total generator $A_d=A_{\rm tot}-L$, write the charge as its momentum part plus its quadratic multiplication part, $D=T+U$. Homogeneity gives

$$
C_{A_d}=3iU-[D,L].
\tag{31}
$$

Thus the combined source contains no second derivative of $\Psi$.

The vacuum cancellation is stronger. The first error column

$$
E_0=DJ_0-J_0D_s=V+\mathcal CJ_0
$$

is $Q$-valued: the vacuum expectation of the mixed derivative vanishes by Gaussian parity. Since $A_dJ_0=J_0A_s$,

$$
C_{A_d}J_0=i(E_0-\delta E_0),
\qquad
\delta E_0=V+\frac52\mathcal CJ_0-iF_dE_0.
\tag{32}
$$

Consequently $PC_{A_d}P=0$ exactly, and the finite-column estimate is

$$
\|C_{A_d}J_0b\|
\le\mathsf B_1\|\nabla b\|+\mathsf B_0\|b\|,
\quad
\mathsf B_1=CNc_0,\quad \mathsf B_0=CNb_0.
\tag{33}
$$

The $PQ$ block is its negative adjoint because $C_{A_d}$ is anti-Hermitian on the core. On $Q$, the accepted $K_{\rm phys}+V\le2q+2C_0\|\cdot\|^2$ and bounded-correction estimates imply

$$
\|C_{A_d}v\|\le M_D\|Dv\|,
\qquad
M_D=3\sqrt{2(1+C_0/\Delta)}+M_L+\|L\|.
\tag{34}
$$

In the stated far field, $M_D\le C\sqrt\kappa N$.

For a longitudinal $\eta(c_e)$, the multiplier $[D,\eta]=-i\Gamma_e\cdot\nabla\eta$ commutes with $P$. Choose $\theta=1$ near the source support and write $\theta\Psi=J_0a+v$. Put $n=\|a\|$, $s=\|\nabla a\|$, $t=\|Dv\|$, $\ell_1=\|\nabla\eta\|_\infty$, and $\ell_2=\|\nabla^2\eta\|_{{\rm HS},\infty}$. Define

$$
F_Q=\frac{R_c}{\sqrt{a_0\Delta}}
+\frac{2(1+C_0/\Delta)}\rho+\frac{\|L\|}\Delta.
$$

Blockwise use of (30)–(34) gives the explicit first-derivative bound

$$
\boxed{
\begin{aligned}
|S_{\rm phys}|\le C\Bigg\{&
\sqrt\varepsilon\,\ell_1(R_csn+F_Qt^2)\\
&+\frac{M_D\ell_1}{\sqrt\Delta}
\left(1+\frac{\ell_1}{\sqrt\Delta}\right)t^2\\
&+\frac t{\sqrt\Delta}
\left[\mathsf B_1\ell_1s+
\bigl(\mathsf B_1(\ell_1^2+\ell_2)+\mathsf B_0\ell_1\bigr)n\right]
\Bigg\}.
\end{aligned}
}
\tag{35}
$$

Here the $PP$ term of the $A_d$ pairing is at most $C\ell_1R_csn$; scalar divergence and cutoff-derivative terms have zero imaginary part. The $QQ$ fast current uses

$$
\|p_zv\|\,\||z|v\|
\le\frac{K_{\rm phys}[v]+V[v]}\rho
\le\frac{2(1+C_0/\Delta)}\rho\,t^2.
$$

Applying (33) to the slow Clifford multiplier produces only $\ell_2n+\ell_1s$, explaining the remaining terms. Thus no derivative of $v$ beyond its charge norm enters. The actual localized-state input is

$$
\begin{gathered}
q[\theta\Psi]=\varepsilon\|\theta\Psi\|^2+\alpha_\theta^2,\\
s^2\le C\left(q[\theta\Psi]
+\frac{L_{N,\kappa}(\rho)+\kappa^2N^2}{\rho^2}\|\theta\Psi\|^2\right),\\
t^2\le2q[\theta\Psi]+2F(a)^2.
\end{gathered}
\tag{36}
$$

The source can therefore be small from local shell mass and charge energy. A general transverse slow cutoff has a charge symbol linear in $z$ and loses the simple $P/Q$ split. Its fast current can require $|z|^2v$ or weighted fast energy, which (36) alone does not provide.

## Physical source versus Schur source

Formula (35) is not substituted for the Schur source in (12). Their exact difference should be retained. Set $\phi=Z_\varepsilon a$, $e=R_\varepsilon Qf=\psi-\phi$, and formally $\delta Z=i(ZA_s-A_dZ)$. Whenever the displayed terms are separately defined,

$$
\begin{aligned}
2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a]
={}&S_{\rm phys}
-2\operatorname{Im}\langle A_de,f\rangle
+2\operatorname{Re}\langle e,f\rangle\\
&+2\operatorname{Re}\langle\delta Za,f\rangle.
\end{aligned}
\tag{37}
$$

For lower regularity this is an identity of simultaneous regularizations, not an assertion that all three correction terms have separate finite bounds. The direct estimate (15) avoids this difficulty and includes their combined contribution automatically.

Multiplying $A_d$ symmetrically by a compact slow scalar does preserve $P$, but it does not automatically create a form-$C^1$ generator on the whole fast space. The resulting vector field contains $(h(c)c,h(c)z)$, whose cross derivative produces $(z\cdot p_z)(\nabla h\cdot p_c)$. At fixed separated collinear centers, fast-tail packets with $z=RZ$ and frequency $R^3$ can have charge form of order $R^6$ while this term is of order $R^7$. The Gaussian projection correction is negligible there. Thus the variational $H^1$ test argument, rather than an unproved compact-generator commutator estimate, supplies the domain repair used in (12).

## Angular partition and exhaustion

The independent derivation and precise weighted-cutoff criterion are in [annulus-exhaustion.md](annulus-exhaustion.md). Here is the cancellation relevant to dilation. Let $\sum_j\chi_j^2=1$ be a complete physical quadratic partition, with real homogeneous degree-zero $\chi_j$. For a compactly supported smooth $\phi$, set $f=(H-\varepsilon)\phi$, $\phi_j=\chi_j\phi$, and $f_j=(H-\varepsilon)\phi_j$. Then

$$
\boxed{
\sum_j\left[
2\operatorname{Im}\langle A_{\rm tot}\phi_j,f_j\rangle
-2\operatorname{Re}\langle\phi_j,f_j\rangle
\right]
=2\operatorname{Im}\langle A_{\rm tot}\phi,f\rangle
-2\operatorname{Re}\langle\phi,f\rangle.
}
\tag{38}
$$

Indeed, $W_\chi=\frac12\sum_j|\nabla_X\chi_j|^2$ satisfies $\sum_j\chi_j[H,\chi_j]=W_\chi$, $[A_{\rm tot},\chi_j]=0$, and $X\cdot\nabla_XW_\chi=-2W_\chi$. The added imaginary contribution is $2\int W_\chi|\phi|^2$, canceling the added real contribution.

For a common corrected generator $A_d=A_{\rm tot}-L$ with $[L,\chi_j]=0$, the difference between the two sides of (38) is

$$
-2\operatorname{Im}\langle L\phi,W_\chi\phi\rangle.
\tag{39}
$$

Thus the cancellation remains exact if $[L,W_\chi]=0$. In particular this holds for a common-chart partition depending only on $c_e$, whose physical gradient norm and $W_\chi$ are longitudinal scalar multipliers. General transverse slow partitions have $W_\chi(c,z)$, usually quadratic in fast coordinates, and (39) need not vanish. Different chart generators leave their individual correction terms. The complete partition, including its uncontrolled complement, is essential; (38) provides no justified cancellation after deleting inconvenient channels. Schur reconstruction adds the differences in (37).

Finally, the old coarse bound (14) cannot be repaired by asserting that sufficiently distant shells always beat every polynomial weight. For a finite radial mass $d\mu(r)=\varrho(r)\,dr$, consider

$$
\mathcal E_W(\eta)
=\int_1^\infty W(r)|r\eta'(r)|^2\,d\mu(r).
\tag{40}
$$

Compact radial cutoffs converging to one in $L^2(\mu)$ with $\mathcal E_W\to0$ exist exactly when every sufficiently far tail has infinite resistance:

$$
\boxed{
\int_R^\infty\frac{dr}{r^2W(r)\varrho(r)}=\infty.
}
\tag{41}
$$

This follows by setting $t=\log r$ and minimizing $\int a(t)|\dot\eta|^2dt$, where $a=W(e^t)e^t\varrho(e^t)$: the transition energy is the reciprocal of $\int a^{-1}$. Every finite radial mass admits such cutoffs if and only if $\int^\infty dr/[r\sqrt{W(r)}]=\infty$. Positive polynomial weights fail this universal test. For example, $W=r^p$ and $d\mu=q r^{-q-1}dr$, $0<q<p$, have positive tail capacity $q(p-q)R^{p-q}$, even though the mass can be realized by a smooth $H^1$ function. These are cutoff obstructions, not BFSS eigenfunction examples.

The improved longitudinal estimate (23) removes this growing separation weight. At fixed rank, on an already controlled conic chart, ordinary outer shell mass and IMS energy can be made arbitrarily small by an exhausting radial cutoff; the radius can then be chosen diagonally with rank. This guarantees neither a polynomial choice of that radius nor retention of norm in separated scalar charts. Those geometric and transverse-source issues remain the global limitation.
