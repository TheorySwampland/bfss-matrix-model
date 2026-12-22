# Thirty-fifth research batch

Date: 2026-10-14.

Physics Atlas #70 remains unresolved. No exact positive BFSS eigenvalue at increasing rank has been constructed, and no uniform exclusion of a compact positive mass window has been proved. The canonical domain, every Spin(9) type, both fermion parities and the exact point-spectrum requirement remain unchanged. The full [ENTRY.md](../ENTRY.md) was reread, and the preceding publication is classified as substantive progress.

This batch obtains stronger regularity for the complete retained radial charge defect, a direct observation bound on the color-invariant component of actual low states, and a transversality identity for the joint angular constraint. It also transfers the favorable radial current to the actual forest coefficients and reduces three physical binary normal corrections to one explicit retained charge. The low radial count, remaining angular current and retained binary cancellation are still open.

## Complete radial defect

The [radial-equation note](../work/core-radial-equation.md) and [supporting derivation](../work/core-radial-regularity.md) use the actual common angular projection from the earlier spectral reduction. In this section, $d=N^2-1$, $h=d^{-1}$, $r=\mathfrak s_Nx$, and $\mathfrak s_N=\sqrt d\,N^{-1/6}$. The normalized radial variable lies in a fixed positive interval with Dirichlet boundary.

Let $m_\alpha$ be the retained drift, $J$ the complete variance including every outgoing column, and $K_\alpha P$ the full drift columns. The positive matrix and actual retained operator are

$$
W=\overline m^{\,2}+J
=\frac1{16}\sum_\alpha(K_\alpha P)^*(K_\alpha P),
\qquad
L_P=-h^2\partial_x^2+W+h\overline m'.
$$

For every vector in the entire low spectral range $\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L_P)$, the positive-matrix integration identity gives

$$
\boxed{
\|h^2\phi''\|^2+\|W\phi\|^2
+2\|W^{1/2}h\phi'\|^2
\le C(\varepsilon+h)^2\|\phi\|^2.
}
$$

The proof retains the boundary terms and uses the zero trace of $\phi$, without setting its derivative to zero. It uses the spectral operator bound, a stronger premise than merely having a small form quotient.

For the full sixteen-charge row

$$
\mathbf q[\phi]=\frac14
\bigl((h\partial_x-K_\alpha)\phi\bigr)_{\alpha=1}^{16},
$$

the same identity and the bounded derivative of the full columns imply

$$
\boxed{
\|\mathbf q[\phi]\|\le\sqrt\varepsilon\|\phi\|,
\qquad
\|h\partial_x\mathbf q[\phi]\|
\le C(\varepsilon+h)\|\phi\|.
}
$$

At the mass scale $\varepsilon=b/(dN^{4/3})=O(h^{5/3})$, the ordinary derivative of the full defect is bounded, while its squared semiclassical derivative is $O(h^2)=o(\varepsilon)$. Restoring the radial physical prefactor gives derivative scale $O(N^{-5/3})$. This is a defect-derivative estimate, not a Hamiltonian residual estimate or an energy bound for the defect itself.

The Hilbert-valued one-dimensional trace inequality also gives, for a radially normalized vector,

$$
\sup_x\|\mathbf q[\phi](x)\|^2
+\sup_x\langle\phi(x),J(x)\phi(x)\rangle
\le C\sqrt\varepsilon=O(N^{-5/3}).
$$

This improves the preceding complete-variance density bound $O(N^{-2/3})$. It includes the outgoing array and the endpoint trace of $h\phi'$. These remain absolute radial densities, not bounds divided by $\|\phi(x)\|^2$.

Writing $E_\delta(x)=\mathbf1_{[0,\delta]}(W(x))$ supplies the additional observation

$$
\|(1-E_\delta)\mathbf1_{[0,\varepsilon]}(L_P)\|
\le C\frac{\varepsilon+h}{\delta}.
$$

The projection is only used as a measurable multiplier. No differentiable angular subbundle, uniform variance gap or bound on its rank is assumed. Converting these approximate constraints and the actual tangent drift into a sufficient low radial count remains the core problem.

