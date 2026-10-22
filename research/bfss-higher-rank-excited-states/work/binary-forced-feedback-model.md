# Binary forced feedback model

Date: 2026-10-22. Batch: 074. Status: an exact realization of the complete forced feedback in the analytic de Branges–Rovnyak and physical Herglotz model spaces, with a quotient norm controlled by the original physical source. The derivation uses polarized forced Green identities and the reverse adjoint cascade. It keeps the direct forced field, every physical component and the original completed source. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) and [passive feedback source](binary-passive-feedback-source.md) were read in full; no old certificate was rerun.

## Physical port

Use the full actual interface and the conventions of [passive feedback source](binary-passive-feedback-source.md). The core conormal is $N_i$, the impedance $Z$ is positive and energy independent, and

$$
\mathcal W=\frac{2}{ih}N_i u,
\qquad
a_\pm=\frac12\bigl(Z^{1/2}\gamma u
\pm Z^{-1/2}\mathcal W\bigr).
\tag{1}
$$

The incoming and outgoing ports are respectively $(a_-,a_+)$ in the core and $(a_+,a_-)$ in the exterior. Let $\mathscr H=\mathscr H_i\oplus\mathscr H_e$ be the entire physical volume space and $\mathcal B$ the actual impedance port space. No child, fast, angular or closed-channel coordinate is removed. All formulas below are first established on the common smooth boundary/volume class and then extended in the actual bounded port and resolvent topologies.

Inner products in the displayed polarized calculations are linear in the first variable. For either domain, write $\operatorname{in}_j u,\operatorname{out}_j u$ for its incoming and outgoing ports. The outward-normal reversal in the exterior gives the same Green identity in both domains:

$$
\langle H_j u,v\rangle-\langle u,H_jv\rangle
=ih\bigl(
\langle\operatorname{in}_j u,\operatorname{in}_j v\rangle
-\langle\operatorname{out}_j u,\operatorname{out}_j v\rangle
\bigr).
\tag{2}
$$

At nonreal energy the exterior fields used here are square-integrable in the entire exterior, so there is no omitted flux term at infinity.

For $z\in\mathbb C_+$, retain the homogeneous Poisson fields $P_j(z)$, reflections $R_j(z)$, and zero-incoming forced resolvents $T_j(z)$:

$$
\begin{aligned}
(H_j-z)P_j(z)a&=0,
&\operatorname{in}_jP_j(z)a&=a,
&\operatorname{out}_jP_j(z)a&=R_j(z)a,\\
(H_j-z)T_j(z)q_j&=q_j,
&\operatorname{in}_jT_j(z)q_j&=0,
&\operatorname{out}_jT_j(z)q_j&=j_j(z)q_j.
\end{aligned}
\tag{3}
$$

Thus $j_j$ is determined by actual forcing, not chosen independently of the physical volume source.

## Polarized forced identity

Apply (2) to $v_z=T_j(z)q$ and $v_w=T_j(w)r$. The exact identity is

$$
\begin{aligned}
&(z-\bar w)\langle v_z,v_w\rangle
+\langle q,v_w\rangle-\langle v_z,r\rangle\\
&\hspace{35mm}=-ih\langle j_j(z)q,j_j(w)r\rangle.
\end{aligned}
\tag{4}
$$

Equivalently, in operator form,

$$
(z-\bar w)T_j(w)^*T_j(z)+T_j(w)^*-T_j(z)
=-ih\,j_j(w)^*j_j(z).
\tag{5}
$$

At $w=z$, this becomes

$$
2\operatorname{Im}T_j(z)
-2\operatorname{Im}z\,T_j(z)^*T_j(z)
=h\,j_j(z)^*j_j(z).
\tag{6}
$$

The volume term in (6) is retained; the forced resolvent is not replaced by its boundary dissipation alone.

For the mixed homogeneous/forced pairing, (2) also gives

$$
(z-\bar w)\langle P_j(z)a,T_j(w)r\rangle
-\langle P_j(z)a,r\rangle
=-ih\langle R_j(z)a,j_j(w)r\rangle.
\tag{7}
$$

