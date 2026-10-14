# Core Fano reduction

Date: 2026-10-14. Batch: 036. Status: an exact real-axis core response formula, a quantitative criterion converting complete conormal strength into radiation strength, and an actual positive-background spectral-measure identity. The complete conormal controls total background coupling; its radiation at one energy requires a further conservative overlap. No such overlap is evaluated here, and no complex resonance or positive eigenvalue is established. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are [conormal-adapted core matching](conormal-adapted-core-matching.md), [core conormal obstruction](core-conormal-obstruction.md), and the accepted actual lower bound in [quantitative pole conormal](quantitative-pole-conormal.md). Those results are used without rerunning their proofs or certificates.

Batch 037 continuation: the [normal diagnostic](core-radiation-normal-diagnostic.md) identifies the actual Dirichlet charge-domain defect and gives a positive two-resolvent Gram with explicit local-density and conservative-root error bounds. The required matrix elements and regularity constants remain unevaluated.

## Exact core response

Keep one fixed physical operator, interface, retained interior space $Z$, and coordinate norm while the real energy $e$ varies. The actual adapted matrix and radiation map are

$$
M(e)=\begin{pmatrix}M_b(e)&G\\G^*&D-e\end{pmatrix},
\qquad M_b=A_b-iT_b^*T_b,
\qquad T=(T_b,0).
\tag{1}
$$

Every high boundary mode and every closed, threshold, and complementary field remains in these exact matrices. On the real-axis domain where $M_b(e)$ is invertible, define

$$
\begin{aligned}
\Sigma(e)&=G^*M_b(e)^{-1}G,\\
W(e)&=T_b(e)M_b(e)^{-1}G,\\
F(e)&=D-e-\Sigma(e).
\end{aligned}
\tag{2}
$$

The inverse optical identity gives

$$
\operatorname{Im}M_b^{-1}
=M_b^{-*}T_b^*T_bM_b^{-1}.
\tag{3}
$$

Consequently

$$
\boxed{
F(e)=D-e-\operatorname{Re}\Sigma(e)-iW(e)^*W(e).
}
\tag{4}
$$

This is an exact finite core reduction, not a weak-coupling approximation. Its reconstruction and stationary criterion are

$$
\begin{aligned}
b&=-M_b^{-1}Ga,\qquad T_b b=-Wa,\\
\ker(P-e)&\cong\ker F(e)\\
&=\ker\bigl(D-e-\operatorname{Re}\Sigma(e)\bigr)\cap\ker W(e).
\end{aligned}
\tag{5}
$$

The same reconstruction shows why the identically zero radiation of the pure coordinate $(0,a)$ is not the radiation in (2): the latter includes the boundary field needed to solve its conservative boundary equation.

For a retained core source $f\in Z$, the actual outgoing equation $(P-e)\Psi=Jf$ has, where also $F(e)$ is invertible,

$$
a=F(e)^{-1}f,\qquad
\boxed{\mathcal A_f(e)=-W(e)F(e)^{-1}f.}
\tag{6}
$$

Here $J$ extends an interior vector by zero, and $\mathcal A_f$ has the actual flux normalization of $T_b$. In particular the physical core resolvent and its radiated intensity satisfy

$$
\boxed{\begin{aligned}
J^*(P-e-i0)^{-1}J&=F(e)^{-1},\\
\operatorname{Im}F(e)^{-1}
&=F(e)^{-*}W(e)^*W(e)F(e)^{-1}.
\end{aligned}}
\tag{7}
$$

For general finite source coordinates $(s_b,s_Z)$, the amplitude includes a direct term:

$$
\mathcal A
=T_bM_b^{-1}s_b
-WF^{-1}\bigl(s_Z-G^*M_b^{-1}s_b\bigr).
\tag{8}
$$

Equation (8) is the exact interference formula. It does not presume an energy-independent background or a Lorentzian profile.

## Simple pole

Suppose $Z$ consists of one normalized actual interior eigenvector with eigenvalue $\lambda$; a fixed symmetry multiplicity may first be factored out. Write its conormal column as $g$. Define

$$
s(e)=\operatorname{Re}\bigl(g^*M_b^{-1}g\bigr),\qquad
\gamma(e)=\|T_bM_b^{-1}g\|^2.
\tag{9}
$$

Then

$$
F(e)=\lambda-e-s(e)-i\gamma(e),
\qquad
\boxed{\|\mathcal A_1(e)\|^2
=\frac{\gamma(e)}{[\lambda-e-s(e)]^2+\gamma(e)^2}.}
\tag{10}
$$

