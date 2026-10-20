# Spectator return flux balance

Date: 2026-10-20. Batch: 065. Status: an actual weighted section observable, a one-return Green identity with its source, and a linear compression-loss estimate on the common positive-crossing section; new derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Accepted inputs are the [occupied logarithmic observable](spectator-occupied-region-quantum-tube.md), the [full section and minimal-domain flux](spectator-tetrahedral-quantum-section.md), and the [uniform thin return](spectator-thin-section-quantum-return.md). No earlier proof or coefficient certificate is rechecked.

## Retained branch

Use the actual first positive-crossing return on the common section

$$
\Sigma=\{v=0,\ p=0,\ p_v<0\},
\qquad c=\sqrt\mu\,v e+c_\perp.
\tag{1}
$$

Its 44 tangential configuration variables are

$$
y=(s,c_\perp,a,b)\in
\mathbb R^5\oplus\mathbb R^6\oplus\mathbb R^3
\oplus\mathbb R^{30}.
$$

The section Hilbert space retains the full Clifford and intertwiner fiber, the inherited equivariance, and every finite identification. It is the actual equivariant trace image on a compactly saturated section patch.

Work on a retained first-return patch with

$$
cr\le -p_v\le Cr,\qquad
0<\tau_{\min}\le \tau\le\tau_{\max}<\infty.
\tag{2}
$$

Choose an inner flow tube containing every trajectory issued from this input patch through its full first return, and an outer flow tube on which the local logarithmic commutator is valid. The outer cutoff equals one near the entire inner tube. Both are genuine full-normal phase tubes, with radii bounded by fixed multiples of \(r\). Their occupied variables stay in the fixed enlarged occupied region. These requirements concern all input-retained trajectories before output compression, not only those which survive the output cutoff.

The small parameter and logarithm are

$$
\theta=\frac h{r^2},\qquad
L=\log(K_0^2r^2/h),\qquad
r=\epsilon h^{1/6}.
\tag{3}
$$

The fixed multiples in the flow tube are included when choosing \(\epsilon\) small. The argument below concerns the full first positive \(c\)-section return. It is not a statement about the selected perpendicular section or the radial annular return.

## One section observable

Let \(A=A_{h,r}=A^*\) be the accepted bounded logarithmic observable. In the adapted selected variables its local expression is

$$
A=\frac1L\left[
\log\frac{|X|^2+h}{|X|^2+K_0^2r^2}
-\log\frac{|hD_X|^2+h}{|hD_X|^2+K_0^2r^2}
\right],
\qquad \|A\|\le1.
\tag{4}
$$

The canonical tube construction is the identity on the \(c\) phase factor. Consequently \(A\) is independent of \(v,p_v\) on the working plateau and is tangential to the \(v\)-section, retaining the selected 18 pairs among the full section variables. Proper cutoffs or a cap outside the outer flow tube are chosen equal to one on the region used below. Their commutators remain explicit if that plateau condition is not met.

There is a concrete compatible section weight. Let \(K_D\) be the local Dirichlet Poisson operator for the negative \(p_v\) branch:

$$
\operatorname{tr}_{v=0}K_D=I,\qquad
P_{h,\zeta}K_D=O(\theta^\infty).
$$

Define its tangential Dirichlet-to-Neumann operator and positive flux metric by

$$
N=-\operatorname{tr}_{v=0}(hD_vK_D),\qquad
G=\frac{N+N^*}{2},\qquad
\Lambda=G^{1/2}.
\tag{5}
$$

