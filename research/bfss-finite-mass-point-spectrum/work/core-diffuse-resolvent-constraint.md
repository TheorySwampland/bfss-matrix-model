# Actual resolvent constraint and mixed position response

## Result

The actual regularized charge branch from the [charge-band theorem](core-diffuse-charge-band.md) satisfies a stronger constraint than previously established. Both its common source and its sixteen charge entries obey the joint constraint at the natural scale $\sqrt h$, in the actual form norm:

$$
\boxed{
\|Ba\|_{\mathcal H_{\mathsf A}}
+\sum_{\alpha=1}^{16}\|Bt_\alpha\|_{\mathcal H_{\mathsf A}}
\le C\sqrt h.
}
\tag{1}
$$

Here $\mathsf A=L/h$, $\mathsf R=(1+\mathsf A)^{-1}$, $B=\Phi+2U$, and

$$
w=G\chi u,\qquad z=\frac{Bw}{\sqrt h},\qquad
r_\alpha=\frac{Q_\alpha(Bw)}h,
\qquad a=\eta\mathsf Rz,\qquad
t_\alpha=\eta\mathsf Rr_\alpha.
\tag{2}
$$

The original packet, observation and native Hamiltonian are exactly those of the preceding theorem. In particular $u$ is a unit vector in the original global or full native Dirichlet spectral interval $[0,C_0h^{5/3}]$. The real cutoff $\eta$ has fixed separated balanced buffers around the support of $w$. Choosing these buffers does not change the original observation. The form norm is $\|f\|_{\mathcal H_{\mathsf A}}^2=\|f\|^2+q_L[f]/h$.

When $\|w\|$ stays bounded below, the common source and each regularized charge remain nonvanishing. A mixed position and potential-charge Ward identity then proves that the scale in (1) is necessary: for each $f=a,t_\alpha$,

$$
\boxed{
c\le\left\|\frac{Bf}{\sqrt h}\right\|
\le\left\|\frac{Bf}{\sqrt h}\right\|_{\mathcal H_{\mathsf A}}
\le C.
}
\tag{3}
$$

Thus the normalized constraint of these actual descendants is itself a nonzero vector with bounded actual form energy at scale $h$. A localized position Clifford multiplier also has a nonvanishing commutator with the same actual resolvent on the common source. Its leading term is a controlled potential-charge response, rather than a scalar-cutoff error.

These fifty-fifth-batch direct derivations are pending independent review. They give a stronger actual constrained branch and a quantitative normal-position response. They do not replace the whole transverse gradient by the common-source energy, bound the output-band dimension, or prove that the original diffuse observation is nonvanishing.

## Convention and accepted input

Throughout this note

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad x=|y|,\\
L=-h^2\Delta_y+2\Phi+2U,\qquad U=s^2v,\qquad B=\Phi+2U,\\
S_\alpha=Q_\alpha/\sqrt h,\qquad Y=B/\sqrt h.
\end{gathered}
\tag{4}
$$

All support regions below lie in a fixed compact interior annulus and a fixed balanced frequency region $s\mu(y)\le M$. Constants may depend on these fixed regions. In particular $B$, $U$ and the potential-charge multipliers are bounded there. All physical spin types and both fermion parities remain.

The accepted [transverse-control theorem](core-diffuse-transverse-control.md) and charge-band theorem supply

$$
\begin{gathered}
\|z\|_{\mathcal H_{\mathsf A}}+\sum_\alpha\|r_\alpha\|\le C,
\qquad \|Br_\alpha\|\le C\sqrt h,\\
\|a\|_{\mathcal H_{\mathsf A}}+\sum_\alpha\|t_\alpha\|_{\mathcal H_{\mathsf A}}\le C.
\end{gathered}
\tag{5}
$$

The norm lower bounds for $a,t_\alpha$ follow under $\|w\|\ge b_0>0$ from their already established actual spectral capture. No form bound for the unregularized $r_\alpha$ is inserted.

The sharp compact commutator estimate in the transverse-control theorem gives, after writing $q_L[f]=h q_{\mathsf A}[f]$,

$$
\boxed{
\|[S_\alpha,B]f\|
\le C\sqrt h\,\|f\|_{\mathcal H_{\mathsf A}}.
}
\tag{6}
$$

