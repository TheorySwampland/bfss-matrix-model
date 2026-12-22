# Ninety-seventh research batch

Physics Atlas #70 remains unresolved. The main advance is a common actual-source geometry and finite-operator target: after a scalar restriction with a paid charge error, a bounded low source lives on configurations with an active block of rank $N-O(N/\log N)$. The restriction preserves the low spectrum and fixed-time physical heat. A finite kinetic matrix then preserves the same form source and gives an explicit spectral-count and heat certificate. Polynomially many chronological slices suffice for operator accuracy, although the finite matrix dimension can still be exponential in $d\log d$.

The outer-current route uses that geometry to pay both a thin-block hard current and its Ward flux. A distinct Gaussian calculation gives an actual chronological heat gain. An irreducible balanced fiber shows why geometry alone cannot finish the capacity estimate. The point route controls the complete all-minus energy sector, and the binary route constructs the global supersymmetric constant threshold endpoint and a precise positive coupling test.

The entry and original problem were reread in full. The published batch-96 state was inspected and the own-unit worktree was clean at continuation. Seven new derivation notes are linked below. New mathematical conclusions await independent review.

## An almost-full block in the actual source

The root's [source restriction](../work/core-almost-full-block-source.md) refines the previous fixed thin-block domain. Set $d=N^2-1$, $h=d^{-1}$ and work inside native radius and matrix cap two. For any fixed $0<p<2$, choose

$$
\eta_N=N^{-p},\qquad
\theta_N\sim\frac{27}{16p\log N}.
$$

The note gives an exact finite-rank calibration, including the complete profile count. The union $f_{\theta_N}<4\eta_N$ has relative volume at most $e^{-27d/2}$, and its original physical Dirichlet operator obeys

$$
\boxed{
L_{\mathrm{tube}}\ge
\left(\frac{81e}{4}-16\sqrt2\right)I>30I.
}
$$

Let the scalar good cutoff switch between $f=\eta_N$ and $f=2\eta_N$. The whole low spectral window has transition-region norm at most

$$
a_N=e\exp[-2\sqrt{20}\,\ell_N/e],\qquad
\ell_N=\eta_N\sqrt{\theta_N}/h
\asymp\frac{N^{2-p}}{\sqrt{\log N}}.
$$

For an actual form-only row $T$ with norm at most $A_0$ and energy at most $e_N$, split it spectrally only to estimate its transition-region mass. The actual output remains $T_{\rm g}=\chi_{\rm g}T$. With $\Delta_N=\pi^2/(4\ell_N^2)$, the resulting bounds are

$$
\boxed{
\begin{aligned}
T_{\rm g}^*T_{\rm g}
&\succeq T^*T-
\left(2A_0^2a_N^2+\frac{e_N}{5}\right)I,\\
q[T_{\rm g}u]
&\le\left[
(1+\Delta_N/5)e_N+2\Delta_NA_0^2a_N^2
\right]\|u\|^2.
\end{aligned}
}
$$

Each additional normalized-supercharge source has squared norm at most $\Delta_N(a_NA_0+\sqrt{e_N/10})^2$. Thus $e_N=o(h)$ and a nonvanishing Gram survive for every $p<2$. The improved range comes from weighting the IMS error by actual transition mass. It does not claim exponential depletion of a general form-only row.

On the retained domain, the adaptive hierarchy has an actual compression of rank $n$ satisfying

$$
\boxed{
\begin{gathered}
\frac nN>a_{\theta_N}:=
\frac{1+\sqrt{1-2\theta_N}}2,\qquad
N-n<\left(\frac{27}{32p}+o(1)\right)\frac N{\log N},\\
g(P)>\frac{a_{\theta_N}^2}{16}N^{-4p},\qquad
\#\left\{\lambda_j(N\Lambda_y)\ge
\frac{a_{\theta_N}^2}{16}N^{-4p}\right\}
>a_{\theta_N}^2N^2-1.
\end{gathered}
}
$$

The gap includes every traceless direction of the compressed matrices. The last count concerns the original full inertia. No moving block projector is chosen in the actual source map, and the smaller spectators remain.

