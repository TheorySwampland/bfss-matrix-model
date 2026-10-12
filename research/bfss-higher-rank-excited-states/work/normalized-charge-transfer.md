# Normalized charge transfer

Date: 2026-10-12. Status: abstract operator derivation and its application to the scalar extraction estimate; not independently reviewed.

## Result

A first-order charge-intertwining error controls the normalized charges on any fixed positive source-energy window. No target spectral gap, second-order operator error, or commutator estimate for a square root is needed. The same identity controls the nonlocal normalized-charge commutator with a slowly varying spatial cutoff.

Consequently an exactly rotation-equivariant scalar extraction transfers the exact superspin projector to the channel projector, with an error tending to zero. Applied to a fixed positive-energy Weyl sequence, it also produces a channel form Weyl sequence. This removes the functional-calculus obstruction to a sharp superspin exterior comparison. Global geometric localization and the channel threshold calculation remain separate inputs.

The BFSS inputs are the common charge domain and square identity recorded in [the superspin construction](superspin-route.md), and the signed first-order identity underlying [the scalar projection estimate](positive-energy-projection.md), especially its equations (7)–(10). The local quadratic-form inequality alone would not imply the first-order hypothesis used here.

## First-order lemma

Let $A$ and $B$ be self-adjoint operators on Hilbert spaces $\mathcal H$ and $\mathcal K$, respectively. Let $L:\mathcal H\to\mathcal K$ be bounded, with

$$
L D(A)\subset D(B),\qquad F=BL-LA,
$$

and assume that, for $u\in D(A)$,

$$
\|Fu\|\le \epsilon\|Au\|+\eta\|u\|.
\tag{1}
$$

Set $c=\operatorname{sgn}(A)$, $s=\operatorname{sgn}(B)$, both equal to zero on their respective kernels. For $0<a\le b<\infty$, write

$$
P=\mathbf1_{[a,b]}(A^2),\qquad f=\epsilon\sqrt b+\eta.
$$

Then

$$
\boxed{
\|(sL-Lc)P\|\le\frac{2f}{\sqrt a}.
}
\tag{2}
$$

The target zero-energy leakage obeys the sharper bound

$$
\boxed{
\|\mathbf1_{\{0\}}(B^2)LP\|\le\frac f{\sqrt a}.
}
\tag{3}
$$

### Proof

Regard $Y=(sL-Lc)P$ as a map from $P\mathcal H$ to $\mathcal K$, and put $C=|A|\vert_{P\mathcal H}\ge\sqrt a$. Directly using $sB=Bs=|B|$ and $cA=Ac=|A|$ gives the Sylvester identity

$$
|B|Y+YC=(F-sFc)P.
\tag{4}
$$

Every term is a bounded operator on the indicated source band. In particular, $LP$ and $LcP$ have range in $D(B)$, and $BLP=FP+LAP$ is bounded. The band need not reduce $L$ or $B$.

Differentiate $e^{-t|B|}Ye^{-tC}$ and integrate from zero to infinity. Its norm tends to zero at infinity because $C\ge\sqrt a$, even if $|B|$ has spectrum accumulating at zero. Thus

$$
Y=\int_0^\infty e^{-t|B|}(F-sFc)P e^{-tC}\,dt.
\tag{5}
$$

The integral converges in operator norm. Since $c$ preserves $P\mathcal H$, both $FP$ and $FcP$ have norm at most $f$, proving (2).

If $Q_0=\mathbf1_{\{0\}}(B^2)$, then $Q_0F=-Q_0LA$. Consequently

$$
Q_0LP=-Q_0Fc|A|^{-1}P,
$$

which proves (3). All inverse powers here are bounded on the fixed positive source band.

## Cutoff commutator

Take $B=A$, $L=\chi$, where $\chi$ is a bounded multiplication operator preserving $D(A)$ and $[A,\chi]$ is bounded. Equation (2) gives

$$
\boxed{
\|[\operatorname{sgn}(A),\chi]\mathbf1_{[a,b]}(A^2)\|
\le\frac{2}{\sqrt a}\|[A,\chi]\|.
}
\tag{6}
$$

This bound allows the output spectrum to reach zero. In particular, it does not require a spectral gap for the full Hamiltonian.

For the first-order BFSS charges and a smooth scalar cutoff $\chi_R(X)$, the potential multipliers commute with $\chi_R$. The charge commutator is a bounded Clifford multiplier with norm at most $C\|\nabla\chi_R\|_\infty$. Hence on a fixed positive energy band

