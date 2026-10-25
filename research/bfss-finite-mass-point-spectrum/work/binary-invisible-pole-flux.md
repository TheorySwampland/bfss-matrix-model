# Invisible pole flux and boundary resistance

**Batch 89 continuation.** The [relative invisible-pole theorem](binary-invisible-relative-flux.md) controls the positive-kernel projection defect after division by the actual Dirichlet energy. It reduces the complete collar residue to the true whole-zero-kernel overlap and bounds it above by a true exterior-tail Gram. The tail-normalized overlap and the finer matching scale remain unproved; the matrix resistance and flux identities below are retained.

## Result

The unpaid invisible Dirichlet residue has an exact boundary-flux representation and an exact matrix resistance law. These identities retain the whole invisible zero kernel, including its internal crossings and noncommuting boundary coupling. They require no relative tail ansatz for a zero mode.

In a parallel orthonormal frame of the actual invisible Dirichlet cluster, let $\mathsf L_R$ be its positive energy matrix and let $\mathsf N_R$ map its coefficient vector to the outward normal trace. Then

$$
\boxed{
\mathsf L_R'=-\frac12\mathsf N_R^*\mathsf N_R,
\qquad
\mathsf L_R=\frac12\int_R^\infty
\mathsf N_s^*\mathsf N_s\,ds .
}
\tag{1}
$$

The intrinsic residue operator is $\mathsf K_R=\tfrac14\mathsf N_R\mathsf L_R^{-1}\mathsf N_R^*$. Its trace is the logarithmic decay rate of the actual cluster determinant:

$$
\boxed{
\operatorname{Tr}\mathsf K_R
=-\frac12\frac{d}{dR}\log\det\mathsf L_R .
}
\tag{2}
$$

Consequently cancellation of the leading $k\sqrt R$ inward cost for every sufficiently large radius requires $-\log\det\mathsf L_R\ge(4k/3+o(1))R^{3/2}$. The accepted estimates do not establish or exclude this decay rate.

There is also a direct identity with the actual global invisible zero-mode boundary Gram $\mathsf W_R$. With the overlap matrix $\mathsf M_R$ defined below, the inverse energy satisfies

$$
\boxed{
(\mathsf L_R^{-1})'
=2\mathsf M_R^*\mathsf W_R^{-1}\mathsf M_R
+\frac12\mathsf L_R^{-1}
\mathsf N_{R,\perp}^*\mathsf N_{R,\perp}
\mathsf L_R^{-1}.
}
\tag{3}
$$

The second term is an explicit positive correction from normal flux orthogonal to the true zero-mode traces. Dropping it would replace the physical problem by a scalar resistance model. Its size and the orientation of the flux against the evanescent datum remain unpaid.

## Physical cluster and matching input

Use the original physical rank-two Hamiltonian $H_2=-\Delta/2+V_B+Y$, with its complete finite fermion module and gauge condition. The [visible-pole separation](binary-visible-pole-observation.md) identifies an isolated Dirichlet cluster of dimension

$$
d=\dim\ker A_2
$$

whose zero-extended projection converges to the global invisible zero kernel faster than every inverse power. Its eigenvalues are strictly positive and smaller than every inverse power. This note concerns $d>0$; when $d=0$, the preceding note already gives a positive order-$\sqrt R$ interior cost.

For either the original normalized datum or its constructed ungated analytic version, the accepted exact collar lift has

$$
\begin{aligned}
\operatorname{tr}_{\Sigma_R}E_R&=f_R,\qquad \|f_R\|=1,
\qquad g_R=H_2E_R,\\
q[E_R]&=(k+o(1))\sqrt R,\qquad
\|E_R\|=O(R^{-1/4}),\qquad
\|g_R\|=O(R^{-3/2}),\\
k&=\sqrt{2\lambda},\qquad\lambda=2\sqrt2 .
\end{aligned}
\tag{4}
$$

