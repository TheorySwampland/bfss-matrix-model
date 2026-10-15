# SU(3) opening penalty commutator

Date: 2026-10-16. Batch: 051. Status: an operator module for the physical opening penalty. It identifies the shifted channel limit, proves the bounded and Dini penalty current using the original parent filter, and gives a finite rank method for removing an auxiliary reference atom without assuming regularity of its eigenvectors. The full reference Mourre estimate still uses the separate actual energy insertion and shifted product positivity. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The inputs are [homogeneous extraction](su3-homogeneous-extraction.md), [current domain](su3-low-current-domain.md), [localized child intertwiner](su3-local-child-intertwiner.md), and the bounded child correction in [nonthreshold continuous resolvent](su3-nonthreshold-continuous-resolvent.md).

## Operator

Let $H=H_3=Q^2$, $h=H_2$, and let $\pi_\tau$ be the complete child eigenspace projection at a fixed $\tau>0$. It is finite rank, its vectors are Schwartz, and it commutes with the child charges. Let $L_a$ be the original cut extraction, $I_a=L_a^*$, and set

$$
V=\gamma\sum_{a\text{ proper}}I_a\pi_\tau L_a,
\qquad H_\gamma=H+V,
\qquad \gamma>0.
\tag{1}
$$

All slow, inner radial, and compact fast cutoffs remain in $L_a$ and $I_a$. In particular an internal projection is followed by the original physical output cutoff. The sum is finite, so $V$ is bounded, positive and self-adjoint. Thus

$$
D(H_\gamma)=D(H),\qquad H_\gamma\ge H\ge0.
\tag{2}
$$

This is an exact physical Hamiltonian. It is not assigned a supersymmetry algebra.

Choose the child generator $a_*$ from the nonthreshold construction with the entire level $\tau$ included in its finite point projection. Then

$$
a_*\pi_\tau=\pi_\tau a_*=0.
\tag{3}
$$

Let $C$ denote the assembled raw current with this child generator, including its child ground correction. Parent ground compression is unnecessary here and is omitted. Choose the original parent filter $F(H)$ broadly enough for the reference window, and put

$$
A=\overline{F(H)CF(H)}.
\tag{4}
$$

The existing domain construction before its optional parent ground compression gives self-adjointness, $D(\rho)\subset D(A)$, and $A\rho^{-1}\in\mathcal B$, where $\rho=\langle X\rangle$. The same raw spectral calculation gives

$$
[F(H),C]\in\mathcal B,
\qquad CF(H)\rho^{-1}\in\mathcal B.
\tag{5}
$$

Adding the bounded child correction does not affect the first assertion in (5). Its physical cut lift preserves every fixed physical polynomial weight: both physical endpoints have radius comparable to the same unchanged outer radius.

## Channel limit

In a fixed proper channel the model penalty is $\gamma\pi_\tau$ and the model Hamiltonian is

$$
K_{a,\gamma}=h+T_y+\gamma\pi_\tau.
\tag{6}
$$

Here is why the actual sum in (1) has this limit. First truncate the child eigenspace at $\beta=\langle B\rangle\le L$. At outer radii $r\ge cL$, the proper cutoff is on its plateau and incompatible proper extractions vanish on the incoming cut section. The same-channel fast section is normalized. Hence, on this truncated input, the penalty has exactly the single-channel value in (6), apart from a fixed inner radial region. A frame partition of the same channel gives the same value by its squared partition identity.

On the remaining region $\beta\gtrsim r$, every fixed weighted and differentiated norm of $\pi_\tau$ is $O(r^{-N})$ for any prescribed $N$. This pays the proper-to-regular transition, all incompatible channel intersections, and the defect of the self-channel cutoff. Adjoining the calculation treats an eigenspace projection on the input rather than the output. Consequently, after a fixed physical energy factor and with the original cutoffs retained,

$$
L_aV-\gamma\pi_\tau L_a
\tag{7}
$$