## Actual color observation

The [color-observation note](../work/core-color-observation.md) considers the simultaneous $SO(d)$ action on all color-coordinate vectors and all sixteen fermionic color copies, with $d=N^2-1$ and $N\ge3$. Its invariant projection $P_0$ has physical range because this color group contains the adjoint gauge action. An arbitrary color rotation need not preserve the whole physical space, and the interacting Hamiltonian need not have this larger symmetry.

Write the actual Hamiltonian as $H_N=K+r^4v+rF$. For the angular scalar potential and Yukawa multiplier, direct color averaging gives

$$
\boxed{
P_0vP_0=v_0P_0,\qquad
\|(v-v_0)P_0\|\le\frac{4\sqrt5}{d-1},
\qquad
P_0FP_0=0,\qquad
\|FP_0\|\le8\sqrt{3N}.
}
$$

The scalar mean is

$$
v_0(n)=\frac N{d-1}\sum_{i<j}
\left(|n_i|^2|n_j|^2-(n_i\cdot n_j)^2\right)
\le\frac{4N}{9(d-1)}.
$$

The fluctuation estimate follows from the exact fourth sphere moment of a traceless Hermitian matrix, the expected squared double commutator, and the color-rotation Poincaré inequality. The Yukawa column follows by averaging the physical structure three-form and bounding its fermionic coefficient row. The note supplies both calculations, including the group normalization and the residual Clifford space.

Since $P_0$ commutes with the kinetic and radial operators,

$$
P_0H_NP_0=K+r^4v_0\ge K.
$$

The off-diagonal column on a ball of radius $L$ has norm at most

$$
\beta_L=\frac{4\sqrt5\,L^4}{d-1}+8\sqrt{3N}\,L.
$$

A localized projected equation for the actual global low spectral range, combined with the full-dimensional Hardy inequality, now proves

$$
\boxed{
\|\mathbf1_{\{r\le R\}}P_0\Pi_E\|
\le C\left(\frac{R^6}{d^3}
+\frac{R^3\sqrt N}{d^2}+\frac1d\right),
\qquad
E\le\frac{(9d-2)^2}{64R^2}.
}
$$

The proof bounds the actual coupling to $(1-P_0)\Pi_E$; it does not replace the full operator by its compression. Local elliptic regularity suffices, and no global separate kinetic or potential moment is required. At fixed natural radius and the full mass window,

$$
\boxed{
\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
P_0\Pi_{b/(2N)}\|
\le C_{\rho,b}N^{-1}.
}
$$

The squared observation is therefore $O(N^{-2})$. The entire low Dirichlet spectral subspace on the corresponding ball has the same bound, without the final $1/d$ term in the general formula.

Both previously constructed common kinetic families lie in this sector. Their actual low-state component is now controlled, strengthening the preceding restricted high-energy statement. The estimate does not suppress the rest of the physical space or provide global radial mass capture.

## Joint angular constraint

The [joint-constraint note](../work/core-joint-constraint.md) uses the actual BFSS Clifford frames. Define

$$
\mathcal K_A=\bigcap_\alpha\ker(A_\alpha-\overline A),
\qquad
\mathcal K_B=\bigcap_\alpha\ker(B_\alpha-\overline B),
\qquad
\mathcal K=\mathcal K_A\cap\mathcal K_B.
$$

For every smooth real gauge- and spatial-rotation-invariant scalar $q$,

$$
\boxed{
\frac1{16}\sum_\alpha
\|[A_\alpha-\overline A,q]u\|^2
\ge\frac78\int|\nabla_Sq|^2|u|^2,
\qquad u\in\mathcal K_B.
}
$$

Gauge invariance makes the potential-frame/gradient contraction skew, while spatial invariance makes the radial-frame/gradient contraction zero. The Clifford calculation retains arbitrary residual states and the two active vacuum branches. The critical set of the nonconstant real-analytic $v$ has measure zero, so

$$
u\in\mathcal K,\quad vu\in\mathcal K_A
\quad\Longrightarrow\quad u=0.
$$

This excludes scalar-potential invariance of a nonzero joint kernel; it does not establish that the kernel itself is zero.

