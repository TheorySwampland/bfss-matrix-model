# Compact frame boundary profile choice

Date: 2026-10-16. Batch: 049. Status: two permitted changes of the actual compact high-angular profile preserve the physical complete-frame construction and its finite leading selection set, but give different responses at a prescribed nonreal normal energy. One admits an exact physical energy-polynomial preparation whose full and complementary source responses are compact. The other forces a nonzero outgoing normal boundary pairing for the actual complete-frame background coupling, uniformly over its finite selections. Neither result evaluates the originally fixed radial-bump column or gives a real outgoing width.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [high-angular compact profile](high-angular-compact-core.md), [compact Clifford frame](compact-clifford-core-frame.md), [selected quartic escape flux](selected-quartic-escape-flux.md), and [quartic forced physical response](quartic-forced-physical-response.md). The fixed-profile symbolic transfer is the one in [weighted quartic core operator](weighted-quartic-core-operator.md), with the finite higher preparation specified below. The [actual generalized-resolvent limit](compact-core-spectral-limit.md) is used without choosing a normal self-adjoint extension.

## Domain and fixed parameter

Let $\mathcal D$ be the inherited compact smooth normal domain of ordinary type $\Lambda=(10,10,10,0)$, canonical-conjugation sign minus, and one fixed half-return character. Keep all 45 coordinates and the full fermion fiber. Its expression $K$ preserves $\mathcal D$. Write the original radial-bump polynomial profile as

$$
\phi_0(y)=\eta_0(|y|^2)P_\chi(y),\qquad
z=x+i\eta,\quad x\in\mathbb R,\quad\eta>0 .
\tag{1}
$$

The spectral height $\eta$ is distinct from the bump $\eta_0$. It remains fixed as $h\to0$. Let $\mathfrak A$ be the finite family of actual leading occupation, superspin, and carrier selection maps, with one representative odd slot for each seed choice. For $A\in\mathfrak A$ set

$$
\mathcal H_A=\overline{A\mathcal D},\qquad
S_A=\overline{\{A\psi\mapsto AK\psi:\psi\in\mathcal D\}},\qquad
\mathfrak A_0=\{A\in\mathfrak A:\|A\phi_0\|>0\} .
\tag{2}
$$

The other slots have the same normalization by the exact matrix-unit and Clifford identities. Each $S_A$ is the actual symmetric selected quotient. The established bounded operator $A^*A$ preserves the compact domain and commutes there with $K$. In particular $A\psi=0$ implies $AK\psi=0$.

Every fixed nonzero profile in $\mathcal D$ has the physical compact transfer, the $O(h^{4/3})$ quasimode estimate with every fixed uncentered graph bound, and the exact complete-frame construction. Its ordinary representation remains $\Lambda$, so all completed constituents still have third row at least six. A profile change within $\mathcal D$ preserves these facts; it need not preserve the old normal mean or variance.

## A compact profile with zero boundary response

Define the fixed permitted profile

$$
\phi_d=p_z(K)\phi_0,\qquad
p_z(t)=(t-z)(t-\overline z)=(t-x)^2+\eta^2 .
\tag{3}
$$

It preserves ordinary type, canonical sign, fermion parity, and half-return. If an auxiliary commuting antiunitary fixes $\phi_0$, the real polynomial also preserves that reality condition. For every $A$,

$$
\begin{aligned}
\langle A\phi_0,A\phi_d\rangle
&=\|A(K-x)\phi_0\|^2+\eta^2\|A\phi_0\|^2,\\
\|A\phi_d\|&\ge\eta^2\|A\phi_0\| .
\end{aligned}
\tag{4}
$$

The second line is needed only for $A\phi_0\ne0$. If $A\phi_0=0$, kernel invariance gives $A\phi_d=0$. Thus (3) preserves exactly $\mathfrak A_0$.

For any actual generalized-resolvent limit $G_A(z)$, its minimal-domain identity gives

