# Core charge reciprocal width

Date: 2026-10-14. Batch: 040. Status: an exact BFSS charge identity turns a nonzero scalar conservative width into a reciprocal odd-sector response, on four explicitly admitted ordinary representations. In the full ordinary isotypic Hilbert space, a background-regular scalar conservative center necessarily has positive width; a full eigenvalue seen by the core instead forces invisible background atoms. This regularity distinction disappears from the scalar function after factoring out the exactly decoupled rotational carrier, so it does not exclude a zero-width scalar-continuation root. No quantitative odd-sector inverse bound or exclusion of the atomic alternative is obtained. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the closed massless charge domain in the supplied [charge algebra source](../input/openai/threshold-bound-state/sections/02-algebra.tex), the actual [scalar conservative crossing](core-scalar-conservative-crossing.md), the admitted-sector [reference construction](threshold-conormal-response.md), and [background pole subtraction](core-background-lap-transfer.md). The [charge-domain defect](core-radiation-normal-diagnostic.md) remains in force.

## Spectral identity on the actual charge domain

Fix the semiclassical parameter and suppress it. Let $P\ge0$ be the full physical SU(3) BFSS operator and let $Q_v$ be its self-adjoint massless charge for a real unit spinor $v$. Then $Q_v^2=P$ and $D(Q_v)=D(P^{1/2})$. Let

$$
f=Ja,\qquad \|f\|=1,\qquad
\lambda=q_P[f],\qquad g_v=Q_vf.
\tag{1}
$$

Here $a$ is the batch 039 one-core vector, in ordinary type $\lambda_0=(6,6,6,0)$ with canonical conjugation sign minus. It has even fermion parity. Its zero extension belongs to the global form domain, so $g_v$ is a compactly supported odd $L^2$ vector and

$$
\|g_v\|^2=\lambda.
\tag{2}
$$

One does not need $g_v\in D(Q_v)$, and does not apply $Q_v$ twice to $f$. For an exact Dirichlet pole, the nonzero boundary trace proved in the charge-domain note in fact prevents its charge image from belonging to the global form domain.

Write $\nu_f(\Delta)=\|\mathbf1_\Delta(P)f\|^2$ and $\nu_{g_v}(\Delta)=\|\mathbf1_\Delta(P)g_v\|^2$. Spectral calculus for the self-adjoint $Q_v$ gives

$$
\boxed{d\nu_{g_v}(t)=t\,d\nu_f(t).}
\tag{3}
$$

For example, first insert bounded spectral cutoffs of $P$ into $f$, commute them through $Q_v$, and then pass to the charge graph limit. The integral $\int t\,d\nu_f(t)=\lambda$ is finite. Thus, for every nonreal $z$,

$$
\begin{aligned}
K_v(z)&:=\langle g_v,(P-z)^{-1}g_v\rangle\\
&=\int\frac{t}{t-z}\,d\nu_f(t)
=1+z\langle f,(P-z)^{-1}f\rangle.
\end{aligned}
\tag{4}
$$

The exact scalar form Feshbach function is

$$
F(z)=\lambda-z-\Sigma^{(1)}(z),\qquad
\langle f,(P-z)^{-1}f\rangle=\frac1{F(z)}.
\tag{5}
$$

Consequently the actual charge response satisfies

$$
\boxed{K_v(z)=1+\frac z{F(z)}.}
\tag{6}
$$

The right side is independent of the real unit spinor $v$. This identity concerns the full physical resolvent acting on a compact $L^2$ source; it does not identify the constrained background with a square of a compressed charge.

## Admitted odd representation

Rotation covariance makes the bilinear map $(v,f)\mapsto Q_vf$ an intertwiner from the spinor representation $S_{16}$ tensored with the ordinary input type. For the actual input,

$$
\begin{aligned}
S_{16}\otimes V_{(6,6,6,0)}
={}&V_{(13/2,13/2,13/2,1/2)}
\oplus V_{(13/2,13/2,11/2,1/2)}\\
&\oplus V_{(13/2,11/2,11/2,1/2)}
\oplus V_{(11/2,11/2,11/2,1/2)}.
\end{aligned}
\tag{7}
$$

For completeness, the spinor character is the sum of the sixteen weights $(\pm1/2,\pm1/2,\pm1/2,\pm1/2)$. Multiply the Weyl alternant of $\lambda_0+\rho=(19/2,17/2,15/2,1/2)$ by this character. A negative last sign puts the shifted alternant on the zero wall. A negative sign followed by a positive sign among the first three coordinates puts it on an equality wall. The remaining four sign patterns are the initial strings of positive signs followed by negative signs, with positive last sign; their regular dominant alternants give exactly (7), each once.