The operators are localized between nested section patches. A positive elliptic extension outside those patches can be used for the square root. On (2), \(G\ge c'r\) microlocally, its principal symbol is \(|p_v|\), and

$$
K_\Sigma=K_D\Lambda^{-1}
\tag{6}
$$

is flux normalized. All equations here and below involving the Poisson parametrix have the controlled \(O(\theta^\infty)\) error of that parametrix.

For the actual Green form with the normal toward increasing \(v\),

$$
\mathcal J_\Sigma(u_1,u_2)
=-\frac12\left[
\langle u_1,hD_vu_2\rangle_\Sigma
+\langle hD_vu_1,u_2\rangle_\Sigma
\right].
\tag{7}
$$

The symmetrized \(A\)-weighted flux defines the same self-adjoint section operator at every crossing:

$$
\boxed{
A_\Sigma
=\Lambda^{-1}\frac{AN+N^*A}{2}\Lambda^{-1}.
}
\tag{8}
$$

Indeed, for \(u=K_D\psi\), the real weighted flux is

$$
\operatorname{Re}\mathcal J_\Sigma(u,Au)
=\left\langle\psi,\frac{AN+N^*A}{2}\psi\right\rangle
=\langle\Lambda\psi,A_\Sigma\Lambda\psi\rangle.
\tag{9}
$$

The common section, the same branch, and the same Poisson normalization are used at the initial and final crossing. Independent endpoint weights would not telescope.

Its principal symbol is the restriction of \(A\) to the characteristic section. In the rescaled calculus,

$$
A_\Sigma=A|_\Sigma+O(\sqrt\theta/L+\theta),
\qquad
B:=\|A_\Sigma\|\le1+o(1).
\tag{10}
$$

For this comparison, \(N/r\) and \(G/r\) have uniform smooth symbols. The selected logarithms have first derivatives \(O(\theta^{-1/2}/L)\); commuting them with a fixed smooth section symbol costs \(O(\sqrt\theta/L)\). The subprincipal correction costs \(O(\theta)\). The complete matrix term \(F_1(s)+F_r(b)\) is included in \(N\); its Hermiticity does not require a Clifford projection.

One can equivalently use paired, transported transition averages of the weighted commutator flux. A finite transition average is not automatically the raw value of \(A\) at its central section. Formula (8) fixes the sharp weight. A cutoff derivation must either use this compatible flux weight, use the same transported average at both ends, or retain the comparison error.

## Green balance and source

Use an inner product linear in the second argument. The exact bounded-observable identity on the minimal domain is

$$
\mathfrak J_C(u)
:=
\frac ih\left(
\langle P_{\min}u,Cu\rangle
-\langle Cu,P_{\min}u\rangle
\right),
\qquad
|\mathfrak J_C(u)|
\le\frac{2}{h}\|P_{\min}u\|\,\|Cu\|,
\tag{11}
$$

for a self-adjoint, properly supported compact full-phase smoothing observable \(C\) preserving the sector. It is obtained on the compact smooth core and extended in the minimal graph norm. It does not impose a boundary condition or a raw trace on every unlocalized domain vector.

In particular, for \(C=\chi A\chi\),

$$
\frac ih[P,\chi A\chi]
=\chi\frac ih[P,A]\chi
+\frac ih[P,\chi]A\chi
+\chi A\frac ih[P,\chi].
\tag{12}
$$

The last two terms are the actual \(A\)-weighted boundary commutator. Replacing them by collar mass loses the weight required for the return argument. Its total source pairing obeys

$$
|\mathfrak J_{\chi A\chi}(u)|
\le\frac{2\|A\|}{h}\|\chi Pu\|\,\|\chi u\|.
\tag{13}
$$

After flux normalization, the local first-order model is

$$
Q=hD_t+H(t),\qquad H(t)=H(t)^*,\qquad Qw=f,
$$

with all 44 tangential variables and the full fiber. If

$$
\mathcal D_tA=\partial_tA+\frac ih[H,A],
$$

then the exact weighted identity is

$$
\frac{d}{dt}\langle w,A(t)w\rangle
=\langle w,\mathcal D_tA(t)w\rangle
+\frac2h\operatorname{Im}\langle f,A(t)w\rangle.
\tag{14}
$$

The source therefore contributes at most

$$
\frac{2\sup_t\|A(t)\|}{h}
\|f\|_{L^2_t}\|w\|_{L^2_t}.
\tag{15}
$$

Let \(R\) denote the full homogeneous first-return operator. Duhamel's formula gives

$$
b_1=Rb_0+g,\qquad
\|g\|\le
\frac{\sqrt{\tau_{\max}}}{h}\|f\|_{L^2_t}
+\text{controlled parametrix error}.
\tag{16}
$$

Here \(b_0,b_1\) are the normalized local section traces. The induced change in the endpoint quadratic form relative to the homogeneous one is bounded by

$$
B\left(2\|Rb_0\|\|g\|+\|g\|^2\right).
\tag{17}
$$

For an arbitrary \(u\in D(P_{\min})\), choose the proper outer flow cutoff \(B_{\rm fl}\) and apply this construction to \(B_{\rm fl}u\). Its effective source is exactly

$$
f_{\rm eff}
=B_{\rm fl}Pu+[P,B_{\rm fl}]u,
\tag{18}
$$

before the bounded canonical transfer. Thus

$$
\|g\|
\le \frac C h
\left(\|B_{\rm fl}Pu\|
+\|[P,B_{\rm fl}]u\|\right)
+O(\theta^N)\|u\|,
\tag{19}
$$

with \(N\) arbitrary after increasing the parametrix order. In the rescaled operator \(P/r^2\), the source is divided by \(r^2\) and the semiclassical parameter is \(\theta=h/r^2\); their ratio is still \(h^{-1}\). No extra inverse power of \(r\) is inserted in (19).

The second term in (18) is supported at the lateral, occupied, or branch cutoffs which actually vary along the localized tube. It is not absorbed merely because the commutator of \(A_\Sigma\) with a section cutoff is small. Endpoint cutoff transitions can be placed outside the propagation interval. Other cutoff sources stay in (19). Compact microlocalization supplies the graph-continuous trace used here; no artificial unlocalized trace condition is imposed on \(D(P_{\min})\).

## Positive homogeneous drift

Let \(K_{\rm fl}\) be the flux-normalized Poisson continuation from the initial section through the retained flight. Its bulk norm satisfies the accepted finite-time relation

$$
K_{\rm fl}^*K_{\rm fl}
=\operatorname{Op}_\theta(\tau)+O(\theta),
\qquad \tau\ge\tau_{\min}>0.
\tag{20}
$$

The weighted Green identity, with the compatible weight (8), is

$$
R^*A_\Sigma R-A_\Sigma
=K_{\rm fl}^*
\left(\frac ih[P,A]\right)
K_{\rm fl}
+\mathcal E_{\rm fl}.
\tag{21}
$$

It is first an identity on the homogeneous microlocal solution space. Flow-cutoff errors lie in \(\mathcal E_{\rm fl}\) only when separated-support calculus proves them negligible. Otherwise they are the explicit source or lateral term in (18). There is no replacement of such a term by an assumed zero boundary value.

On the enlarged retained flow tube, the accepted local positive commutator has lower bound \(c/L\). The actual quartic, Clifford, occupied, and locality errors after division by \(h\) have the sizes

$$
O(\epsilon^3/L),\qquad
O(\sqrt h/L),\qquad
O(r^2),\qquad
O(\theta^N),
\tag{22}
$$

with the fixed flow-tube enlargement included in their constants. Choose \(\epsilon\) small enough to absorb the first term. The others are \(o(L^{-1})\). Together with (20), this gives, for a retained input cutoff \(E\),

$$
E(R^*A_\Sigma R-A_\Sigma)E
\ge \gamma E^2-\rho_h I,
\qquad
\gamma=\frac{c_1\tau_{\min}}{L},
\qquad
\rho_h=o(L^{-1}).
\tag{23}
$$

This is the quantitative matching of the bulk positive term to the weighted section flux. The necessary geometrical hypothesis is precisely that the whole flow used on the left of (23) lies in the region of strict local commutator positivity. Positivity only along output survivors would not prove (23).

## Exact smooth cutoff loss

Choose a bounded self-adjoint section operator \(\Theta\), with a fixed smooth symbol in the rescaled variables, so that its principal value is zero on the retained plateau and \(\pi/2\) outside the selected patch. Set by exact operator functional calculus

$$
E=\cos\Theta,\qquad F=\sin\Theta,
\qquad E^2+F^2=I.
\tag{24}
$$

Both are contractions. They preserve the actual sector. The cutoff can include normal, occupied, crossing-velocity, and branch restrictions; these are distinct possible losses.

The logarithmic commutator estimate is

$$
\|[A_\Sigma,E]\|+\|[A_\Sigma,F]\|
\le C(\sqrt\theta/L+\theta)
=o(L^{-1}).
\tag{25}
$$

For the position logarithm, its Lipschitz constant in rescaled variables is \(O(\theta^{-1/2}/L)\). The kernel of a fixed smooth semiclassical cutoff gives a commutator norm bounded by \(C\theta\) times that Lipschitz constant, by the kernel moment estimate and Schur's test. The momentum logarithm is treated after Fourier transform. Duhamel's formula for functions of \(\Theta\) transfers the estimate from \([A_\Sigma,\Theta]\) to (25). This proves the needed estimate without treating a principal-symbol partition as an exact operator partition.

Define the exact partition error

$$
\mathcal K=EA_\Sigma E+FA_\Sigma F-A_\Sigma,
\qquad \delta_h=\|\mathcal K\|=o(L^{-1}).
\tag{26}
$$

Use first the exact unitary representative \(U\) in the compact first-order model and put \(M=EUE\). This auxiliary model agrees with the actual microlocal return to the prescribed remainder order; it is not a global self-adjoint realization of \(P_{\min}\). Its norm defect is

$$
D:=I-M^*M
=F^2+EU^*F^2UE\ge0.
\tag{27}
$$

The two terms are exactly initial discard and output discard. Direct expansion gives

$$
\begin{aligned}
M^*A_\Sigma M-A_\Sigma
={}&E(U^*A_\Sigma U-A_\Sigma)E\\
&-FA_\Sigma F-EU^*FA_\Sigma FUE\\
&+\mathcal K+EU^*\mathcal KUE.
\end{aligned}
\tag{28}
$$

Using (23) yields the requested one-step estimate

$$
\boxed{
M^*A_\Sigma M-A_\Sigma
\ge
\gamma I-(B+\gamma)(I-M^*M)
-(\rho_h+2\delta_h)I.
}
\tag{29}
$$

Thus compression enters linearly through the lost flux norm. An arbitrary sharp projection without control of its commutator with \(A_\Sigma\) would leave cross terms of square-root-loss size; (24)–(28) avoid that error.

For the actual approximately unitary \(R\), retain its \(O(\theta^N)\) isometry defect in (27)–(29). If desired, the compressed operator can be divided by \(1+O(\theta^N)\) to be a contraction; the added error is \(o(L^{-1})\). For a product of several smooth cutoffs and propagators, the total defect is the sum of their propagated squared losses, with the same corresponding partition errors.

## Exact loss label

Equation (29) is a statement on the retained common-section return map. Its defect includes every cutoff actually used:

* Exit from the full-normal section tube.
* Exit from the occupied cutoff.
* Exit from the selected first-return branch.
* Exit from the window \(cr\le-p_v\le Cr\).
* Any additional chart cutoff which is not identically one on the retained propagation.

A separate estimate can remove one of these contributions. It cannot be renamed as another loss without that estimate. This note does not establish the optional uniform occupied commutator bound needed to remove occupied loss over repeated returns.

There is also an explicit difference between a compressed iteration and the section traces of an arbitrary domain vector. If \(b_1=Ub_0+g\), and \(a_j=Eb_j\), then

$$
a_1-Ma_0
=EUF^2b_0+Eg.
\tag{30}
$$

The first term is discarded input feeding the retained output; the second contains the physical residual and the flow-cutoff sources from (18). Neither is silently dropped.

The result of this block is the actual one-return weighted Green balance (21), the source control (19), and the linear loss estimate (29), with one compatible bounded \(A_\Sigma\). The passage to repeated-return contraction can telescope this same observable. Matching the resulting defect to a global exterior equation remains a separate task.
