# Equivariant fiber heat selection

A uniform ordinary heat trace for each fast fiber cannot, by itself, be extracted from a quantum trace with a shared gauge constraint. This remains false when the fast representation is fixed, its vacuum is a fixed neutral vector, its gap is uniformly positive, and its family is smooth and connected to a constant family through the same properties. Different slow charge sectors can select different low fast excitations at different slow positions.

The missing estimate has a precise local formulation. The representation multiplicity bound controls the norm of an integrated positive operator-valued slow heat density. Extraction of an arbitrary position-dependent scalar fast heat bound instead requires the integral of that density's norm. A common trace-class operator dominating all fast heat operators is a second sufficient condition and uses only the existing multiplicity bound.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs are [auxiliary charge heat induction](auxiliary-charge-heat-induction.md) and [physical normal quadratic heat](physical-normal-quadratic-heat.md). The counterexamples and criteria below are new deductions, not counterexamples to the BFSS Hamiltonian itself. They identify a transfer hypothesis that cannot be omitted.

## A finite counterexample

Fix inverse temperature \(\beta=1\) and a gap \(g>0\). Let \(K=U(1)\). The slow Hilbert space has orthonormal vectors \(s_0,\ldots,s_M\) of charges \(0,\ldots,M\), with \(H_s=0\). Every nonzero slow representation multiplicity is one, so

\[
z_{s,\pi}(1)\le1= A_s(1)\dim V_\pi.
\tag{1}
\]

The fixed fast space has a neutral vector \(f_0\) and vectors \(f_j\) of charges \(-j\), \(1\le j\le M\). Put \(L=g+2\log M\), for \(M\ge2\). At slow position \(s_j\), let the diagonal fast operator \(B(j)\) have energies

\[
B(j)f_0=0,
\qquad
B(j)f_k=
\begin{cases}
g f_k,&k=j\ne0,\\
L f_k,&\text{otherwise}.
\end{cases}
\tag{2}
\]

Every \(B(j)\) has the same unique neutral vacuum, gap at least \(g\), and commutes with the same fixed fast representation. Its ordinary heat trace obeys

\[
\operatorname{Tr}_{\rm fast}e^{-B(j)}
\le1+e^{-g}+Me^{-L}
\le1+2e^{-g}.
\tag{3}
\]

The joint Hamiltonian is \(H=\bigoplus_j B(j)\). Its invariant space is spanned by \(s_0\otimes f_0\) and \(s_j\otimes f_j\), \(1\le j\le M\). Consequently

\[
\boxed{
\operatorname{Tr}_{\rm inv}e^{-H}=1+Me^{-g}.
}
\tag{4}
\]

No universal constant times the product of (1) and (3) bounds (4). The failure does not require the ground representation to change. It comes entirely from the charged excitation above that ground state. The linear interpolation from the constant family with all charged energies \(L\) to (2) preserves the neutral vacuum, the gap, and (3).

## A smooth kinetic realization

The same failure occurs for a smooth family over a connected base with an ordinary retained kinetic term. Let \(X_M\) be the circle of length \(4M\), partitioned into cells of length \(4\), with centers \(x_j\), \(1\le j\le M\). Choose a fixed smooth function \(\chi\), with values in \([0,1]\), equal to one on \([-1,1]\), and supported in \((-3/2,3/2)\). Its translates \(\chi_j\) have disjoint supports. Define

\[
W_M=2\log M,
\qquad V_j(x)=W_M(1-\chi_j(x)),
\qquad h_j=-\partial_x^2+V_j(x).
\tag{5}
\]

Take

\[
\mathscr H_s=L^2(X_M)\otimes\mathbb C^M,
\qquad H_s=\bigoplus_{j=1}^M h_j,
\tag{6}
\]

where the \(j\)-th internal vector has charge \(j\), and \(K\) acts trivially on \(X_M\). All \(h_j\) are translates and have the same heat trace \(z_M\). Neumann bracketing at the endpoints of the cell around \(x_j\) gives

\[
z_M\le Z_N(1;4)+e^{-W_M}Z_N(1;4M-4),
\tag{7}
\]