Every output third coordinate is at least $11/2>4$. The canonical conjugation action commutes with the physical charges, so its sign remains minus. The finite odd reducing sum $\mathscr H_{\mathrm{odd},1}$ in (7) therefore satisfies the same admitted-sector hypothesis as the reference and finite matching construction. A fixed $g_v$ need not occupy every summand, but has no support outside this sum.

## Reciprocal response at a conservative center

Let $e>0$ be a scalar conservative center at which the scalar self-energy is continuous and

$$
\operatorname{Re}F(e+i0)=0,
\qquad
\gamma(e)=\operatorname{Im}\Sigma^{(1)}(e+i0)>0.
\tag{8}
$$

Then (6) has the finite boundary value

$$
\boxed{
K_v(e+i0)=1+i\frac e{\gamma(e)},
\qquad
\operatorname{Im}K_v(e+i0)=\frac e{\gamma(e)}.
}
\tag{9}
$$

Thus a small width requires a large response to every unit-real-spinor charge image. This is a physical odd-sector $L^2$ resolvent response, even though the scalar self-energy was defined using a form-dual coupling source.

Here is a concrete sufficient quantitative certificate. Choose a real compact cutoff $\chi$ equal to one on $\operatorname{supp}g_v$, and suppose the actual odd-sector outgoing inverse has

$$
\|\chi(P|_{\mathscr H_{\mathrm{odd},1}}-e-i0)^{-1}\chi\|
\le C_{\mathrm{odd},\chi}(e)<\infty.
\tag{10}
$$

At a conservative center, this bound first excludes $\gamma(e)=0$: equation (6) would otherwise diverge as $z\to e+i0$. Equations (2) and (9) then give

$$
\boxed{\gamma(e)\ge\frac e{\lambda C_{\mathrm{odd},\chi}(e)}.}
\tag{11}
$$

Equivalently, an actual weighted estimate $\|R_{\mathrm{odd}}^+(e)\|_{L^2_s\to L^2_{-s}}\le C_{\mathrm{odd},s}(e)$ gives

$$
\gamma(e)\ge
\frac e{C_{\mathrm{odd},s}(e)\|\langle X\rangle^s g_v\|^2},
\qquad 1<s<5/4.
\tag{12}
$$

The existing construction supplies continuous inverses away from its actual finite matching zeros, with reference and Poisson norms and the matching inverse entering the constants. It supplies no uniform high-energy value for either constant in (11) or (12). An odd-sector atom prevents the full operator-norm estimate unless explicitly removed; a finite scalar pairing alone does not assert operator invertibility. At a positive-width center (3) does imply that any atom there is invisible to $g_v$.

This certificate relocates the unresolved estimate. It does not produce that estimate from supersymmetry, and the corresponding even-source identity already gives $\operatorname{Im}\langle f,R^+(e)f\rangle=1/\gamma(e)$.

## Carrier multiplicity and invisible atom

There are two different meanings of regularity in the scalar crossing argument. Continuity of $\Sigma^{(1)}$ allows background atoms with zero scalar residue. Invertibility of the complete background matching matrix excludes those atoms as well.

Take the one-core compression literally in the full ordinary isotypic Hilbert space, before factoring out its finite carrier. Its rotational decomposition has the form

$$
\mathscr H_{\lambda_0,-}=V_{\lambda_0}\otimes\mathscr M,
\qquad P=I_{V_{\lambda_0}}\otimes p.
\tag{13}
$$

Here $d_0=\dim V_{\lambda_0}>1$; the Weyl product gives $d_0=4\,744\,224$. If $e$ is a full eigenvalue in this sector, its eigenspace $\mathscr E_e$ has dimension at least $d_0$. The subspace

$$
\mathscr E_e\cap f^\perp
\tag{14}
$$

has codimension at most one in $\mathscr E_e$. Every vector in (14) is an eigenvector of the form-constrained background, because the full eigenvalue equation holds against all constrained tests. It also has zero coupling to $f$, hence is an invisible background eigenvector. Therefore

$$
\boxed{
e\in\sigma_{\mathrm p}(P|_{\mathscr H_{\lambda_0,-}})
\quad\Longrightarrow\quad
\dim\ker(H_b-e)\ge d_0-1.
}
\tag{15}
$$

In particular, at a center where the complete background matching matrix is invertible, the scalar width must be positive. Indeed a zero width would reconstruct a full eigenstate by the accepted radiation-free matching theorem, contradicting (15). Under the full-carrier convention, the branch of the batch 039 crossing theorem with a regular complete background can therefore be strengthened to $\gamma(e_c)>0$. The separate invisible-atom branch remains unexcluded.