$$
\boxed{
G_A(z)A\phi_d=A(K-\overline z)\phi_0\in A\mathcal D .
}
\tag{5}
$$

Every outgoing maximal-domain witness has zero Green pairing with the compact minimal-domain vector on the right. Equivalently both conjugate deficiency projections of $A\phi_d$ vanish. This is an actual choice within the permitted BFSS profile domain, rather than an abstract model with the same moments.

The coupling has the same zero. For the normalized column $f=A\phi_d/\|A\phi_d\|$, put $\mu=\langle f,S_Af\rangle$ and $F=(S_A-\mu)f$. The identity

$$
G_A(z)F=f+(z-\mu)G_A(z)f
\tag{6}
$$

makes this response compact as well. This already proves that a nonzero compact column, a positive leakage variance, and a nonzero fourth-jet boundary space cannot force a nonzero boundary pairing for every admissible profile.

## Finite higher periodic preparation

An exact physical version of (5) requires preparation beyond the old one-step remainder. It cannot be obtained by simply applying two centered Hamiltonian powers to that remainder.

Put $\epsilon=h^{1/3}$ and $T_h=E(P_h-1)$, $E=h^{-4/3}=\epsilon^{-4}$. On fixed compact coefficient profiles, the same local graph FIO, exact cubic phase, and orbit transport have a finite weighted expansion of the form

$$
\mathcal L_\epsilon
=\epsilon^{-1}D_t+L_0(t)
+\epsilon L_1(t)+\cdots+\epsilon^N L_N(t)
+O(\epsilon^{N+1}),\qquad L_0(t)=K_4(t) .
\tag{7}
$$

For any prescribed finite $N$ this is obtained by taking the ordinary Taylor and FIO composition expansions to that finite order before evaluating the fixed squeezed profile. Each coefficient is a finite differential operator with smooth periodic coefficients on the inherited bundle. Only finite profile seminorms occur. Off the fixed compact wavefront set the error is $O(h^\infty)$ in every required fixed graph norm. Increasing the finite FIO expansion order includes its previous $O(h^2)$ error in (7); that old error is not left untreated while claiming a higher remainder.

Let $P_0$ project onto the inherited fast kernel of $D_t$. The inverse of $D_t$ on its orthogonal complement is bounded on the finite-period smooth coefficient space. Construct finite differential series

$$
\mathcal J_\epsilon=I+\epsilon J_1(t)+\cdots,
\qquad K_\epsilon=K+\epsilon K_1+\cdots
\tag{8}
$$

by solving $\mathcal L_\epsilon\mathcal J_\epsilon-\mathcal J_\epsilon K_\epsilon$ successively. If $R_j$ is the coefficient remaining at a given order after the preceding choices, take

$$
K_j=P_0R_j,\qquad
J_{j+1}=-D_t^{-1}(I-P_0)R_j .
\tag{9}
$$

Here $K_j$ is regarded as an operator between the fast-kernel coefficients, and the identity inclusion is implicit. The first step is exactly the existing periodic correction. The half-return condition is included in $P_0$ and the complementary inverse. Every correction is obtained by finite differentiation and integration in $t$, so normal compact support, ordinary covariance, canonical sign, and parity are preserved. The averaged coefficients $K_j$ remove the possible kernel obstruction at each order; no inverse of the quartic normal operator is needed.

Take enough terms that the resulting compact physical map $\mathcal I_h^{(N)}$ obeys, on every profile in a fixed finite family,

$$
T_h\mathcal I_h^{(N)}\psi
=\mathcal I_h^{(N)}K_\epsilon\psi+r_{h,\psi},\qquad
\|P_h^j r_{h,\psi}\|\le C_{j,\psi}\epsilon^{10}
\tag{10}
$$

for the finitely many graph indices required by the charge clearing. The fixed compact wavefront cutoff gives these graph estimates from the corresponding finite symbolic remainder. Since $T_h=\epsilon^{-4}(P_h-1)$, applying $T_h^r$ to this error costs at most $\epsilon^{-4r}$. Thus (10), applied also to the finite coefficient family in $K_\epsilon\psi$ and $K_\epsilon^2\psi$, gives

