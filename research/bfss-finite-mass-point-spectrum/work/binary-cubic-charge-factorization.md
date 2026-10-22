# Binary cubic charge factorization

## Result

The complete cubic coefficient of the local selected-charge reduction has a charge primitive. Its child part is an anisotropic coordinate dilation of the ordinary child charge. This identifies the actual coefficient to which the preceding [gap-free threshold transfer](binary-child-threshold-transfer.md) can apply; it does not yet control the complete remainder on an expanding child support.

Fix the singleton split $N=M+1$, a scalar separation $c=re$, and canonical coupling one. If $C$ is the canonically normalized relative-center coordinate, then $c=C/\kappa$ with $\kappa=\sqrt{M/N}$. The notation $D_c,p_c$ below continues to denote the canonical center operators acting in $C$; the radius $r$ is the actual color separation. Write

$$
\begin{aligned}
s_\alpha&=Q_{M,\alpha}\otimes1+\Gamma_M\otimes D_{c,\alpha},\\
Q_{M,\alpha}&=T_{e,\alpha}+T_{\perp,\alpha}
                    +V_{e,\alpha}+V_{\perp,\alpha},\\
A_*&=A_e+\tfrac12A_\perp,\qquad
A_i=\tfrac12\sum_a(U_i^ap_i^a+p_i^aU_i^a),\qquad
g=8NM.
\end{aligned}
\tag{1}
$$

The symbol $V_e$ contains curvature brackets with one spatial index $e$, while $V_\perp$ contains two transverse indices. All ordinary child momenta, curvature multipliers and fermions remain present. The relative Clifford module has its full dimension $256$. Grading by $\Gamma_M$ is understood on every center charge below.

In the selected fast-vacuum frame with the radial child phase used in [the actual compression](binary-effective-charge.md), the unnormalized charge Schur coefficient is

$$
\boxed{
S_\alpha
\doteq_3 s_\alpha+r^{-3}\left[
g s_\alpha+\frac1i[Q_{M,\alpha},A_*]
-N D_{c,e,\alpha}-\frac N2D_{c,\perp,\alpha}
\right].
}
\tag{2}
$$

Here $\doteq_3$ denotes equality of the actual local differential-operator coefficients through order $r^{-3}$ on fixed-rank smooth slow jets. It is not a uniform operator-norm expansion on unbounded child momenta. Derivatives of displayed center coefficients first contribute at the next order. Gram normalization removes $g s_\alpha$ at this order. The entire remaining child operator is

$$
\boxed{
\frac1i[Q_{M,\alpha},A_*]
=-T_{e,\alpha}-\tfrac12T_{\perp,\alpha}
  +V_{\perp,\alpha}+\tfrac32V_{e,\alpha}.
}
\tag{3}
$$

The same $A_*$ works for all sixteen charges in the explicit orthonormal spinor basis used in the coefficient calculation. On a child common zero mode, the source is consequently $(1/i)Q_{M,\alpha}A_*\Omega$. Its primitive belongs to the actual closed charge domain using only the already available third and fourth position moments.

There is a corresponding same-frame Hamiltonian coefficient. With $H_s=H_M+K_c$, its Gram-normalized form is

$$
\boxed{
H_{\mathrm{iso},3}
=\frac1i[H_M,A_*]
  -Np_{c,e}^{\,2}-\frac N2|p_{c,\perp}|^2.
}
\tag{4}
$$

The unnormalized Hamiltonian Schur coefficient is $gH_s+H_{\mathrm{iso},3}$. Formula (4) follows from an exact block identity, not by discarding the ordinary child Hamiltonian in a normal denominator.

The coefficient calculation exposed a sign error in the old axial Wick formula. The corrected sign is essential in (2)–(4). Targeted supersession notices have been inserted in [the physical square note](binary-square-column.md) and [the axial contraction note](binary-axial-contraction.md). Their norm bounds and static estimates remain valid; the old positive mixed coefficient and isotropy claim do not.

The actual full-child Hamiltonian Schur operator of [the preceding transport note](binary-effective-channel-transport.md) is covered by this coefficient calculation only after its selected projection, chart, density and retained identification are matched to the same ones here. The calculation does not itself provide the required weighted remainder, common physical sixteen-charge lift, or full angular gluing at cubic accuracy. Physics Atlas #70 remains unresolved. The new coefficient and domain conclusions are pending independent review.