There is a sharper statement when the full eigenvalue is seen by the core. Put $\alpha=\|\mathbf1_{\{e\}}(P)f\|^2>0$. Any constrained background eigenvector $w$ satisfies, as a form equation on the full space,

$$
(P-e)w=\beta f.
\tag{16}
$$

Pairing with $\mathbf1_{\{e\}}(P)f$ gives $\beta\alpha=0$. Hence $\beta=0$: the entire constrained eigenspace at this energy consists of full eigenvectors orthogonal to $f$, and its scalar coupling residue vanishes.

The admitted full-sector pole subtraction also gives, with a continuous scalar remainder $r$,

$$
\langle f,(P-z)^{-1}f\rangle
=\frac\alpha{e-z}+r(z).
\tag{17}
$$

It follows that

$$
F(z)=\frac{e-z}{\alpha}+O(|z-e|^2),
\qquad
\gamma(e)=0,
\qquad
F'(e)=-\frac1\alpha.
\tag{18}
$$

Thus an actual full eigenvalue may appear as a regular zero of the scalar function, while the complete background inverse is singular. Scalar continuity cannot distinguish this situation from complete background regularity.

If a fixed rotational carrier has first been factored out, (15) does not apply to that reduced multiplicity problem. One must not use the full-carrier argument to declare its regular roots radiating.

## Carrier factor correction

For the prepared family this distinction can be made explicit. The [squeezed-core section](squeezed-quantum-core.md#fixed-type-section-and-half-return) is an intertwiner in its carrier vector, and the subsequent physical transfer and Dirichlet spectral filtering commute with rotations. Under (13), its normalized one-core vector consequently has the form $f=\xi\otimes b$, with $\|\xi\|=\|b\|=1$. Let $p_b$ be the multiplicity Hamiltonian's form restriction to $b^\perp$. Then the background obtained by removing only $f$ splits exactly as

$$
H_b\simeq
\bigl(I_{\xi^\perp}\otimes p\bigr)\oplus p_b
\quad\text{on}\quad
\bigl(\xi^\perp\otimes\mathscr M\bigr)
\oplus\bigl(\xi\otimes b^\perp\bigr).
\tag{19}
$$

The form coupling from $f$ to the first summand is zero. Thus, writing $F_{\mathrm{mult}}$ and $\Omega_{\mathrm{mult}}$ for the scalar reduction with core $b$ in multiplicity space,

$$
\boxed{
F(z)=F_{\mathrm{mult}}(z),\qquad
\Omega^{(1)}(\Delta)=\Omega_{\mathrm{mult}}(\Delta).
}
\tag{20}
$$

Removing the whole carrier core $V_{\lambda_0}\otimes\mathbb Cb$ instead gives background $I_{V_{\lambda_0}}\otimes p_b$, core Feshbach matrix $F_{\mathrm{mult}}(z)I_{V_{\lambda_0}}$, and coupling measure $\Omega_{\mathrm{mult}}(\Delta)I_{V_{\lambda_0}}$. Its scalar coefficient is therefore exactly the same. The other magnetic copies in (19) are decoupled from $f$; their invisible atoms can destroy invertibility of the unfactored background without changing $F$, $\Omega^{(1)}$, or the scalar width.

Accordingly, strict width at an unfactored-background-regular center is bookkeeping about the chosen background. It does not exclude zero-width roots of the scalar continuation through those invisible atoms. The unresolved width problem survives unchanged in multiplicity space.

## Odd eigenpartner and scope

There is a related exact statement independent of carrier multiplicity. Enlarge the even input space by the four admitted odd sectors in (7), keeping the same even core vector $f$. The scalar coupling measure is unchanged: $P$ preserves parity, and the extra odd summands are decoupled from the even form coupling. If $\psi$ is an even eigenvector at $e>0$ seen by $f$, then $Q_v\psi$ is a nonzero odd eigenvector at the same energy. It is orthogonal to $f$ and hence is an invisible atom of this enlarged constrained background.

Equation (3) fixes the atom observed by the charge source exactly:

$$
\boxed{\nu_{g_v}(\{e\})=e\alpha.}
\tag{21}
$$

No charge is applied twice to the truncated core in this argument: the eigenvector itself belongs to every required spectral domain. The normalized partner $Q_v\psi/\sqrt e$ is defined by the genuine full-space charge.

The deductions are therefore a reciprocal response identity and an explicit admitted sector in which to seek a quantitative bound, together with a representation-theoretic explanation of the invisible-atom alternative. They do not remove that alternative, bound the actual odd matching inverse, or establish a positive BFSS eigenvalue or its absence.
