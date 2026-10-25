# Binary ground fast-graph comparison

Date: 2026-10-25. Batch: 102. The [entry](../ENTRY.md) was reread fully. The completed fifth-order normal form extends to actual ground-supported annular bounded-carrier data after an explicit proper child cutoff and a bounded normalized fast-graph construction. The full continuous-child part of the residual is retained.

Let $G$ be the finite SU(2) ground projection, including the complete neutral center Clifford spectator, and let
$$
\mathcal M=\frac14\left(|\nabla U|^2+\nabla U\cdot\nabla V_F\right),\qquad
m=\sqrt{\frac32}|C|,\qquad T_C=\frac12|p_C|^2.
\tag{1}
$$
For $R\to\infty$, the construction below gives an isometric physical preparation $\mathcal W_R$ on ground coefficients and a bounded reconstruction $\mathcal A_R$ on full child coefficients. On each fixed annular bounded-carrier profile,
$$
\boxed{
H_{\rm phys}\mathcal W_R f_R
-\mathcal W_R T_C f_R
-\mathcal A_R m^{-5}\mathcal M G N_R f_R
=o(R^{-\gamma})
\quad\text{for every }\gamma<\frac{91}{16}.
}
\tag{2}
$$
Here $N_R$ is a finite ground Gram normalization, specified below. There is no ground projection after $\mathcal M$. In particular (2) has error $o(R^{-5})$. The displayed exponent is a sufficient rate from the proved source bounds, not an asserted optimal physical asymptotic rate.

## Input and cutoff

Use profiles
$$
f_R(C)=e^{ik\cdot C}R^{-9/2}F(C/R),\qquad
|k|\le P,\qquad
F\in C_c^\infty(\mathcal A;\operatorname{Ran}G),
\tag{3}
$$
where $\mathcal A$ is a fixed center annulus. Constants are uniform on bounded sets of a fixed finite collection of profile seminorms. The ground vector may vary coherently across the annulus. The child and center Clifford carrier is never reduced to a selected component.

Choose the two scales
$$
\boxed{
K=R^{7/8},\qquad \Lambda=R^{29/16}.
}
\tag{4}
$$
The proper child cutoff is $\chi_K(B)=\chi(|B|/K)$, with $\chi=1$ below one and zero above two. It is a cutoff in all twenty-seven physical child coordinates. Choose a real radial momentum cutoff $\vartheta(p_B/\Lambda)$ equal to one on a fixed inner ball, and put
$$
T_R=\chi_{2K}\,\vartheta(p_B/\Lambda)\,\chi_K .
\tag{5}
$$
The outer cutoff equals one on the support of the inner one. Fixed larger nested plateaus will be used in the graph construction. Every cutoff preserves physical Gauss equivariance. The momentum cutoff is an auxiliary bounded-graph device; its actual commutator source is estimated below.

The [proper radial cutoff theorem](su2-ground-radial-cutoff.md) gives
$$
\begin{aligned}
\|(1-\chi_K)G\|&=o(K^{-a}),&&a<9/2,\\
\|[H_2,\chi_K]G\|&=o(K^{-\beta}),&&\beta<13/2,\\
\|(1-\chi_K)\mathcal M G\|&=o(K^{-s}),&&s<3/2.
\end{aligned}
\tag{6}
$$
The last line uses the established full-output force domain. The first two lines are different estimates. The first line is not an $o(R^{-5})$ replacement of a vector.

For any prescribed fixed polynomial differential source $D$, the [new derivative envelope](binary-ground-derivative-envelope.md) gives arbitrarily small momentum-cap tails:
$$
\|D(T_R-\chi_K)G\|=O(R^{-L}),\qquad
\|D(T_R-\chi_K)\mathcal M G\|=O(R^{-L})
\tag{7}
$$
for every prescribed $L$, using sufficiently many of the available finite derivative bounds. The constants may depend on $D,L$.

To see the scale explicitly, for a derivative order $n\ge4$ the tame estimate is
$$
\|\partial^n(\chi_KG)\|
\le C_{\epsilon,n}(1+K^{2n-17/2+\epsilon}).
$$
A high-momentum tail gains $\Lambda^{-n}$, and
$$
\frac{K^2}{\Lambda}=R^{-1/16}.
\tag{8}
$$
Additional fixed derivatives and polynomial coefficients only add fixed powers before this arbitrary gain. Derivatives of $\mathcal M$ have finite polynomial degree, so the same argument applies to its complete output. The outer multiplication cutoff in (5) contributes ordinary fixed-order product-rule terms.