Subtracting the local bad energy in min--max gives the sharper low-eigenvalue shift $\zeta_N=\Delta_Na_N^2/(1-a_N^2)$. Therefore

$$
Z_{D_{\rm g}}(2)\le Z_D(2)
\le e^{2d\zeta_N}Z_{D_{\rm g}}(2)+e^{-3d},
\qquad d\zeta_N\to0.
$$

The original domain $D$ may already include batch 96's fixed tube deletion, so both restrictions can be retained. The direct global spectral estimate separately pays the native cap margin: its exponent is proportional to $h^{-1}\min\{\Delta_r,\Delta_M/\sqrt N,2\eta_N\sqrt{\theta_N}\}$. A bounded-domain conclusion is not transferred to the global operator without that payment.

## A finite matrix with the original interaction

The [finite operator theorem](../work/core-retained-block-heat.md) works on the same ordinary retained domain and any pre-existing constant proper-color restriction. Write

$$
H=L/h=A+B,\qquad A=-h\Delta_D^D,\qquad
B=(2U+2P\Phi P)/h.
$$

The actual potential has $B\ge-bI$, $\|B\|\le v/h$, where $b=8\sqrt2R/h$ and $v=2M^2R^2+8\sqrt2R$. Let $P_\Lambda=\mathbf1_{[0,\Lambda]}(A)$ and $H_\Lambda=P_\Lambda HP_\Lambda$ on its finite range. Completing the high kinetic block gives, for $\Lambda\ge b+v^2/(h^2\varepsilon)$,

$$
\boxed{
\|(I-P_\Lambda)T\|^2
\le\frac{e_N/h+bA_0^2}{\Lambda},\qquad
q_L[P_\Lambda Tu]\le(e_N+h\varepsilon A_0^2)\|u\|^2.
}
$$

For example $\varepsilon=1/\log(N+1)$ and $\Lambda=O(d^2\log N)$ preserve a genuine $o(h)$ form source and its Gram. The matrix retains the original scalar potential and the actual compressed field. No small individual-charge commutator is asserted for this subsequent kinetic projection.

The exact Schur complement also gives a two-sided count. At generator energies $E\le E_*/h$,

$$
\Lambda\ge b+E_*/h+v^2/(h^2\varepsilon)
\quad\Longrightarrow\quad
N_{H_\Lambda}(E)\le N_H(E)
\le N_{H_\Lambda}(E+\varepsilon).
$$

At $R=M=2$, $E_*=10$ and time two, this becomes the concrete full-heat certificate

$$
\boxed{
\operatorname{Tr}e^{-2H_\Lambda}
\le Z_D(2)
\le e^{2\varepsilon}\operatorname{Tr}e^{-2H_\Lambda}+e^{-3d},
\qquad
\Lambda=(16\sqrt2+10)d+(32+16\sqrt2)^2d^2/\varepsilon.
}
$$

The note explicitly composes this with the almost-full block source and its actual heat restriction. A 256-column source with a nonvanishing Gram forces 256 finite-matrix eigenvalues tending to zero in generator units. An upper evaluation contradicting that count has not been obtained.

## Polynomial slice cost for operator accuracy

The same note supplies an improved chronological certificate. With

$$
S_\delta=e^{-\delta A/2}e^{-\delta B}e^{-\delta A/2},\qquad
L_B=8(M^2R+\sqrt2)/h,
$$

a midpoint killed-bridge estimate gives $\|S_\delta-e^{-\delta H}\|\le2L_Be^{b\delta}\delta^{3/2}$. The actual physical nonnegativity $H\ge0$ then supplies stability for the telescoping product:

$$
\boxed{
\|S_{t/m}^{,m}-e^{-tH}\|
\le\exp\left[2L_Be^{bt/m}t\sqrt{t/m}\right]-1.
}
$$

At fixed cap and time, $O(h^{-2}\varepsilon_{\rm op}^{-2})$ slices suffice for operator error $\varepsilon_{\rm op}$. The estimate retains the actual killed kernel and does not assume pathwise positivity of a matrix trace. The ambient endpoint integral is performed before physical restriction, so no gauge drift is omitted.