where \(Z_N(1;\ell)\) is the heat trace of \(-\partial_x^2\) on a Neumann interval of length \(\ell\). Since

\[
Z_N(1;\ell)=1+\sum_{n\ge1}e^{-\pi^2n^2/\ell^2}
\le1+\frac{\ell}{2\sqrt\pi},
\tag{8}
\]

(7) is bounded by a constant \(A_*\) independent of \(M\). Thus all normalized slow multiplicities obey the uniform bound \(A_*\).

Use the same fixed fast representation \(f_0,f_1,\ldots,f_M\) as above, and set

\[
B(x)f_0=0,
\qquad B(x)f_j=(g+V_j(x))f_j.
\tag{9}
\]

At every \(x\), at most one charged energy can be below \(g+W_M\). Hence

\[
\sup_x\operatorname{Tr}_{\rm fast}e^{-B(x)}
\le1+e^{-g}+Me^{-(g+W_M)}
\le1+2e^{-g}.
\tag{10}
\]

The vacuum is the constant vector \(f_0\), so its derivative and Berry connection vanish. The family is smooth, and the interpolation \(g+W_M(1-t\chi_j)\), \(0\le t\le1\), retains the uniform gap and heat bound.

On the actual joint invariant space, the operator \(H_s\otimes I+B(x)\) is

\[
\bigoplus_{j=1}^M\bigl(-\partial_x^2+2V_j(x)+g\bigr).
\tag{11}
\]

Restrict each summand to the Dirichlet interval \(I_j=(x_j-1,x_j+1)\), where \(V_j=0\). The min–max principle gives

\[
\boxed{
\operatorname{Tr}_{\rm inv}e^{-(H_s\otimes I+B)}
\ge M e^{-g}Z_D(1;2),
\qquad Z_D(1;2)=\sum_{n\ge1}e^{-\pi^2n^2/4}>0.
}
\tag{12}
\]

The right side grows linearly in \(M\), while both proposed input bounds remain uniform. A connected base, a smooth potential, a genuine slow kinetic energy, and a fixed neutral fast vacuum therefore do not repair the implication. No moving basis occurs in this example.

## Local equivariant heat criterion

Here is a sufficient criterion that retains the gauge constraint and the slow kinetic energy. Work first with a finite-dimensional fast space \(\mathscr V\), a slow space \(L^2(X;E)\), and an invariant slow operator \(H_s\). The compact group may act geometrically on \(X\) and on the slow bundle \(E\). Let \(P_K\) be the joint invariant projection and put \(T=H_s\otimes I\). Assume the operators and kernels below have their usual self-adjoint, semibounded heat-kernel realizations. Let \(B\) be multiplication by an equivariant fast operator field \(B(x)\), so that \(B\) preserves the joint invariant space.

Define the local positive fast operator

\[
Q_{\beta,\mathscr V}(x)
=\operatorname{tr}_{E_x}
\left[(P_K e^{-\beta T})(x,x)\right].
\tag{13}
\]

It is positive because \(P_K\) commutes with \(T\) and

\[
P_K e^{-\beta T}
=e^{-\beta T/2}P_K e^{-\beta T/2}\succeq0.
\]

The same definition can be phrased as a positive operator-valued measure using localization by characteristic functions, without first assuming a pointwise kernel. For a geometric group action, (13) involves slow heat kernels between points on the same group orbit; replacing it by an unconstrained scalar diagonal is an additional estimate.

Golden–Thompson on the invariant subspace gives

\[
\begin{aligned}
\operatorname{Tr}_{\rm inv}e^{-\beta(T+B)}
&\le\operatorname{Tr}\bigl(P_K e^{-\beta T}e^{-\beta B}\bigr)\\
&=\int_X\operatorname{Tr}_{\mathscr V}
\left[Q_{\beta,\mathscr V}(x)e^{-\beta B(x)}\right]dx\\
&\le\left(\sup_x\operatorname{Tr}_{\mathscr V}e^{-\beta B(x)}\right)
\int_X\|Q_{\beta,\mathscr V}(x)\|\,dx.
\end{aligned}
\tag{14}
\]