There is a further identity at a common kinetic endpoint. If $A_\alpha u=\lambda u$ and $B_\alpha u=w$ for every charge, then $w\in\mathcal K$, $Fu\in\mathcal K_A$, and

$$
\delta B_\alpha(Fu)=-\delta A_\alpha(vu),
$$

$$
\boxed{
\langle Fu,S_BFu\rangle
=\langle vu,S_Avu\rangle
\ge\frac78\int|\nabla_Sv|^2|u|^2>0
\qquad(u\ne0).
}
$$

Thus Yukawa multiplication necessarily leaves the common potential kernel at such an endpoint. The integral has no proved uniform lower bound, and the argument supplies no radial level count.

## Actual radial current

The [descendant-current note](../work/stopped-descendant-current.md) closes the radial coefficient comparison left after the preceding common-limit theorem. Let $F=F_0\rho$ be the original exterior analysis at one refinement, including all its actual later maps, and let $u$ be the actual prefix coefficient. Here $\rho$ is the original radial exterior weight.

A smooth cutoff $\beta_\tau=\beta(\rho/\tau)$ vanishes where $\rho\le\tau$ and equals one where $\rho\ge2\tau$. The bounded auxiliary coefficient

$$
\xi_\tau=F\frac{\beta_\tau}{\rho}u=F_0\beta_\tau u
$$

has norm at most $\|u\|$. The ratio is extended by zero near $\rho=0$. Applying the original complete-charge comparison to this bounded scalar multiple gives its forced canonical equation, with error tending to zero at the displayed polynomial floor.

For scalar transport $W_a=Fa-a_fF$, the exact graph identity is