$$
\boxed{
T_h^j\mathcal I_h^{(N)}\phi_0
=\mathcal I_h^{(N)}K^j\phi_0+O(\epsilon),
\qquad 0\le j\le3 .
}
\tag{11}
$$

The worst repeated remainder is $O(\epsilon^2)$, and replacing $K_\epsilon$ by $K$ costs $O(\epsilon)$ on this fixed finite family. The same statement holds in any fixed graph norm needed before applying a raw column map. This is a new finite preparation. It makes no claim about the unmodified old frame's higher centered moments.

## Exact physical compact response

Set $v_h=\mathcal I_h^{(N)}\phi_0$ and use the actual compact physical input

$$
q_h=p_z(T_h)v_h,
\qquad u_h^d=q_h/\|q_h\| .
\tag{12}
$$

Equations (4) and (11) show that its norm is bounded below and that its leading profile is $\phi_d$. They also give $\|T_hq_h\|=O(1)$. The fixed microlocal graph argument therefore yields

$$
\lambda_h=\langle u_h^d,P_hu_h^d\rangle=1+O(E^{-1}),\qquad
\|P_h^j(P_h-\lambda_h)u_h^d\|=O(E^{-1})
\tag{13}
$$

for every fixed $j$. The physical differential polynomial preserves compact support and the exact symmetries. Consequently the existing complete-frame algorithm applies with its usual normalization floor and exact charge formulas.

Every raw column operator $A_h$ commutes with $T_h$. Each normalized column of the completed frame $J_h^d$ is therefore $p_z(T_h)$ applied to a compact smooth vector. For $R_H(z)=(T_h-z)^{-1}$ one has exactly

$$
R_H(z)\frac{A_hq_h}{\|A_hq_h\|}
=\frac{(T_h-\overline z)A_hv_h}{\|A_hq_h\|} .
\tag{14}
$$

The right side is compactly supported in the same fixed invariant physical ball in scaled coordinates. The analogous identity holds at $\overline z$.

Remove the entire new frame. Write $Q_h^d=I-J_h^d(J_h^d)^*$, $B_h^d=Q_h^dT_hQ_h^d$, and $\mathbf F_h^d=Q_h^dT_hJ_h^d$, with the actual closed form compression. The exact block resolvent identity is

$$
\boxed{
(B_h^d-z)^{-1}\mathbf F_h^d
=J_h^d-R_H(z)J_h^d
\bigl[(J_h^d)^*R_H(z)J_h^d\bigr]^{-1} .
}
\tag{15}
$$

The finite matrix being inverted has strictly positive imaginary part, so it is invertible. Its two parity blocks are the exact scalar responses of the balanced frame. Equation (13) gives a uniform positive lower bound at fixed $z$ through the spectral inequality

$$
\operatorname{Im}\langle f_h,R_H(z)f_h\rangle
\ge\frac{\eta}{\|(T_h-x)f_h\|^2+\eta^2}>0
\tag{16}
$$

for each normalized frame column. Both terms on the right of (15) are exactly compact. Therefore the actual full-background response to the whole coupling vanishes outside their common support at this chosen nonreal energy. This conclusion includes every parity and carrier column. It does not result from discarding a channel or replacing the background by a model.

The input (12) depends on the chosen spectral parameter. Exact compact response at that nonreal parameter does not establish a real eigenvalue, a resonance, or zero radiation at a real conservative center.

## A common profile with nonzero boundary response

Use instead the existing common outgoing maximal-domain packet $U$, initialized by the fourth transverse jet of $P_\chi$. For every $A\in\mathfrak A_0$, its selected version $U_A=AU$ has

$$
\mathcal B_A(U_A,U_A)=-i\mathfrak f_A,\qquad
\mathfrak f_A=\frac{c_J}{\sqrt{21}}\|A\phi_0\|^2>0,
\tag{17}
$$

