# Binary response fast-graph comparison

Date: 2026-10-25. Batch: 105. The [entry](../ENTRY.md) was reread fully, together with the current next step. The actual regularized ground response has a finite weighted derivative envelope that permits the bounded physical fast graph to act on its order-five correction. With the scales below, the physical intertwining error contributed by that correction is \(O(R^{-125/16+\epsilon})\) for every \(\epsilon>0\). This is smaller than the existing ground preparation error. No ground Schwartz estimate is applied to the response.

The inputs are the [response force domain](binary-response-force-domain.md), the [ground derivative envelope](binary-ground-derivative-envelope.md), the actual source classification in the [retained remainder](binary-ground-retained-remainder.md), and the bounded construction in the [ground fast-graph comparison](binary-ground-fast-graph-comparison.md). The completed physical coefficients and preceding calculations are not repeated.

## Response and scale

Use the complete physical child Hamiltonian and source

\[
H=-\tfrac12\Delta_B+U+V_F,\qquad
G=\mathbf1_{\{0\}}(H),\quad P=1-G,
\qquad S=P\mathcal MG,
\qquad X_\kappa=(H+\kappa)^{-1}S.
\tag{RFG1}
\]

Every map has the full finite ground space as its input and the complete physical child space as its output, including the neutral center spectator. On a center annulus with \(m=\sqrt{3/2}|C|\asymp R\), put

\[
a(C)=m(C)^{-5},\qquad
\boxed{\kappa=R^{-1},\quad K=R^{7/8},\quad\Lambda=R^{29/16}.}
\tag{RFG2}
\]

These three cutoff parameters are fixed on the annulus; they are not functions of \(C\). Let \(\chi_L(B)=\chi(\rho/L)\), \(\rho=\langle B\rangle\), with \(\chi=1\) below one and zero above two, and define

\[
Y=Y_{\kappa,K}=P\chi_{K/4}X_\kappa,
\qquad
T_R=\chi_{2K}\vartheta(p_B/\Lambda)\chi_K.
\tag{RFG3}
\]

The response cutoff is strictly inside the reconstruction plateau. The fixed changes in radial cutoff convention and plateau constants do not change any power estimate. All cutoffs are invariant under physical color rotations. In particular, \(K\) need not equal \(\kappa^{-1}\); the choice in (RFG2) remains inside the binary cone.

## Actual response derivative

For every fixed derivative order \(j\), define

\[
\sigma_0=\tfrac32,\qquad \sigma_1=1,
\qquad \sigma_j=\tfrac92-2j\quad(j\ge2).
\tag{RFG4}
\]

The actual response satisfies, for every \(\epsilon>0\),

\[
\boxed{
\|\rho^{\sigma_j-\epsilon}\partial_B^\gamma X_\kappa\|
\le C_{j,\epsilon}\kappa^{-1},\qquad |\gamma|=j.
}
\tag{RFG5}
\]

In addition,

\[
\|\rho^{1/2-\epsilon}UX_\kappa\|
+\|\rho^{-3/2-\epsilon}|F|^2X_\kappa\|
\le C_\epsilon\kappa^{-1},\qquad F=\nabla U.
\tag{RFG6}
\]

The columns \(j=0,1,2\) follow from the proved response spatial, weighted IMS, and polynomial graph estimates. For the second column of derivatives, apply the ordinary weighted elliptic estimate to the controlled Laplacian; the lower weight commutators use the first derivative bound. The force comparison in (RFG6) is the actual inequality \(|F|^2\le8\rho^2U\).

Here is the continuation argument, including the differentiated inhomogeneous source. Write \(S=\mathcal MG-GA_0\), \(A_0=G\mathcal MG\). The multiplier \(\mathcal M\) has polynomial degree at most six. The accepted ground derivative table and the Leibniz rule give

\[
\begin{aligned}
\|\rho^{-7/2-\epsilon}\partial^2S\|&<\infty,\\
\|\rho^{5/2-2j-\epsilon}\partial^jS\|&<\infty,
&&j\ge4.
\end{aligned}
\tag{RFG7}
\]

