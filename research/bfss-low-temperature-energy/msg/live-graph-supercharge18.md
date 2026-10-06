# Slow graph supercharge and Gauss defect

## Result

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), and [sparse graph task](live-graph-next-task18.md). The actual finite-color BFSS calculation gives three new conclusions.

* Projecting every color slot of the cubic supercharge to a fixed slow graph still gives an exact nonnegative Hamiltonian form on the complete fermion space. The traced sixteen-supercharge identity requires total antisymmetry of the color tensor, not Jacobi.
* Nonclosure is visible in the untraced supersymmetry relation, the algebra of the projected Gauss operators, and their covariance with the projected supercharge. All three defects have an explicit alternating four-color tensor. For full Cartan plus selected root pairs, this tensor vanishes exactly when the graph is a disjoint union of cliques.
* A deformation that restores the omitted slow-slow-to-fast output has exactly one half of the complete mixed Yukawa coefficient. Its discriminant gives a coherent comparison against the quartic leakage. The parent's stronger even/odd deformation of all three color slots has an exact all-variable positive square and the usual coefficient-one discriminant constant.

The calculation uses the normalization in [the operator audit](../work/operator-audit.md#positivity). It is a fixed-color, full-core statement. It does not identify the slow graph with a physical gauge subgroup, drop any physical Gauss constraint, or account for a moving diagonal frame or graph transitions.

An independent algebra branch checked the untraced four-form coefficient, the Gauss commutator sign, the supercharge covariance defect, and the half-mixed-Yukawa coefficient. Its further independent checks agreed. It also verified the mixed spinor identity and potential four-form coefficient using exact integer real symmetric \(16\times16\) gamma matrices; all residuals were zero. No canonical source, status, journal, or commit was modified.

## Fixed graph and cubic operator

Let \(\mathfrak g\) be the real traceless Hermitian color space, with

\[
\operatorname{Tr}(t^at^b)=\delta_{ab},\qquad
[t^a,t^b]=if^{abc}t^c,\qquad
\{\psi_\alpha^a,\psi_\beta^b\}=\delta^{ab}\delta_{\alpha\beta}.
\tag{1}
\]

Fix an undirected graph \(\mathcal G\) on the \(N\) eigenvalue labels. Let \(\mathfrak s\) contain the entire traceless Cartan space and both real root vectors for every selected edge:

\[
X_{ij}=\frac{E_{ij}+E_{ji}}{\sqrt2},\qquad
Y_{ij}=-\frac{i(E_{ij}-E_{ji})}{\sqrt2}.
\]

Let \(\mathfrak f=\mathfrak s^\perp\), with orthogonal projections \(P_s,P_f\). Denote slow color indices by \(a,b,c,d\) and fast ones by \(u,v\). Their real dimensions are

\[
d_s=N-1+2|E(\mathcal G)|,\qquad d_f=N^2-1-d_s.
\tag{2}
\]

The complete fermion space is retained, with its slow and fast graded factors of dimensions \(2^{8d_s}\) and \(2^{8d_f}\). At a fixed commuting background \(D=\operatorname{diag}(d_1,\ldots,d_N)\), the intended example selects the edges satisfying \(|d_i-d_j|\le R\). The algebra below holds for any fixed graph and does not differentiate this selection rule.

Use the Hermitian bracket

\[
\mathcal C(U,V)=-i[U,V].
\]

For \(B_I\in\mathfrak s\), define its two commutator outputs

\[
C^s_{IJ}=P_s\mathcal C(B_I,B_J),\qquad
C^f_{IJ}=P_f\mathcal C(B_I,B_J),\qquad I<J.
\tag{3}
\]

For example, the cubic multiplication part with slow output is exactly

\[
\begin{aligned}
W_{s,\alpha}
&=\sqrt N\sum_{I<J,a\in\mathfrak s,\beta}
(C^s_{IJ})^a\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a\\
&=-i\sqrt N\sum_{I<J,\beta}\Gamma^{IJ}_{\alpha\beta}
\operatorname{Tr}\!\left(P_s\psi_\beta[B_I,B_J]\right).
\end{aligned}
\tag{4}
\]

Writing the matrix trace as a root-indexed sum gives

\[
\operatorname{Tr}\!\left(P_s\psi_\beta[B_I,B_J]\right)
=\sum_{i,j,k}(P_s\psi_\beta)_{ki}
\left((B_I)_{ij}(B_J)_{jk}-(B_J)_{ij}(B_I)_{jk}\right).
\tag{5}
\]

Every input off-diagonal entry in (5) lies on a selected edge. Slow or fast output is determined by whether the pair \(ik\) is selected. The kinetic derivative is always defined in the real orthonormal basis (1), rather than by treating conjugate matrix entries as independent coordinates.

For an omitted edge \(ik\), the exact leakage entry is

\[
(C^f_{IJ})_{ik}
=-i\sum_{j\in\mathcal N(i)\cap\mathcal N(k)}
\left((B_I)_{ij}(B_J)_{jk}-(B_J)_{ij}(B_I)_{jk}\right).
\tag{6}
\]

Terms with \(j=i\) or \(j=k\) vanish because the \(ik\) input entry is zero. Thus the leakage is exactly supported on length-two selected paths entering an omitted edge. This statement keeps both root orientations and the full physical Hilbert–Schmidt normalization.

## Positive projected slow form

Restrict the ambient structure tensor to the three slow color slots:

\[
c^{abc}=f^{abc},\qquad a,b,c\in\mathfrak s.
\]

This tensor remains totally antisymmetric even though it need not satisfy Jacobi. Define

\[
\begin{aligned}
K_{s,\alpha}
&=\frac1{\sqrt N}\sum_{I,a\in\mathfrak s,\beta}
\Gamma^I_{\alpha\beta}\psi_\beta^a p_I^a,\\
Q_{s,\alpha}&=K_{s,\alpha}+W_{s,\alpha}.
\end{aligned}
\tag{7}
\]

All fast coordinates, when present, are spectators for this operator, and all fast fermions remain in the Hilbert space. On the joint compact smooth core,

\[
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}Q_{s,\alpha}^2
=H_s^{\rm proj}:=T_s+V_s+F_{sss}\ge0,
}
\tag{8}
\]