Indeed its squared estimate divided by $h$ is bounded by
$C(h\|f\|^2+h\|f\|\sqrt{q_{\mathsf A}[f]}+h^{3/2}q_{\mathsf A}[f])$.
Polarizing the charge form therefore gives the local form-dual estimate

$$
\|[\mathsf A,B]\|_{\mathcal H_{\mathsf A}\to
\mathcal H_{\mathsf A}'}\le C\sqrt h.
\tag{7}
$$

Both arguments in (7) are localized to the stated balanced region. This is not an assertion that the unbounded multiplier $B$ has this global operator norm.

## Buffered actual resolvent

For real scalar cutoffs with $|\nabla\eta_j|\le Cs$, put $\kappa=\sqrt h\,s$. The charge product rule gives

$$
\|[\mathsf A,\eta_j]\|_{\mathcal H_{\mathsf A}\to
\mathcal H_{\mathsf A}'}\le C\kappa,
\qquad \kappa^2=hs^2=N^{-1}=O(\sqrt h).
\tag{8}
$$

Suppose $f$ is supported in the innermost region and the cutoffs have successively separated transition regions. Iterating the actual resolvent identity gives, for each fixed number $m$ of buffers,

$$
\|(1-\eta_m)\mathsf R f\|_{\mathcal H_{\mathsf A}}
\le C_m\kappa^m\|f\|.
\tag{9}
$$

To see the iteration without second derivatives, use $\eta_jf=f$ to write
$(1-\eta_j)\mathsf Rf=-\mathsf R[\mathsf A,\eta_j]\mathsf Rf$.
The form commutator is supported where $\nabla\eta_j$ is supported. Its form-dual norm is at most $C\kappa$ times the form norm of an enclosing local cutoff of $\mathsf Rf$. For the next transition that enclosing cutoff is supported outside the preceding buffer. This proves (9) inductively. The cutoffs act on the native form space, so the argument applies to both original realizations.

Two buffers improve the localization and common-source comparisons to

$$
\boxed{
\begin{aligned}
\|t_\alpha-\mathsf Rr_\alpha\|_{\mathcal H_{\mathsf A}}
+\|a-\mathsf Rz\|_{\mathcal H_{\mathsf A}}&\le C\sqrt h,\\
\|t_\alpha-S_\alpha a\|&\le C\sqrt h.
\end{aligned}
}
\tag{10}
$$

For the last line use the accepted [interior native charge interface](core-negative-charge-transfer.md#passing-through-the-true-native-charge), whose radial-cutoff error is $O(\sqrt h)$. The additional term $[S_\alpha,\eta]\mathsf Rz$ is supported in a separated transition and is $O(\kappa^2)$. Only its $L^2$ norm is needed; no second derivative of the frequency cutoff or form bound for $S_\alpha a$ is asserted.

A useful constraint version holds for any compact supported $f$ with $Bf\in L^2$:

$$
\boxed{
\|B\eta\mathsf Rf-\eta\mathsf R(Bf)\|_{\mathcal H_{\mathsf A}}
\le C\sqrt h\,\|f\|.
}
\tag{11}
$$

Choose a larger balanced cutoff $\psi=1$ near $\operatorname{supp}\eta$. The bounded multiplier $\psi B$ has
$[S_\alpha,\psi B]=\psi[S_\alpha,B]+[S_\alpha,\psi]B$.
The first term costs $O(\sqrt h)$ by (6). In the form commutator with $\mathsf A$, every cutoff term contains either the input or its charge on the transition of $\psi$. That local form norm for $\mathsf Rf$ is $O(\kappa)$ by one intervening buffer. Its additional cutoff coefficient costs $\kappa$, so
$\|[\mathsf A,\psi B]\mathsf Rf\|_{\mathcal H_{\mathsf A}'}\le C\sqrt h\|f\|$.
Now use
$\psi B\mathsf Rf-\mathsf R(Bf)=\mathsf R[\mathsf A,\psi B]\mathsf Rf$
and multiply by $\eta$. This proves (11). The buffer is essential for avoiding the earlier $h^{1/4}$ loss.

## Strong constraint of the common source

Apply (11) to $f=r_\alpha$. Since $\|Br_\alpha\|\le C\sqrt h$,

$$
\|Bt_\alpha\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.
\tag{12}
$$

Equation (10), boundedness of $B$ on the support and (6) then give

$$
\|B S_\alpha a\|\le C\sqrt h,
\qquad
\|S_\alpha(Ba)\|
\le\|B S_\alpha a\|+\|[S_\alpha,B]a\|
\le C\sqrt h.
\tag{13}
$$

Consequently $q_L[Ba]\le Ch^2$. The actual radial pairing used in the transverse-control theorem now improves the norm of $Ba$ as well. With $\mathcal C=B/x$ and bounded radial potential Clifford multiplier $b_\alpha$, that pairing is

$$
\begin{aligned}
2\|\mathcal C a\|^2-2h\operatorname{Re}\langle\mathcal C a,b_\alpha a\rangle
={}&-\operatorname{Re}\langle q_\alpha(Ba),b_\alpha a\rangle\\
&-\operatorname{Re}\langle b_\alpha Ba,q_\alpha a\rangle.
\end{aligned}
\tag{14}
$$

Here the radial charge has the same norm as the Cartesian charge. Retaining the new $q_L[Ba]\le Ch^2$ bound in (14), and using $q_L[a]\le Ch$, gives

$$
\|Ba\|^2\le Ch+C\sqrt h\,\|Ba\|,
\qquad
\|Ba\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.
\tag{15}
$$

Equations (12) and (15) prove (1). This improvement uses the constrained complete charge row, rather than an assumed stronger bound on the original $Bz$.

## Mixed position and potential charge

Let $P_\alpha$ denote the complete potential part of $Q_\alpha$, and let $R_\alpha$ be the radial position Clifford multiplier. Define

$$
\begin{gathered}
P_\alpha=c(s b(y)e_\alpha),\qquad R_\alpha=c(E(y)e_\alpha),\\
\mathcal D=h(y\cdot\nabla+9d/2),\qquad
X=\mathcal D/\sqrt h,\qquad J=-iX,\qquad
C_\alpha=iR_\alpha P_\alpha.
\end{gathered}
\tag{16}
$$

The skew operator is $X$; $J$ is its Hermitian momentum convention. The physical same-charge identities are

$$
\begin{gathered}
R_\alpha^2=x^2I,\qquad P_\alpha^2=2UI,
\qquad \{R_\alpha,P_\alpha\}=0,\\
\{S_\alpha,R_\alpha\}=2J,
\qquad \{S_\alpha,P_\alpha\}=2Y,\\
C_\alpha^*=C_\alpha,\qquad C_\alpha^2=2x^2U I.
\end{gathered}
\tag{17}
$$

For the potential anticommutator, write $Q_\alpha=Q_{\mathrm{kin},\alpha}+P_\alpha$. The physical identity $Q_\alpha^2=L$, together with $Q_{\mathrm{kin},\alpha}^2=-h^2\Delta$ and $P_\alpha^2=2U$, gives $\{Q_{\mathrm{kin},\alpha},P_\alpha\}=2\Phi$. Thus the second anticommutator in (17) has the full $B=\Phi+2U$ coefficient.

The corresponding mixed commutators are

$$
\begin{gathered}
[\mathsf A,R_\alpha]=-2i\sqrt h S_\alpha+6iP_\alpha,\qquad
[S_\alpha,X]=\sqrt h S_\alpha-3P_\alpha,\\
[X,Y]=\sqrt h Y+6U,\qquad
[\mathsf A,X]=2\sqrt h\mathsf A-6Y,\\
[Y,R_\alpha]=2i\sqrt h P_\alpha,\qquad
[Y,P_\alpha]=-i\sqrt h\,c(E(\nabla U)e_\alpha).
\end{gathered}
\tag{18}
$$

These follow directly from the homogeneous Cartesian operator in (4), the Yukawa Clifford commutator and dilation. They are interior identities, not commutation statements for a Dirichlet charge and a spectral projection.

There is a useful exact positive-form identity retaining its signed spin contribution:

$$
\boxed{
q_{\mathsf A}[R_\alpha f]
=\|xS_\alpha f\|^2+6\langle f,C_\alpha f\rangle.
}
\tag{19}
$$

Indeed move one $R_\alpha$ through $\mathsf A$ and use $R_\alpha^2=x^2$. The scalar product-rule term from $[S_\alpha,x^2]=-2i\sqrt h R_\alpha$ cancels the $-2i\sqrt h S_\alpha$ term in (18); the remaining term is exactly $6C_\alpha$. In particular, if $x\le\rho$ and
$\langle f,C_\alpha f\rangle\le-\gamma\|f\|^2$ with $\gamma>0$, then

$$
\boxed{\ q_{\mathsf A}[f]\ge6\gamma\rho^{-2}\|f\|^2.\ }
\tag{20}
$$

This is a genuine conditional coercive estimate for a specified spin polarization. It is not a uniform sign statement for $C_\alpha$ or the full transverse angular correction.

Put $p_*^2=\sup 2U$ on the fixed balanced support. Equations (17) and (19) imply

$$
\|Jf\|^2
\le\frac12\bigl(q_{\mathsf A}[R_\alpha f]+\|R_\alpha S_\alpha f\|^2\bigr)
\le\rho^2q_{\mathsf A}[f]+3\rho p_*\|f\|^2.
\tag{21}
$$

Thus the normal momentum is controlled by the actual form, with the spin term retained in its derivation. The position multiplier preserves that form. If in addition $Yf$ is bounded, the potential charge does too:

$$
\begin{aligned}
q_{\mathsf A}[P_\alpha f]
&=\|2Yf-P_\alpha S_\alpha f\|^2
\le8\|Yf\|^2+2p_*^2q_{\mathsf A}[f],\\
\|YP_\alpha f\|
&\le p_*\|Yf\|+C\sqrt h\,\|f\|_{\mathcal H_{\mathsf A}},\\
\|YR_\alpha f\|
&\le\rho\|Yf\|+2\sqrt h\,\|P_\alpha f\|.
\end{aligned}
\tag{22}
$$

The force estimate from the [balanced-force theorem](core-balanced-force.md) controls the multiplier $c(E(\nabla U)e_\alpha)f$ in the second line. Equation (22) preserves bounded form energy and the natural multiplication constraint. It does not claim a form bound for $YP_\alpha f$ solely from those two hypotheses.

## Natural constraint uncertainty

The normal pair in (18) gives

$$
[J,Y]=-i(\sqrt hY+6U),
\qquad
6\langle f,Uf\rangle
\le\bigl(2\|Jf\|+\sqrt h\|f\|\bigr)\|Yf\|.
\tag{23}
$$

Writing $E=q_{\mathsf A}[f]$, $n=\|f\|$ and $u_f=\langle f,Uf\rangle$, this becomes the explicit constraint

$$
\boxed{
\|Yf\|\ge
\frac{6u_f}{2\sqrt{\rho^2E+3\rho p_*n^2}+\sqrt h\,n}.
}
\tag{24}
$$

For the nonzero vectors considered here the denominator is positive. The lower potential moment required in (24) follows for these descendants from ordinary Cartesian Hardy, without carrying over an original-packet probability estimate. Componentwise Hardy in ambient dimension $9d$ gives

$$
\begin{aligned}
\|P_\alpha f\|
&\ge\|Q_{\mathrm{kin},\alpha}f\|-\sqrt h\|S_\alpha f\|\\
&\ge\frac{9-2h}{2\rho}\,n-\sqrt{hE},\qquad
2u_f=\|P_\alpha f\|^2.
\end{aligned}
\tag{25}
$$

The last equality is used with the positive part of the preceding lower bound. If $n\ge b>0$ and $E\le E_0$, then $u_f$ is bounded below for sufficiently small $h$. Equations (21), (24) and the strong form constraint (1) prove (3). Consequently the normal constraint scale of these nonvanishing descendants cannot be uniformly improved to $o(\sqrt h)$.

This is compatible with small original mass energy. It describes the actual output scale $h$, and retains both the normal momentum and the signed spin response rather than adding independent kinetic costs.

## Nonzero actual position-resolvent response

Fix one charge label. Add fixed balanced buffers outside the support of $a$, and put

$$
b=\eta_1\mathsf Ra,\qquad
J_{\mathrm{pos},\alpha}=\theta R_\alpha,\qquad
c_\alpha=\eta_2[\mathsf R,J_{\mathrm{pos},\alpha}]a.
\tag{26}
$$

Here $\theta=1$ near $\operatorname{supp}\eta_1$, and $\eta_2=1$ near $\operatorname{supp}\theta$. Their transition regions are separated from the preceding supports. The position multiplier $J_{\mathrm{pos},\alpha}$ is bounded and preserves the native form space.

Equation (11) and (1) give $\|Bb\|_{\mathcal H_{\mathsf A}}\le C\sqrt h$. The actual resolvent identity, (18), and the buffered estimates yield

$$
\boxed{
c_\alpha=-6i\eta_2\mathsf R(P_\alpha b)+e_\alpha,
\qquad \|e_\alpha\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.
}
\tag{27}
$$

Indeed $[\mathsf R,J_{\mathrm{pos},\alpha}]
=-\mathsf R[\mathsf A,J_{\mathrm{pos},\alpha}]\mathsf R$.
The intrinsic charge term is $O(\sqrt h)$. A derivative of $\theta$ costs $\kappa$ and meets an $O(\kappa)$ local form tail. In its potential term, replacing the inner resolvent by $b$ loses $O(\sqrt h)$ by two buffers and boundedness of $P_\alpha$ on the support. These are all form-dual estimates followed by the actual resolvent; no operator-domain assertion about the frequency cutoff is needed.

For completeness, this response is bounded below, rather than merely formally nonzero. A nonnegative actual operator satisfies

$$
\|\mathsf Rg\|
\ge\frac{\|g\|^3}{\|g\|_{\mathcal H_{\mathsf A}}^2}
\qquad(g\ne0),
\tag{28}
$$

by Cauchy--Schwarz applied to $\mathsf R^{1/2}g$ and $\mathsf R^{-1/2}g$. Thus $b$ remains nonvanishing. Equations (22) and (25) make $P_\alpha b$ a nonvanishing actual form vector with bounded energy and $\|BP_\alpha b\|\le C\sqrt h$. Apply (28) again, and remove the outer tail with (9). Equation (27) proves

$$
\boxed{
\|c_\alpha\|\ge c>0,\qquad
\|c_\alpha\|_{\mathcal H_{\mathsf A}}
+\|Yc_\alpha\|_{\mathcal H_{\mathsf A}}\le C.
}
\tag{29}
$$

For the last term use (11) on the compact source $P_\alpha b$ in (27). Multiplication by $B$ is uniformly bounded on the local form space, by (6), so the error there also has $B$-form norm $O(\sqrt h)$.

The leading response is therefore an actual constrained, form-controlled vector. It records a nonzero commutator between a bounded position observable and the resolvent of the same Hamiltonian. For example, for any real $\lambda$,

$$
\|[\mathsf R,J_{\mathrm{pos},\alpha}]a\|
\le\|(\mathsf R-\lambda)J_{\mathrm{pos},\alpha}a\|
+\|J_{\mathrm{pos},\alpha}\|\,
\|(\mathsf R-\lambda)a\|.
\tag{30}
$$

Thus $a$ and its position image cannot both become concentrated in the same shrinking resolvent spectral window. The bounded actual form energy keeps their upper energy tails controlled. No direction of an energy shift, pure-point conclusion, or multiplication of input dimensions follows from this response.

## Remaining question and source

The new constraint controls the actual common source and regularized charges in the form norm at their natural scale, and proves that their normalized constraint is nonvanishing. The mixed position Ward adds a concrete signed spin observable with conditional coercivity, as well as a nonzero actual position-resolvent response.

The full transverse gradient in the signed angular identity remains uncontrolled. Resolvent regularization is not an isometry of the original charge row or its radial orthogonal complement. Consequently that identity does not permit replacing the whole unregularized transverse charge norm by the common-source energy. The conditional spin estimate (20) also has no established uniform negative-polarization premise.

An upper count for the actual constrained output band and a lower bound for the original diffuse observation probability are still missing. The fixed-input direction count from the preceding batch remains a lower bound for one input and cannot be multiplied by the input-space dimension. Nothing here decides the original finite-mass point-spectrum question.

All differential identities start on compact smooth physical inputs and extend by the accepted form approximation. The only frequency-cutoff estimates use first weak derivatives. The native resolvent and interior charge interface preserve the boundary distinction throughout; no native charge is assumed to preserve a spectral interval.

This note uses accepted material in this research unit and new direct derivations. The one existing helper developed the mixed position and potential-charge Ward identities and completed its work. There were no external sources, network searches, numerical research calculations, other research units, linked partner derivations, excluded batch material or forum activity. Unchanged accepted proofs were not independently re-audited.

## Fifty-sixth-batch continuation

The [actual position-energy calculation](core-diffuse-position-energy.md) proves the strong constraint before regularization for the position, potential-charge and constraint images. It gives the nonzero second image $B^2w/h$, its return to the original packet, a two-step actual spectral relation and a complete spin-observation calculation.