For the first line, the three worst weights are those of \(\mathcal M\partial^2G\), \((\partial\mathcal M)\partial G\), and \((\partial^2\mathcal M)G\): their thresholds are respectively \(-7/2,-1,1/2\). For \(j\ge4\), the undifferentiated multiplier times the highest ground derivative gives \(17/2-2j-6=5/2-2j\); every other Leibniz term is better. The finite ground subtraction has stronger weights. These are actual source bounds, independent of \(\kappa\).

The response equation and its iterated Laplacian are

\[
\Delta X_\kappa=2(U+V_F+\kappa)X_\kappa-2S,
\]

\[
\begin{split}
\Delta^2X_\kappa={}&4(U+V_F+\kappa)^2X_\kappa
-4(U+V_F+\kappa)S\\
&+4(F+\nabla V_F)\cdot\nabla X_\kappa
+2(\Delta U)X_\kappa-2\Delta S.
\end{split}
\tag{RFG8}
\]

Every term in the second line of (RFG8), and both terms in its first line, have weight \(-7/2-\epsilon\) and norm \(O(\kappa^{-1})\). In particular, \(U^2X_\kappa\) uses the first bound in (RFG6) and \(U\le C\rho^4\); \(US\) uses the known source weight below \(3/2\). This proves the fourth derivative column by weighted elliptic regularity. Weighted interpolation between the second and fourth columns gives the third column.

For each subsequent even order, differentiate the first equation in (RFG8) and use the same elliptic estimate. Adding two derivatives loses four spatial weights through \(U=O(\rho^4)\). A differentiated potential term improves that count, since \(\partial^rU=O(\rho^{4-r})\), while \(V_F\) is linear. The required source derivative is covered by (RFG7). The intervening odd orders follow by interpolation. Local smoothness, bounded weight truncations and the controlled lower derivatives justify each step; no global smooth-vector domain for \(X_\kappa\) is assumed. This proves (RFG5) at every prescribed finite order.

## Literal child cutoff

The derivative and multiplier estimates imply, for fixed \(d\ge0\), \(j\ge0\),

\[
\|\rho^d\partial^\gamma(\chi_{K/4}X_\kappa)\|
\le C_{d,j,\epsilon}\kappa^{-1}
\left(1+K^{(d-\sigma_j+\epsilon)_+}\right).
\tag{RFG9}
\]

Every derivative of the cutoff has its literal annular factor \(K^{-1}\) and is bounded by a lower derivative column; those terms are smaller than the displayed envelope. No cutoff commutator is replaced by this derivative estimate alone.

The projection in (RFG3) can be written explicitly as

\[
Y=\chi_{K/4}X_\kappa-Gc_{\kappa,K},\qquad
c_{\kappa,K}=G\chi_{K/4}X_\kappa
\quad\text{on }\operatorname{Ran}G.
\tag{RFG10}
\]

Since \(GX_\kappa=0\), the ground spatial weights below \(9/2\) and the response weights below \(3/2\) even give

\[
\|c_{\kappa,K}\|\le C_\epsilon\kappa^{-1}K^{-6+\epsilon}.
\tag{RFG11}
\]

Indeed pair the two factors in \(G(1-\chi_{K/4})X_\kappa\) with complementary spatial weights whose sum is any number below six. The weaker bound \(C\kappa^{-1}\) suffices below. The subtracted ground vector has strictly better derivative weights than (RFG5), so (RFG9), with an additional fixed reconstruction cutoff when required, holds for \(Y\) as well. The multiplier bounds (RFG6) likewise persist.

The original response equation retains its own inner child-cutoff source. Separately, the reconstruction cutoff in \(T_R\) differentiates only the second term of (RFG10): the first term is supported where \(\chi_K=1\). Consequently the accepted proper ground cutoff estimate gives, apart from momentum-cap sources treated next,

\[
\|[H,T_R]Y\|
\le C_\epsilon\kappa^{-1}K^{-13/2+\epsilon}
+\text{momentum-cap source}.
\tag{RFG12}
\]