where

\[
T_s=\frac1{2N}\sum_{I,a\in\mathfrak s}(p_I^a)^2,\qquad
V_s=\frac N2\sum_{I<J}\|C^s_{IJ}\|_{\rm HS}^2,
\]
\[
F_{sss}
=\frac i2\sum_{I,a,b,c\in\mathfrak s,\beta,\gamma}
c^{abc}B_I^c\Gamma^I_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b.
\tag{9}
\]

The proof is the traced BFSS calculation with \(f\) replaced by the antisymmetric tensor \(c\). The kinetic square gives \(16T_s\); the potential square gives \(16V_s\); the mixed derivative gives \(16F_{sss}\). The first-order mixed coefficient vanishes by \(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\). The remaining derivative is

\[
\partial_{B_K^a}(C^s_{IJ})^b
=c^{bac}(\delta_{KI}B_J^c-\delta_{KJ}B_I^c),
\]

and \(\sum_I\Gamma^I\Gamma^{IJ}=8\Gamma^J\) supplies the physical Yukawa coefficient. None of these three steps uses Jacobi.

Equation (8) is a nonnegative form on every complete-Fock vector, including vectors entangled with fast fermions and other variables. It does not mean that every physical Yukawa term at \(B\) is contained in \(H_s^{\rm proj}\): the mixed slow-fast and fast-fast terms are displayed separately below.

## Exact untraced defect

Define the alternating four-color tensor

\[
\boxed{
\mathcal J^{abcd}
=\sum_{e\in\mathfrak s}
\left(c^{eab}c^{ecd}-c^{eac}c^{ebd}+c^{ead}c^{ebc}\right).
}
\tag{10}
\]

Total antisymmetry of \(c\) makes \(\mathcal J\) a four-form. Ambient Jacobi expresses it entirely through omitted output colors:

\[
\mathcal J^{abcd}
=-\sum_{u\in\mathfrak f}
\left(f^{uab}f^{ucd}-f^{uac}f^{ubd}+f^{uad}f^{ubc}\right).
\tag{11}
\]

The projected Gauss operators are