has an arbitrarily high inverse-power exterior bound. Regular channels have the same statement with zero model penalty. Fixed energy factors are needed when a derivative of a retained coefficient occurs. No assertion that a spectral factor preserves a cone is used.

The penalty therefore moves the threshold $\tau$ to $\tau+\gamma$ in the actual asymptotic model. It need not be a projection on the full physical Hilbert space. Gram normalization is unnecessary for (6).

## Filter commutator

The filter terms in the current require more than compact commutation in the Calkin algebra. The useful estimate is an ordinary spatially weighted operator estimate, not a full charge graph estimate.

Write $S_a^2=K_a$ and

$$
\mathcal F_a=S_aL_a-L_aQ.
\tag{8}
$$

Since $[S_a,\pi_\tau]=0$, the weak commutator of a single summand has the exact form

$$
[Q,I_a\pi_\tau L_a]
=I_a\pi_\tau\mathcal F_a-\mathcal F_a^*\pi_\tau L_a.
\tag{9}
$$

The bulk estimate in the homogeneous extraction note is

$$
r_a^{3/2}\mathcal F_a^{\rm bulk}:D(Q)\longrightarrow\mathcal H_a
\quad\text{bounded}.
\tag{10}
$$

The leading angular term is only $O(r^{-1})$ before projection. Its projection by $\pi_\tau$ gains arbitrarily many powers: on its support $\beta\asymp r$, and adjunction puts the derivative of the angular cutoff onto a fixed Schwartz child column. Thus (10) also controls (9), as a two-sided decaying charge form, after this projection. Fixed inner radial terms are compactly supported.

The known section and cutoff kernels preserve the outer coordinate, and both physical radii on their support are comparable to $r$. Applying the charge resolvent on both sides of (9), followed by the almost analytic formula for $q\mapsto F(q^2)$, gives, for every $0<\epsilon<1/2$,

$$
\rho^{1+\epsilon}[F(H),V],\qquad
[F(H),V]\rho^{1+\epsilon}\in\mathcal B.
\tag{11}
$$

One may obtain (11) by a dyadic form truncation. A term on an annulus $r\asymp R$ has $O(R^{-3/2})$ norm from $D(Q)$ to its dual. The two charge resolvents map this form to a bounded operator. Moving an endpoint outside an enlarged annulus is estimated by the spatial charge resolvent calculus; its losses are polynomial in the imaginary spectral parameter and are paid by increasing the almost analytic order. Summing the annuli with the smaller weight $R^{1+\epsilon}$ gives (11). This argument also retains polynomial first and higher fixed spatial moment bounds for the truncated kernels.

Local compactness follows directly. A compact physical cutoff followed by $F(H)$ is compact by local ellipticity. In the term with $V$ first, the original two cone cutoffs constrain both physical endpoints to a fixed enlarged ball. Thus (11) implies

$$
\rho[F(H),V],\qquad [F(H),V]\rho\in\mathcal K.
\tag{12}
$$

The estimate with an extra charge on the output is not claimed. Indeed the outgoing off-diagonal block in homogeneous extraction obeys

$$
\|B_af\|\le C\bigl(R^{-3/2}\|S_af\|+R^{-1}\|f\|\bigr).
\tag{13}
$$

A charge on the outgoing fast complement can remove the half-power gain supplied by the resolvent. Replacing (11) by a charge graph assertion would therefore require a separate argument.

## Penalty current

First consider $F(H)[C,V]F(H)$. In the interior of a proper tube its exact model is

$$
[a_*+a_y,\gamma\pi_\tau]=0.
\tag{14}
$$

Every remaining term contains either a cutoff defect acting on a Schwartz child column, a differentiated such column, or an incompatible-channel intersection. The argument for (7), with one additional current derivative, gives arbitrarily fast exterior decay after fixed spectral localization. Nonlocal bounded child output remains cut back into its physical tube. In particular,

$$
F(H)[C,V]F(H)\in\mathcal K.
\tag{15}
$$

