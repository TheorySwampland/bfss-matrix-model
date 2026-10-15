# Stationary global Cauchy handoff

Date: 2026-10-16. Batch: 046. Status: an exact two-boundary handoff relation and, at a fixed nonthreshold energy, a finite-dimensional compatibility test for the selected batch-045 local field. A genuine incoming scattering port is constructed from the existing distorted exterior solutions. The resulting global trace range is actual, but its intersection with the selected local source has not been evaluated. No nonzero radiation minor for that source, or point-spectrum conclusion, is asserted. The unit [ENTRY](../ENTRY.md) was read in full.

## Local datum

Fix $h$ and a real nonthreshold energy in the range of the actual exterior construction. This nonthreshold restriction applies to the incoming/scattering completeness and finite global-germ statements below, in particular (22)--(27). The collar relation itself retains any threshold row when used in the previously established threshold-admissible exterior class; the finite-germ theorem here makes no additional threshold completeness assertion. Write $P=\mathbb H_h-E$. Let $u_h$ be the particular exact field selected in [the original stationary observation](stationary-original-higher-pair-observation.md), not an arbitrary field with the same measured incoming coefficient. Thus its original extractor satisfies $\Gamma_{2,h}\mathcal C_-u_h=a_h$, while its complete incoming pair includes the correlated defect specified there.

Choose a smooth bounded domain $\Omega_0$ compactly contained in its exact physical neighborhood, and an actual outer matching interface $\Sigma$ enclosing $\overline{\Omega_0}$. Let $\Gamma=\partial\Omega_0$. Use the full physical traces

$$
a=\gamma_\Gamma u_h,
\qquad c=N_0u_h,
\qquad N_0=\frac{h^2}{2}\partial_{n_0},
\tag{1}
$$

with the actual covariant conormal if a non-Cartesian expression is used. The scaled conormal is obtained by $2N_0/(ih)$. The closed $\Gamma$ contains the incoming and outgoing carrier caps, lateral part and physical fast boundary. Smoothing their corners does not omit any trace row. Compact symmetry translates and the same reducing physical sector can be used throughout.

The problem is to continue this *whole pair* to the actual interface and infinity. A prescribed value $a$ by itself defines a different problem. No source is inserted into $P$ in the construction below.

## Two-boundary collar

Let $\Omega_c$ be the bounded region between $\Gamma$ and $\Sigma$. Its normals point into $\Omega_0$ at $\Gamma$ and toward the exterior at $\Sigma$. Include its complete Dirichlet pole space

$$
Z_c=\ker(P_{c,D}),
\qquad C_c=(C_\Gamma,C_\Sigma).
\tag{2}
$$

The actual regular collar Poisson map $P_c^{\rm reg}$, orthogonal to $Z_c$, has residual $C_\Gamma a+C_\Sigma b$. Its regular conormal block is Hermitian:

$$
\Lambda_c^{\rm reg}=
\begin{pmatrix}
\Lambda_{\Gamma\Gamma}&\Lambda_{\Gamma\Sigma}\\
\Lambda_{\Sigma\Gamma}&\Lambda_{\Sigma\Sigma}
\end{pmatrix}.
\tag{3}
$$

For $u_c=P_c^{\rm reg}(a,b)+z$, $z\in Z_c$, the three equations are

$$
\begin{aligned}
Pu_c&=C_\Gamma a+C_\Sigma b,\\
N_c^\Gamma u_c&=\Lambda_{\Gamma\Gamma}a+\Lambda_{\Gamma\Sigma}b+C_\Gamma^*z,\\
N_c^\Sigma u_c&=\Lambda_{\Sigma\Gamma}a+\Lambda_{\Sigma\Sigma}b+C_\Sigma^*z.
\end{aligned}
\tag{4}
$$

The pole rows in (4) are essential even if the selected local energy is regular for some other bounded domain.

Let $P_e^+$, $\Lambda_e^+$ and $R$ be the actual outgoing exterior Poisson map, outward conormal and optical radiation map from [the global matching construction](stationary-contact-global-transmission.md). They include all high-fast, closed and threshold responses. A purely outgoing continuation has $u_e=P_e^+b$. Its outer matching equation is