The Hamiltonian cap source is also included in (7). The kinetic energy commutes with $\vartheta(p_B/\Lambda)$. For the quartic $U$, the Weyl commutator expansion terminates after four derivatives; for the linear $V_F$ it terminates after one. Every term has a differentiated momentum cutoff, hence lies in its high-frequency transition, and has a polynomial coefficient. Equations (7)--(8) control all these terms. Therefore
$$
\boxed{
H_2T_RG=[H_2,\chi_K]G+O(R^{-L})
}
\tag{9}
$$
in full $L^2$, for every fixed $L$. This equation includes the outer cutoff in (5), whose extra action is on the same negligible momentum-cap tail.

## Retained source estimate

The [new physical retained-remainder ledger](binary-ground-retained-remainder.md) replaces the unspecified Schwartz seminorm in the preceding normal form by actual source weights. Its conclusion on $T_RG$ is
$$
\boxed{
\|\mathcal E_{\rm ret}T_RG\|
\le C_{\epsilon,P}
\left[
R^{-6}+R^{-7}\left(1+K^{3/2+\epsilon}\right)
\right].
}
\tag{10}
$$
The required center derivatives are taken on (3). Adding the cap in (5) changes the same finite source expressions only by (7).

Several structural facts are essential to (10). The complete quadratic vacuum tail after degree six is bounded by $Cm^{-7}\rho^4U$, rather than by a generic eighth-degree polynomial. Its value and first derivative vanish on every commuting rank-one tuple; its uniform analytic Hessian and the distance to that locus give this force factor. The actual ordinary derivative estimates then give $\|\rho^4U\chi_KG\|=O(K^{3/2+\epsilon})$.

The diagonal quadratic-momentum tail is bounded using $\rho^4\partial_B^2G$ with the same cutoff loss. The order-six mixed term needs only $\rho^3\partial_BG$. Regular static coefficients have child degree at most $n-2$ at inverse-mass order $n$. The exceptional highest-degree common-$U$ static words retain at least two undifferentiated forces; their envelope is $m^{-n}\rho^{n-5}|F|^2$, and the proved force weights control it. Scalar odd-momentum terms vanish in the actual canonical frame. The remaining finite higher differential words are bounded by the derivative table and the cone grading recorded in the linked ledger.

This source argument treats the exact quadratic band as a function of $B/m$. It does not infer an order-six coefficient, assign Schwartz decay to $G$, or use only a formal degree bound for the scalar static tail.

## Bounded fast graph

Here is an actual normalization and source realization of the finite graph used in (10). Its purpose is to avoid exponentiating or inverting an unspecified unbounded formal Gram.

Work inside a fixed small true-normal binary cone. Because $K/m\to0$, the supports in (5) and their fixed enlargements lie in that cone for large $R$. Keep the quadratic fast band and its Kato section $I_q$ exact in $B/m$. Its complementary positive inverse has gap $cm$ and uniform differentiated finite oscillator-source bounds. The exact chart density, normal connection, off-block Gauss action and neutral right action remain in every source.

At each finite step the correction is obtained from the positive fast inverse applied to the off-diagonal residual. The common scalar child potential and common slow kinetic symbol cancel from its leading denominator. The actual first graph seeds have the scales
$$
\begin{array}{c|c}
\text{source}&\text{graph size}\\ \hline
\text{quadratic derivative}&m^{-2}p_B\\
\text{off-diagonal slow metric}&m^{-4}p_B^2\\
\text{Yukawa}&m^{-3/2}\\
\text{gauge square, quartic and density}&m^{-3}.
\end{array}
\tag{11}
$$
Center momenta are bounded and give smaller or equal bounds. Fixed fast creation and annihilation words have bounded norms on the finite source enlargement at each step.

Insert nested smooth spatial plateaus of scale $K$ and momentum plateaus of scale $\Lambda$. The elementary gains controlling the actual recursion are
$$
\begin{aligned}
K/m&=O(R^{-1/8}),&
\Lambda/m^2&=O(R^{-3/16}),\\
\Lambda/(Km)&=O(R^{-1/16}),&
K^3/(m\Lambda)&=O(R^{-3/16}).
\end{aligned}
\tag{12}
$$
The third ratio is the common-kinetic commutator, including derivatives of a spatial plateau. The fourth is the common-$U$ commutator: $[U,p_B]$ replaces one momentum by $\nabla U=O(K^3)$ before the fast inverse is applied. Further derivatives improve these ratios. Common neutral Yukawa multiplication costs at most $K/m$, and its differentiated commutators are smaller. The scalar and matrix product rules therefore give a common small parameter $q_R=C R^{-1/16}$ for the finite recursive correction. This explicitly includes the force cost; cancellation of the common scalar potential is used before taking a bound.