The physical first inward open component remains $R^{-3/2}[3/(4\sqrt\lambda)]\chi_e\otimes y_e$. It is part of $g_R$ and is not removed by a fast projection.

The visible pole and the remaining Dirichlet spectrum have already been paid in the exact positive quantity $\mathcal C_R^{\mathrm{inv}}$. The intrinsic residue form therefore satisfies

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R^{\mathrm{inv}}
-\langle f_R,\mathsf K_Rf_R\rangle
+O_M(R^{-M}),
\qquad
\mathcal C_R^{\mathrm{inv}}=(k+o(1))\sqrt R ,
}
\tag{5}
$$

for every fixed $M$. The definition of $\mathcal C_R^{\mathrm{inv}}$ remains exact. Its leading asymptotic alone is insufficient at the $R^{-5/2}$ matching scale.

## Smooth physical frame

Radial unitary scaling sends the ball problem to the fixed physical Dirichlet domain in the unit ball:

$$
H_R^D\sim
-\frac1{2R^2}\Delta+R^4V_B+RY,
\qquad
\mathcal D=H^2(B_1)\cap H_0^1(B_1)
\quad\text{in the physical subspace}.
\tag{6}
$$

The potentials are bounded matrix multipliers on the unit ball at each fixed $R$, and the coefficients are analytic in $R>0$. The gauge subspace is fixed under this scaling. The isolated finite cluster thus has smooth local orthonormal frames, including through internal eigenvalue crossings. One can patch these frames along the radius interval.

Choose a physical orthonormal frame $\psi_a^R$, $a=1,\ldots,d$, for the cluster. Derivatives below are evaluated at fixed ambient $X$. Define

$$
\begin{aligned}
(\mathsf L_R)_{ab}
&=\langle\psi_a^R,H_R^D\psi_b^R\rangle,\\
(\mathsf A_R)_{ab}
&=\langle\psi_a^R,\partial_R\psi_b^R\rangle,\\
\mathsf N_Rc
&=\sum_{a=1}^d c_a\,
\partial_\nu\psi_a^R\big|_{\Sigma_R},
\qquad \Sigma_R=\{r=R\}.
\end{aligned}
\tag{7}
$$

All traces are in the original physical boundary space. The frame functions are smooth up to the boundary. Their zero extensions have no first-order boundary distribution, because their Dirichlet trace vanishes.

Differentiating the moving boundary condition and the normalization gives

$$
\operatorname{tr}_{\Sigma_R}\partial_R\psi_a^R
=-\partial_\nu\psi_a^R,
\qquad
\mathsf A_R^*=-\mathsf A_R .
\tag{8}
$$

## Exact matrix shape identity

Differentiate the first line of (7). The moving-volume term vanishes because the frame has zero boundary trace. Green's identity with kinetic coefficient $-1/2$ gives

$$
\boxed{
\mathsf L_R'
=[\mathsf L_R,\mathsf A_R]
-\frac12\mathsf N_R^*\mathsf N_R .
}
\tag{9}
$$

For example, the derivative of the first argument contributes $-\mathsf A_R\mathsf L_R$. Moving $H_2$ from the differentiated second argument contributes $\mathsf L_R\mathsf A_R$ and the boundary term $\tfrac12\langle\partial_\nu\psi_a,\partial_R\psi_b\rangle =-\tfrac12\langle\partial_\nu\psi_a,\partial_\nu\psi_b\rangle$. This proves the sign and the factor in (9).

A unitary change of frame solving $U_R'=-\mathsf A_RU_R$ makes the connection vanish. In that parallel frame,

$$
\mathsf L_R'=-\frac12\mathsf N_R^*\mathsf N_R\preceq0.
\tag{10}
$$

Since all invisible eigenvalues tend to zero, $\mathsf L_R\to0$ in operator norm in every unitary frame. Integrating (10) proves (1). The integral includes the complete matrix products at different radii in this one parallel frame; no simultaneous diagonalization is made.

For a simple normalized eigenbranch, (9) reduces to the physical Hadamard identity