The trace inequality is the usual partition-function inequality originating in [Golden, *Lower Bounds for the Helmholtz Function* (1965)](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127); the new content here is the retained projection and local operator density. In an infinite-dimensional realization, (14) requires an applicable form-sum Golden–Thompson theorem and a finite right side, or a justified form-core approximation as specified below.

By the multiplicity calculation in the auxiliary induction note,

\[
\int_X Q_{\beta,\mathscr V}(x)\,dx
=\mathcal T_{s,\mathscr V}(\beta)
\preceq A_s(\beta)I.
\tag{15}
\]

Thus the existing induction controls \(\|\int Q\|\). The extra local statement needed by (14) is

\[
\boxed{
\int_X\|Q_{\beta,\mathscr V}(x)\|\,dx
\le C_s(\beta)A_s(\beta).
}
\tag{16}
\]

Under (16), the desired extraction holds with the additional factor \(C_s\). The distinction between (15) and (16) is substantive even though every integrand is positive: positive operators supported in different fast representation directions need not contribute to the same largest eigenvalue after integration.

The constant \(\int\|Q(x)\|dx\) is optimal for the scalar-fiber step in (14). In fact,

\[
\sup_{\substack{F(x)\succeq0\\ \operatorname{Tr}F(x)\le1}}
\int_X\operatorname{Tr}[Q(x)F(x)]dx
=\int_X\|Q(x)\|dx.
\tag{17}
\]

The upper bound is trace duality. For the lower bound, choose measurable unit vectors approaching the maximal Rayleigh quotient and take their rank-one projections. A countable dense family of unit vectors supplies a measurable choice. When \(Q\) is equivariant and the base measure is invariant, averaging these fields over the group preserves both the objective and the trace constraint. Formula (17) establishes sharpness of this extraction step; it does not assert necessity of (16) for the exact coupled heat trace, because Golden–Thompson itself can be strict.

## A common thermal envelope

There is a second sufficient condition which uses (15) directly. Suppose a single positive, trace-class, \(K\)-invariant operator \(D_\beta\) on the fixed fast space satisfies

\[
\boxed{
e^{-\beta B(x)}\preceq D_\beta
\quad\text{for every }x.
}
\tag{18}
\]

Positivity of \(Q\), followed by (15), gives

\[
\boxed{
\operatorname{Tr}_{\rm inv}e^{-\beta(T+B)}
\le A_s(\beta)\operatorname{Tr}_{\mathscr V}D_\beta.
}
\tag{19}
\]

Invariance of \(D_\beta\) can be arranged by group averaging whenever (18) holds for an equivariant family on an invariant base. The trace is unchanged by that average. A scalar bound on \(\operatorname{Tr}e^{-\beta B(x)}\) supplies no such envelope with comparable trace. In the finite example, every envelope has diagonal matrix element at least \(e^{-g}\) on every \(f_j\), and therefore trace at least \(Me^{-g}\).

For a chosen positive reference oscillator number operator \(\mathcal N\), one way to prove (18) would be a weighted heat estimate

\[
\left\|e^{t\mathcal N/2}e^{-\beta B(x)}e^{t\mathcal N/2}\right\|
\le C,
\tag{20}
\]

which yields \(D_\beta=C e^{-t\mathcal N}\). Such an estimate is stronger than a scalar fiber trace bound and must be proved in one common fast trivialization. It does not require differentiation of the fast diagonalizing unitary. In an oscillator family with uniformly comparable covariances, (20) is a concrete Gaussian estimate to investigate; a bound only on the instantaneous gap does not imply it.

## A fixed energy comparison

An alternative sufficient condition is a comparison at the level of quadratic forms. If \(R\succeq0\) is a fixed \(K\)-invariant fast operator with finite heat trace and, on the actual joint invariant space,

\[
H_{\rm chart}\succeq H_s'\otimes I+I\otimes R-E,
\tag{21}
\]