A finite kinetic cutoff of each symmetric slice gives a positive finite matrix with an explicit additional operator error. Its threshold eigenvalue counts bracket the actual low-energy count. This does not bound the absolute full-trace error by the same polynomial budget. The cutoff dimension can be $\exp[O(d\log d)]$, so no feasible large-rank numerical computation or evaluated strict capacity is claimed.

## An actual chronological Gaussian gain

The [Gaussian overlap theorem](../work/core-chronological-gaussian-overlap.md) bounds the full physical two-slice kernel using the affinity of its two original-time thermal densities. For real Gaussian covariance $K$, put

$$
Q_K=\sqrt{I+K^2}+K\in SO(16d).
$$

The noncommuting identity is

$$
\boxed{
\operatorname{Tr}\sqrt{\rho_K}\sqrt{\rho_L}
=\det\left[I-\tfrac14(Q_K-Q_L)^T(Q_K-Q_L)\right]^{1/4}.
}
$$

Its metric contains both covariance and mixedness change. Inserting its positive bound inside the actual gauge-averaged endpoint kernel gives a valid two-slice estimate without independently multiplying a thermal character.

On the native matrix cap, set $B_*=6tM\sqrt d/N$, $\lambda=t^2\operatorname{sech}^2B_*$, $a=1+2t\lambda$ and

$$
\kappa=\sup_{u\ge0}
\left[\frac92\log(1+\lambda^2tu/a)-\frac{\lambda^2u^2}{2}\right]>0.
$$

A pointwise scalar convolution, after symmetrizing the actual potential weights, proves

$$
\begin{aligned}
Z_{\Omega,P}(t)\le{}&
a^{-9d/2}e^{-d\kappa}(4\pi ht)^{-9d/2}
\int_\Omega e^{-2tdU(x)}Z_F(x,td)\\
&\quad\times\int_{SU(N)}
\exp\left[-\frac{a|x-gx|^2}{4ht}
-\frac{d\lambda^2|x-gx|^4}{32}\right]dg\,dx.
\end{aligned}
$$

The physical time, kinetic normalization and scalar potential are unchanged. The proper-color trace is first enlarged by a valid comparison of true forms; no compressed exponential is assigned a Gaussian determinant. The displayed gains are extensive relative to the corresponding free one-slice expression without fermionic character. The complete spatial exponent is not proved negative.

The exact affinity also retains an opposite-sign spectral-overlap witness with an order-one low-temperature coefficient. Its actual weighted endpoint distribution remains the sharper unresolved quantity; a free Brownian variance is not substituted for it.

## Strong irreducibility still permits a balanced negative fiber

The [irreducible construction](../work/core-irreducible-fiber-inertia.md) provides a complementary limitation inside the actual retained geometry. Four independent Haar unitaries give eight traceless Hermitian components with radius and native cap tending to $9/5$. The Hermitian quantum-expander statement in [Hastings, arXiv:0706.0556v1, pages 1–2](https://arxiv.org/pdf/0706.0556v1) gives deterministic choices for all sufficiently large ranks such that

$$
\boxed{
N\Lambda_y\ge81/40,\qquad
\frac{Ne_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}}
\ge\frac9{4\sqrt5}>1
\quad\text{for every nontrivial profile}.
}
$$

The precise degree-eight Haar model was read at the primary source. The required scalar and field moments are derived by finite Haar contractions, without an asymptotic freeness import. At radius $r=9/5$, they give $U\to3r^4/8$ and field ground magnitude $G\ge8r/\sqrt3>2U$. An actual finite occupation choice therefore has $\Phi\psi=(-2U+O(h))\psi$.

For the established joint gauge comparison, the same vector has optimized multiplication expectation below $-8/5$, after retaining its complete realized color and field-square moments. Negativity below $-3/2$ persists on a full-dimensional neighborhood of fixed native cap width $10^{-3}$, still outside every thin block tube. The full inverse-inertia orbit kinetic cost is bounded above by $320/81+o(1)$ and remains a required cost.