$$
\boxed{
\lambda_j'(R)
=-\frac12\|\partial_\nu\phi_j^R\|_{L^2(\Sigma_R)}^2 .
}
\tag{11}
$$

At a crossing, the branch slopes are the eigenvalues of the negative normal-flux Gram matrix on the crossing eigenspace, divided by two. The matrix formula (9) avoids selecting a preferred branch there.

## Flux observation and determinant

In any orthonormal cluster frame define

$$
\mathsf K_R
=\frac14\mathsf N_R\mathsf L_R^{-1}\mathsf N_R^*,
\qquad
J_R[f]=\langle f,\mathsf K_Rf\rangle .
\tag{12}
$$

This positive finite-rank boundary operator is invariant under unitary changes of frame. In an eigenframe it is precisely the invisible normal-residue sum in (5).

In the parallel frame let $\mathsf G_R=\int_R^\infty\mathsf N_s^*\mathsf N_s\,ds=2\mathsf L_R$. The exact dual characterization is

$$
\boxed{
J_R[f]
=\frac12
\sup_{c\ne0}
\frac{|\langle \mathsf N_Rc,f\rangle_{\Sigma_R}|^2}
{\displaystyle\int_R^\infty\|\mathsf N_sc\|_{\Sigma_s}^2\,ds}.
}
\tag{13}
$$

The coefficient $c$ is held fixed in the parallel frame inside the denominator. Formula (13) compares a present boundary flux with its actual future-radius flux norm. It does not insert a model zero-mode tail or a frozen normal inverse.

Taking the trace of $\mathsf L_R^{-1}$ times (9) removes the commutator and gives (2). In particular, for every unit datum,

$$
0\le J_R[f]\le\operatorname{Tr}\mathsf K_R
=-\frac12\partial_R\log\det\mathsf L_R .
\tag{14}
$$

The companion [charge-partner construction](binary-invisible-charge-partner.md) identifies the same quantity without an unbounded spectral inverse. If $\boldsymbol\Psi_R=\mathscr D\boldsymbol\psi_R\,\mathsf L_R^{-1/2}$ is the orthonormal sixteen-row partner frame and $(\mathsf a_\nu z)_\alpha=-ia_\alpha(\nu)z/4$, then $\mathsf a_\nu^*\mathsf a_\nu=I/2$ and

$$
\begin{aligned}
\operatorname{tr}\boldsymbol\Psi_R
&=\mathsf a_\nu\mathsf N_R\mathsf L_R^{-1/2},\\
J_R[f]
&=\|(\operatorname{tr}\boldsymbol\Psi_R)^*\mathsf a_\nu f\|^2,\\
\|\operatorname{tr}\boldsymbol\Psi_R\|_{\mathrm{HS}}^2
&=-\partial_R\log\det\mathsf L_R .
\end{aligned}
\tag{15}
$$

The partner's global boundary source and its actual domain are retained in that companion note. It is not a global zero vector merely because its Dirichlet eigenvalue tends to zero.

## Required determinant decay

Fix a sufficiently large reference radius $R_0$ and put

$$
\Phi(R)=
\log\frac{\det\mathsf L_{R_0}}{\det\mathsf L_R},
\qquad
\Phi'(R)=2\operatorname{Tr}\mathsf K_R\ge0 .
\tag{16}
$$

Suppose the interior cost were $o(\sqrt R)$ for every sufficiently large radius. The stronger requested matching bound $\mathcal M_R[f_R]=o(R^{-5/2})$ would imply this. Equations (5) and (14) force

$$
\boxed{
\Phi'(R)\ge(2k+o(1))\sqrt R .
}
\tag{17}
$$

If this holds at all sufficiently large radii, integration gives the necessary determinant bound

$$
\boxed{
\Phi(R)\ge
\left(\frac{4k}{3}+o(1)\right)R^{3/2},
\qquad
\det\mathsf L_R
\le
\exp\!\left[-\left(\frac{4k}{3}+o(1)\right)R^{3/2}\right].
}
\tag{18}
$$