These identities fix the sign and scale of the source observation used below.

## Reflected adjoint Poisson field

For $\zeta\in\mathbb C_-$, let $P_j^\dagger(\zeta)b$ be the actual homogeneous solution with its original outgoing port prescribed:

$$
\operatorname{out}_j P_j^\dagger(\zeta)b=b,
\qquad
\operatorname{in}_jP_j^\dagger(\zeta)b
=R_j^\dagger(\zeta)b.
\tag{8}
$$

This is the adjoint impedance problem in the lower half-plane. It is not the original dissipative Poisson problem analytically pushed through its poles. Pairing $P_j(z)a$ with $P_j^\dagger(\bar z)b$ in (2) gives

$$
R_j^\dagger(\bar z)=R_j(z)^*.
\tag{9}
$$

Pairing $T_j(z)q_j$ with the same adjoint field instead gives

$$
\langle q_j,P_j^\dagger(\bar z)b\rangle
=-ih\langle j_j(z)q_j,b\rangle,
\qquad
\boxed{j_j(z)=\frac{i}{h}P_j^\dagger(\bar z)^*.}
\tag{10}
$$

The reflected argument and adjoint in (10) are necessary for analyticity in $z\in\mathbb C_+$.

The lower-half-plane homogeneous Green identity, followed by (9), yields the left analytic kernel

$$
\boxed{
\begin{aligned}
k_{R_j}(z,w)
&:=\frac{I-R_j(z)R_j(w)^*}{-i(z-\bar w)}\\
&=\frac1hP_j^\dagger(\bar z)^*P_j^\dagger(\bar w)
=h\,j_j(z)j_j(w)^*.
\end{aligned}}
\tag{11}
$$

This is the column-valued analytic de Branges–Rovnyak kernel. The earlier right identity

$$
\frac{I-R_j(w)^*R_j(z)}{-i(z-\bar w)}
=\frac1hP_j(w)^*P_j(z)
\tag{12}
$$

remains valid, but its operator ordering does not identify the forced observation map in (10). Passing from (12) to the analytic source model requires the adjoint Poisson problem; it is not a scalar rearrangement of the factors.

## Cascade and direct field

Put

$$
\mathcal R=R_eR_i,
\qquad \mathcal M=I-\mathcal R,
\qquad
\mathcal J(z)=\bigl[\,R_e(z)j_i(z),\ j_e(z)\,\bigr].
\tag{13}
$$

For $q=(q_i,q_e)\in\mathscr H$, the actual drive is exactly

$$
d_q(z)=\mathcal J(z)q
=j_e(z)q_e+R_e(z)j_i(z)q_i.
\tag{14}
$$

The direct forced field and the forward homogeneous cascade are

$$
\begin{aligned}
\mathcal D(z)q
&=\bigl(T_i(z)q_i,
\ T_e(z)q_e+P_e(z)j_i(z)q_i\bigr),\\
\Psi(z)a
&=\bigl(P_i(z)a,\ P_e(z)R_i(z)a\bigr).
\end{aligned}
\tag{15}
$$

The two $a_+$ traces of $\mathcal Dq$ agree. Its core $a_-$ trace is zero and its exterior $a_-$ trace is $d_q$. The two $a_+$ traces of $\Psi a$ also agree, and its $a_-$ mismatch, core minus exterior, is $\mathcal Ma$. Hence

$$
\boxed{
(H_{\rm phys}-z)^{-1}q
=\mathcal D(z)q+\Psi(z)\mathcal M(z)^{-1}d_q(z).
}
\tag{16}
$$

The incoming core port of the full left side is therefore

$$
f_q(z):=a_-\bigl((H_{\rm phys}-z)^{-1}q\bigr)
=\mathcal M(z)^{-1}d_q(z).
\tag{17}
$$

In particular, the exterior term $P_ej_iq_i$ in the direct field cannot be omitted. On a regular real patch it supplies the direct radiation $T_{\rm out}j_iq_i$, in addition to the radiation of $T_eq_e$. The full radiation coefficient remains