$$
T'_\alpha W_a-W_aT_\alpha
=(T'_\alpha F-FT_\alpha)a
-a_f(T'_\alpha F-FT_\alpha)
-i\bigl(Fc_\alpha(da)-c_\alpha(da_f)F\bigr).
$$

Together with the actual scalar and Clifford transport bounds, this controls
$\eta_{\rm ext}-\rho_f\xi_\tau$ in the complete canonical graph and hence in its free derivative graph. No distinct terminal products or individual free directions are identified.

The radial descendant current consequently satisfies

$$
\boxed{
\mathcal J_{{\rm rad},k}
\ge c_0\|\sqrt b\,F_v\xi_\tau\|^2
-C\tau^{-2}E_{{\rm stop},v}[\eta_{\rm ext}]
-C\delta^2E_o[\xi_\tau]
-\mathcal E_{k,N}(\tau,R).
}
$$

The first term has a favorable sign. The outside energy $E_o$ retains every interacting spectator. The error budget obeys

$$
\limsup_{R\to\infty}
\frac{\mathcal E_{k,N}(\tau,R)}{q^2M^2}
\le C\delta^{-1}(\sqrt\tau+\tau).
$$

At the original $\delta=(8\sqrt N)^{-1}$, choosing $\tau$ of order $\epsilon^2N^{-3}$ makes the summed comparison error small after a polynomial increase of the floor. The summed stopped-energy cost $CN\tau^{-2}E_{\rm stop}$ and the numerical spectator-energy cost remain explicit.

The note also derives the normalized free-velocity pullback through an actual one-step refinement. Its physical principal multiplier is the scalar-frame average of the chart Clifford position; the exact difference factors through the copied discard. The polarized identity uses only first derivatives of the original partition. This compares linear free velocity, but does not yet bound the quadratic angular current.

The original angular connection and local diagonal descendant currents remain unresolved. The complete current is therefore not yet shown small or favorable.

## Binary correction

The [retained-charge note](../work/binary-retained-charge.md) works on the singleton split $1+(N-1)$ at separation $d\asymp N^{5/6}$; here $d$ denotes separation, not color dimension. It retains the moving selected fast charge $E$, vacuum $P$, full slow charge $s$, and joint inverse

$$
B^{-1}=\bigl(Q(E+s)Q\bigr)^{-1},\qquad Q=1-P.
$$

The actual selected charge is $\mathcal Q=E+s+R$. Let $A=P\mathcal QP$, $G=P\mathcal QQ$, $r_0=Q\mathcal QPu$ and $\delta=\sqrt{N(N-1)}/d^{3/2}=O(N^{-1/4})$. The compact slow coefficient has a fixed support margin inside the physical operator tube and a natural-radius child ball.

The initial source has total boson-plus-fermion occupation at most four. The inverse output generally has unbounded occupation. With

$$
X_k=\operatorname{Dom}(1+\mathcal N_B+\mathcal N_F)^k,
$$

the new finite hierarchy instead proves

$$
\boxed{
\|QR\chi B^{-1}r\|_{X_k}
\le C_k\delta\|r\|_{X_{k+1}}.
}
$$

The proof includes moving excitation weights, complete slow-charge and annihilator graphs, intermediate child Gauss action, the external representation index, and the reconstructed derivative. Scalar slow exponential localization remains valid in the weighted graph. No slow derivative of the source is assumed.

Choose three nested slow cutoffs, put $\phi_j=\chi_jB^{-1}r_{j-1}$ and $r_j=QR\phi_j$, and define

$$
\Psi_3=Pu-\phi_1+\phi_2-\phi_3.
$$

The actual normal and retained equations give

$$
\boxed{
\|\mathcal Q\Psi_3-S_2u\|
\le C\delta^3\|r_0\|,
\qquad
S_2u=Au-G\chi_1B^{-1}r_0
+G\chi_2B^{-1}QR\chi_1B^{-1}r_0.
}
$$

For a connection-size source $\|r_0\|=O(N^{1/6})$, the error is $O(N^{-7/12})$, below the target charge scale $N^{-1/2}$. The norm satisfies

$$
\|\Psi_3\|^2=\|u\|^2+O(d^{-1}\|r_0\|^2)
=1+O(N^{-1/2})
$$

for normalized $u$. A final fast cutoff at $|z|\asymp d$ has a smaller error and gives the same comparison with the equally cut off $S_2u$.

The two explicit retained corrections still have direct sizes $O(N^{-1/12})$ and $O(N^{-1/3})$. Fast parity leaves four allowed first-correction contractions; the even part of the actual joint inverse contains the full slow charge. Neither parity nor normal coercivity removes the retained expression.

The remaining local target is $\|S_2u\|=O(N^{-1/2})$ on suitable compact child data. No such bound, common sixteen-charge construction, global capture or exact positive atom is asserted.

## Remaining target

The main core target is still a sufficient low radial count for the actual retained operator. The stronger defect derivative and angular observation should be combined with tangent evolution; the exact transversality estimate currently lacks a rank-uniform coercive consequence. The color observation rules out a large candidate sector's low component but leaves the rest of the physical space.

The forest route now has the actual radial square, complete graph transfer and a physical linear free-velocity multiplier. It must still control the angular and local diagonal currents and their stopped/spectator energy costs. The binary route has reduced the local normal-elimination problem below the target scale; its complete retained charge is the remaining cancellation problem. Each route also requires the global spectral step appropriate to exact atoms.

## Source and validation

The authorized forum was checked once with overlap after comment 6152823518; no newer partner report was present at that check. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was used. New delegation stayed within this unit and temporary files, with at most one helper per new task and no further helper delegation.

Six new retained notes give the direct derivations and explicit limitations; the [source record](../work/source.md) describes their provenance. No new external spectral theorem, separate independent proof audit or numerical spectral test was added. The research arguments remain pending independent review.

Scoped document checks covered eighteen changed or new Markdown files: 82 new or changed local-link occurrences, 32 distinct targets, six heading anchors, 229 display pairs and five changed status rows. New equation tags, control characters, display delimiters, common LaTeX spacing transcription and whitespace were checked. A link scanner was adjusted to exclude mathematical expressions that resemble Markdown links; no research formula was changed for that false positive. These checks concern document integrity and do not independently certify the arguments.

The research was committed as `5a78c61f4c970ca40bda1393bb74a67b1ab5a935` and synchronized with `origin/main`. It was shared in [forum comment 6153530681](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6153530681); exact API readback matched the complete 370-word body and six immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.