\[
G_s^a=c^{abc}\left(
\sum_I B_I^b p_I^c-\frac i2\sum_{\rho=1}^{16}
\psi_\rho^b\psi_\rho^c\right).
\tag{12}
\]

They are well-defined symmetric operators on the slow-coordinate core, but in general they are not generators of a Lie algebra with structure tensor \(c\). The exact untraced supercharge identity is

\[
\boxed{
\begin{aligned}
\{Q_{s,\alpha},Q_{s,\beta}\}
={}&2\delta_{\alpha\beta}H_s^{\rm proj}
+2\sum_{I,a}\Gamma^I_{\alpha\beta}B_I^aG_s^a\\
&-2N\sum_{I<J<K<L}
\Gamma^{IJKL}_{\alpha\beta}
\mathcal J^{abcd}B_I^aB_J^bB_K^cB_L^d .
\end{aligned}
}
\tag{13}
\]

Here \(\Gamma^{IJKL}\) is the antisymmetrized four-gamma product, equal to \(\Gamma^I\Gamma^J\Gamma^K\Gamma^L\) for distinct ordered indices. All repeated color indices in (10), (12), and (13) are slow.

The extra term is entirely bosonic. The kinetic part and the kinetic-potential mixed part have the usual forms; the latter is linear in \(c\), so its gamma identity requires only antisymmetry. The potential anticommutator has the exact expression

\[
\{W_{s,\alpha},W_{s,\beta}\}
=2\delta_{\alpha\beta}V_s
-\frac N4\sum_{I,J,K,L,a}
\Gamma^{IJKL}_{\alpha\beta}
(C^s_{IJ})^a(C^s_{KL})^a.
\tag{14}
\]

The scalar term follows from the equal spatial pairs. The rank-two gamma terms cancel between the two pair orders. The remaining four-gamma term is

\[
-\frac N{12}\sum_{I,J,K,L}
\Gamma^{IJKL}_{\alpha\beta}
\mathcal J^{abcd}B_I^aB_J^bB_K^cB_L^d,
\]

which is the last line of (13). In a Lie-closed color space Jacobi removes it. For a general graph it remains. Its spinor trace is zero, as is the trace of the Gauss term, consistently recovering (8) after summing the diagonal anticommutators.

## Gauss algebra and covariance

Put

\[
T^{cd}=\sum_I B_I^c p_I^d
-\frac i2\sum_{\rho=1}^{16}\psi_\rho^c\psi_\rho^d.
\]

The exact defect of the projected Gauss algebra is

\[
\boxed{
[G_s^a,G_s^b]-ic^{abe}G_s^e
=-i\mathcal J^{abcd}T^{cd}
=-i\mathcal J^{abcd}\sum_I B_I^c p_I^d
-\frac12\mathcal J^{abcd}\sum_\rho\psi_\rho^c\psi_\rho^d.
}
\tag{15}
\]

There is no scalar term. Both the coordinate and fermion parts realize ordinary infinitesimal orthogonal rotations of their color indices; their commutator differs from the projected adjoint bracket by the matrix \(-\mathcal J^{ab\cdot\cdot}\).

The projected Gauss operators also fail to commute with the supercharge:

\[
\boxed{
[G_s^a,Q_{s,\alpha}]
=-i\sqrt N\sum_{I<J,b,c,d,\beta}
\mathcal J^{abcd}B_I^cB_J^d
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^b.
}
\tag{16}
\]

Indeed

\[
[G_s^a,B_I^b]=ic^{abc}B_I^c,\qquad
[G_s^a,p_I^b]=ic^{abc}p_I^c,\qquad
[G_s^a,\psi_\beta^b]=ic^{abc}\psi_\beta^c.
\]

These skew rotations preserve the kinetic contraction, so \([G_s^a,K_{s,\alpha}]=0\). The three variations of the cubic coefficient give

\[
\sum_e\left(
c^{bed}c^{aec}+c^{bce}c^{aed}+c^{ecd}c^{aeb}\right)
=-\mathcal J^{abcd},
\]

which proves (16), including its sign.