Now put $E=[F(H),V]$. On the weighted core,

$$
[A,V]=F[C,V]F+FCE+ECF.
\tag{16}
$$

The apparent graph loss in the second term is avoided by moving the filter first:

$$
FCE=CFE+[F,C]E
=(CF\rho^{-1})(\rho E)+[F,C]E.
\tag{17}
$$

Equations (5) and (12) make (17) bounded and compact. The third term in (16) is its adjoint up to the commutator sign. Thus

$$
\boxed{\quad i[V,A]\in\mathcal K.\quad}
\tag{18}
$$

The cut kernel of $V$ preserves $D(\rho)$. Since this is an $A$ core, the bounded weak commutator calculation proves $V\in C^1(A)$. Together with the established $H\in C^1(A)$ and bounded $i[H,A]$, it follows that

$$
H_\gamma\in C^1(A),\qquad
i[H_\gamma,A]=i[H,A]+i[V,A]\in\mathcal B.
\tag{19}
$$

The compact current in (18) has Dini regularity as well. Apply the actual dyadic kernel truncation before the charge functional calculus and before the products in (17). Its approximation error is $O(R^{-\epsilon})$ by (11). The kernels on the truncated slots have finite differential order and polynomial coefficient bounds. The same weighted raw estimate with one extra annular weight gives

$$
CF(H):D(\rho^2)\longrightarrow D(\rho).
\tag{20}
$$

It follows that the resulting bounded approximants $B_R$ to $B_V=i[V,A]$ satisfy, for some $M<\infty$,

$$
\|B_V-B_R\|\le CR^{-\epsilon},\qquad
\|\rho B_R\|+\|\rho B_R^*\|\le CR^M.
\tag{21}
$$

For the adjoint products one keeps both endpoint moments of the truncated kernel and uses $\rho^{-1}CF(H)\in\mathcal B$, which follows by adjunction from (5) and the bounded $[F,C]$. The bounded commutator factor in (17) retains the same polynomial moment estimate from its explicit raw spectral formula; boundedness alone would not justify that step.

Since $A\rho^{-1}$ is bounded, optimizing $R$ in (21) gives a positive Hölder exponent for the $A$ orbit of $B_V$. Hence

$$
\int_0^1\|e^{itA}B_Ve^{-itA}-B_V\|\,\frac{dt}{t}<\infty.
\tag{22}
$$

This module supplies the added penalty current. The localized current of $H_\gamma$ still requires the actual comparison between its spectral factors and (6). Bare essential commutation of $H$ and $V$ does not replace that comparison or provide its Dini approximation bounds.

## Auxiliary atom

Suppose the shifted product comparison and the actual spectral insertion have given, on a neighborhood $U$ of $\tau$,

$$
\eta(H_\gamma)i[H_\gamma,A]\eta(H_\gamma)
\ge c\eta(H_\gamma)^2+K,
\quad c>0,\quad K\in\mathcal K,
\tag{23}
$$

together with the local Dini current condition. These hypotheses do not automatically put an auxiliary $H_\gamma$ eigenvector in $D(A)$. The charge-orbit proof for $H$ cannot simply be reused: $Q^2=H_\gamma-V$, and physical charges do not commute with $H_\gamma$.

There is a finite rank alternative. By the compact Mourre estimate the space

$$
\mathcal E=\ker(H_\gamma-\tau)
\tag{24}
$$

is finite dimensional. If it is zero, no correction is needed. Otherwise choose finitely many vectors $\phi_j\in D(A^2)\cap D(\rho)$ whose overlaps separate $\mathcal E$, and put

$$
W=\sum_{j=1}^n|\phi_j\rangle\langle\phi_j|,
\qquad H_{\gamma,t}=H_\gamma+tW.
\tag{25}
$$