$$
\beta_q=\operatorname{Out}(T_eq_e)+T_{\rm out}j_iq_i
+T_{\rm out}R_i\mathcal M^{-1}d_q.
\tag{18}
$$

The left kernel has the same cascade ordering as the actual drive:

$$
\begin{aligned}
k_{\mathcal R}(z,w)
&:=\frac{I-\mathcal R(z)\mathcal R(w)^*}{-i(z-\bar w)}\\
&=k_{R_e}(z,w)
+R_e(z)k_{R_i}(z,w)R_e(w)^*\\
&=\boxed{h\,\mathcal J(z)\mathcal J(w)^*}.
\end{aligned}
\tag{19}
$$

For comparison, define the reverse adjoint cascade in the lower half-plane by

$$
\Theta(\zeta)b
=\bigl(P_i^\dagger(\zeta)R_e^\dagger(\zeta)b,
\ P_e^\dagger(\zeta)b\bigr).
\tag{20}
$$

Equations (9)–(10) imply

$$
\mathcal J(z)=\frac{i}{h}\Theta(\bar z)^*,
\qquad
k_{\mathcal R}(z,w)=\frac1h\Theta(\bar z)^*\Theta(\bar w).
\tag{21}
$$

The reversed order in (20) is essential: the adjoint loop is $R_i^\dagger R_e^\dagger$, not $R_e^\dagger R_i^\dagger$.

## Fixed physical jump

In the upper half-plane retain the physical lift

$$
\mathcal U(z)=\Psi(z)\mathcal M(z)^{-1}.
\tag{22}
$$

Its $a_+$ trace is continuous and its $a_-$ mismatch is the prescribed input $a$. In terms of the usual traces, that means

$$
\Delta\gamma\,\mathcal U(z)a=Z^{-1/2}a,
\qquad
\Delta N_i\,\mathcal U(z)a=-\frac{ih}{2}Z^{1/2}a,
\tag{23}
$$

Here $\Delta$ is core minus exterior with the same $N_i$ orientation. The jumps are independent of $z$.

Fix $z_0\in\mathbb C_+$. The full physical resolvent defines the same fixed-jump field throughout $\mathbb C\setminus\mathbb R$:

$$
\boxed{
\mathcal U(z)=\mathcal U(z_0)
+(z-z_0)(H_{\rm phys}-z)^{-1}\mathcal U(z_0).
}
\tag{24}
$$

The added term has matched physical traces. It cancels the volume defect of $\mathcal U(z_0)$ at energy $z$, without changing (23). Uniqueness follows because the difference of two such fields would be a global nonreal homogeneous physical solution. Thus (24), rather than a continuation of the separate dissipative pieces, defines the reflected field $\mathcal U(\bar z)$ used below.

The adjoint cascade $\Theta(\bar z)b$ has continuous $a_+$ and $a_-$ mismatch

$$
\bigl(R_i(z)^*R_e(z)^*-I\bigr)b
=-\mathcal M(z)^*b.
$$

Comparison with (23)–(24) gives

$$
\Theta(\bar z)=-\mathcal U(\bar z)\mathcal M(z)^*.
\tag{25}
$$

Substituting this identity into (21) proves the exact physical source formula

$$
\boxed{
\mathcal M(z)^{-1}d_q(z)
=-\frac{i}{h}\mathcal U(\bar z)^*q.
}
\tag{26}
$$

There is also a direct global Green proof. Pair the full glued forced field $v=(H_{\rm phys}-z)^{-1}q$ with $\mathcal U(\bar z)a$, sum the two domain identities (2), and use the continuity of both ports of $v$. The continuous $a_+$ trace of $\mathcal U$ cancels, while its $a_-$ jump is $a$. Therefore

$$
\langle q,\mathcal U(\bar z)a\rangle
=ih\langle a_-(v),a\rangle,
$$

which is (26). This pairing uses the entire field (16), including its direct forced part. There is no extra direct term in (26) after that complete gluing. Applying the pairing only to the feedback homogeneous field would not give (26).