and its function and differential-image tails are $O(R^{-1/2})$. Here $\mathcal B_A(u,v)=\langle u,S_A^*v\rangle-\langle S_A^*u,v\rangle$. The packet is full dimensional and includes the complete transverse and fermion transport.

For one fixed sufficiently large $R$, put

$$
\phi_b=\zeta(r/R)(K-z)U\in\mathcal D .
\tag{18}
$$

The common invariant cutoff commutes with every $A$. The forced-response estimate and the finite family of tail constants allow the same $R$ to be chosen so that, for **every** actual generalized-resolvent limit and every $A\in\mathfrak A_0$,

$$
\operatorname{Im}\mathcal B_A
\bigl(U_A,G_A(z)A\phi_b\bigr)
\le-\frac{3\mathfrak f_A}{8} .
\tag{19}
$$

Thus every active $A\phi_b$ is nonzero. Inactive maps remain inactive as well. Indeed $A\phi_0=0$ implies $AP_\chi=0$ on the scalar polynomial coefficient space. Naturality of the fourth jet gives $A J_4P_\chi=0$. The selected transport preserves its squared norm, so $AU=0$ throughout the tube, including its invariant cutoffs. The quotient adjoint identity gives $AKU=S_A^*AU=0$. Hence $A\phi_b=0$. Therefore (18) also preserves exactly $\mathfrak A_0$.

Apply the physical transfer and the complete-frame algorithm to this new fixed profile. It is smooth, compact, even, of the same ordinary type and canonical sign, and obeys the same half-return quantization. No previously inactive leading selection can become the chosen component for sufficiently small $h$: such components tend to zero, whereas the selection algorithm has a fixed positive normalization floor. For any active selection define

$$
v_A=\frac{A\phi_b}{n_{A,b}},\qquad
n_{A,b}=\|A\phi_b\|,\qquad
\mu_A=\langle v_A,S_Av_A\rangle,
\qquad F_A=(S_A-\mu_A)v_A .
\tag{20}
$$

After normalization, (19) gives $|\mathcal B_A(U_A,G_A(z)v_A)|\ge c_A:=3\mathfrak f_A/(8n_{A,b})$. The minimum $c_*:=\min_{A\in\mathfrak A_0}c_A$ is positive. Equation (6) then gives

$$
\left|\mathcal B_A\bigl(U_A,G_A(z)F_A\bigr)\right|
\ge\eta c_* .
\tag{21}
$$

This already concerns the leading full-frame Hamiltonian coupling, rather than an unrelated forced source. The next step keeps the actual complementary background too.

## Transfer to the whole background

For the new physical odd column $f_h$ set

$$
\alpha_h=\langle f_h,T_hf_h\rangle,\qquad
F_h=(T_h-\alpha_h)f_h,
\qquad k_h(z)=\langle f_h,(T_h-z)^{-1}f_h\rangle .
\tag{22}
$$

The source $F_h$ is exactly $Q_hT_hJ_hv$ after removal of the complete new frame. Its norm is bounded, its leading normal vector is $F_A$, and $\alpha_h\to\mu_A$. The first-residual transfer is sufficient for these statements. Exact occupation and carrier orthogonality make the full compressed resolvent scalar in this odd slot. Thus

$$
\boxed{
r_h(z):=(B_h-z)^{-1}F_h
=f_h-\frac{(T_h-z)^{-1}f_h}{k_h(z)} .
}
\tag{23}
$$

Here $B_h=Q_hT_hQ_h$ is the actual centered background, so in original physical units its resolvent is evaluated at $E+z$. Inequality (16) and the new fixed-profile first residual bound keep $k_h$ away from zero. Also $|k_h|\le\eta^{-1}$.

Along any actual normal-limit subsequence, (23) therefore has the normal response

$$
r_A=v_A-\frac{G_A(z)v_A}{k_A(z)},\qquad
k_A(z)=\langle v_A,G_A(z)v_A\rangle,
\qquad |k_A(z)|\le\eta^{-1} .
\tag{24}
$$