No proper-color retention, spatial low-energy source or heat lower bound is proved for this vector. The construction shows that the retained geometry cannot be closed by positivity of that joint multiplication potential alone.

## Outer hard current and its Ward flux

The [outer-current theorem](../work/stopped-outer-current-source.md) uses the actual local block gap on child ranks $n$, then transfers it through the compact soft-space right-intertwining equation. A Caccioppoli estimate also controls the physical gradient. Thus the noncommuting hard complement has exponential mass and gradient suppression on the displayed outer natural-radius/cap tube, uniformly in the intrinsic onset and compact cluster width.

For fixed $0<p<1/2$, the rank-dependent cutoff has gradient at most $C_p\sqrt n$ and actual margin of order $n^{-1/2}$. Its exponent remains $n^{3/2}$. The same estimate pays the signed curvature and the genuine annular Ward form, including the complete high-charge source tail:

$$
\boxed{
\frac{\text{absolute paired tube current}+
\text{absolute paired tube Ward flux}}q
\le C\left[N^{3/2}m^{2/3}e^{-c m^{3/2}}
+N^{19/6}r_N^2\right].
}
$$

The established original-source floor gives $r_N=O(N^{-13/4})$, so the second term is $O(N^{-10/3})$. Both contributions are negligible for $m\gg(\log N)^{2/3}$. Within the stated outer window, the remaining actual hard current is therefore supported on the almost-full block geometry. This is a scalar decomposition of the same coefficient, not a factorization into independently replaced children.

Smaller ranks, the surviving stiff current, the matrix-cap complement and larger radii remain. An exact radial-flux return is also recorded; its angular torque still contains the signed physical curvature, so it does not independently remove those terms. A free-center packet satisfies all sixteen source equations with $o(q)$ errors while retaining the same order-$q$ annular current in every charge, so charge averaging alone cannot replace the geometric estimate.

## Physical energy of wrong spin polarization

The [wrong-spin theorem](../work/point-wrong-spin-energy.md) evaluates the whole all-minus charge sector. With $s=\sqrt H$, $E=q^2$, $U_-=\Pi_{16}\mathcal C\Psi$ and the actual averaged curvature $m_-$,

$$
\boxed{
m_-=-\frac{s-q}{3}U_-,\qquad
\Pi_{16}\mathcal D\Psi=P_E\Pi_{16}\mathcal D\Psi.
}
$$

The first identity gives an $O(\delta qd)$ curvature bound in a relative width-$\delta$ window, while the second retains the pure-wrong column's all-minus part only at the whole energy atom. The actual off-atom quadratic response is

$$
F_-=(s+q)^{-2}(I-P_E)U_-,\qquad
\|F_-\|\le M_N/E,\quad
\|H^{1/2}F_-\|\le M_N/(4q),\quad
\|HF_-\|\le M_N,
$$

where $M_N^2=81d^2/4-4$. These bounds use no upper position moment.

The complete wrong-column normal norm bounds its full physical energy by $g_D^2\ge(\|H^{1/2}U_D\|^2+E\|U_D\|^2)/8$. An explicit positive matrix of energy measures retains all fifteen intermediate wrong sectors and every atom, and yields an optimized conditional capture inequality. Its required favorable sign remains unproved.

The symmetric representative $\mathcal C_* =\mathcal C+\mathcal D/16$ has the same resonant and zero response and satisfies $\|\mathcal C_*\Psi\|^2\ge1/128$. This follows from a tensorial auxiliary color-Casimir spectrum, with the Gauss restriction preserved by the resulting scalar operator. The variance remains split between resonant, zero and wrong response; it is not a capture theorem.

## The global binary threshold endpoint

The [compact-source theorem](../work/binary-compact-source-coupling.md) constructs actual global common-charge constant-tail solutions $V(c)$ for $c\in\mathbf{44}\oplus\mathbf{84}$. Finite Hamiltonian jets, the free indicial gap $(-7,0)$ and the actual reduced inverse supply the domain-valid construction. The solutions are non-square-integrable, and the whole zero kernel remains in the argument.