Each recursive kernel is properly supported and carries larger plateaus than the source to its right. A fixed finite construction uses a fixed finite number of plateaus between the inner and outer enlarged supports. Integration by parts in the smooth momentum kernel bounds every discarded off-plateau tail to an arbitrarily prescribed power of $(K\Lambda)^{-1}$. Momentum commutators with the physical polynomial potential are retained as above. Thus cutoffs introduced to bound the graph produce actual controlled sources rather than being silently commuted through an inverse.

For definiteness take the recursive depth and subsequent Gram expansion depth to be $256$, increasing a fixed finite source enlargement and the number of product-rule derivatives accordingly. The resulting off-diagonal graph $X_R$, with $I_q^*X_R=0$, is a bounded operator between the retained and complementary coefficient spaces. Its operator norm tends to zero. All finite phase-supported Hamiltonian source norms have the crude bound $C_N R^4$: $\Lambda^2<R^4$, $K^4<R^4$, and each fixed fast oscillator level costs $C_Nm$. The finite product remainder is consequently bounded by
$$
C_N R^4 q_R^{256}=O(R^{-12}).
\tag{13}
$$
The constant $C_N$ is fixed once the finite depth is chosen. The equality of powers in (13) concerns $R$; a fixed factor $C^{256}$ is included in $C_N$.

Define the exact positive-Gram column
$$
\boxed{
J_R=(I_q+X_R)(I+X_R^*X_R)^{-1/2}.
}
\tag{14}
$$
The square root is now an ordinary bounded functional calculus, with a convergent binomial expansion for large $R$. Thus $J_R^*J_R=I$ exactly on the coefficient chart. Applying the finite Gram expansion and its exact remainder to the same nested phase-supported sources gives the bound (13), with room to spare. Outside those supports $X_R$ is zero; the nontrivial Gram part has smooth compact base kernels, so the finite profile inputs and their physical outputs lie in the actual Hamiltonian domain.

The finite chart Taylor remainder and fast normal collars are restored after the construction. The chart functions are uniformly analytic on the fixed small cone, and the normal cut Gaussian has all required finite moments with exponentially small outer collar. Increasing the finite Taylor order makes their source contribution $O(R^{-8})$. Together with the proper-support and momentum tails this yields an actual graph intertwining error $O(R^{-8})$ on the source family used here. It uses no child resolvent, no child spectral gap and no finite-dimensional projection of the continuous output.

## Normal-form map and source order

Use the exact cutoff-unitary coefficient transformation $\mathcal U_R$ from the [completed fifth-order normal form](binary-fifth-order-normal-form.md), with its spatial plateaus outside those in (5). Its generators are the scalar joint coordinate generator and the symmetric first-order cubic/fermion generators specified there. Their cutoffs have complete flows or symmetric matrix evolution.

The weighted derivative table controls their finite action and commutator remainder on $T_RG$. The potentially largest cubic coordinate square has coefficient $\rho^6\partial_B^2$ and hence norm $O(K^{7/2+\epsilon})$ on ground input; its prefactor is $R^{-10}$. This is smaller than (10) for (4). The joint coordinate commutator starts at $R^{-6}$ and requires at most the finite source weights in that ledger. The compact generators preserve the physical subspace, and their finite evolution stays inside the larger source plateaus. All cutoff and frame effects are therefore included in (10) and the $O(R^{-8})$ source allowance.

Set
$$
\mathcal A_R=J_R\mathcal U_R^*T_R,\qquad
N_R=(G T_R^*T_RG)^{-1/2}\big|_{\operatorname{Ran}G},
\qquad
\mathcal W_R=\mathcal A_R G N_R.
\tag{15}
$$
The inverse in $N_R$ is only the finite positive ground Gram. It exists for large $R$. Since the other factors in (15) are isometries or unitaries before $T_R$, $\mathcal W_R$ is an exact isometry from ground coefficients on the stated chart to the physical Hilbert space.

The state loss in (6) gives the stronger squared Gram estimate
$$
G T_R^*T_RG=G+o(K^{-a}),\qquad
N_R=I+o(K^{-a}),
\qquad a<9.
\tag{16}
$$
The negligible momentum-cap terms do not change this range. At (4) the normalization cost can therefore be taken with every exponent below $63/8$. It is harmless for (2), but it is not a replacement of the weaker vector-tail estimate.