It belongs to $D(S_A^*)$ and is orthogonal to $v_A$. In this slot let $Q_A=I-|v_A\rangle\langle v_A|$ and form the compressed normal minimum on $Q_AD(S_A)$. Subtracting the compact vector $v_A\langle v_A,U_A\rangle$ from $U_A$ preserves its maximal-domain Green pairing. Thus $Q_AU_A$ is an actual maximal-domain witness for the compressed minimum, and

$$
\boxed{
\mathcal B_{A,b}(Q_AU_A,r_A)
=-\frac{\mathcal B_A(U_A,G_A(z)v_A)}{k_A(z)},\qquad
\left|\mathcal B_{A,b}(Q_AU_A,r_A)\right|
\ge\eta c_* .
}
\tag{25}
$$

The finite-rank domain statement follows directly: $Q_AD(S_A)\subset D(S_A)$, and for a vector in $D(S_A^*)\cap v_A^\perp$ the compressed adjoint acts as $Q_AS_A^*$. Its boundary form is the full form on these vectors. Compact minimal-domain subtraction has zero boundary pairing against every maximal-domain vector. The exact multiplicity factorization justifies using this one slot after removing the entire physical frame; no other retained column contributes to (23).

Equation (25) gives a uniform source-specific normal boundary response of the **actual** complement for the changed compact frame. It retains all indirect channel feeds. The original fixed radial-bump frame has not been substituted into it.

## Compact physical detector

The pairing in (25) is detectable by finitely many actual compact physical probes. In the full selected normal space,

$$
(S_A^*-z)r_A=F_A+\sigma_A(z)v_A,\qquad
\sigma_A(z)=\mu_A-z-k_A(z)^{-1} .
\tag{26}
$$

This is the limiting scalar self-energy; (16) bounds it on the fixed finite family. For a large fixed cutoff $L$ define the compact profiles

$$
p_{A,L}=\zeta(r/L)U_A,\qquad
q_{A,L}=\zeta(r/L)(S_A^*-\overline z)U_A .
\tag{27}
$$

They have compact preimages under $A$, as in the selected packet construction. The tail bounds and $\|r_A\|\le\sup_h\|F_h\|/\eta$ imply

$$
\mathcal B_A(U_A,r_A)
=\langle p_{A,L},F_A+\sigma_A(z)v_A\rangle
-\langle q_{A,L},r_A\rangle+O(L^{-1/2}) .
\tag{28}
$$

Choose one $L$ for the finite family so that this error is at most $\eta c_*/4$. Transfer the two fixed compact profiles in (27), and put $\sigma_h(z)=\langle F_h,r_h(z)\rangle$. The actual finite physical detector

$$
\mathcal D_{h,A,L}(z)
=\langle p_{h,A,L},F_h+\sigma_h(z)f_h\rangle
-\langle q_{h,A,L},r_h(z)\rangle
\tag{29}
$$

then satisfies, for sufficiently small $h$ and the actually selected index,

$$
\boxed{\liminf_{h\to0}|\mathcal D_{h,A,L}(z)|\ge\frac{\eta c_*}{2}>0 .}
\tag{30}
$$

Indeed every subsequence has a further generalized-resolvent limit for the finite compact profiles involved; (23), (25), and (28) give the same positive lower bound there. The finite source transfer also gives the limit of $\sigma_h$ through its exact scalar Schur identity. This rules out a sequence violating (30). The detector uses the actual background response and self-energy. It introduces no chosen normal boundary condition or inverse estimate for an exterior model.

## Compressed deficiency relation

There is a useful direct check on the role of the coupling. For any closed symmetric selected minimum $S$, normalized $v\in D(S)$, $F=(S-\mu)v$, $\mu=\langle v,Sv\rangle$, and compressed minimum $B=QSQ$ on $QD(S)$, write