$$
\widehat M_c\binom b z=\eta_\Gamma(a),
\qquad
\widehat M_c=
\begin{pmatrix}
\Lambda_{\Sigma\Sigma}+\Lambda_e^+&C_\Sigma^*\\
C_\Sigma&0
\end{pmatrix},
\qquad
\eta_\Gamma(a)=-\binom{\Lambda_{\Sigma\Gamma}a}{C_\Gamma a}.
\tag{5}
$$

After (5), the still independent inner conormal equation is

$$
\boxed{c+\Lambda_{\Gamma\Gamma}a+
\Lambda_{\Gamma\Sigma}b+C_\Gamma^*z=0.}
\tag{6}
$$

Equations (5)--(6) are an actual continuation relation for the full local pair. The right side of (5) comes from its prescribed inner value through an actual homogeneous collar, not from a freely chosen bulk forcing column.

## Complete outer elimination

Apply the established high-boundary elimination to $\widehat M_c$. Its principal boundary symbol at $\Sigma$ is the same positive scalar elliptic symbol as in the bounded-core construction. The separated inner boundary changes only the lower-order and smoothing dependence. Retain a sufficiently large finite boundary space together with all of $Z_c$, and write

$$
\begin{aligned}
D_c&=Q\widehat M_cQ,\qquad
L_c=\Pi-D_c^{-1}Q\widehat M_c\Pi,\\
M_c&=\Pi\widehat M_cL_c=A_c-iT_c^*T_c,
\qquad T_c=RL_c,\\
E_c&=\Pi-\Pi\widehat M_cQD_c^{-1}Q,
\qquad K_c=\ker M_c=\ker M_c^*.
\end{aligned}
\tag{7}
$$

The radiation map in (7) acts on the $b$ component and is zero on $z$. For a right side $\eta$, put

$$
q_\eta=D_c^{-1}Q\eta,
\qquad e_\eta=E_c\eta.
\tag{8}
$$

The outer equation is solvable exactly when $P_{K_c}e_\eta=0$. In that case every solution is

$$
\binom b z=q_\eta+L_cM_c^\dagger e_\eta+L_cn,
\qquad n\in K_c.
\tag{9}
$$

In particular the complete outgoing handoff candidate and its first defect are

$$
\begin{aligned}
\mathcal R_\Gamma a
&=Rq_{\eta_\Gamma(a)}+T_cM_c^\dagger E_c\eta_\Gamma(a),\\
\mathcal D_\Gamma a&=P_{K_c}E_c\eta_\Gamma(a).
\end{aligned}
\tag{10}
$$

The inhomogeneous high lift $q_\eta$ is retained in both radiation and conormal. With $B_\Gamma=(\Lambda_{\Gamma\Sigma},C_\Gamma^*)$, the second defect is the requirement that some $n\in K_c$ solve

$$
c+\Lambda_{\Gamma\Gamma}a+
B_\Gamma\bigl(q_{\eta_\Gamma(a)}+L_cM_c^\dagger E_c\eta_\Gamma(a)\bigr)
+B_\Gamma L_cn=0.
\tag{11}
$$

The kernel fields represented by $n$ are radiation-free exterior-of-$\Omega_0$ Dirichlet eigenfields. Their conormal at $\Gamma$ cannot be discarded. Formulas (10)--(11) are a finite outer solve followed by the full inner Cauchy compatibility equation. Outside $\ker\mathcal D_\Gamma$, the formula in (10) is only a reconstruction accompanied by the exact finite matching defect, not radiation of a homogeneous continuation.

## Pure outgoing obstruction

If (10)--(11) are compatible for the actual local pair (1), the reconstructed field is homogeneous on both sides of each interface and has no value or conormal jump. It is therefore a global homogeneous outgoing field. The actual optical identity and radiation-free bootstrap imply

$$
\boxed{\mathcal R_\Gamma a=0.}
\tag{12}
$$

There is also a direct boundary proof. Green's identity on the bounded $\Omega_0$ gives $\operatorname{Im}\langle a,c\rangle=0$. The same identity on the collar, with (6), makes the exterior optical flux zero. Every term $C_\Gamma^*z$, $C_\Sigma^*z$ and every high-boundary lift belongs to these identities. Zero outgoing radiation then gives square integrability by the existing threshold-safe exterior result. The global field is an eigenfunction candidate.