Apply the actual graph identity, then the coefficient normal form, then the ground equation with the literal cutoff:
$$
\begin{aligned}
H_{\rm phys}\mathcal W_R f_R
={}&\mathcal W_R T_C f_R
+\mathcal A_R m^{-5}\mathcal M G N_Rf_R
+\mathfrak e_R(f_R),\\
\|\mathfrak e_R(f_R)\|
\le{}&
C_{\epsilon,P}
\left[R^{-6}+R^{-7}(1+K^{3/2+\epsilon})\right]p(F)\\
&+o(K^{-\beta})p_1(F)+O(R^{-8})p_2(F),
\qquad \beta<13/2.
\end{aligned}
\tag{17}
$$
The same cutoff map is used on both copies of $T_C$, and $N_R$ acts only on the child ground factor. Thus no $T_C$ times a discarded ground-vector tail is estimated in (17). The actual child cutoff source is (9). The commutator of $T_R$ with $\mathcal M$ is a momentum-cap source covered by (7), because the proper spatial cutoff commutes with that multiplier.

The third term in the first line of (17) is the reconstruction of the entire $\mathcal M G$ output. It includes $(1-G)\mathcal M G$. The factor $T_R$ in that reconstruction is the same actual spatial/momentum localization used in the physical map; it is not a spectral projection onto the ground space. If its discarded coefficient tail is measured separately, (6) gives the additional bound $m^{-5}o(K^{-s})$, $s<3/2$.

Substitution of (4) in (17) gives
$$
R^{-7}K^{3/2}=R^{-91/16},\qquad
K^{-13/2}=R^{-91/16}.
\tag{18}
$$
Strictly admissible weights on both sides yield (2) for every $\gamma<91/16$. The small $\epsilon$ in the derivative bound and the nonincluded radial endpoint are why no endpoint rate is asserted.

## Physical ground expectation

Let $\|F\|=1$ in (3), and let $\delta_0=659/8-19\sqrt{13}>0$ be the established [complete ground compression bound](binary-ground-cubic-ward.md). The actual prepared vector $\Psi_R=\mathcal W_R f_R$ is normalized. Pairing (17) with this same vector and using (15) gives
$$
\langle\Psi_R,H_{\rm phys}\Psi_R\rangle
-\langle f_R,T_Cf_R\rangle
=\langle N_Rf_R,\,
G T_R^*T_R\,m^{-5}\mathcal M G N_Rf_R\rangle
+o(R^{-5}).
\tag{19}
$$
The output pairing is legitimate because $\mathcal M G\in L^2$ and the same bounded $T_R$ occurs on both sides. Replacing $G T_R^*T_R$ by $G$ in this pairing costs $m^{-5}o(K^{-a})$ for any $a<9/2$, by (6)--(7) and boundedness of the cap. The finite Gram correction in (16) is smaller. No tail is multiplied by the order-one center kinetic energy: that term was already canceled with the same map in (17).

Consequently
$$
\boxed{
\langle\Psi_R,H_{\rm phys}\Psi_R\rangle
-\langle f_R,T_Cf_R\rangle
\ge \delta_0 c_F R^{-5}+o(R^{-5}),
\qquad
c_F=\int_{\mathcal A}
\left(\sqrt{\frac32}|x|\right)^{-5}\|F(x)\|^2\,dx>0.
}
\tag{20}
$$
This identifies a strictly positive fifth-order coefficient in an actual normalized physical ground preparation. It is an expectation comparison, with the complete continuous-child source still present in (17); it gives neither a spectral eigenvalue nor a dynamical invariant ground branch.

## Scope

The theorem supplies normalized physical ground preparation and a full-output Hamiltonian source comparison beyond order five. It is a one-time annular comparison for bounded center carriers. The actual nonconstant $m^{-5}\mathcal M$ source remains, including its continuous-child component.

It does not approximate an uncut ground coefficient in vector norm by $o(R^{-5})$, prove that the ground space is invariant, supply $H_2^{-1}(1-G)\mathcal M G$, determine the actual order-six coefficient, or establish a long-window propagator estimate. The positive ground compression and separate threshold-response estimates concern distinct questions and are not used to discard any source in (17).

All ingredients are finite physical source constructions, proper cutoff identities and proved ground weights. No previous coefficient calculation was rerun. The new extension and normalized source theorem await independent review.