Equations (15)–(16) prevent replacing the physical Gauss constraint by an independent slow-graph singlet constraint with structure constants \(c\). The nonnegative form (8) remains valid without such a replacement. Its positivity does not make the projected Gauss system close or make its common kernel invariant under every \(Q_{s,\alpha}\).

## Actual three-vertex witness

Suppose \(12\) and \(23\) are selected but \(13\) is omitted. Take the normalized real root vectors

\[
A=X_{12},\quad B=Y_{12},\quad C=X_{23},\quad D=Y_{23}.
\]

Their Hermitian brackets obey

\[
\mathcal C(A,B)=\operatorname{diag}(1,-1,0)=D_{12},\qquad
\mathcal C(C,D)=\operatorname{diag}(0,1,-1)=D_{23}.
\]

Both outputs are retained because the full Cartan is slow. Every bracket between one \(12\) root vector and one \(23\) root vector lies in the omitted \(13\) root plane. Hence

\[
\boxed{
\mathcal J(A,B,C,D)=\operatorname{Tr}(D_{12}D_{23})=-1.
}
\tag{17}
\]

At \(B_1=A,B_2=B,B_3=C,B_4=D\), the supersymmetry defect in (13) is \(+2N\Gamma^{1234}\). Multiplying these four fields by small amplitudes scales the defect by their product; it does not make the identity vanish. One may add a commuting Cartan background in a fifth spatial direction whose three positions satisfy \(|d_1-d_2|,|d_2-d_3|\le R<|d_1-d_3|\). Thus the witness occurs for an actual distance-selected slow graph near a commuting BFSS background.

A graph that is not a union of cliques contains an induced length-two path, so (17) always supplies a nonzero Jacobi tensor. Conversely a union of cliques gives a block-diagonal Lie subalgebra, including its relative Cartan directions. Therefore

\[
\boxed{
\mathcal J=0
\quad\Longleftrightarrow\quad
\mathcal G\text{ is a disjoint union of cliques}
\quad\Longleftrightarrow\quad
[\mathfrak s,\mathfrak s]\subset\mathfrak s.
}
\tag{18}
\]

This is an obstruction specific to the actual matrix-root structure, not a generic example from an unrelated projected algebra.

## Restoring the leaked output

Define the fast-output cubic column

\[
W_{f,\alpha}(B)
=\sqrt N\sum_{I<J,u\in\mathfrak f,\beta}
(C^f_{IJ})^u\Gamma^{IJ}_{\alpha\beta}\psi_\beta^u,
\]

and the nonnegative leakage quartic

\[
V_{\rm leak}(B)
=\frac N2\sum_{I<J}\|C^f_{IJ}\|_{\rm HS}^2.
\tag{19}
\]

The complete physical mixed Yukawa term at the slow background is

\[
F_{\rm mix}(B)
=i\sum_{I,a\in\mathfrak s,u\in\mathfrak f,c\in\mathfrak s,\beta,\gamma}
f^{auc}B_I^c\Gamma^I_{\beta\gamma}\psi_\beta^a\psi_\gamma^u.
\tag{20}
\]

The factor \(i\), rather than \(i/2\), includes both mixed color orientations of the physical quadratic fermion operator. For real \(\lambda\), put

\[
Q_{s,\alpha}(\lambda)=K_{s,\alpha}+W_{s,\alpha}+\lambda W_{f,\alpha}.
\]

The exact all-state identity is

\[
\boxed{
\frac1{16}\sum_\alpha Q_{s,\alpha}(\lambda)^2
=H_s^{\rm proj}+\frac\lambda2F_{\rm mix}
+\lambda^2V_{\rm leak}\ge0.
}
\tag{21}
\]

The one-half coefficient is essential. The disjoint output Clifford colors give \(\{W_{s,\alpha},W_{f,\alpha}\}=0\) for each \(\alpha\), while the traced kinetic-leakage derivative is

\[
\sum_\alpha\{K_{s,\alpha},W_{f,\alpha}\}
=-8i\sum_{a,u,c,I,\beta,\gamma}
f^{uac}B_I^c\Gamma^I_{\beta\gamma}\psi_\beta^a\psi_\gamma^u
=8F_{\rm mix}.
\]

The leakage potential square is \(16V_{\rm leak}\). These give (21) directly.