$$
\|[c_\alpha,\chi_R]P\|
\le C_a\|\nabla\chi_R\|_\infty.
\tag{7}
$$

A radial cutoff on scale $R$ gives $O(R^{-1})$. A relative internal-size cutoff on physical scale $R\delta_R$ gives $O((R\delta_R)^{-1})$, so one needs $R\delta_R\to\infty$. Finite products satisfy the corresponding bound with the number of factors as an additional constant: every normalized charge preserves the same source energy band.

## Local scalar extraction

Now let $D_\alpha^2=H$ and $S_\alpha^2=K$ be two systems of sixteen self-adjoint charges with the common form domain in each system. Let $T_R$ be the scalar extraction on a $2+1$ neighborhood. It is bounded, independent of $\alpha$, and exactly intertwines physical rotations. Extend it by the chosen local coordinate identification, and take a smooth invariant cutoff $\chi_R$ supported strictly inside its domain of definition. Put

$$
L_R=T_R\chi_R.
$$

Assume the local signed charge estimate

$$
\|(S_\alpha T_R-T_RD_\alpha)u\|
\le a_R\|H^{1/2}u\|+b_R\|u\|
\tag{8}
$$

for chart-supported form-domain vectors, uniformly in $\alpha$, and let

$$
\|T_R\|\le M_T,\quad \|\chi_R\|\le M_\chi,
\quad \max_\alpha\|[D_\alpha,\chi_R]\|\le\kappa_R.
$$

The domain statement in (8) includes $T_Ru\in D(K^{1/2})$. Multiplication by $\chi_R$ preserves the source charge domain. Therefore $L_R$ is a globally defined bounded map with first-order defect

$$
F_{\alpha,R}=S_\alpha L_R-L_RD_\alpha
=(S_\alpha T_R-T_RD_\alpha)\chi_R
+T_R[D_\alpha,\chi_R],
$$

and

$$
\|F_{\alpha,R}u\|
\le a_RM_\chi\|H^{1/2}u\|
+\bigl(a_R\kappa_R+b_RM_\chi+M_T\kappa_R\bigr)\|u\|.
\tag{9}
$$

This is the hypothesis of the first-order lemma. In the scalar projection calculation, (8) follows by retaining the signed projected charge identity: the projected fast term is $O(\delta_R)(\|H^{1/2}u\|+\|u\|)$, while the physical projected remainder and scalar-bra derivative vanish with $R$. In particular one may take

$$
a_R=O(\delta_R+R^{-3/2}),\qquad
b_R=O(\delta_R+R^{-1}).
$$

The intrinsic moving slice has the same estimates. With $\delta_R\to0$ and $R\delta_R\to\infty$, suitable invariant cutoffs give $a_R,b_R,\kappa_R\to0$.

On $P=\mathbf1_{[a,b]}(H)$, define

$$
f_R=a_RM_\chi\sqrt b+a_R\kappa_R+b_RM_\chi+M_T\kappa_R.
$$

Equations (2) and (3) now give, simultaneously for all sixteen charges,

$$
\|(s_\alpha L_R-L_Rc_\alpha)P\|
\le\frac{2f_R}{\sqrt a}\longrightarrow0,
\qquad
\|\mathbf1_{\{0\}}(K)L_RP\|
\le\frac{f_R}{\sqrt a}\longrightarrow0.
\tag{10}
$$

Here $c_\alpha=\operatorname{sgn}(D_\alpha)$ and $s_\alpha=\operatorname{sgn}(S_\alpha)$. The first inequality is uniform over the entire fixed source energy band, not merely over a prepared oscillator ansatz.

## Superspin projector

Remove the target kernel by setting

$$
R_R=\mathbf1_{(0,\infty)}(K)L_R.
$$

The difference $(R_R-L_R)P$ tends to zero by (10), and $R_R$ exactly intertwines physical rotations because both of its factors do. On the two positive-energy spaces, the normalized charges represent $\mathrm{Cl}_{16}$ and define the Clifford spin representations $V_c(g)$ and $V_s(g)$ used in [the superspin construction](superspin-route.md).

For any Clifford word $I$ of length $m$, telescoping (10) gives

$$
\|(s_I R_R-R_Rc_I)P\|
\le\frac{2m f_R}{\sqrt a}.
\tag{11}
$$

The universal Clifford algebra is finite dimensional. Each $V(g)$ has an expansion in its fixed monomial basis, with coefficients uniformly bounded for $g\in\operatorname{Spin}(9)$. Thus

$$
\sup_g\|(V_s(g)R_R-R_RV_c(g))P\|\longrightarrow0.
\tag{12}
$$