For the regularized growing singlet $F_{\rm reg}$, write $w=P_0G=-(11/2)A_2^*1$ and $L_\alpha=Q_\alpha F_{\rm reg}$. The exact global extension is

$$
\boxed{
Q_\beta L_\alpha
=V(D_\beta D_\alpha Z)+\delta_{\alpha\beta}w,
\qquad Q_\gamma Q_\beta Q_\alpha F_{\rm reg}=0.
}
$$

The constant $84$ endpoint exists independently of visibility, so a terminating charge ladder does not force $w\ne0$.

There is a precise positive test. If the actual reduced Hardy constant is $a>0$, put $B_0=a^{-1}\|\rho G\|^2$. Every compact physical trial satisfies

$$
\boxed{
\|P_0G\|^2
\ge\frac{(|\langle G,v\rangle|-\sqrt{B_0q[v]})_+^2}{\|v\|^2}.
}
$$

The supremum over such trials equals the desired residue. An equivalent finite-radius resolvent criterion is also proved. No trial with a strictly positive bracket has been found. The raw large-radius cutoff source retains a leading fast-Gaussian dilation term, which makes its simple moment test fail.

A limited primary-source check of [Hoppe, Lundholm and Trzetrzelewski, arXiv:0809.5270v2](https://arxiv.org/abs/0809.5270v2) confirms that its origin statement assumes a nonzero value there; it supplies no missing global coupling premise.

## Remaining target

The core route now has one actual almost-full-block domain, its preserved form source and heat, an explicit finite operator certificate, and a nontrivial chronological affinity bound. The useful finite capacity or weighted opposite-band endpoint estimate is still missing. The irreducible balanced fiber makes that remaining physical requirement concrete.

The forest route has paid another genuine outer current and its Ward flux. The remaining stiff, cap-complement, larger-radius and smaller-rank contributions are not negligible by the present bounds. The point route still needs the intermediate wrong-polarization energy/covariance estimate. The binary route still needs a positive compact-source test or equivalent nonzero extension coefficient.

The original canonical operator, domain, all Spin(9) types, both fermion parities and strictly increasing-rank exact-positive-eigenvalue quantifier are unchanged.

## Provenance

The root and six route leads produced seven derivation notes with focused helpers. Root read every completed note for synthesis. The new imported probability theorem is Hastings' precise Hermitian Haar-expander statement; the needed finite moments and BFSS applications are derived locally. The near-origin article was consulted only to check its stated premise. Other inputs are recorded own-unit results.

Focused checks include exact rational gap and joint-potential constants, finite Haar and spin identities, source/rank powers, twelve dense noncommuting Gaussian cases and six radial convolution checks. The Gaussian determinant discrepancy in those small cases was at most $2.64\times10^{-12}$. These checks support the displayed algebra; they are neither numerical BFSS spectral certificates nor independent mathematical certification. Only affected older interfaces receive forward notices. The Markdown style skill remains applied; no AGENTS file was modified, AGENTS2.md was not read, and no other research unit or forum was consulted.

## Documentation check

Scoped checks passed for eight complete new Markdown files and additions to ten existing files: 64 local links to 22 targets, ten explicit heading anchors, 219 display pairs and 197 unique ordered equation tags. Raw UTF-8/control-byte and final-newline checks preceded normalization of only new prose joins. A trailing mathematical space was rewritten explicitly. Scoped whitespace, mathematical delimiters and braces, nested environments, paired delimiter commands, tables and command escapes passed. Root read every new derivation for synthesis; every route lead and helper completed. These are document-integrity checks, not independent mathematical certification or numerical BFSS spectral certificates.

## Publication

Research commit [4f64515](https://github.com/TheorySwampland/bfss-matrix-model/commit/4f64515afd9d422631543e53113cc7ae047f71fd) contains exactly eighteen designated unit files. Its staged and committed manifests and scoped whitespace checks passed. It was pushed to origin/main and verified as an ancestor of the freshly fetched remote branch; the own-unit worktree was clean before this publication record. Every route lead and helper completed. Parallel changes were preserved, and no forum publication occurred. Publication metadata is checked separately. The original existence question remains unresolved and the research goal remains active.