This deliberately uses the weaker bound on \(c_{\kappa,K}\). The actual inner response commutator \([H,\chi_{K/4}]X_\kappa\) is already part of \(HY\) and must not be added a second time in (RFG12).

## Momentum-cap source

For \(n\ge2\), (RFG9) gives

\[
\|\partial^n(\chi_{K/4}X_\kappa)\|
\le C_{n,\epsilon}\kappa^{-1}
\left(1+K^{2n-9/2+\epsilon}\right),
\qquad \frac{K^2}{\Lambda}=R^{-1/16}.
\tag{RFG13}
\]

Thus every fixed polynomial differential source applied to a high-momentum tail gains an arbitrarily prescribed inverse power of \(R\), after taking sufficiently many of these finite derivatives. Additional fixed spatial weights and derivatives cost fixed powers only. The same conclusion applies to the subtracted ground term, to \(S\), and to fixed polynomial differential operators applied to \(Y\). No constants uniform in the derivative order are needed.

The literal Hamiltonian cap commutator is included. The kinetic term commutes with \(\vartheta(p_B/\Lambda)\). Its quartic-potential composition expansion terminates after four derivatives, and its linear Yukawa expansion after one; every commutator term has a derivative of the momentum cutoff, supported in the high-frequency transition. For \(\mathcal M\), the corresponding polynomial expansion terminates after six derivatives. Polynomial coefficients and lower ordering terms are covered by (RFG13). Outer spatial cutoffs and the fixed nested graph plateaus contribute either the already stated child commutator or a separated smooth-kernel tail, controlled by integration by parts. Hence, for any fixed requested \(L\), the cap contribution to (RFG12), and to \([\mathcal M,T_R]Y\), is \(O(R^{-L})\) at (RFG2).

This statement uses the response derivative envelope; the ground cap estimate is not being extended to \(Y\) by analogy.

## Retained response remainder

Apply the actual finite source classification of the retained-remainder note to the new table (RFG4). The order-six classes are bounded by

\[
\|\rho^4\chi_KY\|+
\|\rho^3\nabla(\chi_KY)\|+
\|\nabla^2(\chi_KY)\|+
\|\rho|F|^2\chi_KY\|
\le C_\epsilon\kappa^{-1}(1+K^{5/2+\epsilon}).
\tag{RFG14}
\]

For the force term use \(|F|^2\le8\rho^2U\) and (RFG6). The mixed center/child quadratic coefficient has only one child derivative; the vanishing cubic jet of the diagonal scalar quadratic block and the excluded scalar odd-momentum class are the accepted physical source facts.

The largest order-seven bounds are

\[
\begin{split}
&\|\rho^4U\chi_KY\|
+\|\rho^4\nabla^2(\chi_KY)\|
+\|\nabla^4(\chi_KY)\|\\
&\hspace{25mm}\le
C_\epsilon\kappa^{-1}(1+K^{7/2+\epsilon}).
\end{split}
\tag{RFG15}
\]

The first term uses the exact quadratic-vacuum tail \(O(m^{-7}\rho^4U)\), not a generic eighth-degree polynomial. A regular static word at inverse-mass order \(n\) has degree at most \(n-2\), and the exceptional static force family has envelope \(m^{-n}\rho^{n-5}|F|^2\). Both cost at most \(\kappa^{-1}K^{n-7/2+\epsilon}\) on the response. For child derivative order \(j\ge2\), the filtration \(d+2j\le n+1\) and (RFG4) give that same upper power. The linear classes are smaller by their actual source deficits. Every subsequent finite order is therefore bounded by the order-seven term times \((K/m)^{n-7}\).

The normal-form transformations also preserve this estimate. Their scalar coordinate and symmetric matrix first-order generators have coefficients and differentiated coefficients that are uniformly small on the enlarged \(K\)-plateaus. Finite weighted Sobolev energy estimates for their cutoff evolutions therefore preserve the response envelope, with fixed constants for each required derivative order. Their finite commutator remainders obey the same source classification. As a direct check on the largest cubic coordinate square, its contribution is bounded by