Where the limiting absorption boundary value exists, $\pi^{-1}$ times the last expression is the absolutely continuous spectral density of the actual global vector $Ja$. The coefficient $\gamma$ is an exact on-shell radiation strength. Calling $2\gamma$ a resonance width requires additional complex continuation and approximation hypotheses discussed below.

The exact real eigenvalue test is the simultaneous pair

$$
\lambda-e-s(e)=0,\qquad \gamma(e)=0.
\tag{11}
$$

A zero of $\gamma$ with nonzero real denominator instead gives zero continuum response to this core source at that energy. Neither situation follows merely from $g\ne0$.

If one pole is selected inside a larger retained window, the other retained poles must be included in the background block

$$
\mathbb B(e)=\begin{pmatrix}M_b(e)&G_\perp\\G_\perp^*&D_\perp-e\end{pmatrix},
\qquad \widetilde g=(g,0),\qquad \widetilde T=(T_b,0).
\tag{12}
$$

The scalar formulas then use $\mathbb B^{-1}$ on its actual invertibility domain. A small spacing to another pole cannot be hidden by dropping its coordinate. The negative-energy total coupling for this scalar reduction must also be recomputed for the one-dimensional core; it need not equal the diagonal entry of the total coupling in the original larger-window reduction.

## Conservative overlap

There is a precise extra quantity between the complete conormal and its on-shell radiation. At a real energy where $M_b$ is invertible, put

$$
N_b=\ker T_b,\qquad
\mathscr D_b=A_bN_b=M_bN_b.
\tag{13}
$$

Thus $\mathscr D_b$ consists of complete conservative boundary sources that can be supported by a radiation-free background field. The equality in (13) retains all closed and threshold directions in $N_b$.

For every $a\in Z$,

$$
\boxed{Wa=0\quad\Longleftrightarrow\quad Ga\in\mathscr D_b.}
\tag{14}
$$

For $n=\operatorname{rank}T_b>0$, the following two-sided quantitative comparison holds:

$$
\boxed{
\frac{\sigma_+(T_b)^2}{\|M_b\|^2}
\operatorname{dist}(Ga,\mathscr D_b)^2
\le\|Wa\|^2
\le\|T_b\|^2\|M_b^{-1}\|^2
\operatorname{dist}(Ga,\mathscr D_b)^2.
}
\tag{15}
$$

Indeed set $y=M_b^{-1}Ga$. Radiation measures its distance from $N_b$:

$$
\sigma_+(T_b)\operatorname{dist}(y,N_b)
\le\|T_by\|
\le\|T_b\|\operatorname{dist}(y,N_b).
$$

Apply $M_b$ and its inverse to the corresponding distances to obtain (15). If there are no open channels, $W=0$ and (11) or its matrix version remains a conservative equation; no positive singular value is inserted into (15).

This overlap is not the projection of $Ga$ onto $\operatorname{Ran}T_b^*$. The actual conservative background can carry a source with components in that coordinate space while its supporting field remains radiation-free. The relevant subspace is $A_b\ker T_b$.

The overlap can be evaluated without inverting the possibly singular dark compression $U^*A_bU$. For an orthonormal frame $U$ of $N_b$, $A_bU$ is injective because $M_b$ is invertible, and

$$
P_{\mathscr D_b}
=A_bU\,(U^*A_b^2U)^{-1}U^*A_b.
\tag{16}
$$

Thus the actual finite positive Gram

$$
G^*(I-P_{\mathscr D_b})G
\tag{17}
$$

is the new overlap target. Formula (15) compares it directly with the radiation-width matrix $W^*W$.

For a simple exact pole define

$$
\theta(e)=\operatorname{dist}\bigl(g/\|g\|,\mathscr D_b(e)\bigr).
\tag{18}
$$

The accepted actual conormal bound now gives the conditional but explicit width bound

$$
\boxed{
\gamma(e)\ge
\frac{\sigma_+(T_b(e))^2\theta(e)^2}{\|M_b(e)\|^2}
c h^4R^{-8}
\exp\!\left[-C\left(1+R^3/h\right)\right].
}
\tag{19}
$$

Constants have absorbed the squaring of the earlier exponential estimate. A certified positive $\theta$ therefore turns the quantified complete conormal into a positive on-shell width and excludes a real eigenstate at that energy through this core coordinate. No such overlap certificate is established here.

For a pole of multiplicity $p$, use the smallest singular value of

$$
(I-P_{\mathscr D_b})G_\lambda
(G_\lambda^*G_\lambda)^{-1/2}
\tag{20}
$$