then min–max and the multiplicity estimate for \(H_s'\) give

\[
\boxed{
\operatorname{Tr}_{\rm inv}e^{-\beta H_{\rm chart}}
\le e^{\beta E}A_s'(\beta)\operatorname{Tr}e^{-\beta R}.
}
\tag{22}
\]

For a product kinetic operator, the pointwise form bound \(B(x)\succeq R\) is sufficient for (21). The justification is the form comparison of the total Hamiltonians, not an asserted operator inequality \(e^{-\beta B(x)}\preceq e^{-\beta R}\): the exponential is not operator monotone. Conditions (18) and (21) should therefore be kept distinct.

## Moving frame cost

An equivariant position-dependent unitary can put the fast potential into a convenient fixed representation, but it also transforms the kinetic energy. For \(T_s=\kappa\nabla^*\nabla\), multiplication by \(U(x)\) gives

\[
U^*T_sU=\kappa(\nabla+\mathcal A)^*(\nabla+\mathcal A),
\qquad \mathcal A_a=U^*\partial_aU.
\tag{23}
\]

For \(0<\varepsilon<1\), Cauchy–Schwarz gives the form bound

\[
\kappa\|(\nabla+\mathcal A)\psi\|^2
\ge(1-\varepsilon)\kappa\|\nabla\psi\|^2
-\kappa(\varepsilon^{-1}-1)
\langle\psi,W_{\mathcal A}\psi\rangle,
\qquad W_{\mathcal A}=\sum_a\mathcal A_a^*\mathcal A_a.
\tag{24}
\]

The corresponding contraction by the base metric replaces the sum in a curved chart. For example, if \(U^*BU\succeq R\) and

\[
\kappa(\varepsilon^{-1}-1)W_{\mathcal A}
\preceq\eta R+w(x)I,
\qquad 0\le\eta<1,
\tag{25}
\]

then (21) holds with fast energy \((1-\eta)R\) and slow operator \((1-\varepsilon)T_s+V_s-w\), assuming \(H_s=T_s+V_s\) and the stated common-domain conditions. Its multiplicity heat bound must be established for this altered slow operator. When the connection acts unboundedly on Fock space, (25) is a real additional estimate; control of the vacuum derivative alone does not establish it on all charged excitations.

## Infinite fast space

The counterexamples are finite-dimensional in the fast variable, so their conclusion needs no limiting argument. The sufficient criteria extend to an infinite fast space when their forms and traces are well defined. One explicit route is an increasing sequence of finite-rank \(K\)-invariant fast projections \(\Pi_n\), whose joint restricted form domains have union a form core for the total operator.

The projections need not commute with \(B(x)\). For its form compression \(B_n(x)\), scalar spectral Jensen applied to eigenvectors of \(B_n(x)\) gives

\[
\operatorname{Tr}_{\Pi_n\mathscr V}e^{-\beta B_n(x)}
\le\operatorname{Tr}_{\mathscr V}
\bigl[\Pi_n e^{-\beta B(x)}\Pi_n\bigr].
\tag{26}
\]

Thus a scalar fiber bound survives compression. For the local criterion, \(Q_n=\Pi_nQ\Pi_n\) has the same pointwise scalar bound. Form-core convergence and heat-trace lower semicontinuity then pass the finite-dimensional conclusion to the full space. Strong convergence \(\Pi_n\to I\) alone is insufficient to justify this step; the form-core requirement is part of this route. A common envelope can instead be used directly with a form-sum Golden–Thompson theorem when its right side is finite.

## Consequence for the BFSS step

The physical normal quadratic calculation supplies a scalar full-charge fiber bound, with its vacuum-energy debt controlled by the slow internal potential. Auxiliary charge induction supplies (15). These two established statements cannot alone be combined into the desired joint heat bound. A neutral normal vacuum and a gap-preserving deformation do not supply the missing implication, as (5)–(12) demonstrate.

Three concrete sufficient targets remain: prove the local estimate (16), construct a common thermal envelope (18) with trace of the required rank scale, or prove a full form comparison (21), including the moving-frame cost if a moving frame is used. The counterexample rules out a general extraction lemma based only on scalar fiber heat and integrated representation multiplicities. It leaves the actual BFSS structure available to establish one of these stronger statements.
