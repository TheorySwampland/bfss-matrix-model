# Signed angular response of an actual diffuse packet

## Result

The signed angular coefficient from the [preceding equality](core-diffuse-equality.md) belongs to a complete family of physical charge responses. This gives a new constraint on its sign. After radial projection, its sum with the positive fermion color Casimir is exactly a gradient response minus a charge response, up to a vanishing error on the actual diffuse observation. Optimizing that family gives a sharper constraint involving the component of the tangential gradient correlated with the potential force.

There is also a positive decomposition of the scalar curl form that eliminates the signed angular coefficient without adding orbital and curl energies as ordinary kinetic terms. Its horizontal Dirac term has a forced radial response. The actual small constraint image $(\Phi+2U)w$ itself has charge energy at least $ch^2\|w\|^2-Ch^{9/4}$, complementing its accepted upper bound of order $h^2$.

Keep the preceding conventions

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},
\qquad \delta=hs,\qquad U=s^2v,\qquad \Phi=\delta\mathcal J(A).
\tag{1}
$$

The physical observation is exactly

$$
w=\beta(s\mu(\omega)/M_0)\chi u,\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\qquad
\|u\|=1,\qquad \varepsilon\le C_0h^{5/3}.
\tag{2}
$$

Here $L$ is the actual global physical operator or its native full Dirichlet realization, $\chi$ has fixed interior annular support $r_-<r<r_+$, and $M_0\ge2$ is fixed. All spin types and both fermion parities remain. Write $n=\|w\|$ and $\mathsf M=\Phi+U$.

For every fixed real $t$, define the actual multiplier and its complete charge row by

$$
\Psi_t=\Phi+tU,\qquad
\mathbf K_t=\bigl(h^{-1}[Q_\alpha,\Psi_t]w\bigr)_\alpha.
\tag{3}
$$

The superscript $\perp$ below means a real Hilbert-space projection: the gradient column is projected off $(y_jw)_j$, and the charge row off $i(R_\alpha w)_\alpha$, with $R_\alpha=c(E(y)e_\alpha)$. The main actual identity is

$$
\boxed{
h^2s^2\bigl(\langle w,\mathscr A w\rangle+\mathcal C_F[w]\bigr)
=\|\bigl(\nabla\Psi_t\,w\bigr)^\perp\|^2
-\frac1{16}\|\mathbf K_t^\perp\|^2
+O_{\chi,M_0,t}(h^{1/4}n+h).
}
\tag{4}
$$

Thus the actual angular correction cannot be assigned an arbitrary sign independently of the physical response. If it is nonnegative on a nonvanishing observation, every fixed member of the transverse gradient family in (4) has a positive norm bounded away from zero. If one such gradient response vanishes, the angular form must be negative enough to cancel the large actual color Casimir.

These are fifty-second-batch direct derivations, pending independent review. They give an actual response-sector constraint and a constraint-image energy floor, not a Hamiltonian gap, observation probability, channel count or decision of the positive point-spectrum problem. No new external source or numerical computation is used.

## Accepted input

All exact equations first concern a compact smooth physical vector $z$. Use the real part of the Hilbert inner product for projections, while the complex inner product itself is linear in its second slot. Define

$$
\begin{gathered}
\mathsf c=s^2\mathcal H[z],\qquad
\mathsf f=h^2s^2\mathcal C_F[z],\qquad
\mathsf a=h^2s^2\langle z,\mathscr A z\rangle,\qquad
\mathsf E=s^2\mathcal E[z],\\
\mathbf g=\bigl((\partial_j\mathsf M)z\bigr)_j,
\qquad \mathbf k=\bigl((\partial_jU)z\bigr)_j,
\qquad \mathbf H=(sH_\alpha z)_\alpha.
\end{gathered}
\tag{5}
$$

Here $\mathcal H$, $H_\alpha$, $\mathscr A$, $\mathcal C_F$ and the exact remainder $\mathcal E$ are those in equations (2), (9), (13) and (17) of the preceding note. The two accepted equalities are