The fixed reference determinant is absorbed in the lower-order term. A small matching cost only along a sparse sequence gives (17) there, and does not imply the integrated conclusion (18).

More generally, integration of (5) and (14) yields

$$
\boxed{
\int_{R_0}^{R}\mathcal B_{\mathrm{int},s}[f_s]\,ds
\ge
\left(\frac{2k}{3}+o(1)\right)R^{3/2}
-\frac12\Phi(R).
}
\tag{19}
$$

The integral of a fixed sufficiently high inverse-power remainder contributes only a constant. Consequently a future estimate $\limsup\Phi(R)/R^{3/2}=a<4k/3$ would imply the concrete obstruction

$$
\limsup_{R\to\infty}
\frac{\mathcal B_{\mathrm{int},R}[f_R]}{\sqrt R}
\ge k-\frac{3a}{4}>0.
\tag{20}
$$

No such upper bound on $\Phi$ is presently established.

The orientation of the residue remains a separate physical quantity. For a unit datum define $\eta_R=J_R[f_R]/\operatorname{Tr}\mathsf K_R\in[0,1]$. Near cancellation, where $J_R>0$, the exact identity is

$$
\Phi'(R)=\frac{2J_R[f_R]}{\eta_R}.
\tag{21}
$$

Thus a bound $\eta_R\le\eta_*<1$ would require an even faster determinant decay, with $4k/3$ in (18) replaced by $4k/(3\eta_*)$. The trace alone does not decide the alignment with the actual evanescent datum.

## Single-pole flux geometry

When the invisible cluster has dimension one, write $n_R=\partial_\nu\phi_R$. The exact residue is

$$
\boxed{
J_R[f]
=-\frac12(\log\lambda_R)'
\left|\left\langle
\frac{n_R}{\|n_R\|},f
\right\rangle\right|^2 .
}
\tag{22}
$$

The denominator in the original pole is thus a logarithmic radius derivative multiplied by an actual boundary angle. It is not determined by the statement that $\lambda_R$ and the numerator are both flat.

Equation (1) also gives the probability measure on future radii

$$
d\mu_R(s)=
\frac{\|n_s\|^2}{2\lambda_R}\,ds,
\quad s\ge R,
\qquad
\mu_R([S,\infty))=\frac{\lambda_S}{\lambda_R}.
\tag{23}
$$

If the sustained cancellation premise of (17) holds, then for every fixed $L>0$,

$$
\limsup_{R\to\infty}
\mu_R\!\left([R+L/\sqrt R,\infty)\right)
\le e^{-2kL}.
\tag{24}
$$

This is concentration of the future-radius boundary-flux distribution, not a claim about the spatial probability of the original zero mode. The companion charge-partner note separately proves the spatial collar concentration required by near matching.

## Exact zero-mode tail duality

Choose a fixed orthonormal basis $\Omega_b$ of the global invisible kernel. Define its trace column, boundary Gram and overlap with the moving Dirichlet frame:

$$
\begin{aligned}
\mathsf T_Rc&=
\operatorname{tr}_{\Sigma_R}\sum_b c_b\Omega_b,
\qquad
\mathsf W_R=\mathsf T_R^*\mathsf T_R,\\
(\mathsf M_R)_{ba}
&=\langle\Omega_b,\psi_a^R\rangle_{B_R}.
\end{aligned}
\tag{25}
$$

The trace on the global zero kernel is injective, as proved in [exact boundary matching](binary-exact-boundary-matching.md), so $\mathsf W_R$ is positive definite. The flat convergence of the invisible cluster projection makes $\mathsf M_R$ invertible for large $R$, with its singular values tending to one. No bound on $\mathsf W_R^{-1}$ is inferred from this.

Apply Green's identity to $H_2\Omega_b=0$ and $H_2\boldsymbol\psi_R=\boldsymbol\psi_R\mathsf L_R$. The Dirichlet trace of the second vector is zero. The exact result is