$$
s=\|P_{\ker(S^*-\overline z)}v\|,\qquad
\delta=\|P_{\ker(B^*-\overline z)}F\| .
\tag{31}
$$

Then

$$
\boxed{\delta\ge\frac{\eta s}{\sqrt{1+s^2}}\ge\frac{\eta s}{\sqrt2}.}
\tag{32}
$$

To prove it, first note that subtracting the bounded rank-two off-diagonal operator $|v\rangle\langle F|+|F\rangle\langle v|$ from $S$ gives $\mu\oplus B$ on the same split domain. Hence $B$ is closed and symmetric. Use the closed range of $B-z$ to write $F=(B-z)q+p$, with $\|p\|=\delta$ and $p,q\perp v$. Setting $a=\mu-z-\langle F,q\rangle$ gives

$$
(S-z)(v-q)=av+p .
\tag{33}
$$

Projection onto $\ker(S^*-\overline z)$ gives $|a|s\le\delta$. Symmetry and $\|v-q\|\ge1$ give $\eta^2\le|a|^2+\delta^2$, proving (32). If $s=0$, write $v=(S-z)q_0$. Then $a_0=\langle v,q_0\rangle\ne0$ and $(B-z)Qq_0=-a_0F$, so $\delta=0$. For the profile (3), the solution is explicitly compact. Thus a missing column deficiency component is not repaired by removing the whole core; a proved component does survive in its coupling.

## Fixed physical outgoing section

The same bright frame also has a response at an actual fixed small outgoing phase-space section. The [nonlinear stationary physical detector](nonlinear-stationary-physical-detector.md) uses precisely the common source $f_*=\chi_{R_*}(K-z)U$. Choose (18) with that already fixed $R_*$ and cutoff. Its physical preparation is the same original linear compact transfer, followed by the same denominator-cleared $A_h$; the higher preparation (7)–(11) belongs only to the separate example (12). Thus its normalized selected source is exactly an odd column $f_h$ of the bright completed frame, up to the fixed coefficient-slot identification.

Let $D_{\delta,h}$ be its normalized probe projection at the fixed section $r\asymp\delta>0$. The physical theorem gives, uniformly over the actual finite selection,

$$
\|D_{\delta,h}(T_h-z)^{-1}f_h\|
\ge c_{\delta,z}h^{1/6},\qquad
\|D_{\delta,h}J_h\|=O(h^\infty) .
\tag{34}
$$

The second estimate follows from disjoint semiclassical wavefront support. The compact frame remains microlocal at the breathing base, while the probe lies on its fixed nonzero outgoing section. Fixed charge polynomials and compact Haar completion preserve this separation. This is a phase-space statement, not a claim of sharp configuration-space separation.

Apply $D_{\delta,h}$ to the exact scalar identity (23), retaining $|k_h|\le\eta^{-1}$. For the old coupling of this **newly chosen** bright frame one obtains

$$
\boxed{
\|D_{\delta,h}(B_h-z)^{-1}F_h\|
\ge\eta c_{\delta,z}h^{1/6}-O(h^\infty).
}
\tag{35}
$$

It also bounds the corresponding operator on the whole frame coefficient space from below. Equivalently, multiplying (15) by the full compressed resolvent gives the same conclusion from $\|J_h^*(T_h-z)^{-1}J_h\|\le\eta^{-1}$. Thus the physical excursion estimate transfers to the actual complementary Hamiltonian with every indirect feed retained. The energy is still $E+z$ with fixed positive imaginary part; the bound is not a real-axis flux estimate.

The unmodified $\phi_0$ still requires its actual pairing calculation or inward continuation. Its nonzero fourth jet constructs the witness and the common profile (18), but does not evaluate that old pairing. What is now established is actual choice dependence within the permitted compact BFSS construction: (12) has exactly compact physical responses at the chosen nonreal energy, while (18) has the nonzero complete-background detector (30) and fixed-section bound (35). These statements neither locate a real conservative zero nor decide its radiation width.