$$
\mathsf c+\frac{\mathsf a}{8}=\|\mathbf g\|^2-\frac{\mathsf E}{16},
\qquad
\|\mathbf H\|^2=16\mathsf c-16\mathsf f-14\mathsf a.
\tag{6}
$$

Eliminating the angular form gives the positive decomposition

$$
\boxed{
\mathsf c
=\frac78\|\mathbf g\|^2+\frac18\mathsf f
+\frac1{128}\|\mathbf H\|^2-\frac7{128}\mathsf E.
}
\tag{7}
$$

This is one identity between the complete physical forms. It does not interpret the three positive terms as disjoint ordinary kinetic energies.

On (2), accepted estimates from the [small-frequency constraint theorem](core-configuration-frequency.md), the [balanced force theorem](core-balanced-force.md) and the preceding equality give

$$
\begin{gathered}
q_L[w]=O(h^{3/2}),\qquad \|(\Phi+2U)w\|=O(\sqrt h),
\qquad |\mathsf E|\le C(h^{1/4}n+h),\\
\|\mathbf g\|+\|\mathbf k\|\le C(n+h^{3/4}),
\qquad \mathsf f\ge cn^2-Ch.
\end{gathered}
\tag{8}
$$

The compact small-frequency support also has $0\le U\le C$. The accepted lower-potential observation implies $\langle w,Uw\rangle\ge cn^2-Ce^{-c\sqrt{Nd}}$. These bounds are absolute and do not divide by the observed norm.

## Radial response

Let

$$
\mathbf R=(R_\alpha z)_\alpha,\qquad
\mathbf Y=(y_jz)_j,\qquad
R_2=\|\mathbf Y\|^2=\langle z,r^2z\rangle,\qquad
\phi=\langle z,\Phi z\rangle,\qquad
\upsilon=\langle z,Uz\rangle.
\tag{9}
$$

The complete sixteen-label Clifford identities are

$$
\sum_\alpha R_\alpha^2=16r^2I,
\qquad
\boxed{\ \sum_\alpha\{H_\alpha,R_\alpha\}
=32ih\mathcal J(A)=\frac{32i}{s}\Phi.\ }
\tag{10}
$$

For the second identity, the derivative coefficient vanishes because the spin trace of a two-gamma times a one-gamma matrix is zero. Differentiating $R_\alpha$ leaves the finite Clifford coefficient

$$
\sum_{a,k<i,\alpha}
c(e_a\otimes\gamma^{ki}e_\alpha)
c\bigl(E(\mathscr C_{a,ki}y)e_\alpha\bigr)
=c^{\mathsf T}(8A)c=32i\mathcal J(A).
\tag{11}
$$

Each $H_\alpha$ is skew-symmetric and each $R_\alpha$ is Hermitian. Pairing (10) with the same input therefore gives

$$
\operatorname{Im}\langle\mathbf R,\mathbf H\rangle=16\phi,
\qquad
\boxed{\ \|\mathbf H\|^2\ge\frac{16\phi^2}{R_2}.\ }
\tag{12}
$$

No physical equation is imposed on an individual output of $H_\alpha$ or $R_\alpha$. For the force row $\mathbf F=(s^2W_\alpha z)_\alpha$, homogeneity gives

$$
\|\mathbf F\|^2=16\|\mathbf k\|^2,
\qquad
\operatorname{Re}\langle\mathbf R,\mathbf F\rangle=64\upsilon.
\tag{13}
$$

The accepted physical commutators become

$$
\mathbf K_t=\mathbf H+i(1-t)\mathbf F,
\qquad
\operatorname{Im}\langle\mathbf R,\mathbf K_t\rangle
=16\bigl(\phi+4(1-t)\upsilon\bigr).
\tag{14}
$$

In particular all three charge responses at $t=0,1,2$ retain a radial component. On the actual observation $\phi=-2\upsilon+O(\sqrt h\,n)$, their radial squared norms have leading coefficients $64$, $64$ and $576$ times $\upsilon^2/R_2$. This describes their radial projections; no ratio is asserted for the full row norms.

For later use put