as the corresponding angle. The complete pole Gram is invertible by the accepted lower bound. A positive angle gives (19) as a lower matrix bound on that pole space. If $p>n$, a positive lower width bound on the entire pole space is impossible: $\operatorname{rank}W\le n$, so at least $p-n$ core combinations have zero on-shell width. They must still satisfy the conservative equation in (5) to be eigenvectors. For a window combining distinct energies, the pole lower bound must not be applied to all combinations without the additional exponentially narrow-window condition or a directly evaluated window Gram.

## Relation to the constrained residual

When the dark compression happens to be invertible, the prior transverse equation appears explicitly in the same reduction. Split the boundary into $N_b\oplus N_b^\perp$ and write

$$
A_b=\begin{pmatrix}C&B\\B^*&K\end{pmatrix},
\qquad G=\binom{G_N}{G_R},\qquad
Q_R=(T_b|_{N_b^\perp})^*(T_b|_{N_b^\perp})>0.
\tag{21}
$$

If $C$ is invertible, put

$$
\begin{aligned}
H_c&=D-e-G_N^*C^{-1}G_N,\\
L_c&=G_R-B^*C^{-1}G_N,\\
K_c&=K-B^*C^{-1}B.
\end{aligned}
\tag{22}
$$

Exact elimination gives

$$
\boxed{\begin{aligned}
F&=H_c-L_c^*(K_c-iQ_R)^{-1}L_c,\\
W&=(T_b|_{N_b^\perp})(K_c-iQ_R)^{-1}L_c.
\end{aligned}}
\tag{23}
$$

For $H_ca=0$, the radiation-free constrained vector has boundary coordinate $-C^{-1}G_Na$ and transverse residual $L_ca$. Thus the width vanishes exactly when that already identified residual vanishes. Equations (14)–(17) remain valid when $C$ is singular, so the main overlap criterion does not add a dark-compression invertibility assumption.

## Actual background measure

The BFSS positivity and the negative-resolvent identity give additional information absent from a generic finite dissipative matrix. Let $\mathscr H_b=(JZ)^\perp$ and let $B_0$ be the nonnegative self-adjoint operator generated by restricting the actual global form $q_P$ to

$$
\mathscr V_b=D(q_P)\cap\mathscr H_b.
\tag{24}
$$

This is the full BFSS background with an orthogonality constraint on the retained core. It includes the regular interior, exterior, thresholds, and closed components. Let $V:Z\to\mathscr V_b^*$ be the off-diagonal form coupling, defined by pairing $q_P(v,Ja)$ with $v\in\mathscr V_b$.

For nonreal $z$, exact orthogonal form elimination gives

$$
\begin{aligned}
\Sigma(z)&=V^*(B_0-z)^{-1}V,\\
F(z)&=D-z-\Sigma(z),\\
F(z)^{-1}&=J^*(P-z)^{-1}J.
\end{aligned}
\tag{25}
$$

The resolvent in the first line acts between the form-dual and form spaces. On the real-axis invertibility domain of (2), its outgoing boundary value is precisely the self-energy in (2), by uniqueness of the same background reconstruction. Equation (25) supplies a global nonreal definition even when one local finite chart cannot be continued to a distant energy.

Set $S=(B_0+1)^{-1/2}V$, understood through the form-dual Hilbert identification. It is a bounded map from the finite core space into $\mathscr H_b$. Its finite positive operator-valued spectral measure is

$$
\Omega(\Delta)=S^*\mathbf1_\Delta(B_0)S.
\tag{26}
$$

Its support lies in $[0,\infty)$, and spectral calculus gives

$$
\boxed{\begin{aligned}
\Sigma(z)&=\int_{[0,\infty)}\frac{t+1}{t-z}\,d\Omega(t),\\
\Omega([0,\infty))&=\Sigma(-1)=G^*G.
\end{aligned}}
\tag{27}
$$

The second identity follows by comparing (25) at $z=-1$ with the accepted formula $G^*G=D+1-[J^*(P+1)^{-1}J]^{-1}$. In particular the actual conormal lower bound controls total background spectral coupling, rather than a merely formal matrix residue.

Where the outgoing boundary value exists, Stieltjes inversion yields, almost everywhere in the regular real-axis domain,

$$
\boxed{
\frac{d\Omega_{\rm ac}}{de}(e)
=\frac{W(e)^*W(e)}{\pi(e+1)}.
}
\tag{28}
$$

The measure may also have singular components; these must not be silently counted as open radiation. Globally the corresponding sum rule is