\[
R^{-10}\|\rho^6\nabla^2(\chi_KY)\|
\le C_\epsilon R^{-10}\kappa^{-1}(1+K^{11/2+\epsilon}),
\tag{RFG16}
\]

which is smaller than the order-six bound below because \(K/R\to0\). All generator cutoffs lie outside the response and reconstruction plateaus.

It follows that the complete retained coefficient remainder, after the same normal-form transformation as in the physical construction, satisfies

\[
\boxed{
\|\mathcal E_{\rm ret}T_R(aYu)\|
\le C_\epsilon\kappa^{-1}
\left[
R^{-11}(1+K^{5/2+\epsilon})
+R^{-12}(1+K^{7/2+\epsilon})
\right]\mathfrak c_{J_C}(u).
}
\tag{RFG17}
\]

The factor \(a\) and all of its center derivatives have been included here. The precise finite center norm is specified next.

## Finite center norm

The general center input is an annular vector \(u\in H_C^{J_C}\otimes\operatorname{Ran}G\), supported in \(R\mathcal A\). A useful special family is

\[
f_R(C)=e^{ik\cdot C}R^{-9/2}F(C/R),\qquad |k|\le P,
\qquad F\in C_c^\infty(\mathcal A;\operatorname{Ran}G).
\tag{RFG18}
\]

Fix once and for all the depth-256 graph, finite Gram expansion, finite chart Taylor order and finite normal-form commutator expansion of the bounded construction. Let \(\mathfrak D\) be their finite family of differential source words, including the words used to estimate their integral remainders, cutoff commutators, and final Hamiltonian source. Left-order their center derivatives. If a word has a term \(A_{\gamma\zeta}\partial_B^\gamma\partial_C^\zeta\), include \(|\zeta|\) in the following maximum:

\[
\boxed{
d_C=\max_{D\in\mathfrak D}\operatorname{ord}_C D,
\qquad J_C=d_C+32,
\qquad
\mathfrak c_{J_C}(u)
=\sum_{|\zeta|\le J_C}\|p_C^\zeta u\|_{L^2_C\otimes\operatorname{Ran}G}.
}
\]
\[
\mathfrak p_{J_C}(F)
=\sum_{|\zeta|\le J_C}
\|\partial_\xi^\zeta F\|_{L^2(\mathcal A;\operatorname{Ran}G)}.
\tag{RFG19}
\]

This defines the required center norm by the actual fixed finite construction; it does not hide a child Schwartz seminorm. The final Hamiltonian derivatives are already included in \(d_C\). The extra 32 derivatives allow the bounded center extension described in the [quantum ground column](binary-quantum-ground-column.md): internal center momentum plateaus at scale \(R^{1/2}\) have a tail gain \(R^{-16}\) beyond the entire finite source order. On the bounded phase support the crude Hamiltonian source cost is \(O(R^4)\), so those center tails and their differentiated collars are \(O(R^{-12})\mathfrak c_{J_C}(u)\). The explicit \(T_R\) cap in (RFG3) acts only in the child variable. The construction is fixed before \(R\to\infty\), and no uniformity in a growing graph depth is asserted.

For every \(|\zeta|\le J_C\), the bounded carrier and annular scaling bound \(\partial_C^\zeta f_R\) by \(C_{J_C,P}\mathfrak p_{J_C}(F)\). Moreover

\[
\sup_{C\in R\mathcal A}|\partial_C^\zeta a(C)|
\le C_\zeta R^{-5-|\zeta|}.
\tag{RFG20}
\]

Since \(Y\) is independent of \(C\), every center derivative in the response calculation acts only on these known coefficients and on \(u\). The left-ordered source family therefore proves (RFG17) with \(\mathfrak c_{J_C}(u)\) for arbitrary annular inputs; density extends the smooth-input argument to that Sobolev space. For (RFG18), \(\mathfrak c_{J_C}(f_R)\le C_{J_C,P}\mathfrak p_{J_C}(F)\). The same bound permits an \(R\)-dependent profile family with uniformly bounded \(\mathfrak p_{J_C}\), as required when a separate finite ground normalization is inserted.