$$
\mathbf H_0=\mathbf H-i\frac{\phi}{R_2}\mathbf R,
\qquad
\mathbf F_0=\mathbf F-\frac{4\upsilon}{R_2}\mathbf R.
\tag{15}
$$

They are real-orthogonal to $i\mathbf R$ and $\mathbf R$, respectively. The exact projection formula is

$$
\|\mathbf K_t\|^2
=\frac{16(\phi+4(1-t)\upsilon)^2}{R_2}
+\|\mathbf H_0+i(1-t)\mathbf F_0\|^2.
\tag{16}
$$

In particular the horizontal term in (7) cannot vanish at its natural scale on a nonvanishing actual observation. Equations (8), (12) and the lower-potential observation give $\|\mathbf H\|^2\ge cn^2-Ch$.

## Complete force interference

The force interference $\Omega$ in equation (14) of the preceding note is retained with its sign. Set

$$
\begin{gathered}
K_y=\sum_{k<i}\operatorname{ad}_{[y_k,y_i]}\otimes\gamma^{ki},
\qquad F=\nabla v,\\
\mathcal M_3=-8A^3+\frac52(AK_y+K_yA),\qquad
\Omega=-ihs\,c^{\mathsf T}\bigl(\mathcal M_3-A(F)\bigr)c.
\end{gathered}
\tag{17}
$$