## Source and coefficient convention

The unit's [entry](../ENTRY.md) was reread in full. The forum is closed, no partner is used, and no other research unit or `AGENTS2.md` was read. The Markdown style skill remains in use.

The primary local formula is the accepted threshold-bound-state manuscript, commit `adc7f12`, [exact slice and charge](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), labels `fast:E-coordinate`, `fast:R-coordinate`, `fast:gauge-momentum` and `fast:neutral-square`. The bracket is

$$
[A,B]=(AB-BA)/i,\qquad
A_i(v)=\Gamma^iv,\qquad B_{ij}(v)=-\Gamma^{ij}v.
\tag{5}
$$

Let $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$ and $K_e=rJ_{\rm col}$ at the scalar axis. The singleton cross-color trace weights are

$$
\operatorname{Tr}_{\mathbb R}(\Delta_q\Delta_{q'})
=2\omega_q\delta_{qq'},\qquad
\omega_q=1\text{ on child colors},\qquad
\omega_c=N,
\tag{6}
$$

where $K_q=J_{\rm col}\Delta_q$. In particular $\sum_q\omega_q=NM$. Center momenta in (1)–(4) are canonically normalized; $r$ is the actual color separation used in $K_e=rJ_{\rm col}$.

At fixed rank and on a bounded slow core, the fast scaling is $z=r^{-1/2}x$, $p_z=r^{1/2}p_x$. The exact selected Gaussian and sea are analytic in $U/r$ on the operator tube. Expanding them gives genuine local coefficients, including their child derivatives. Fast parity, rather than an assumption about a slow state, determines which orders can return to the vacuum.

## Sea sign

The accepted canonical fast square is

$$
H_f=H_{\rm osc}
-\frac{ir}{2}\theta_f^{\mathsf T}
 (J_{\rm col}\otimes\Gamma^e)\theta_f.
\tag{7}
$$

Its actual ground covariance is

$$
\boxed{
\langle\theta_f\theta_f^{\mathsf T}\rangle
=\frac12\left(I-iJ_{\rm col}\otimes\Gamma^e\right).
}
\tag{8}
$$

This sign can be fixed without any Schur approximation. Put $J=J_{\rm col}\otimes\Gamma^e$, so $J^2=-I$ on $32M$ real fast fermions. Inserting (8) into the fermionic term in (7) gives $-8Mr$, canceling the bosonic ground energy $+8Mr$. The opposite covariance gives $+8Mr$ and therefore describes the opposite fermionic polarization, not the fast vacuum of (7).

Keep the actual signs of the two operators in the old square-column calculation:

$$
\begin{aligned}
R_\partial^{\rm ax}
&=r^{-1}\sum_{a\perp e,q}
 \theta_f(\Gamma^ev)\cdot\Delta_qz_a\,p_{aq},\\
Y_z
&=i\sum_{a\perp e,q}\theta_f^{\mathsf T}
  (J_{\rm col}\Delta_qz_a\otimes\Gamma^a)\theta_s^q.
\end{aligned}
\tag{9}
$$

The real covariance contribution to their vacuum contraction is zero by the color trace containing one $J_{\rm col}$. The imaginary contribution in (8), $\langle z_a^Az_b^B\rangle=\delta_{ab}\delta_{AB}/(2r)$, and $E^{-2}=(2r)^{-1}$ on the one-boson/one-fermion output give

$$
\boxed{
\sigma_1(PR_\partial E^{-2}Y_zJ)(\xi)
=-\frac1{4r^3}\sum_{a\perp e,q}
\omega_q\theta_s^q(\Gamma^av)\xi_{aq}.
}
\tag{10}
$$

Thus equation (32) in the old physical square note and equation (11) in the old axial note had the wrong sign. The even overlap in the latter note uses the covariance twice, so its equations (9)–(10) are unchanged. Its formerly isotropic sum (12) becomes longitudinal coefficient $1$ and transverse coefficient $1/2$. The associated absolute norm estimate is unchanged. No correction to the full physical square, its second-order metric symbol, the mixed-Yukawa norm, or the old static-column bound follows from this sign correction.

A targeted dependency check covered [the full velocity curvature](binary-full-velocity-curvature.md), [the full momentum source](binary-full-momentum-source.md), and [the finite momentum return](binary-finite-momentum-return.md). None cites the old axial or square-column note or uses its isotropic combined coefficient. The velocity route instead uses its own complete $E_1,S_0$ CAR/CCR computation. The finite-momentum return explicitly uses the annihilator $f(w)=[\theta_f(w)+i\theta_f(J_Fw)]/\sqrt2$, which annihilates precisely the covariance $(I-iJ_F)/2$. Its positive definition of $J_F=\Gamma^e\otimes J_{\rm col}$ is therefore compatible with (8); it is not the erroneous positive covariance. The fixed-rank far-lift argument uses absolute graph and compression bounds, which the correction preserves. This discrepancy consequently does not invalidate those later pair-norm, normal-return or far-lift conclusions. This is a dependency and convention check prompted by the specific sign error, not a new proof audit of those notes.

## Actual compression jet

The actual selected compression is $s_\alpha+V_{\rm comp,\alpha}$, with the three coefficients already identified in the selected-charge note:

$$
V_{\rm comp}=\beta+V_2+V_{\rm orb}.
\tag{11}
$$

They contain, respectively, the vacuum Berry form in radial child gauge, the Gaussian contraction of the slow-color $[z,z]$ vertex, and the imaginary orbit-spin contraction. The orbit's real scalar contraction cancels the half-density term exactly. The reconstructed derivative has zero direct compression by fast parity. All these statements are used in the coefficient calculation; the Berry term is not set to zero away from the scalar axis.

The complete second child jet is

$$
\boxed{
V_{\rm comp,\alpha}^{[2]}
=r^{-3}\left(2V_{\perp,\alpha}+\frac52V_{e,\alpha}\right).
}
\tag{12}
$$

There is no quadratic center-color coefficient. The following finite matrix calculation specifies how (12) was obtained, rather than inferring it from the bound $O(r^{-3}|U|^2)$.

Set $r=1$ for the Taylor calculation and order fast phase space as $(p,z)$. The actual fast Dirac matrix has column blocks

$$
\begin{aligned}
L_{p_a}&=I\otimes A_a
 -(K_aK_e^{-1})^{\mathsf T}\otimes A_e,\\
L_{z_a}&=\sum_{i\ne a}K_i\otimes B_{ia},\qquad
J_0=\begin{pmatrix}0&-I\\ I&0\end{pmatrix}.
\end{aligned}
\tag{13}
$$

Use the sixteen orthonormal spinors $(e_b\pm e_{b+8})/\sqrt2$, $b=1,\ldots,8$, in a real gamma frame with $e=e_9$. They have $v^{\mathsf T}\Gamma^ev=0$, and $L_{00}^{\mathsf T}L_{00}=I$. The covariance and sea are therefore expanded using only products and the quadratic power rule

$$
(I+X)^\rho=I+\rho X+\frac{\rho(\rho-1)}2X^2+O(X^3).
\tag{14}
$$

In detail, apply (14) to

$$
\begin{aligned}
G&=L^{\mathsf T}L,\qquad C=LJ_0L^{\mathsf T},\qquad
J_f=C(-C^2)^{-1/2},\\
\Sigma&=\tfrac12G^{-1/2}
\left|G^{1/2}J_0G^{1/2}\right|G^{-1/2},\\
R&=(2\Sigma_{zz})^{-1},\qquad
I=-\Sigma_{zz}^{-1}\Sigma_{zp}.
\end{aligned}
\tag{15}
$$

The sign in $J_f$ here gives exactly (8). Expand the background as $U\mapsto tU+uh$ and retain coefficients $00,10,01,20,11$. The first variation of the Berry curvature is

$$
\begin{aligned}
F^F_1(U,h)
&=\frac1{16}\operatorname{Tr}J_{00}
 \left(2[J_{20},J_{01}]+[J_{10},J_{11}]\right),\\
F^B_1(U,h)
&=\operatorname{Tr}
 \left(\Sigma^{zz}_{10}\Sigma^{zp}_{11}
       -2\Sigma^{zz}_{01}\Sigma^{zp}_{20}\right).
\end{aligned}
\tag{16}
$$

The radial-phase homotopy integrates this coefficient with factor $1/3$ in a child direction and $1/2$ in a center direction. Insert that connection into $\beta$, the $20$ Gaussian covariance into $V_2$, and the three $20$ product contributions of $J_fK_qK_e^{-1}$ into $V_{\rm orb}$. This yields (12).

For a representative spinor with its transverse vector along $f=e_8$, the entries below multiply the corresponding selected child curvature term. Here $a,b$ are distinct elements of $\{1,\ldots,7\}$.

| Spatial pair | $V_2$ | $V_{\rm orb}$ | $\beta$ | Sum |
| --- | ---: | ---: | ---: | ---: |
| $a,b$ | $1$ | $1$ | $0$ | $2$ |
| $a,f$ | $0$ | $1/2$ | $3/2$ | $2$ |
| $a,e$ | $3/2$ | $1$ | $0$ | $5/2$ |
| $f,e$ | $0$ | $1/2$ | $2$ | $5/2$ |

The finite reproduction is retained in [the coefficient script](binary-cubic-charge-jet.py). The calculation covers all sixteen displayed spinors and all thirty-six spatial pairs, including the complete slow-spin coefficient rather than one expectation in a slow state.

Here is why a two-color noncommuting probe suffices for arbitrary child rank. Every second-jet coefficient in (11), including (16), is a single color trace with one insertion $q$ and two background insertions $U_i,U_j$. The commuting-background identity removes the symmetric color words, leaving only $\operatorname{Tr}(q[U_i,U_j])$. For the Berry term, diagonal differentiated directions stay in the commuting physical vacuum with zero Berry form; an off-diagonal insertion has zero trace against diagonal background words. The Pauli probes determine the remaining commutator coefficient for each spatial pair and spinor. For the scalar center color that commutator trace vanishes. No large-rank extrapolation of a numerical norm is used in this color reduction.

## Complete return at cubic order

In this section $\mathcal Q_\alpha$ is the actual physical charge in the selected frame and $P=JJ^*$ is its selected fast vacuum. Write its blocks as

$$
\mathcal Q_\alpha=
\begin{pmatrix}A&C^*\\ C&D\end{pmatrix},
\qquad S=A-C^*D^{-1}C.
\tag{17}
$$

The inverse notation in coefficient algebra means the finite normal expansion beginning with the central fast inverse. A bounded inverse of the complete $D$ on arbitrary slow $L^2$ is not assumed. Where such an inverse is defined, the block identities below are exact; otherwise their finite coefficient identities are used on the smooth core. The actual positive Hamiltonian normal inverse of the preceding batch remains the available inverse for estimating a completed physical remainder.

Let $E=r^{1/2}E_0$ at the scalar axis. Split the charge column by fast parity:

$$
C_{\rm even}=r^{-1}c_0+O_{m jet}(r^{-2}),\qquad
C_{\rm odd}=r^{-3/2}c_1+O_{m jet}(r^{-5/2}).
\tag{18}
$$

$c_0$ includes the moving-vacuum derivative, the quadratic vertex and the centered orbit-density row. $c_1$ is the complete leading reconstructed derivative in (9). Its action on the moving vacuum costs a further inverse radius and does not enter the cubic coefficient. In the normal block, the complete ordinary slow charge is retained between the fast inverses.

The leading normal Hamiltonian column is $r^{-1/2}b_0$, supplied by the actual mixed Yukawa term. The physical square identity gives $b_0=E_0c_0$. Both columns lie in total fast excitation two, where $E_0^2=2$, so

$$
X:=E_0^{-1}c_0=\tfrac12b_0.
\tag{19}
$$

The even-even contraction with just one fast inverse vanishes by parity. The next inverse term retains $s_\alpha$ and contributes $X^*s_\alpha X$. Both even-odd cross terms contribute at the same order. Consequently the **complete** cubic charge coefficient is

$$
\boxed{
S_3=V_{\rm comp,3}+X^*s_\alpha X-X^*c_1-c_1^*X.
}
\tag{20}
$$

This is an exhaustive coefficient count. The first background correction to an even source or to the fast inverse gains $r^{-1}$; its putative earlier even-even return still vanishes by parity. A normal insertion of the even physical remainder costs $r^{-1}$ and first returns at order $r^{-4}$. A second slow insertion into the even-even response has odd fast parity and vanishes; the next one starts at order $r^{-4}$. The odd-odd term with a single fast inverse also vanishes. Derivatives of the leading center-dependent coefficients cost $r^{-1}$. None of these operations discards an ordinary child derivative or its curvature multiplier.

The full Wick contraction behind the first return is particularly simple. For any even slow operator $O$,

$$
b_0^*Ob_0=4\sum_{q,\beta}\omega_q\theta_\beta^q O\theta_\beta^q.
\tag{21}
$$

It follows from the real fast covariance, the Gaussian second moment and the eight transverse gamma contractions. The imaginary covariance term has zero color trace. Hence

$$
X^*X=gI,\qquad
X^*s_\alpha X=(g-1)Q_{M,\alpha}+(g-N)D_{c,\alpha}.
\tag{22}
$$

For the second equality, $s_\alpha$ is odd in slow fermions, so moving it past the single fast fermion in $b_0$ contributes a minus sign. The Clifford identity is

$$
-\sum_{q,\beta}\omega_q\theta_\beta^q\theta_\gamma^{q'}\theta_\beta^q
=(8NM-\omega_{q'})\theta_\gamma^{q'}.
\tag{23}
$$

It applies to both the kinetic and potential parts of the child charge; the ordinary child curvature has not been replaced by zero in the intermediate return.

The corrected contraction (10) gives

$$
X^*c_1+c_1^*X
=-\tfrac12(T_{\perp,\alpha}+N D_{c,\perp,\alpha}).
\tag{24}
$$

Substituting (12), (22) and (24) into (20) proves (2) and (3). The leading graph Gram is $I+gr^{-3}I$. Its isometric normalization subtracts $g s_\alpha$ from the cubic coefficient; the derivatives generated by this normalization begin at order $r^{-4}$.

## Hamiltonian comparison

An exact algebraic identity keeps track of the Hamiltonian and its metric. When the blocks in (17) admit the displayed inverses, put

$$
K=D^{-1}C,\qquad G_Q=I+K^*K.
\tag{25}
$$

The Hamiltonian Schur complement of $\mathcal Q_\alpha^2$ on the same retained space satisfies

$$
\boxed{F_H=S G_Q^{-1}S.}
\tag{26}
$$

Indeed the charge graph $(I,-K)^{\mathsf T}$ maps under $\mathcal Q_\alpha$ to $(S,0)^{\mathsf T}$. Its Hamiltonian normal residual is $CS$. Removing that residual gives

$$
F_H=S\left[I-C^*(D^2+CC^*)^{-1}C\right]S
   =S(I+K^*K)^{-1}S.
\tag{27}
$$

The identity also holds order by order in the finite fast-inverse expansion. Thus it determines the same-projection Hamiltonian coefficient without assuming that the complete charge inverse is globally bounded. The first Hamiltonian graph correction is the same $r^{-3/2}X$ as the charge graph; subsequent graph differences do not change the cubic Gram $gI$.

Write $S_3=g s_\alpha+\delta_\alpha$, with $\delta_\alpha$ the three terms after $g s_\alpha$ in (2). Equations (26)–(27) give

$$
F_H\doteq_3H_s+r^{-3}(gH_s+\{s_\alpha,\delta_\alpha\}).
\tag{28}
$$

On the retained physical slow core, the child charge squares to $H_M$ and the graded center cross term vanishes. Consequently $\{s_\alpha,\delta_\alpha\}$ is (4). In particular the full child expression is

$$
\begin{aligned}
\frac1i[H_M,A_*]
={}&-|p_{U,e}|^2-\tfrac12|p_{U,\perp}|^2\\
&+3V_{B,e}+2V_{B,\perp}+Y_e+\tfrac12Y_\perp.
\end{aligned}
\tag{29}
$$

This includes the child kinetic energy, quartic bosonic potential and linear Yukawa multiplier. $V_{B,e}$ contains one axial and one transverse bracket, while $V_{B,\perp}$ contains two transverse indices.

A direct physical principal-symbol calculation gives the same result. The reconstructed $M_A^2/2$ term contributes $+\frac12\sum_{a\perp e,q}\omega_q\xi_{aq}^2$. The full moving-vacuum derivative, whose Gram is $2\omega_q\delta_{ij}/r^2$, gives $-\sum_{i,q}\omega_q\xi_{iq}^2$ after the fast gap $2r$. The slow-denominator insertion gives $g|\xi|^2/2$, removed by the Gram. What remains is

$$
-\sum_q\omega_q\xi_{eq}^2
-\frac12\sum_{a\perp e,q}\omega_q\xi_{aq}^2,
\tag{30}
$$

as in (4). The old positive Wick sign would instead have produced transverse coefficient $-3/2$ in the charge calculation, inconsistent with this physical metric coefficient.

Equations (26)–(30) are a comparison within one selected frame and one physical slice. Applying them to the preceding batch's actual $F_R$ requires choosing its $J$ to be this selected column and matching its density and slow identification. The finite coefficient comparison is then available. What is not supplied is a remainder estimate in the weighted domains occupied by the actual projected parent zero mode, or a comparison between different charge-dependent selected projections to this precision. Intermediate normal vectors remain physical residual-equivariant slice vectors throughout (17)–(27); no separate child-singlet assumption has been inserted inside their inverse.

## Actual dilation domain

The primitive in (3) is controlled on the actual child zero mode. Let $\Omega$ have finite third and fourth moments, as established at each fixed rank. The earlier threshold-transfer note proves

$$
r_U\nabla_U\Omega\in L^2,
\qquad V_{M,\alpha}\Omega\in L^2.
\tag{31}
$$

For completeness, the first assertion follows from the real-multiplier identity $q_H[r_U\Omega]=1/2$, the nonnegative bosonic potential, and $Y_F\ge-\Lambda_M r_U$:

$$
\|\nabla_U(r_U\Omega)\|^2
\le1+2\Lambda_M\langle r_U^3\rangle.
\tag{32}
$$

The same argument with the constant multiplier gives the ordinary first kinetic norm. Thus $A_*\Omega\in L^2$ and each term on the right of (3), acting on $\Omega$, belongs to $L^2$. Distributionally,

$$
Q_{M,\alpha}A_*\Omega
=i\left(-T_{e,\alpha}-\tfrac12T_{\perp,\alpha}
          +V_{\perp,\alpha}+\tfrac32V_{e,\alpha}\right)\Omega.
\tag{33}
$$

The accepted maximal-domain lemma `lem:domains` in [the charge algebra source](../input/openai/threshold-bound-state/sections/02-algebra.tex) proves $A_*\Omega\in D(Q_{M,\alpha})$. This uses no unproved second-derivative domain for $\Omega$.

The unnormalized child source in (20), after the terms proportional to the child charge are removed, can therefore be written exactly as

$$
\boxed{
\left(\tfrac12T_{\perp,\alpha}
       +2V_{\perp,\alpha}+\tfrac52V_{e,\alpha}\right)\Omega
=\frac1iQ_{M,\alpha}A_*\Omega.
}
\tag{34}
$$

This is the actual square-root spectral numerator required by the threshold-transfer theorem. For the Hamiltonian coefficient, the off-diagonal source is $(1/i)H_MA_*\Omega$ in the form dual. It equals $Q_{M,\alpha}[(1/i)Q_{M,\alpha}A_*\Omega]$, whose displayed primitive is in $L^2$ by (33). No assertion that $H_MA_*\Omega$ itself is in $L^2$ is needed. The associated return form is therefore covered by the finite-susceptibility argument of the preceding batch.

## Normalized child correction

The child coefficient can also be removed without using a resolvent. Put $\omega=c/|c|$ and

$$
B(\omega)=\tfrac12(I+\omega\omega^{\mathsf T}),\qquad
A(\omega)=\tfrac12\sum_{ij,a}
B_{ij}(\omega)(U_i^ap_j^a+p_j^aU_i^a),\qquad
\mathcal U(c)=e^{i r^{-3}A(\omega)}.
\tag{35}
$$

At the axis $A(\omega)=A_*$. This is a genuine unitary coordinate dilation on the whole child Hilbert space. For fixed $\omega$ and parameter $t$ it acts explicitly as

$$
(e^{itA(\omega)}f)(U)
=\det(e^{tB(\omega)})^{(M^2-1)/2}
 f(e^{tB(\omega)}U).
\tag{36}
$$

It commutes with the child Gauss action and fermion parity, and preserves the full fermion module. Direct coordinate conjugation gives

$$
e^{itA_*}Q_{M,\alpha}e^{-itA_*}
=e^{-t}T_{e,\alpha}+e^{-t/2}T_{\perp,\alpha}
 +e^tV_{\perp,\alpha}+e^{3t/2}V_{e,\alpha}.
\tag{37}
$$

Thus the first correction is exactly (3). Let $\Omega_c=\mathcal U(c)\Omega$, so $\|\Omega_c\|=1$. The error made by replacing (37) by its first-order polynomial, on this actual vector, obeys

$$
\left\|\left(Q_{M,\alpha}
 +\frac{r^{-3}}i[Q_{M,\alpha},A(\omega)]\right)\Omega_c\right\|
\le C_Mr^{-6}\left(\|p_U\Omega\|+\|r_U^2\Omega\|\right).
\tag{38}
$$

This uses the scalar exponential remainder and the explicit coordinate transformation, not an assumed $A^2\Omega$ domain. The constants are bounded uniformly in $\omega$ at fixed rank.

The center derivative is also an actual estimate. Since $\|\partial_c(r^{-3}B(\omega))\|\le Cr^{-4}$, differentiation of (36) gives

$$
\boxed{
\|\nabla_c\Omega_c\|
\le C_Mr^{-4}
 \left(\|r_U\nabla_U\Omega\|+(M^2-1)\|\Omega\|\right).
}
\tag{39}
$$

The right side is finite by (31)–(32). All angle derivatives of the anisotropic dilation are included. Consequently removal of the computed child cubic itself costs only a quartic center-connection row and a sixth-order child row, on the actual normalized child state. This does not estimate the separate remainder of the original normal Schur expansion.

Changing the center derivative in (39) from the separation coordinate $c$ to the canonical coordinate $C$ only supplies $\kappa^{-1}\le\sqrt2$; it does not change the stated order.

The same $\mathcal U(c)$ removes the computed slow child coefficient for all sixteen charges. Their selected fast sections and later normal graph corrections have not thereby become one common actual physical lift. That additional compatibility remains necessary for a complete all-charge parent construction.

## Remaining physical estimate

The coefficient problem has advanced beyond an unknown $O(r^{-3}|U|^2)$ term: its full selected-charge child coefficient is now the explicit commutator (3), with an actual common dilation primitive and the domain estimates (33), (38) and (39). The corresponding same-frame Hamiltonian coefficient is (4), including the ordinary child potential and the retained center metric.

The following items remain before claiming actual amplitude closure.

* The finite expansion must be estimated on a child cutoff whose support grows with $r$, using only the known moments and graph norms. A fixed compact smooth jet does not provide that estimate. Higher Taylor coefficients and ordinary derivative terms remain in the exact physical remainder.
* The selected-charge coefficient must be matched to the actual full-child Hamiltonian Schur observation and its moving cutoff. The preceding batch's positive normal inverse and exponential boundary estimate remain available, but do not bound the uncomputed coefficient remainder by themselves.
* Different selected-charge fast graphs and angular charts must be identified to an accuracy sufficient for the corrected common coefficient. The previously proved $r^{-5/2}$ global interface is below the required amplitude precision.
* The child correction (36) is normalized, but a physical parent lift still requires its actual child/fast cutoffs and normal return. No unknown inner-boundary flux is removed by the local coefficient identity.

At fixed rank these are concrete remainder and matching tasks. No rank-uniform conclusion follows: $g=8N(N-1)$, so even the first Gram expansion has size $N^2/r^3$, and the dilation norms in (39) have not been bounded uniformly in rank. The computation neither locates a natural starting radius nor supplies the missing natural-shell amplitude or an exact positive spectral atom.

## Provenance

The reused threshold-kernel helper computed the actual second compression jet, retained the Berry contribution, and identified the sea sign from the exact fast matrix and the canonical square. The cubic-Schur helper derived the complete ordered coefficient, the block identity (26), and the physical metric comparison. This note supplies their combined derivation and the actual anisotropic dilation domain and profile estimates. The coefficient script records the finite reproduction; supplementary floating-point general-spinor and three-color probes were exploratory and are not substitutes for its exact coefficient certificate or the color-word argument.

The executed certificate command, from this research unit, was `uv run --with numpy python work/binary-cubic-charge-jet.py`. All $576$ spinor/pair coefficients and $36$ component-table entries passed exactly, along with the ground-covariance and mixed-Wick sign checks. The script uses integer matrices with dyadic denominators and exact rational scalar traces; all $270{,}053$ matrix products check an integer overflow bound before execution. The largest bound was $704$, the largest stored numerator was $15$, and the largest denominator was $2^3$. The formula-label, display-delimiter, local-link and whitespace checks of the new note passed. These computation and documentation checks do not constitute independent mathematical review.

Only this new note, its new coefficient script, and the two explicitly authorized primary-note supersession notices are part of this route. No forum operation, other-unit access, shared status/source edit, historical batch edit, or commit was performed.