## Bounded physical composition

Use the actual isometric fast column \(J_R\) and cutoff-unitary coefficient transformation \(\mathcal U_R\) from the bounded construction, and put

\[
\mathcal A_R=J_R\mathcal U_R^*T_R,\qquad
L_{\rm eff}=T_C+H+a\mathcal M.
\tag{RFG21}
\]

The response satisfies the same phase-support bounds as that construction. In particular the graph gains remain

\[
K/R=R^{-1/8},\quad \Lambda/R^2=R^{-3/16},\quad
\Lambda/(KR)=R^{-1/16},\quad K^3/(R\Lambda)=R^{-3/16}.
\tag{RFG22}
\]

The positive fast inverse, finite properly supported graph and exact bounded positive Gram can therefore be applied to this input. Their operator source estimate uses these phase caps; it does not require the response to be a ground vector. The new derivative estimate controls their discarded child cap tails, while the finite center norm controls the internal center extension just described. The fixed deep-graph, normal collar and chart Taylor allowance \(O(R^{-8})\), applied to the response of size at most \(C R^{-5}\kappa^{-1}\), contributes \(O(R^{-13}\kappa^{-1})\mathfrak c_{J_C}(u)\). The additional center tail cost is smaller.

Combining the graph identity with the retained normal form leaves precisely its retained error and the reconstruction commutator

\[
[L_{\rm eff},T_R](aYu)
=a[H,T_R]Yu+a^2[\mathcal M,T_R]Yu.
\tag{RFG23}
\]

Here \([T_C,T_R]=0\) because the cutoff scales are fixed on the annulus. Equations (RFG12)--(RFG17) give the actual physical response estimate

\[
\begin{split}
&\|H_{\rm phys}\mathcal A_R(aYu)
-\mathcal A_R L_{\rm eff}(aYu)\|\\
&\quad\le C_\epsilon\kappa^{-1}\mathfrak c_{J_C}(u)
\left[
R^{-11}(1+K^{5/2+\epsilon})
+R^{-12}(1+K^{7/2+\epsilon})
+R^{-5}K^{-13/2+\epsilon}+R^{-13}
\right]
+O(R^{-L})\mathfrak c_{J_C}(u).
\end{split}
\tag{RFG24}
\]

The last power \(L\) can be prescribed for the cap tails. The literal inner response cutoff is contained in \(HY\); the additional outer cutoff, all momentum commutators, normal-form action and bounded graph remainder appear in (RFG24).

Substitution of (RFG2) proves

\[
\boxed{
\|H_{\rm phys}\mathcal A_R(aYu)
-\mathcal A_R L_{\rm eff}(aYu)\|
\le C_\epsilon R^{-125/16+\epsilon}\mathfrak c_{J_C}(u).
}
\tag{RFG25}
\]

The endpoint without \(\epsilon\) is not claimed. Equivalently the error is \(o(R^{-\gamma})\) for every \(\gamma<125/16\), on bounded sets of the indicated finite center norm.

## Comparison scale and scope

Keeping \(K=R^{7/8}\) and choosing \(\kappa=R^{-1}\) independently makes the previously proved regularization and inner cutoff contributions to \(a(S-HY)\) have strict decay exponents approaching \(5+3/4\). The center derivative of \(a\), combined with the accepted threshold norm of \(Y\), has the same limiting exponent. These bounds leave room above the existing ground preparation exponent \(91/16\). The present note supplies the missing physical estimate on the response column; the ordered center identity and exact normalization of the combined ground/response column are separate.

This is a one-time full-output source theorem for the actual response. It proves no propagation of its high weighted derivative envelope, no invariant prepared window, and no positive parent eigenvalue. The precise strict-weight estimates and their bounded physical composition await independent review.