To express its actual sign, use the force multiplier $T_\alpha=c(sAE(F)e_\alpha)$ from the [complete force Ward identity](core-balanced-force.md#variable-coefficient-force-pairing). Its differentiated skew coefficient is $-s(\mathcal M_3+7A(F))$. Subtracting the two coefficients and using $\partial_j\Phi=hsF_j$ gives the exact physical equality

$$
\boxed{
s^2\langle z,\Omega z\rangle
=-32\operatorname{Re}\langle\mathbf g,\mathbf k\rangle-\mathsf J,
\qquad
\mathsf J=2s^2\operatorname{Re}\sum_\alpha
\langle Q_\alpha z,T_\alpha z\rangle.
}
\tag{18}
$$

In detail, the sum of the $\Omega$ coefficient and the Ward coefficient is $8ihs\,c^{\mathsf T}A(F)c=-32hs\mathcal J(A(F))$. After multiplication by $s^2$ this is $-32\sum_j(\partial_j\Phi)(\partial_jU)$. The scalar Ward term supplies $32\|\mathbf k\|^2$, proving (18).

If $s\|A(y)\|\le M$, the full Clifford row gives $\|(T_\alpha z)_\alpha\|\le4Ms^{-2}\|\mathbf k\|$. Since each physical charge has norm $\sqrt{q_L[z]}$,

$$
|\mathsf J|\le32M\sqrt{q_L[z]}\,\|\mathbf k\|.
\tag{19}
$$

Only the original input has a frequency support condition. On (2), (19) is $O(h^{3/4}n+h^{3/2})$.

The complete squared force response is $\|\mathbf K_t\|^2=\|\mathbf H\|^2+16(1-t)^2\|\mathbf k\|^2+(1-t)s^2\langle\Omega\rangle$. Substituting (6) and (18) gives the entire multiplier family

$$
\boxed{
\|\mathbf K_t\|^2
=16\|\nabla\Psi_t\,z\|^2
-16(\mathsf f+\mathsf a)-\mathsf E-(1-t)\mathsf J,
\qquad t\in\mathbb R.
}
\tag{20}
$$

The same signed angular form occurs for every $t$. The force interference has become a gradient-current correlation with a controlled actual charge remainder, rather than an absolute estimate for an unrelated cubic coefficient.

## Projected angular constraint

Set $b=\phi+2\upsilon$ and define the real-orthogonal gradient columns

$$
\mathbf g_0=\mathbf g-\frac{\phi+4\upsilon}{R_2}\mathbf Y,
\qquad
\mathbf k_0=\mathbf k-\frac{4\upsilon}{R_2}\mathbf Y.
\tag{21}
$$

Their coefficients follow from Euler's identities $y\cdot\nabla\Phi=\Phi$ and $y\cdot\nabla U=4U$. Thus the projected columns in (4) are explicitly

$$
\mathbf G_{t,0}=\mathbf g_0-(1-t)\mathbf k_0,
\qquad
\mathbf K_{t,0}=\mathbf H_0+i(1-t)\mathbf F_0.
\tag{22}
$$

Subtract the radial squared norms in (20). Their difference divided by sixteen is
$[(\phi+4t\upsilon)^2-(\phi+4(1-t)\upsilon)^2]/R_2=8(2t-1)\upsilon b/R_2$. Hence the exact signed response equality is

$$
\boxed{
\mathsf a+\mathsf f
=\|\mathbf G_{t,0}\|^2-\frac1{16}\|\mathbf K_{t,0}\|^2
+\frac{8(2t-1)\upsilon b}{R_2}
-\frac{\mathsf E}{16}-\frac{(1-t)\mathsf J}{16}.
}
\tag{23}
$$

On (2), $\upsilon/R_2\le C$ and $|b|\le C\sqrt h\,n$. Equations (8), (19) and (23) prove (4), uniformly for $t$ in a fixed compact interval. In particular, for every fixed $T<\infty$,

$$
\mathsf a+\mathsf f
\le\inf_{|t|\le T}\|\mathbf G_{t,0}\|^2
+C_T(h^{1/4}n+h).
\tag{24}
$$

There is also an exact optimized statement, including all terms that would be amplified by a small force denominator. The two-row Gram inequality from (15) and (18) is

$$
\boxed{
\left|\operatorname{Re}\langle\mathbf g_0,\mathbf k_0\rangle
+\frac{8\upsilon b}{R_2}+\frac{\mathsf J}{32}\right|
\le\frac14\|\mathbf H_0\|\,\|\mathbf k_0\|.
}
\tag{25}
$$

Indeed the centered force cross term obeys

$$
\left|s^2\langle\Omega\rangle-\frac{128\phi\upsilon}{R_2}\right|
\le2\|\mathbf H_0\|\,\|\mathbf F_0\|,
\qquad \|\mathbf F_0\|=4\|\mathbf k_0\|.
\tag{26}
$$

Using (18) and (21) in (26) proves (25). Let $j_0$ denote the expression inside the absolute value in (25). Then

$$
\boxed{
\mathsf a+\mathsf f
\le\|\mathbf g_0\|^2-\frac{j_0^2}{\|\mathbf k_0\|^2}
+\frac{8\upsilon b}{R_2}-\frac{\mathsf E}{16}.
}
\tag{27}
$$

When $\mathbf k_0=0$, (25) gives $j_0=0$ and the quotient is defined as zero. Equivalently, (27) is obtained by optimizing the quadratic right side of the positivity inequality from (23) over all real $t$. This retains the exact small remainder inside $j_0$; it does not replace that numerator by its limiting expression when the denominator can vanish.

Inserting (12) and (25) into (7) gives the associated positive sector inequality

$$
\boxed{
\mathsf c\ge
\frac78\|\mathbf g\|^2+\frac18\mathsf f
+\frac{\phi^2}{8R_2}
+\frac{j_0^2}{8\|\mathbf k_0\|^2}
-\frac7{128}\mathsf E.
}
\tag{28}
$$

This controls the component of the tangential combined-gradient response correlated with the tangential potential-force response. The already accepted positive Hardy defect remains available as a separate bound on the same scalar curl form. These inequalities have not been added as independent pieces of ordinary kinetic energy.

## Actual constraint image

The response at $t=2$ has a further consequence for the actual image itself. Put $B=\Phi+2U$. Equation (14) gives

$$
\operatorname{Im}\sum_\alpha
\langle R_\alpha z,[Q_\alpha,B]z\rangle
=16h(\phi-4\upsilon).
\tag{29}
$$

The term $BQ_\alpha z$ cannot simply be omitted. On the supported input it is controlled in this pairing by moving $B$ onto $R_\alpha z$:

$$
\begin{aligned}
\|([B,R_\alpha]z)_\alpha\|
&\le4hM\rho\|z\|,\\
\left|\sum_\alpha\langle R_\alpha z,BQ_\alpha z\rangle\right|
&\le16\rho\sqrt{q_L[z]}
\bigl(\|Bz\|+hM\|z\|\bigr),
\end{aligned}
\tag{30}
$$

where $r\le\rho$ and $s\|A\|\le M$ on the support. The first line uses $[B,R_\alpha]=-i\delta c(AE(y)e_\alpha)$; the scalar $U$ commutes with $R_\alpha$. The factor sixteen in the second line retains all charge labels.

For (2), equations (8), (29) and (30) therefore imply the actual radial charge pairing

$$
\operatorname{Im}\sum_\alpha
\langle R_\alpha w,Q_\alpha(Bw)\rangle
=-96h\upsilon+O(h^{5/4}).
\tag{31}
$$

Since the two complete row norms in this pairing are $4\sqrt{R_2}$ and $4\sqrt{q_L[Bw]}$, a nonvanishing observed norm gives

$$
\boxed{
q_L[Bw]\ge\frac{36h^2\upsilon^2}{R_2}-O(h^{9/4}),
\qquad \liminf_N\|w\|>0.
}
\tag{32}
$$

There is also an absolute version with no lower norm premise:

$$
\boxed{\quad
ch^2\|w\|^2-Ch^{9/4}\le q_L[(\Phi+2U)w]\le Ch^2.
\quad}
\tag{33}
$$

The upper bound is the accepted small-frequency constraint-image estimate, with the extra fixed radial multiplier. For the lower bound, (31), $R_2\le\rho^2n^2$ and $\upsilon\ge cn^2-Ce^{-c\sqrt{Nd}}$ yield $\sqrt{q_L[Bw]}/h\ge(cn^2-Ch^{1/4})_+/(\rho n)$. Squaring and using $(a-\epsilon)_+^2/a\ge a-2\epsilon$ proves (33), after adjusting constants. The zero vector is treated by continuity.

The image $Bw$ has norm $O(\sqrt h)$, so (33) identifies a real charge-energy floor for this small actual descendant. It does not establish a lower bound for its norm or assert that a charge preserves a Dirichlet spectral interval.

## Domain and remaining question

The finite Clifford contractions, integration by parts and force Ward identity begin on the common compact smooth physical core. On fixed radius and frequency support, the accepted multiplier and charge-form estimates extend them to the actual form domain. The same approximation applies to the interior cutoff for the native Dirichlet realization. No differentiated curl output, color-generator output or charge image is assumed to satisfy the original input support condition or an additional physical spectral premise.

The word transverse in this note means real Hilbert-space orthogonality to the stated complete column. It is not a pointwise tangent bundle, a new angular projection of the Hamiltonian, or a derivative bound for a projected output. All denominators have been left explicit; on the annulus $R_2\ge r_-^2\|z\|^2$, and the force denominator in (27)–(28) is handled by the exact Gram identity.

The sign of $\mathscr A$ is now linked to an actual family of gradient and charge responses, with a quantitative Casimir cost and a forced radial current. What remains missing is an upper estimate for the surviving transverse response, or a closed comparison that counts those constrained response sectors at the original mass scale. Equations (4), (27), (28) and (33) do not supply that estimate. They retain the actual angular coupling and the charge image instead of replacing either by a favorable scalar surrogate.

The derivation uses only the linked accepted notes within this research unit. One existing helper derived the row projection and force-current relation and checked the new finite constants during exploration. No unchanged earlier proof was independently audited; no external source, other research unit, excluded batch material, forum post or numerical probe was used.

## Fifty-third-batch continuation

The [actual transverse transport](core-diffuse-transverse-control.md) proves $BQ_\alpha w=O(h^{5/4})$, identifying the commutator row here with the actual constraint-image charge up to $O(h^{1/4})$. It also gives normalized norm retention and an actual order-$h$ spectral relation between the mean and constraint images. The remaining transverse gradient and original observation probability are still open.