$$
G^*G
=\int_0^\infty\frac{W(e)^*W(e)}{\pi(e+1)}\,de
+\Omega_{\rm sing}([0,\infty)),
\tag{29}
$$

with the integral interpreted through the absolutely continuous boundary values in (28), not through one finite chart outside its domain. A local interval version always bounds its integral above by $G^*G$. Positivity of $G^*G$ neither locates that measure at the target energy nor proves that its singular part vanishes.

There is also an actual low-energy moment constraint. Positivity of the full form gives $F(-s)\ge sI$ for $s>0$, hence $\Sigma(-s)\le D$. Monotone convergence in (27) gives

$$
\Omega(\{0\})=0,\qquad
\int_{(0,\infty)}\frac{t+1}{t}\,d\Omega(t)\le D.
\tag{30}
$$

Equations (27)–(30) constrain the actual background measure, but still allow its density to vanish at a particular positive energy. Thus the known BFSS positivity and the quantified complete conormal do not supply the missing overlap in (18).

## Real eigenstate and complex pole

For the simple core, let a real zero in (11) reconstruct a global eigenvector $\Psi=Ja+v$ with core coefficient one. On the invertible-background domain $v\perp Ja$ is fixed by the background equation. Its norm and the finite angular derivative of the self-energy obey

$$
\|v\|^2
=\int\frac{t+1}{(t-e_*)^2}\,d\Omega(t)
=\Sigma'(e_*),
\qquad
F'(e_*)=-\bigl(1+\|v\|^2\bigr).
\tag{31}
$$

Here the derivative can be understood nontangentially from the upper half-plane; an ordinary analytic continuation through a threshold is not assumed. Finiteness follows from the reconstructed background field being in $L^2$. For a simple matching zero, the actual core spectral atom has weight

$$
\boxed{\|J^*\Psi_{\rm normalized}\|^2
=\frac1{1+\|v\|^2}.}
\tag{32}
$$

The positive support of the background measure gives a quantitative restriction on exact cancellation. With $\tau^2=\Omega([0,\infty))=\|g\|^2$ and $\Sigma(e_*)=\lambda-e_*$,

$$
\boxed{
\|v\|^2\ge
\frac{(\tau^2+e_*-\lambda)_+}{e_*(e_*+1)}.
}
\tag{33}
$$

Indeed subtract $1-(t+1)/(t-e_*)$ from $e_*(e_*+1)(t+1)/(t-e_*)^2$; the result is $(e_*+1)^2t/(t-e_*)^2\ge0$, and integrate. In particular, an eigenvalue remaining exactly at its bare pole $e_*=\lambda$ must have background mass at least $k_{h,R}^2/[\lambda(\lambda+1)]$. The positive conormal forces a nonzero compensating field; it does not prevent that field.

A complex resonance is a different statement. If a holomorphic or meromorphic continuation of the actual outgoing background across a threshold-free interval has separately been justified, a resonance in that continuation is a complex zero of the continued $F(z)$. Near a simple real conservative root $\lambda-e_c-s(e_c)=0$, a controlled small-width expansion would give

$$
z_{\rm res}-e_c
\simeq-\frac{i\gamma(e_c)}{1+\Sigma'(e_c)}.
\tag{34}
$$

For a derivative dominated by its real part this corresponds to decay width $-2\operatorname{Im}z_{\rm res}\simeq2\gamma(e_c)/(1+s'(e_c))$. Neither the needed continuation nor the error control for (34) is supplied by the real-axis matching construction. At a channel threshold there can be branch behavior, and this expansion must not be used without its separate threshold analysis. A small positive $\gamma$ alone is not a certified resolvent pole.

## Schur domain and consequence

The formulas using $M_b^{-1}$ require that inverse at the stated energy. If $M_b$ is singular, its optical identity implies

$$
\ker M_b=\ker A_b\cap\ker T_b=\ker M_b^*.
\tag{35}
$$

This kernel is a reducing zero block. Retain it as additional core coordinates and eliminate only its invertible orthogonal complement. Its coupling to $Z$ must remain in the new finite matrix; division through a background zero would discard a possible matching constraint. Threshold and closed directions are similarly retained throughout, including those carrying no positive flux.

The new usable criterion is (15)–(19): complete conormal strength yields a quantitative on-shell width precisely after a positive overlap with the complement of $A_b\ker T_b$ has been controlled. The background spectral identity (27) explains the limitation using the actual BFSS operator: the known conormal norm is total coupling spectral mass, while width probes its density at one energy. Exact conservative cancellation remains possible under all identities established here. Determining the actual overlap or its cancellation at a conservative root remains the unresolved positive-eigenvalue problem.