Thus a nonzero radiation minor on the *homogeneous, purely outgoing, fully compatible* subspace is impossible. This does not prove that the selected local germ lies in that subspace or that the subspace is zero. It identifies the correct obstruction to interpreting a local forward observation as source-free outgoing radiation.

## Actual incoming port

A nonzero homogeneous scattering continuation has an incoming port at infinity. That port can be constructed with the existing exact distorted solutions; it need not be represented by an arbitrary compact source.

In the retained exterior notation of [distorted scattering](distorted-exterior-matching.md#distorted-scattering-test), let $\phi_j$ be a free zero-Dirichlet standing solution in each open channel. Normalize its incoming coefficient to the corresponding unit vector. Set

$$
\chi_j^+=\phi_j-G_E^+V_E\phi_j,
\qquad V_e\alpha=\mathcal T_E\sum_j\alpha_j\chi_j^+.
\tag{13}
$$

The weighted inverse and exact physical reconstruction are the existing ones. Equation (13) is the outgoing-correction analogue of the previously constructed $\chi_j^-$. It solves the original physical homogeneous equation, has zero full trace at $\Sigma$, and keeps the prescribed incoming amplitude because its added correction is outgoing. All virtual components, threshold terms and closed response are included. Define its actual complete conormal and outgoing amplitude by

$$
G_e\alpha=N_eV_e\alpha,
\qquad \operatorname{In}(V_e\alpha)=\alpha,
\qquad \operatorname{Out}(V_e\alpha)=S_e\alpha.
\tag{14}
$$

Incoming and outgoing amplitudes use the same optical normalization as $R$. Zero Dirichlet trace and the physical Green identity give $S_e^*S_e=I$. Since the open-channel space is finite and the two channel lists agree, $S_e$ is unitary. Threshold and closed channels contribute no open flux but remain in $V_e$ and $G_e$.

The actual exterior field is now

$$
u_e=P_e^+b+V_e\alpha,
\tag{15}
$$

and the two-boundary handoff uses

$$
\eta=\eta_\Gamma(a)-\binom{G_e\alpha}{0},
\qquad
\operatorname{Out}(u_e)=S_e\alpha+Rq_\eta+T_cM_c^\dagger E_c\eta.
\tag{16}
$$

Equations (9), (11) with this $\eta$, and the condition $P_{K_c}E_c\eta=0$ retain every row. The incoming port is not chosen by deleting a cap from $\Gamma$.

For $n\in K_c$, its exterior Dirichlet eigenfield has zero radiation. Green pairing it with $V_e\alpha$ gives $\langle b_n,G_e\alpha\rangle=0$. Hence

$$
P_{K_c}E_c\binom{G_e\alpha}{0}=0.
\tag{17}
$$

The incoming port cannot repair a violated collar pole compatibility condition $\mathcal D_\Gamma a=0$. When that condition holds, it supplies a finite-dimensional family of additional inner conormals. The remaining equation is still an exact equality of full conormal functions on the closed $\Gamma$.

## Global scattering column

There is a compact equivalent description using the actual bounded core inside $\Sigma$. Let $\widehat M,L,D,M,E_0,T$ denote its complete pole-augmented matching construction, and $K=\ker M$. The symbol $E_0$ here is the row elimination map, not the energy. For the incoming port set

$$
\eta_\infty(\alpha)=-\binom{G_e\alpha}{0},
\qquad
q_\infty=D^{-1}Q\eta_\infty,
\qquad e_\infty=E_0\eta_\infty.
\tag{18}
$$

Exactly as in (17), Green pairing with every reconstructed global eigenfield gives $P_Ke_\infty=0$, including the interior pole coordinates. Therefore

$$
\binom{b_\alpha}{z_\alpha}
=q_\infty+LM^\dagger e_\infty
\tag{19}
$$

exists for every incoming amplitude, even at a global matching zero. Define the global homogeneous scattering column $\Psi_{\rm sc}\alpha$ by

$$
\Psi_{\rm sc}\alpha=
\begin{cases}
P_i^{\rm reg}b_\alpha+z_\alpha,&\text{inside }\Sigma,\\
P_e^+b_\alpha+V_e\alpha,&\text{outside }\Sigma.
\end{cases}
\tag{20}
$$

Both values and conormals match. Its outgoing amplitude is the actual finite matrix

$$
\boxed{
S_{\rm gl}\alpha
=S_e\alpha+Rq_\infty+TM^\dagger e_\infty.
}
\tag{21}
$$

The imaginary part of the global Green identity gives $S_{\rm gl}^*S_{\rm gl}=I$, hence unitarity. Adding an eigenfield changes neither incoming nor outgoing amplitude. This construction produces actual global scattering columns; it does not say that they contain the particular selected local germ.

Every admissible global homogeneous field with incoming amplitude $\alpha$ differs from (20) by a homogeneous outgoing field. The latter has zero radiation and is one of the reconstructed eigenfields. Consequently the complete admissible global solution space at this fixed energy is

$$
\boxed{\Psi_{\rm sc}\alpha+\Psi_K n,
\qquad (\alpha,n)\in\mathbb C^m\oplus K.}
\tag{22}
$$

The admissible class is the one already fixed by the outgoing/incoming exterior construction: it excludes independently added growing threshold or closed solutions. Within that class no extra channel is suppressed.

## Finite global germ projector

Restrict the complete value and conormal pairs of (22) to the closed inner boundary:

$$
L_\Gamma(\alpha,n)=\mathcal C_\Gamma(\Psi_{\rm sc}\alpha+\Psi_Kn).
\tag{23}
$$

Use any fixed positive Sobolev inner product on the full trace space $\mathscr Y_\Gamma=H^{1/2}(\Gamma)\oplus H^{-1/2}(\Gamma)$, with the scaled conormal if desired. The matrix $L_\Gamma$ is injective. Indeed a zero complete pair gives a global homogeneous field with zero Cauchy data at $\Gamma$; actual elliptic Cauchy uniqueness makes that field zero. Its incoming amplitude is then zero, and the injective eigenfield reconstruction makes $n=0$.

Thus its finite positive Gram is invertible, and

$$
\boxed{
L_\Gamma^\dagger=(L_\Gamma^*L_\Gamma)^{-1}L_\Gamma^*,
\qquad
\Pi_{\rm gl,\Gamma}=L_\Gamma L_\Gamma^\dagger
}
\tag{24}
$$

is an actual finite-rank projector onto the globally admissible local Cauchy germs. This is a positive trace Gram, not a current Gram. The closed-boundary Green pairing of two homogeneous interior solutions is zero; it cannot be inverted to obtain (24).

For the selected batch-045 field let $s_h=\mathcal C_\Gamma u_h$. Its exact global extension criterion and handoff are

$$
\boxed{
\begin{aligned}
d_{\rm gl,h}&=(I-\Pi_{\rm gl,\Gamma})s_h,\\
d_{\rm gl,h}=0
&\Longleftrightarrow\ u_h\text{ has an admissible global homogeneous extension},\\
\binom{\alpha_h}{n_h}&=L_\Gamma^\dagger s_h,\\
\operatorname{In}(u_h^{\rm gl})&=\alpha_h,
\qquad \operatorname{Out}(u_h^{\rm gl})=S_{\rm gl}\alpha_h.
\end{aligned}}
\tag{25}
$$

The last two lines describe an extension only when the first defect vanishes. If it does not vanish, replacing $s_h$ by $\Pi_{\rm gl,\Gamma}s_h$ changes the local field; it is not a continuation of the selected realization. Cauchy uniqueness proves sufficiency in (25): matching both rows to a global field forces equality with the original local field inside $\Omega_0$.

When (25) is compatible, $\|\operatorname{Out}(u_h^{\rm gl})\|=\|\alpha_h\|$. A nonzero actual radiation witness therefore requires both the exact range condition and $\alpha_h\ne0$. If $\alpha_h=0$, the extension is an eigenfield even if it has the nonzero local higher-pair observation. No entry of the actual range defect or recovered incoming vector is evaluated by the local coefficient calculation.

## Same coefficient versus same field

If one asks only for some global field with the original measured coefficient, define the concrete finite-column operator

$$
A_{\rm in,h}=\Gamma_{2,h}\mathcal C_-
\bigl(\Psi_{\rm sc},\Psi_K\bigr).
\tag{26}
$$

The weaker reachability criterion is

$$
\boxed{a_h\in\operatorname{Ran}A_{\rm in,h}.}
\tag{27}
$$

All original endpoint maps and both Cauchy rows occur in (26). When (27) holds, $A_{\rm in,h}^\dagger a_h$ supplies one global realization, and $\ker A_{\rm in,h}$ describes the remaining freedom. Its outgoing amplitude is $S_{\rm gl}$ applied to the incoming-channel component of that vector. This need not equal the particular local realization used in batch 045. The local observation estimate transfers only after an additional full-pair or paired-detector comparison, not from (27) alone.

Equations (25) and (27) isolate two different unknowns. Neither is an identity matrix obtained by selecting an arbitrary compact forcing source. They are finite-column maps of genuine homogeneous global solutions.

## Conservative standing-wave inclusion

There is a useful exact subspace of (23). Let $\widehat H=\operatorname{Re}\widehat M$, let $L_H$ be its actual Hermitian high-boundary lift, and let $S=\Pi\widehat H L_H$, $F=RL_H$ be the conservative matrix and radiation map of [matched collar transmission](matched-collar-transmission.md). For $y\in\ker S$, put $L_Hy=(b,z)$. Then $\widehat H(b,z)=0$ on every row.

The incoming exterior Poisson map obeys $\Lambda_e^-=(\Lambda_e^+)^*$. Therefore the piecewise field

$$
\Psi_Hy=
\begin{cases}
P_i^{\rm reg}b+z,&\text{inside }\Sigma,\\
\tfrac12(P_e^+b+P_e^-b),&\text{outside }\Sigma
\end{cases}
\tag{28}
$$

is an exact global homogeneous standing-wave field. The pole compatibility and complete conormal matching follow from $\widehat H(b,z)=0$. Its outgoing and incoming amplitudes are $R_+b/2$ and $R_-b/2$. The two optical identities give $R_-^*R_-=R_+^*R_+$, so both norms equal $\|Fy\|/2$. Hence

$$
\mathcal C_\Gamma\Psi_H(\ker S)\subseteq\operatorname{Ran}L_\Gamma,
\qquad
Fy=0\Longleftrightarrow\Psi_Hy\text{ is a genuine eigenfield}.
\tag{29}
$$

This does not make $F$ injective on $\ker S$, and $\ker S$ does not parameterize every global incoming scattering field. It gives an actual standing-wave realization of that particular conservative matching subspace.

## Cap cancellation and quantitative limit

For any compact physical cutoff of the selected exact field, retain the complete source $P(\chi u_h)$. Its exact global radiation and matching defect are zero, as established previously. The present relation explains this at the boundary level: for every actual global adjoint solution, Green's formula on $\Omega_0$ gives

$$
\sum_{\text{all caps and side pieces}}
\bigl(\langle N\xi,\gamma u_h\rangle-
\langle\gamma\xi,Nu_h\rangle\bigr)=0.
\tag{30}
$$

The complete conormal contains the frame derivatives and all high-fast rows. Neither the genuine incoming port (13) nor the projector (24) changes (30). Removing a summand changes the physical problem and introduces its corresponding source or interface jump.

All operators above are actual at the fixed $h,E$, but their norms may depend strongly on the outer interface and the energy. In particular no lower bound for $L_\Gamma^*L_\Gamma$, no bound for the full collar transfer, and no singular-value bound for (26) has been proved uniform as $h\to0$. Thus the local $h^{13/3}$ signal and its $h^{35/8}$ remainder cannot be propagated through these maps by assigning them an unproved $O(1)$ norm.

The new computable targets are the full range defect (25), or the weaker coefficient range test (27), followed by the incoming-channel component. Purely outgoing source-free compatibility has the proved zero-radiation obstruction (12). Genuine incoming compatibility has the exact finite handoff (25), but evaluating it for the selected local source remains open.