They can be chosen with spectral support strictly inside the original Dini plateau. To see this, start with compact smooth physical probes $u_j$ separating $\mathcal E$, take $\eta_0=1$ near $\tau$ supported inside that plateau, and set $\phi_j=\eta_0(H_\gamma)u_j$.

The domain assertions follow from spatial calculus, without an eigenvector decay theorem. The kernels in (1) have bounded $\operatorname{ad}_\rho^jV$ for $j\le2$: their outer coordinate is unchanged, and the child and fast factors have the required fixed moments. Since $0\le H\le H_\gamma$, the form resolvent bounds for $Q(H_\gamma-z)^{-1}$ and the identity

$$
[\rho,H_\gamma]=[\rho,Q]Q+Q[\rho,Q]+[\rho,V]
\tag{26}
$$

give preservation of $D(\rho^2)$ by $\eta_0(H_\gamma)$. Thus $\phi_j\in D(\rho^2)$. The extra annular weight in (20), with the bounded child corrections retained, gives $A:D(\rho^2)\to D(\rho)$. Hence $\phi_j\in D(A^2)$. Consequently $W\in C^2(A)$, and its first current is finite rank and norm Lipschitz under $A$.

Only finitely many parameters in (25) can leave an atom at the specified energy. Indeed, for distinct real $s,t$ and eigenvectors

$$
H_{\gamma,t}\psi_t=\tau\psi_t,
\qquad H_{\gamma,s}\psi_s=\tau\psi_s,
\tag{27}
$$

self-adjointness gives

$$
(t-s)\langle W^{1/2}\psi_s,W^{1/2}\psi_t\rangle=0.
\tag{28}
$$

Each vector $W^{1/2}\psi_t$ is nonzero. Otherwise $\psi_t$ would belong to $\mathcal E\cap\ker W$, which is zero by the separating choice. Distinct bad parameters therefore give mutually orthogonal nonzero vectors in $\operatorname{Ran}W$. Thus

$$
\boxed{\quad
\#\{t\in\mathbb R:\tau\in\sigma_{\rm p}(H_{\gamma,t})\}
\le\operatorname{rank}W.
\quad}
\tag{29}
$$

In particular one of any $\operatorname{rank}W+1$ distinct positive choices is free of an atom at $\tau$. This is an existence statement for a reference parameter; it does not supply a numerical spectral test for which candidate succeeds.

The local Dini passage also remains inside its established plateau. The range of $W$ lies in a fixed compact spectral subspace of $H_\gamma$, which reduces both $H_\gamma$ and $H_{\gamma,t}$. Outside that subspace the operators agree. For a target cutoff $f$ sufficiently close to $\tau$, choose the original plateau cutoff $\eta=1$ on both spectral supports. Then

$$
\eta(H_\gamma)f(H_{\gamma,t})=f(H_{\gamma,t}).
\tag{30}
$$

Since $f(H_{\gamma,t})\in C^1(A)$, equation (30), the original localized Dini current, and $W\in C^2(A)$ give the required localized Dini current for $H_{\gamma,t}$. Compact Mourre passes to this finite rank perturbation by the resolvent identity and functional calculus modulo compact operators.

For a parameter allowed by (29), shrinking (23) about $\tau$ absorbs the compact remainder: the shrinking spectral projections tend strongly to the zero projection because the atom is absent. The strict local Dini theorem then gives the full reference LAP near $\tau$. The physical weight conversion uses the unchanged $A\rho^{-1}$ bound. No auxiliary eigenprojection is compressed through $A$, and no auxiliary eigenvector moment is assumed. The finite rank $tW$ must be retained among the finite source coordinates when the original Hamiltonian is reconstructed.

## Boundary

The construction does not prove that the original physical Hamiltonian has no eigenvalue at $\tau$. It also does not make an arbitrary reference resolvent invertible before its possible atom has been addressed. The conclusions concern the exact positive opening penalty, its compact Dini current, and an optional finite rank adjustment of the reference. Uniform constants in growing child windows and a threshold conclusion for the original Hamiltonian require additional arguments.