## Analytic model norm

Let $\mathcal H(\mathcal R)$ be the analytic reproducing-kernel Hilbert space with kernel (19). The Hardy normalization used here has kernel $i/(z-\bar w)$ and squared norm $(2\pi)^{-1}\int\|g(E)\|^2\,dE$. The kernel factorization by the physical coefficient map $\sqrt h\,\mathcal J(z)$ gives

$$
\boxed{
d_q\in\mathcal H(\mathcal R),
\qquad
\|d_q\|_{\mathcal H(\mathcal R)}
\le h^{-1/2}\|q\|_{\mathscr H}.
}
\tag{27}
$$

This is stronger than assigning an arbitrary Hardy function to the drive: it supplies a coefficient in the original physical volume Hilbert space, with its physical norm. The observation map can have a kernel, so equality with the full norm of every $q$ is not asserted.

Use the same Cayley function as before,

$$
\mathcal F(z)=i(I+\mathcal R(z))\mathcal M(z)^{-1}.
$$

The left multiplication identity is

$$
\boxed{
K_{\mathcal F}(z,w)
:={\mathcal F(z)-\mathcal F(w)^*\over z-\bar w}
=2\mathcal M(z)^{-1}k_{\mathcal R}(z,w)\mathcal M(w)^{-*}.
}
\tag{28}
$$

It follows by multiplying the numerator on the left by $\mathcal M(z)$ and on the right by $\mathcal M(w)^*$, giving $2i(I-\mathcal R(z)\mathcal R(w)^*)$. It does not interchange $\mathcal R(z)$ and $\mathcal R(w)^*$.

Combining (19), (26) and (28) gives the analytic physical feature factorization

$$
\boxed{
K_{\mathcal F}(z,w)
=\frac2h\mathcal U(\bar z)^*\mathcal U(\bar w).
}
\tag{29}
$$

This has the left analytic ordering required for its column-valued RKHS. The previous right-lift identity is

$$
K_{\mathcal F}(z,w)=\frac2h\mathcal U(w)^*\mathcal U(z).
\tag{30}
$$

Their agreement is an actual physical resolvent fact. Equation (24) implies, with $U_0=\mathcal U(z_0)$,

$$
\begin{aligned}
\mathcal U(w)^*\mathcal U(z)
&=U_0^*(H_{\rm phys}-\bar z_0)
(H_{\rm phys}-\bar w)^{-1}(H_{\rm phys}-z)^{-1}
(H_{\rm phys}-z_0)U_0\\
&=\mathcal U(\bar z)^*\mathcal U(\bar w),
\end{aligned}
\tag{31}
$$

where the expressions are defined by the bounded spectral multipliers in (24). The two full physical resolvents commute. No analogous commutation of the two reflection factors is used.

Define only the model observation subspace at this stage,

$$
\mathscr H_{\rm obs}
=\overline{\operatorname{span}}
\{\mathcal U(\bar z)a: z\in\mathbb C_+,\ a\in\mathcal B\},
\qquad P_{\rm obs}\text{ its orthogonal projection}.
\tag{32}
$$

The standard feature-space quotient construction, applied to (29), gives the exact norm

$$
\boxed{
f_q=\mathcal M^{-1}d_q\in\mathcal H(\mathcal F),
\qquad
\|f_q\|_{\mathcal H(\mathcal F)}
=\frac{\|P_{\rm obs}q\|}{\sqrt{2h}}
\le\frac{\|q\|}{\sqrt{2h}}.
}
\tag{33}
$$

Indeed the feature operator is $\sqrt{2/h}\,\mathcal U(\bar z)^*$, and the coefficient for (26) is $-i q/\sqrt{2h}$. Its minimal norm is obtained by projection onto (32). By (25), multiplication by the invertible $\mathcal M(z)^*$ does not change the pointwise ranges spanning this observation subspace. Thus the corresponding exact norm in (27) is $\|P_{\rm obs}q\|/\sqrt h$, and the Cayley multiplier $g\mapsto\sqrt2\mathcal M^{-1}g$ is an isometry from $\mathcal H(\mathcal R)$ onto $\mathcal H(\mathcal F)$.