The discriminant of (21), on every joint core vector \(\Psi\), yields

\[
\boxed{
|\langle\Psi,F_{\rm mix}\Psi\rangle|
\le4\sqrt{
q_{H_s^{\rm proj}}[\Psi]\,
\langle\Psi,V_{\rm leak}\Psi\rangle}.
}
\tag{22}
\]

Consequently, for every \(\varepsilon>0\),

\[
\boxed{
\pm F_{\rm mix}\le\varepsilon H_s^{\rm proj}
+\frac4\varepsilon V_{\rm leak}.
}
\]
\[
\boxed{
H_s^{\rm proj}+V_{\rm leak}+F_{\rm mix}
\ge(1-\varepsilon)H_s^{\rm proj}
-\left(\frac4\varepsilon-1\right)V_{\rm leak}.
}
\tag{23}
\]

The omitted part of the physical fermion operator at \(B\) is

\[
F_{fff}(B)
=\frac i2\sum_{I,u,v\in\mathfrak f,c\in\mathfrak s,\beta,\gamma}
f^{uvc}B_I^c\Gamma^I_{\beta\gamma}\psi_\beta^u\psi_\gamma^v.
\]

Here the label means fast-fast fermions; the coordinate is slow. Precisely,

\[
T_s+V(B)+F(B)
=H_s^{\rm proj}+V_{\rm leak}+F_{\rm mix}+F_{fff}(B).
\tag{24}
\]

Thus (23) has not silently discarded this fast fermion operator. It must remain for any later complete fast comparison. All fermion factors have remained present throughout.

## Full-variable even and odd deformation

The parent proposed a stronger deformation that retains every coordinate already in its nonnegative reference form. Lacia checked its tensor parity and normalization independently.

Let \(\sigma_a=+1\) on \(\mathfrak s\) and \(-1\) on \(\mathfrak f\), and split the full ambient tensor by the parity of all three color slots:

\[
f_{\rm even}^{abc}
=\frac{1+\sigma_a\sigma_b\sigma_c}{2}f^{abc},
\qquad
f_{\rm odd}^{abc}
=\frac{1-\sigma_a\sigma_b\sigma_c}{2}f^{abc}.
\tag{25}
\]

Both tensors are totally antisymmetric. In particular, “even” means zero or two fast indices, not merely a projection on the output color.

Write the full coordinates as \(X_I=B_I+Y_I\), and define the Hermitian commutator channels

\[
C_{BB,IJ}=-i[B_I,B_J],\qquad
C_{YY,IJ}=-i[Y_I,Y_J],\qquad
C_{BY,IJ}=-i([B_I,Y_J]+[Y_I,B_J]).
\]

The exact even and odd cubic coefficient outputs are

\[
\boxed{
C_{{\rm even},IJ}
=P_s(C_{BB,IJ}+C_{YY,IJ})+P_fC_{BY,IJ},
}
\]
\[
\boxed{
C_{{\rm odd},IJ}
=P_sC_{BY,IJ}+P_f(C_{BB,IJ}+C_{YY,IJ}).
}
\tag{26}
\]

These sum to the full physical commutator. Define \(W_{\rm even},W_{\rm odd}\) from these coefficients with the same \(\sqrt N\Gamma^{IJ}\psi\) convention as (4), now keeping every color, and use the complete kinetic supercharge \(K_{\rm full}\). Put

\[
Q_\alpha^{(\lambda)}
=K_{{\rm full},\alpha}
+W_{{\rm even},\alpha}
+\lambda W_{{\rm odd},\alpha}.
\tag{27}
\]

Let

\[
V_{\rm even}=\frac N2\sum_{I<J}\|C_{{\rm even},IJ}\|_{\rm HS}^2,
\qquad
V_{\rm odd}=\frac N2\sum_{I<J}\|C_{{\rm odd},IJ}\|_{\rm HS}^2,
\]
\[
R_V=N\sum_{I<J}
\langle C_{{\rm even},IJ},C_{{\rm odd},IJ}\rangle_{\rm HS}.
\tag{28}
\]

Use \(F_{\rm even}\) and \(F_{\rm odd}\) for the physical quadratic fermion expression with its entire tensor replaced by the respective tensors in (25). Then