$$
\boxed{
\mathsf T_R^*\mathsf N_R=-2\mathsf M_R\mathsf L_R,
\qquad
\mathsf T_R^*\mathsf K_R\mathsf T_R
=\mathsf M_R\mathsf L_R\mathsf M_R^* .
}
\tag{26}
$$

These are identities involving actual global zero-mode tails and actual finite-ball fluxes. In particular $\mathsf N_R$ has full column rank for large $R$: the first identity has an invertible right side. The flux Gram in (10) is therefore strictly positive on this cluster.

Let $\mathsf P_{\mathsf T_R}=\mathsf T_R\mathsf W_R^{-1}\mathsf T_R^*$ and split

$$
\mathsf N_R
=-2\mathsf T_R\mathsf W_R^{-1}
\mathsf M_R\mathsf L_R
+\mathsf N_{R,\perp},
\qquad
\mathsf T_R^*\mathsf N_{R,\perp}=0.
\tag{27}
$$

The two columns on the right have orthogonal boundary ranges. In the parallel frame, differentiating $\mathsf L_R^{-1}$ in (10) and using (27) proves (3), including its full positive correction.

Integrating gives the matrix resistance bound

$$
\boxed{
\begin{aligned}
\mathsf L_R^{-1}
&\succeq
\mathsf L_{R_0}^{-1}
+2\int_{R_0}^{R}
\mathsf M_s^*\mathsf W_s^{-1}\mathsf M_s\,ds,\\
\mathsf L_R
&\preceq
\left[
\mathsf L_{R_0}^{-1}
+2\int_{R_0}^{R}
\mathsf M_s^*\mathsf W_s^{-1}\mathsf M_s\,ds
\right]^{-1}.
\end{aligned}
}
\tag{28}
$$

Every matrix is transported in the same parallel cluster frame. No factors are commuted. Equality in the differential bound occurs precisely when the normal flux lies in the boundary trace range of the actual invisible zero kernel.

This supplies an upper bound on the Dirichlet energy matrix. It does not bound the inverse-weighted residue from above: the positive orthogonal-flux correction in (3) can further increase the inverse matrix.

## Single zero-mode resistance

For one invisible zero mode $\Omega$ of global norm one, let

$$
\tau(R)=\|\operatorname{tr}_{\Sigma_R}\Omega\|,
\qquad
m(R)=\langle\Omega,\phi_R\rangle .
\tag{29}
$$

Here $\tau(R)>0$, and $|m(R)|\to1$. The exact scalar version of (26) is

$$
\boxed{
\lambda_Rm(R)
=-\frac12\langle\operatorname{tr}\Omega,n_R\rangle,
\qquad
J_R\!\left[
\frac{\operatorname{tr}\Omega}{\tau(R)}
\right]
=\frac{\lambda_R|m(R)|^2}{\tau(R)^2}.
}
\tag{30}
$$

This evaluates the intrinsic residue on the true normalized zero-mode trace without an approximation of its normal derivative.

If $n_{R,\perp}$ denotes the component orthogonal to that trace, (3) becomes

$$
\boxed{
\left(\frac1{\lambda_R}\right)'
=\frac{2|m(R)|^2}{\tau(R)^2}
+\frac{\|n_{R,\perp}\|^2}{2\lambda_R^2}
\ge\frac{2|m(R)|^2}{\tau(R)^2}.
}
\tag{31}
$$

In particular,

$$
\lambda_R
\le
\left[
\lambda_{R_0}^{-1}
+2\int_{R_0}^{R}
\frac{|m(s)|^2}{\tau(s)^2}\,ds
\right]^{-1}.
\tag{32}
$$

The actual boundary density $\tau^2$, rather than an assumed pointwise decay law, appears in this resistance integral. The uncontrolled orthogonal-flux term is displayed in (31). The identity (30) is independent of a collar lift; comparing it with (5) additionally requires the actual lift bounds (4) for that boundary family.