Calling (32) a reducing or spectrally cyclic subspace requires an additional argument. The companion [feedback spectral criterion](binary-feedback-spectral-criterion.md) supplies the reducing and point-spectrum visibility arguments. The model membership and quotient norm (33) do not need those assertions.

## Spectral measure and complete source

The fixed-jump formula gives a physical spectral realization without removing a threshold or pole. Let $P_H(d\lambda)$ be the spectral measure of the complete self-adjoint physical Hamiltonian. Weakly on the port space, define

$$
d\Sigma(\lambda)
=\frac2h|\lambda-z_0|^2U_0^*P_H(d\lambda)U_0.
\tag{34}
$$

For each fixed port vector this is a positive measure with the usual $(1+\lambda^2)^{-1}$ integrability. Equations (29)–(31) give

$$
\boxed{
K_{\mathcal F}(z,w)
=\int_{\mathbb R}
\frac{d\Sigma(\lambda)}{(\lambda-z)(\lambda-\bar w)}.
}
\tag{35}
$$

The possible constant Hermitian term in the Herglotz function is immaterial for its model kernel. In this physical realization there is no additional positive linear term: (24) implies $\mathcal U(i\eta)a\to0$ for every fixed $a$ as $\eta\to\infty$, by the spectral theorem. Formula (35) already accounts for the complete kernel.

Every physical positive eigenvalue remains eligible to contribute the positive atom

$$
\Sigma(\{\lambda\})
=\frac2h|\lambda-z_0|^2U_0^*P_H(\{\lambda\})U_0.
\tag{36}
$$

This formula does not infer absence of an eigenprojection when a particular observation or source has zero coupling. Such a conclusion requires a separate visibility argument. The continuous part includes the whole threshold tower; no nonthreshold LAP estimate was used in (24), (33) or (35).

For the unchanged completed physical source $q=e_{0,h}$, the accepted bound $\|e_{0,h}\|\le Ch^5$ therefore gives

$$
\|\mathcal M^{-1}d_{e_{0,h}}\|_{\mathcal H(\mathcal F)}
\le Ch^{9/2}.
\tag{37}
$$

For each actual time slice of the same full coherent defect, $\|F_{0,h}(t)\|\le Ch^6(1+t)^{-3}$ gives

$$
\|\mathcal M^{-1}d_{F_{0,h}(t)}\|_{\mathcal H(\mathcal F)}
\le Ch^{11/2}(1+t)^{-3}.
\tag{38}
$$

The fixed vector $e_{0,h}$ already contains every retained history, the early core contribution and the noncompact completed-wave contribution. Equations (16), (26) and (33) apply to that vector without replacing it by a selected component. The source restriction $q=(q_i,q_e)$ is only the orthogonal domain decomposition used to solve the actual forced problem.

There is a separate distinction for an energy-dependent half-transform of the histories. An expression $z\mapsto\mathcal M(z)^{-1}d_{\widehat F(z)}(z)$ is not covered by (33) merely by inserting $\widehat F(z)$ in place of the fixed coefficient $q$. In particular, multiplication by $e^{izt/h}$ is not automatically a contraction of $\mathcal H(\mathcal F)$. The exact identity

$$
(H_{\rm phys}-z)^{-1}e^{itH_{\rm phys}/h}
=e^{itz/h}(H_{\rm phys}-z)^{-1}
+\frac{i}{h}\int_0^t
e^{i(t-s)z/h}e^{isH_{\rm phys}/h}\,ds
\tag{39}
$$

exhibits the additional direct history term when one passes between those two descriptions. Using the fixed complete physical $e_{0,h}$ in (37) retains it automatically.

The new conclusion is physical model-space membership with the exact norm (33), not an ordinary Hardy multiplier bound for $\mathcal M^{-1}$, a pointwise real-axis estimate, or a bound that deletes positive atoms. Those further questions must use the actual physical Herglotz measure (34) and the complete coefficient, including its direct field.