\[
H_{\rm even}=T_{\rm full}+V_{\rm even}+F_{\rm even},
\qquad R=R_V+F_{\rm odd}.
\]

The traced square is exactly

\[
\boxed{
\frac1{16}\sum_\alpha(Q_\alpha^{(\lambda)})^2
=H_{\rm even}+\lambda R+\lambda^2V_{\rm odd}\ge0.
}
\tag{29}
\]

Here the full kinetic derivative differentiates every color slot, so the odd Yukawa coefficient is one, in contrast with the half coefficient in (21). At \(\lambda=1\), this is the complete physical BFSS Hamiltonian:

\[
H_N=H_{\rm even}+R+V_{\rm odd}.
\tag{30}
\]

For every joint compact-core state,

\[
|\langle R\rangle|
\le2\sqrt{q_{H_{\rm even}}\langle V_{\rm odd}\rangle}.
\]

Therefore, for \(0<\varepsilon<1\), the exact full-variable comparison is

\[
\boxed{
H_N\ge(1-\varepsilon)H_{\rm even}
-\frac{1-\varepsilon}{\varepsilon}V_{\rm odd}.
}
\tag{31}
\]

The regulator keeps its original coefficient:

\[
H_{N,m}
\ge(1-\varepsilon)H_{\rm even}
+\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2
-\frac{1-\varepsilon}{\varepsilon}V_{\rm odd}.
\tag{32}
\]

No root coordinate, kinetic direction, fermion factor, or physical gauge restriction was removed in deriving (29)–(32). However, \(H_{\rm even}\) is a new graph-dependent positive form, not a sum of canonical child BFSS operators or a product of slow and fast Hamiltonians. Its Jacobi tensor need not vanish. In fact the ambient Jacobi identity and the parity splitting imply \(\mathcal J(f_{\rm even})=-\mathcal J(f_{\rm odd})\), while the mixed Jacobi polarization vanishes. Its projected Gauss covariance consequently remains a separate issue.

## Form domain and physical scope

Every supercharge column above is symmetric on the full smooth compact core for its indicated fixed coordinate split, with polynomial multiplication coefficients. Its graph closure defines a nonnegative closed square form. The identities and inequalities hold before any singlet projection, with the complete finite Fock module and arbitrary finite spectator factors. Their expectation inequalities therefore also hold on actual physical singlet test vectors whenever the fixed-coordinate formulation applies.

The discriminant bounds extend by the joint form norm to the intersection of the nonnegative reference-square form domain and the corresponding quartic multiplication form domain. For example, (22) defines the mixed form continuously on \(D((H_s^{\rm proj})^{1/2})\cap D(V_{\rm leak}^{1/2})\). A literal multiplication interpretation beyond the core still requires its integrability, just as in the established coherent-curvature source.

The original full Gauss generator is never replaced by (12). A fixed graph projection generally fails to commute with the physical \(SU(N)\) action. A moving eigenbasis, a graph whose edge set changes with the background, or a local gauge slice therefore requires its own exact derivative, connection, and domain analysis. Equations (13), (15), and (16) show concretely why a graph-positive square does not itself provide a canonical gauge-singlet child theory.

The new identities isolate the genuine graph quantities needing further bounds: the slow-slow leakage in (6), and the odd-output quartic in (26), (28). The parent branch owns their degree/path-count estimates and subsequent assembly. No scalar allowance, fast heat factorization, graph cover, or thermal limit is inferred here without those further steps.

## Assembled response check

**Verdict: passed for the assigned algebra and scope.** Lacia checked [the assembled sparse root graph response](live-graph-response18.md), equations (3)–(9), (16)–(18), and its Gauss-law and moving-frame discussion against this independent derivation.

The parity projection applies to all three color indices, so its tensors remain totally antisymmetric. The full-coordinate square contains the complete odd Yukawa term with coefficient one, the cross potential with coefficient \(N\), and the odd potential with coefficient \(\lambda^2\), exactly as in assembled (5)–(6). The substitution \(\theta=1-\varepsilon\) gives the scalar coefficient \(\theta/(1-\theta)\) in assembled (7), while retaining the entire original scalar mass. The two output sectors in assembled (8) and the diagonal cancellation in (9) are correct.