## What the physical virial estimate pays

The exact shape identity can be compared with the complete fermionic Hamiltonian, without replacing the valley by a scalar potential. For a normalized Dirichlet eigenbranch define $T_R=\langle-\Delta/2\rangle$, $B_R=\langle V_B\rangle$ and $F_R=\langle Y\rangle$. Feynman–Hellmann applied to (6) gives

$$
\boxed{
R\lambda_R'
=-2T_R+4B_R+F_R
=-2\lambda_R+6B_R+3F_R .
}
\tag{33}
$$

The negative Yukawa expectation remains in this identity. A bound on the bosonic potential alone does not control the relative logarithmic derivative.

Supersymmetry gives a stronger estimate than discarding $B_R$. In the scaled representation the complete charge column is $\mathscr D_R=R^{-1}\mathscr D_{\mathrm{kin}}+R^2\mathscr D_{\mathrm{pot}}$. Let $\widetilde\phi_R$ be the unitarily rescaled eigenvector on $B_1$. Writing $\mathscr D_{\mathrm{pot},R}=R^2\mathscr D_{\mathrm{pot}}$, comparison of homogeneous powers gives $\|\mathscr D_{\mathrm{pot},R}\widetilde\phi_R\|^2=B_R$. Differentiating the charge form yields

$$
R\lambda_R'
=-2\lambda_R+
6\operatorname{Re}
\langle\mathscr D_R\widetilde\phi_R,
\mathscr D_{\mathrm{pot},R}\widetilde\phi_R\rangle .
\tag{34}
$$

Together with domain monotonicity, this implies

$$
\boxed{
0\le-(\log\lambda_R)'
\le\frac2R+\frac{6\sqrt{B_R}}{R\sqrt{\lambda_R}},
\qquad
\|\partial_\nu\phi_R\|^2
\le\frac{4\lambda_R+12\sqrt{\lambda_RB_R}}{R}.
}
\tag{35}
$$

On the invisible cluster, $B_R=O(1)$. Indeed the zero-extended eigenvectors converge to the invisible kernel faster than every inverse power; multiplication by $r^2$ on the ball costs only $R^2$, and that kernel has all polynomial moments. The complete normal flux is therefore itself smaller than every inverse power. The factor $\lambda_R^{-1/2}$ in the first inequality of (35) still prevents a useful $C\sqrt R$ bound on its logarithmic rate.

This is an actual fermionic limitation: the paid absolute moment and charge estimates control the flux norm, but not its size relative to the exceptionally small Dirichlet energy. They do not establish the upper bound on $\Phi$ needed in (20), nor bound the orthogonal-flux correction in (3).

## Remaining observation

The residue is now an exact present-versus-future flux observation, a logarithmic determinant rate, and a matrix resistance law involving the actual invisible zero-mode boundary Gram. These descriptions agree with the normalized common-charge partner projection and retain its global boundary source.

A successful exclusion could control the flux orientation and future-radius norm in (13), bound the determinant rate below the threshold in (18), or control the positive orthogonal-flux correction in (3) together with the zero-mode boundary Gram. None of those estimates is supplied by the current all-moment or flat spectral bounds. The required rate and the required thin-collar partner capture are compatible with the already constructed positive-fast evanescent mechanism. No exact invisible zero mode, injectivity theorem, global positive spectral atom or finite-mass conclusion is obtained here.

## Provenance

The own-unit entry was reread in full for batch 85. A focused helper derived the full matrix shape law, its physical analytic-domain justification and the exact supersymmetric virial estimate. A separate focused helper developed the normalized sixteen-charge partner and boundary-source formulation in the linked companion note. The route lead derived the future-flux Gram representation, the zero-mode tail duality and matrix resistance identity, and assembled the integrated matching obstruction. The accepted visible/invisible spectral separation, ungated datum and complete inward open correction were used unchanged. Only this unit and temporary resources were used; no forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new forward exploration pending independent review; no old note, shared metadata or commit is changed by this route.