Write $U$ and $U_s$ for physical rotations, and $W=V_c^{-1}U$, $W_s=V_s^{-1}U_s$ for superspin. The same group element commutes with its Clifford implementation, so one can equivalently write $W(g)=U(g)V_c(g)^{-1}$. Exact equivariance of $R_R$ and (12) therefore imply

$$
\sup_g\|(W_s(g)R_R-R_RW(g))P\|\longrightarrow0.
\tag{13}
$$

No estimate on a varying family $U(g)\psi_R$ is hidden here: applying $U_s(g)$ after the normalized-charge intertwining at $g^{-1}$ directly gives (13).

Haar integration yields, for every fixed superspin label $\lambda$,

$$
\boxed{
\|(P^{W_s}_\lambda R_R-R_RP^W_\lambda)P\|
\longrightarrow0.
}
\tag{14}
$$

If the local extraction and cutoff also intertwine color conjugation, its projector is transmitted exactly and can be included in (14). A constant fast-line sign is absorbed in the fixed channel convention. The character-integral argument above only treats fixed $\lambda$. The subsequent [uniform Clifford transfer](uniform-clifford-transfer.md) replaces it with an exact finite Clifford average: the operator mismatch in (14) is at most $32f_R/\sqrt a$, uniformly over all labels, and exact-sector leakage is at most $16f_R/\sqrt a$. On a complete exact-eigenstate charge orbit it also gives a squared-defect bound without a source-band hypothesis.

## Form Weyl transfer

Fix $E>0$ in the interior of $[a,b]$, and let $\psi_R\in P\mathcal H$ be normalized with

$$
\rho_R=\|(H^{1/2}-\sqrt E)\psi_R\|\longrightarrow0.
\tag{15}
$$

An ordinary operator Weyl sequence at $E$ can be put in this fixed band without changing it in norm or losing its exact reducing symmetry label. A form Weyl sequence can also be cut to this band: the function $(t-E)^2/(1+t)$ is bounded below away from zero outside the band, and on the band it controls $(\sqrt t-\sqrt E)^2$.

Let $y_R=L_R\psi_R$ and $z_R=L_Rc_\alpha\psi_R$. Since the normalized charge preserves the source band and commutes with $H$,

$$
S_\alpha y_R=\sqrt E\,z_R+e_R,
\qquad
S_\alpha z_R=\sqrt E\,y_R+e'_R,
\tag{16}
$$

with

$$
\|e_R\|,\|e'_R\|
\le \|L_R\|\rho_R+f_R=:d_R\longrightarrow0.
$$

For every $v\in D(K^{1/2})$, use the closed charge form, rather than differentiating an error vector:

$$
|q_K(y_R,v)-E\langle y_R,v\rangle|
\le d_R\bigl(\|K^{1/2}v\|+\sqrt E\|v\|\bigr).
\tag{17}
$$

Equivalently, if $\mu_{y_R}^K$ is the target spectral measure,

$$
\int_0^\infty\frac{(t-E)^2}{1+t}\,d\mu_{y_R}^K(t)
\le(1+E)d_R^2\longrightarrow0.
\tag{18}
$$

Every finite Clifford-multiplied source sequence satisfies the same bound. No assertion that $L_R\psi_R\in D(K)$, or that $KL_R-L_RH$ is small in norm, has been used.

Suppose additionally that $\psi_R=P^W_\lambda\psi_R$ and the localized source mass has positive lower limit. The norm-retention estimate for scalar extraction gives

$$
\|y_R\|^2=\|\chi_R\psi_R\|^2+o(1),
\qquad \liminf_R\|y_R\|>0.
$$

By (10) and (14),

$$
\widehat y_R=P^{W_s}_\lambda\mathbf1_{(0,\infty)}(K)y_R
=y_R+o(1)
$$

in norm. Both target projections reduce $K$, so they preserve (18). After normalization, $\widehat y_R$ is a channel form Weyl sequence at exactly $E$ in the exact target superspin sector. In particular

$$
E\ge\inf\sigma\left(K\vert_{\mathcal K^+_\lambda}\right).
\tag{19}
$$

If the extracted relative-center support escapes to infinity, the sequence is weakly null before projection, and fixed target projections preserve weak convergence. It then proves membership in the channel essential spectrum. The local comparison only needs (19).

This implication retains the exact channel label, including its unshifted representation constraint. It does not by itself prove that a $2+1$ localization captures all escaping mass; that is the global exterior-localization problem. It also does not establish binding below the resulting threshold or any positive full-operator eigenvalue.