The projected slow square in assembled (16)–(18) has exactly the required half coefficient of the complete mixed Yukawa. Its factor four discriminant and \(4/\varepsilon\) Young coefficient agree with the independent second check. All fast Clifford generators remain present, with their factor acting as a spectator only at \(\lambda=0\).

The assembled response keeps the original full Gauss generator and does not assert that either graph reference preserves the physical singlet space. Its distinction between a valid fixed-frame all-state inequality and an unconstructed physical moving-frame domain is explicit. It also correctly identifies the reference as an interacting graph Hamiltonian, rather than canonical children or independent fast oscillators. No correction is needed in the checked portion. The parent and other assigned branches own the scalar graph-cap and obstruction estimates outside this check.

## Reference retaining slow leakage

The parent subsequently proposed retaining the complete slow-slow leakage inside the positive reference. This removes its nondecaying scalar penalty. Lacia checked the construction directly, and the separate algebra checker confirmed its exact cross coefficient, half-Yukawa normalization, error potential, and mass accounting.

Use the full-variable decomposition above and put

\[
L_{IJ}=P_f C_{BB,IJ},\qquad
C_{{\rm err},IJ}=P_s C_{BY,IJ}+P_f C_{YY,IJ}.
\]
\[
Q_{r,\alpha}=K_{{\rm full},\alpha}
+W_{{\rm even},\alpha}+W_{L,\alpha},
\qquad
Q_{{\rm full},\alpha}=Q_{r,\alpha}+W_{{\rm err},\alpha}.
\tag{33}
\]

Here \(W_L,W_{\rm err}\) use the same physical \(\sqrt N\Gamma^{IJ}\psi\) coefficient as every previous cubic column. The reference coefficient has the explicit two output sectors

\[
C_{r,IJ}
=P_s(C_{BB,IJ}+C_{YY,IJ})
+P_f(C_{BY,IJ}+C_{BB,IJ}).
\tag{34}
\]

Every kinetic derivative, coordinate, and Majorana generator remains present. Define its nonnegative averaged square by

\[
H_r=\frac1{16}\sum_\alpha Q_{r,\alpha}^2.
\]

Its exact expansion is

\[
\boxed{
H_r=H_{\rm even}+V_{\rm leak}
+N\sum_{I<J}\langle L_{IJ},P_f C_{BY,IJ}\rangle_{\rm HS}
+\frac12F_{\rm mix}(B)\ge0.
}
\tag{35}
\]

The potential cross coefficient is \(N\), because
\(\frac N2\|C_{\rm even}+L\|^2
=V_{\rm even}+V_{\rm leak}+N\langle C_{\rm even},L\rangle\),
and only the fast-output component \(P_fC_{BY}\) pairs with \(L\). For the Yukawa coefficient, the full kinetic supercharge adds no extra derivative contribution: \(W_L\) depends only on \(B\), so its derivative with respect to every fast coordinate is zero. Therefore the already checked identity
\(\sum_\alpha\{K_{{\rm full},\alpha},W_{L,\alpha}\}=8F_{\rm mix}(B)\)
still applies, giving the exact one-half coefficient in (35).

In particular, (35) retains the entire leakage quartic as well as its cubic cross interaction. Its positivity is the square identity, not a positivity assertion for any of its signed summands separately. The reference is not a canonical child Hamiltonian or a tensor product reference.

Let

\[
\boxed{
V_{\rm err}
=\frac N2\sum_{I<J}\|C_{{\rm err},IJ}\|_{\rm HS}^2
=\frac N2\sum_{I<J}
\left(\|P_sC_{BY,IJ}\|_{\rm HS}^2
+\|P_fC_{YY,IJ}\|_{\rm HS}^2\right).
}
\tag{36}
\]

The second equality uses orthogonality of the slow and fast output sectors; no additional factor two is needed. For real \(t\), the tuple \(Q_r+tW_{\rm err}\) consists of symmetric operators, and its traced square has the exact form

\[
\frac1{16}\sum_\alpha(Q_{r,\alpha}+tW_{{\rm err},\alpha})^2
=H_r+tR_{\rm err}+t^2V_{\rm err}\ge0,
\qquad
H_N=H_r+R_{\rm err}+V_{\rm err}.
\tag{37}
\]

No total antisymmetry in all three color slots is needed for this step. It is an ordinary polynomial of nonnegative supercharge squares. At \(t=1\), its tuple is exactly the original physical tuple by (33). The purely multiplicative error column has
\((1/16)\sum_\alpha W_{{\rm err},\alpha}^2=V_{\rm err}\)
by the same gamma trace as before.

The discriminant gives
\(|\langle R_{\rm err}\rangle|\le2\sqrt{q_{H_r}\langle V_{\rm err}\rangle}\).
Consequently, for every \(0<\theta<1\),

\[
\boxed{
H_{N,m}\ge\theta H_r+M_m
-\frac{\theta}{1-\theta}V_{\rm err}.
}
\tag{38}
\]

The scalar regulator has coefficient one. This comparison requires neither a Gauss condition nor a vacuum projection, and therefore remains valid as an expectation inequality on any physical singlet core vector in the stated fixed-frame support.

There is also an immediate exact square proof, supplied by the independent checker:

\[
H_N-\theta H_r+\frac{\theta}{1-\theta}V_{\rm err}
=\frac{1-\theta}{16}\sum_\alpha
\left(Q_{r,\alpha}+\frac{W_{{\rm err},\alpha}}{1-\theta}\right)^2
\ge0.
\]

Thus (38) does not depend on treating the retained-output coefficient as a totally antisymmetric structure tensor.

For the graph caps in the parent assembly, let
\(s_i^A\le\sigma^2\) and
\(\sum_IY_I^2\le\tau^2I\), with maximum slow degree \(\Delta\).
The checked mixed-path and fast-quartic bounds imply

\[
\begin{aligned}
\sum_{I<J}\|P_sC_{BY,IJ}\|_{\rm HS}^2
&\le4\Delta\sum_i s_i^A s_i^Y
\le4N\Delta\sigma^2\tau^2,\\
\sum_{I<J}\|P_fC_{YY,IJ}\|_{\rm HS}^2
&\le2N\tau^4.
\end{aligned}
\]

Thus

\[
\boxed{
V_{\rm err}\le
N^2\left(2\Delta\sigma^2\tau^2+\tau^4\right)I.
}
\tag{39}
\]

There is no \(\mu\sigma^4\) term: the slow-slow-to-fast output is retained entirely in (35). Also the diagonal spread remains absent from the mixed error, because \(P_sC_{BY}=P_s(-i([A_I,Y_J]+[Y_I,A_J]))\).

For \(r>1\), take \(\theta=1-r^{-1/2}\) and \(\tau^2=L^2/r\). Since \(\theta/(1-\theta)=\sqrt r-1\le\sqrt r\), equations (38)–(39) give the explicit near-unit form bound

\[
\boxed{
H_{N,m}\ge
(1-r^{-1/2})H_r+M_m
-N^2\left(
\frac{2\Delta\sigma^2L^2}{\sqrt r}
+\frac{L^4}{r^{3/2}}
\right)I.
}
\tag{40}
\]

For fixed \(\Delta,\sigma,L\), the scalar allowance divided by \(N^2\) is \(O(r^{-1/2})\), and the entire reference coefficient tends to one. These are comparisons on the stated fixed-graph caps. They do not prove that a moving distance-selected graph has uniformly bounded degree or amplitude along a required configuration-space cover.

The same form-Cauchy extension applies on any fixed open domain where (39) is bounded, since \(H_r\) is a nonnegative closed supercharge-column form and the original mass is positive. The Gauss and moving-frame limitations in the previous section remain unchanged. What has improved is the scalar comparison against the interacting reference; no reference heat trace, canonical fast decoupling, or physical local chart is asserted.

The independent second algebra check also passed. It emphasized one scope point: \(V_{\rm err}\) vanishes pointwise at \(Y=0\), but the mixed differential remainder need not vanish there because \(\partial_YW_{\rm err}\) can be nonzero. Equations (37)–(40) retain all fast kinetic directions and apply to full-coordinate states. They cannot be converted into frozen-\(Y\) fiber inequalities by dropping those directions.
