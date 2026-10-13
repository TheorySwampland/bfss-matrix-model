# Binary background band on an absolute internal tube

## Result

The twenty-sixth-batch [collective correction calculation](binary-collective-band.md) cancels the complete scalar-axis order-$d^{-2}$ vacuum scalar and proves a first-normal-form bound with parameter $N/d^3$. It also finds nonzero residual two- and four-boson columns. Those results do not yet lower the separation requirement of the actual complement theorem below.

The actual binary complement estimate holds on a fixed, rank-independent small operator-norm tube around scalar blocks. An exact annihilation factorization retains the reconstructed kinetic square, including its slow derivatives and orbit spin, without losing the bosonic zero-point cancellation. On a center-separation annulus $d\in[d_0,2d_0]$, fixed small internal operator ratio and center angle, and $d_0^3\ge CNnm$, the physical quadratic ground-band complement obeys

$$
q_H[u]\ge q_{K_c}[u]
 +\left(1-\frac{Cm}{d_0^3}\right)q_{H_n}[u]
 +\left(1-\frac{Cn}{d_0^3}\right)q_{H_m}[u]
 +c d_0\|u\|^2.
$$

This is a full form estimate for arbitrary fast occupation and arbitrary slow momentum. The child Hamiltonians remain intact with coefficients tending to one. The proof is given in [Exact annihilation factorization](#exact-annihilation-factorization) and [Absolute-width complement](#absolute-width-complement). For balanced blocks the sufficient center-radius scale is $N^{3/2}$, with internal operator width of order $N$ there, rather than the order $N^{-1}$ width of the preceding sufficient theorem.

A subsidiary comparison drops the positive reconstructed square and permits arbitrary longitudinal internal-block diameter. It requires a smaller transverse region, but its proof isolates both the earlier unnecessary linear loss and the remaining quadratic loss of that comparison.

For a binary split $N=n+m$, put $M=nm$ and let

$$
\Delta_r=b_r^{(n)}\otimes I_m-I_n\otimes(b_r^{(m)})^{\mathsf T},
\qquad
D=\Delta_e\ge gI>0,
\quad
s^2=\sum_{r\ne e}\|\Delta_r\|_{\rm op}^2,
\quad
\Xi=\sum_{r\ne e}\operatorname{Tr}_{\mathbb C^M}\Delta_r^2.
\tag{1}
$$

There is a smooth, even, neutral rank-one ground band $P_b$ of the comparison oscillator on the absolute-width region $s\le c_0g$. Its excitation gap is at least $c_1g$, and its ground energy satisfies

$$
\boxed{\ |e_b|\le C\Xi/g\le CM s^2/g.\ }
\tag{2}
$$

Neither constant depends on the largest eigenvalue of $D$. The first transverse variation of the ground energy vanishes exactly, and the full longitudinal spectrum is retained.

The exact physical Hamiltonian form then obeys, on its $P_b$ complement,

$$
\boxed{
\Xi\le c g^2,\qquad g^3\ge CNM
\quad\Longrightarrow\quad
q_H[u]\ge q_{H_s}[u]+c_2\int g(b)\|u(b)\|_f^2\,db,
\qquad P_bu=0.
}
\tag{3}
$$

The constants $c,C,c_2$ are absolute, with $c$ sufficiently small and $C$ sufficiently large. The trace condition implies the required absolute-width condition after reducing $c$, because $s^2\le\Xi$. A sufficient operator-norm condition is $s/g\le c/\sqrt{nm}$. This replaces the previous internal width $O((nm)^{-1})$ in [Relative binary gate](binary-relative-gate.md#actual-complement-on-a-narrow-tube), while removing its longitudinal-width restriction altogether. Arbitrary fast occupation and arbitrary slow derivatives are included.

There is a sharp limitation to this subsidiary proof: its quadratic transverse loss is already present on commuting backgrounds and is restored by the positive kinetic square that was dropped. The exact factorization below supplies that cancellation and proves the stronger absolute-width theorem stated above.

This is a new twenty-fifth-batch derivation, pending independent review. The frame-free-connection subagent developed the unrestricted longitudinal comparison and full-form estimate; the child-zero-projection subagent developed the exact trace expansion and noncommuting example. Only the present research unit was used. The [child capture consequence](binary-child-capture.md) motivates widening the internal region but is not a premise of the proof.

## Exact physical quadratic operator

Use the ordered binary slice $X=b+z$, $z_e=0$, with the trace metric and the real Hermitian bracket $[A,B]=-i(AB-BA)$. The complex cross space is $\operatorname{Hom}(\mathbb C^m,\mathbb C^n)\simeq\mathbb C^M$, and

$$
z_r=\begin{pmatrix}0&Z_r\\ Z_r^\dagger&0\end{pmatrix},
\qquad r\ne e.
\tag{4}
$$

Realification has $16M$ bosonic coordinates and $32M$ real fast fermions. The sign convention for identifying the real skew operator $K_r=\operatorname{ad}(b_r)|_{\mathfrak n}$ with $-i\Delta_r$ can be reversed consistently without changing any frequency below.

The [exact density identity](binary-relative-gate.md#exact-density) gives

$$
q_K[u]=\frac12\|p_bu\|^2+\frac12\|p_zu\|^2
 +\frac12\|\mathcal L_b p_zu+\mathcal L_zp_{b_\perp}u-\mathcal J_bu\|^2.
\tag{5}
$$

The half-density scalar potential is zero. The last term includes the complete fermionic orbit generator and is nonnegative. The present comparison drops this entire square; it does not retain only its favorable fast part.

Write $U_r=\Delta_r$ for $r\ne e$. The full potential term quadratic in $z$ includes both the square of the linear curvature and the pairing of $[b_i,b_j]$ with $[z_i,z_j]$. Its Hermitian matrix on $\mathbb C^8\otimes\mathbb C^M$ is

$$
\mathsf V_{rs}
=\delta_{rs}\left(D^2+\sum_{t\ne e}U_t^2\right)
 +U_rU_s-2U_sU_r,
\qquad r,s\ne e.
\tag{6}
$$

In particular, $\mathsf V_{sr}^*=\mathsf V_{rs}$. One way to verify the order of the last two products is to start with the linear-curvature matrix $\delta_{rs}\sum_i\Delta_i^2-U_sU_r$. The internal-curvature pairing adds $[U_r,U_s]$, giving (6). Omitting that pairing would produce the averaged frozen-charge oscillator instead of the physical quadratic potential.

There is no term linear in a transverse $U_r$ in (6). The pair involving the slice axis is exactly $\frac12\|[b_e,z_r]\|^2$. The apparently relevant internal curvature $[b_e,b_r]$ pairs with $[z_e,z_r]=0$. Thus arbitrary noncommuting longitudinal internal matrices do not change the quadratic dependence on the transverse tuple.

The physical fast Yukawa operator has Hermitian one-body matrix

$$
\mathsf L_b=\gamma^e\otimes D+\sum_{r\ne e}\gamma^r\otimes U_r
\quad\text{on }\mathbb C^{16}\otimes\mathbb C^M.
\tag{7}
$$

This is the physical Yukawa matrix, without the extra curvature matrix that occurs when the sixteen isolated fast charge squares are averaged. Let $F_f(b)$ be its fermionic second quantization with the usual vacuum constant. Its ground energy is $-\frac12\operatorname{Tr}|\mathsf L_b|$, since $\operatorname{Tr}\mathsf L_b=0$.

Define the flat-kinetic comparison operator and its excitation parts by

$$
\begin{aligned}
H_{q,b}&=K_z+V_{q,b}(z)+F_f(b)=H_{B,b}+H_{F,b}+e_b,\\
E_B(b)&=\operatorname{Tr}_{\mathbb C^{8M}}\sqrt{\mathsf V_b},
&H_{B,b}&=K_z+V_{q,b}-E_B,\\
E_F(b)&=-\frac12\operatorname{Tr}_{\mathbb C^{16M}}|\mathsf L_b|,
&H_{F,b}&=F_f(b)-E_F,\\
e_b&=E_B+E_F.
\end{aligned}
\tag{8}
$$

Each complex bosonic frequency occurs twice in the real coordinate representation, which explains the absence of $1/2$ in $E_B$. Both excitation operators are nonnegative. These definitions use the full quadratic physical potential (6), even though its curvature-cross summand need not be nonnegative by itself.

## Uniform band

At zero transverse tuple the exact matrices and energies are

$$
\mathsf V_0=I_8\otimes D^2,
\qquad \mathsf L_0=\gamma^e\otimes D,
\qquad E_B(0)=8\operatorname{Tr}D,
\qquad E_F(0)=-8\operatorname{Tr}D.
\tag{9}
$$

Thus the ground energy cancels for every ordered $D$, without any bound on its condition number or diameter.

The eight spatial directions are fixed in number. Matrix multiplication and Cauchy–Schwarz give

$$
\|\mathsf V_b-\mathsf V_0\|\le4s^2,
\qquad
\|\mathsf V_b-\mathsf V_0\|_1\le C\Xi,
\qquad
\|\mathsf L_b-\mathsf L_0\|\le\sqrt8\,s.
\tag{10}
$$

For the trace-norm bound, use $\|U_rU_s\|_1\le\|U_r\|_{\rm HS}\|U_s\|_{\rm HS}$ and sum over the fixed spatial index set. It is unnecessary to replace this trace quantity by $Ms^2$.

Choose an absolute $c_0>0$ sufficiently small. If $s\le c_0g$, then

$$
\mathsf V_b\ge\tfrac12g^2I,
\qquad
\operatorname{dist}(0,\sigma(\mathsf L_b))\ge\tfrac12g.
\tag{11}
$$

The bosonic oscillator has a unique positive Gaussian ground state and frequencies at least $g/\sqrt2$. The fermionic ground fills the negative spectral subspace of $\mathsf L_b$ and is a unique Slater line; its excitation energies are at least $g/2$. Consequently

$$
\boxed{\ H_{B,b}+H_{F,b}\ge c_1g(1-P_b).\ }
\tag{12}
$$

Positive square roots and gapped spectral projections vary smoothly with all matrix entries, so $P_b$ is smooth throughout the absolute-width region. It is equivariant under the residual block gauge group. Along the homotopy $U_r\mapsto tU_r$, no fermion frequency crosses zero. Its parity and central gauge character therefore equal those of the longitudinal commuting vacuum: even and neutral. The projection can thus be used on ordinary physical slice sections. No common kernel of the sixteen noncommuting fast charges is asserted.

## Ground-energy defect

The bosonic energy shift is controlled directly by (10). For the positive path $A_t=\mathsf V_0+t(\mathsf V_b-\mathsf V_0)$,

$$
\frac d{dt}\operatorname{Tr}\sqrt{A_t}
=\frac12\operatorname{Tr}\left(A_t^{-1/2}(\mathsf V_b-\mathsf V_0)\right),
\qquad
|E_B(b)-E_B(0)|\le C\Xi/g.
\tag{13}
$$

All lower spectral bounds are uniform in the largest longitudinal frequency.

For the fermions put $W=\sum_{r\ne e}\gamma^r\otimes U_r$ and $L_t=\mathsf L_0+tW$. Since $D>0$,

$$
\operatorname{sign}(\mathsf L_0)=\gamma^e\otimes I_M,
\qquad
\left.\frac d{dt}\operatorname{Tr}|L_t|\right|_{t=0}
=\operatorname{Tr}\bigl((\gamma^e\otimes I)W\bigr)=0.
\tag{14}
$$

The last equality is the exact spin trace $\operatorname{Tr}_{\rm spin}(\gamma^e\gamma^r)=0$ for $r\ne e$; no commutation of $D$ with the $U_r$ is used. Along the gapped path, the trace Hessian obeys

$$
\left|\frac{d^2}{dt^2}\operatorname{Tr}|L_t|\right|
\le\frac Cg\operatorname{Tr}W^2,
\qquad
\operatorname{Tr}W^2=16\Xi.
\tag{15}
$$

For completeness, diagonalize $L_t$ at the differentiation point. The second derivative is a sum of $|W_{ab}|^2$ times the divided difference of the sign function. Same-sign pairs contribute zero; opposite-sign pairs have denominator $|\lambda_a|+|\lambda_b|\ge g$. This proves (15), including eigenvalue multiplicity by continuity. Integrating twice and combining (9), (13), and (14) proves (2).

Thus the removed $O(Ma d)$ loss in the scalar-reference comparison was not required by the physical quadratic band. The actual trace defect starts at second order in transverse matrices, while the longitudinal spectrum cancels exactly.

## Full Hamiltonian form

The exact binary potential has no term cubic in $z$, because $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. Keeping all quadratic curvature terms in (6), the full potential is exactly $V_b+V_{q,b}+V_4(z)$, with $V_4\ge0$. The Yukawa operator splits into its slow, fast, and mixed parts. Dropping only the positive square in (5) consequently gives

$$
\boxed{\ q_H\ge q_{H_s}+H_{B,b}+H_{F,b}+e_b+V_4+F_{\rm mix}(z).\ }
\tag{16}
$$

Here $H_s$ is the complete canonical sum of the two child Hamiltonians and free center kinetic energy. It acts on the full slow–fast section. Its nonnegativity follows from the average of all sixteen canonical slow charge squares, without imposing a separate slow Gauss constraint. In particular the negative slow Yukawa term has not been bounded separately or removed from $H_s$.

The mixed Yukawa term has one slow and one fast fermion. Use creation and annihilation operators for the actual gapped fermion vacuum of (7), rather than the scalar vacuum. Cauchy–Schwarz and the excitation gap imply

$$
\pm F_{\rm mix}(z)
\le\epsilon H_{F,b}+\frac{CN}{\epsilon g}|z|^2,
\qquad \epsilon>0.
\tag{17}
$$

The rank factor follows from the binary restricted adjoint trace

$$
\sum_{r\ne e}\operatorname{Tr}_{\mathfrak n}
\bigl(\operatorname{ad}(z_r)\operatorname{ad}(z_r)^*\bigr)
=N|z|^2.
\tag{18}
$$

Indeed the two off-diagonal blocks of each $\operatorname{ad}(z_r)$ have equal squared Hilbert–Schmidt norm, and their sum is the full Casimir trace $2N\|z_r\|^2$. A unitary change to the background fermion polarization preserves this coefficient sum. The fixed spin dimension contributes only an absolute constant. The argument applies to entangled slow and fast spin vectors.

The actual bosonic oscillator satisfies a moment inequality independent of its largest frequency:

$$
\boxed{\ |z|^2\le Cg^{-2}H_{B,b}+CM/g.\ }
\tag{19}
$$

To prove it, diagonalize the real oscillator into frequencies $\omega_j\ge cg$. For each coordinate, $x_j^2\le2\omega_j^{-2}h_j+\omega_j^{-1}$, where $h_j=\omega_j a_j^*a_j$ is its excitation Hamiltonian. Sum over the $16M$ real modes. Bounding the entire zero-point energy by its largest frequency would lose the uniformity in longitudinal diameter; (19) avoids that step.

Equations (2), (16), (17), and (19) yield the unrestricted actual form inequality

$$
\begin{aligned}
q_H[u]\ge{}&q_{H_s}[u]
 +\int\left(1-\frac{CN}{\epsilon g^3}\right)
       \langle u,H_{B,b}u\rangle_f\,db
 +(1-\epsilon)\int\langle u,H_{F,b}u\rangle_f\,db
 +\langle u,V_4u\rangle\\
&-C\int\left(\frac{\Xi}{g}+\frac{NM}{\epsilon g^2}\right)\|u(b)\|_f^2\,db.
\end{aligned}
\tag{20}
$$

Take $\epsilon=1/4$. Once $g^3\ge C N$, the oscillator coefficient is bounded below by a positive absolute constant. Therefore

$$
q_H[u]\ge q_{H_s}[u]
 +c\int g\|(1-P_b)u\|_f^2\,db+\langle u,V_4u\rangle
 -C\int\left(\frac{\Xi}{g}+\frac{NM}{g^2}\right)\|u\|_f^2\,db.
\tag{21}
$$

This quantitative inequality also controls vectors that are not in the complement. If $\Xi/g^2$ and $NM/g^3$ are sufficiently small absolute constants, its negative term is absorbed on $P_b^\perp$, proving (3). Making both ratios tend to zero gives a correspondingly vanishing error in (21), without requiring a small norm difference between the background vacuum and a scalar Gaussian.

All these are form inequalities for arbitrary fast occupation and arbitrary slow momentum. Initially take an equivariant compact slow core with Schwartz fast dependence. On any bounded ordered slow region with positive lower $g$, impose Dirichlet slow boundary conditions and close the form. The smooth Gaussian band has bounded parameter derivatives and moments on compact subsets, so its projection preserves the relevant form-core closure. The constraint $P_bu=0$ defines a closed complement form with lower bound $c_2\inf g$. The pointwise coefficients in (20) remain independent of the largest longitudinal frequency; compactness is used here only for the local domain statement.

## Geometric width

Write $b_i=c_iT_{n,m}+u_i^{(n)}\oplus u_i^{(m)}$, with each child matrix traceless and $\|T_{n,m}\|_{\rm HS}=1$. The mass-normalized cross-center coefficient is $\kappa=\sqrt{N/M}$. Directly taking the cross-space trace gives the exact identity

$$
\boxed{
\Xi=N|c_\perp|^2
 +m\sum_{r\ne e}\|u_r^{(n)}\|_{\rm HS}^2
 +n\sum_{r\ne e}\|u_r^{(m)}\|_{\rm HS}^2.
}
\tag{22}
$$

The child traces remove the mixed terms. Thus the trace condition in (3) bounds a weighted transverse child radius, not the full child radius. In particular, with

$$
r_{k,\perp}^2=\sum_{r\ne e}\|u_r^{(k)}\|_{\rm HS}^2,
\tag{23}
$$

it implies $r_{n,\perp}\le Cg/\sqrt m$ and $r_{m,\perp}\le Cg/\sqrt n$. There is no restriction on $u_e^{(n)}$ or $u_e^{(m)}$ beyond the ordering condition $D\ge gI$.

For an isotropic tube with transverse cross norm $s\le a d$ and $g\asymp d$, (3) is implied by $a\le c/\sqrt M$ and $d^3\ge CNM$. If the longitudinal widths are also bounded by an absolute multiple of $d$, then $\rho=|c|\asymp d\sqrt{M/N}$ and the sufficient separation scale remains

$$
\rho\gtrsim M^{5/6}N^{-1/6},
\tag{24}
$$

namely $N^{3/2}$ for balanced blocks. At that balanced scale the new transverse operator width is of order one, compared with order $N^{-1}$ in the preceding sufficient theorem. Longitudinal widths may be of order $N$, or may be larger when no comparison between $g$ and the mean center separation is imposed.

The radius relation in (24) is not asserted for arbitrary longitudinal spectra. Nor does this theorem establish that an actual low-energy child occupies the permitted transverse tube. The full-radius small-ball argument in [Binary tube and low-energy child capture](binary-child-capture.md#geometric-inclusion) no longer follows from these hypotheses, since it bounded the longitudinal child coordinate as well. Any further transverse spectral-window restriction requires its own estimate.

## Limitation of dropping the kinetic square

The quadratic error in (2) cannot be removed uniformly from this particular comparison. Consider a commuting background, diagonalize both child tuples, and let a cross-root separation vector be $\lambda_{ab}=(d_{ab},v_{ab})$, with $d_{ab}>0$. The flat-kinetic bosonic potential has one complex frequency $d_{ab}$ in the direction $v_{ab}$ and seven complex frequencies $|\lambda_{ab}|$. Its fermionic ground energy is $-8|\lambda_{ab}|$. Hence the exact comparison ground energy is

$$
\boxed{
e_b=\sum_{a,b}\left(d_{ab}-\sqrt{d_{ab}^2+|v_{ab}|^2}\right).
}
\tag{25}
$$

For $D=dI$ and $|v_{ab}|=hd$ on every cross root,

$$
e_b=-Md\bigl(\sqrt{1+h^2}-1\bigr)
=-\frac12Mh^2d+O(Mh^4d).
\tag{26}
$$

This example can use purely internal transverse matrices: for even $n$, take one child transverse matrix with eigenvalues $hd$ and $-hd$ in equal multiplicities, the other child zero, and scalar longitudinal blocks. Thus the loss is not solely a center-angle effect. All background matrices commute, and the slow curvature is zero.

The exact scalar fast kinetic matrix for this root is $I+v_{ab}v_{ab}^{\mathsf T}/d_{ab}^2$. Retaining it changes the first bosonic frequency to $|\lambda_{ab}|$ and restores zero ground energy. Consequently (26) is a definite obstruction to an absolute transverse width in a proof that drops the entire reconstructed square while retaining the same child Hamiltonian. It is not an obstruction to an absolute-width complement theorem for the actual Hamiltonian.

The algebraic difficulty in retaining the full fast kinetic term is also explicit. Put $A=\mathcal L_z$ and $B=\mathcal L_b$. Ignoring only the lower-order orbit spin for this principal-symbol calculation, the exact momentum quadratic form is

$$
|p_b|^2+|p_z|^2+|Bp_z+Ap_b|^2.
\tag{27}
$$

Minimizing over $p_b$ at fixed $p_z$ gives

$$
|p_z|^2+\langle Bp_z,(I+AA^*)^{-1}Bp_z\rangle,
\tag{28}
$$

which can be strictly smaller than $|p_z|^2+|Bp_z|^2$. Therefore one cannot simply claim $K\ge K_s+K_f(b)$ for arbitrary slow momentum. The annihilation factorization below controls this coupling after the oscillator potential and zero-point energy are included. The exact density identity alone does not remove it.

## Frozen principal trace beyond the comparison

The next algebraic cancellation can be seen explicitly without claiming a new full-form estimate. Freeze the principal reconstructed fast kinetic matrix but omit its slow-momentum and orbit-spin cross terms. In complex cross coordinates that matrix is

$$
\mathsf G_{rs}=\delta_{rs}I+U_rD^{-2}U_s.
\tag{29}
$$

The resulting physical quadratic principal oscillator has ground-energy trace

$$
e_G=\operatorname{Tr}\sqrt{\mathsf G^{1/2}\mathsf V\mathsf G^{1/2}}
 -\frac12\operatorname{Tr}|\mathsf L_b|.
\tag{30}
$$

This includes the physical curvature cross term in $\mathsf V$ and the physical fermion matrix (7). It is not the averaged sum of the isolated fast charge squares, and it is not a replacement for the full square in (5).

When $D=dI$, set $T=\sum_rU_r^2$, $\mathsf A_{rs}=U_rU_s$, $\mathsf R_{rs}=U_sU_r$, and $\mathsf B=I_8\otimes T+\mathsf A-2\mathsf R$. Then $\mathsf G=I+\mathsf A/d^2$, $\mathsf V=d^2I+\mathsf B$. Trace functional calculus through fourth degree gives

$$
\begin{aligned}
E_{B,G}
&=8Md+\frac{\operatorname{Tr}(\mathsf A+\mathsf B)}{2d}
 +\frac{\operatorname{Tr}(\mathsf A\mathsf B)/2
 -\operatorname{Tr}(\mathsf A+\mathsf B)^2/8}{d^3}
 +O(Mh^6d)\\
&=8Md+\frac{4\operatorname{Tr}T}{d}
 -\frac{\operatorname{Tr}T^2}{d^3}+O(Mh^6d),
\qquad h=s/d.
\end{aligned}
\tag{31}
$$

For the last equality, $\operatorname{Tr}(\mathsf A+\mathsf B)=8\operatorname{Tr}T$ and the fourth-degree numerator is $-\operatorname{Tr}(\mathsf A-\mathsf B)^2/8$. Since $\mathsf A-\mathsf B=2\mathsf R-I_8\otimes T$, the identities $\operatorname{Tr}\mathsf R^2=\operatorname{Tr}(\mathsf R(I_8\otimes T))=\operatorname{Tr}T^2$ give the displayed result.

On the fermion side,

$$
\mathsf L_b^2=d^2I+I_{16}\otimes T
 +\sum_{r<s}\gamma^{rs}\otimes[U_r,U_s].
\tag{32}
$$

The last summand has zero spin trace; its square has spin trace $16\sum_{r<s}\|[U_r,U_s]\|_{\rm HS}^2$. Consequently

$$
E_F=-8Md-\frac{4\operatorname{Tr}T}{d}
 +\frac{\operatorname{Tr}T^2+\sum_{r<s}\|[U_r,U_s]\|_{\rm HS}^2}{d^3}
 +O(Mh^6d),
\tag{33}
$$

and therefore

$$
\boxed{
e_G=\frac1{d^3}\sum_{r<s}\|[U_r,U_s]\|_{\rm HS}^2+O(Mh^6d).
}
\tag{34}
$$

The remainder has an absolute constant for sufficiently small fixed $h$, since the analytic matrix expansions have operator norm bounded by $Ch^2$ and matrix dimension proportional to $M$. Equation (34) shows that retaining the exact frozen principal kinetic matrix removes the quadratic transverse loss. It supplies a concrete curvature term for the full-form treatment below, rather than a presumed exact common fast vacuum.

For example, in the physical $2+1$ Pauli family $D=dI_2$, $U_1=A\sigma_1$, $U_2=A\sigma_3$, put $x=A^2/d^2<1/2$. Direct diagonalization gives

$$
\begin{aligned}
e_G/d={}&2\sqrt{1-2x}+2\sqrt{(1+2x)(1+4x)}
 +12\sqrt{1+2x}-8\sqrt{1+4x}-8\\
={}&8x^2-24x^3+O(x^4),\\
e_b/d={}&2\sqrt{1-2x}+12\sqrt{1+2x}-6\sqrt{1+4x}-8\\
={}&-2x+5x^2+O(x^3).
\end{aligned}
\tag{35}
$$

The first leading coefficient agrees with $\|[U_1,U_2]\|_{\rm HS}^2=8A^4$. The second confirms the negative quadratic defect of the comparison actually used in (3).

## Absolute operator tube

Return to the mass-normalized center decomposition $b_i=c_iT_{n,m}+u_i$, where $u_i=u_i^{(n)}\oplus u_i^{(m)}$ is traceless inside each child. Fix an absolute small constant $a_0>0$ and impose

$$
d=\sqrt{N/M}\,c_e>0,
\qquad
|c_\perp|\le a_0c_e,
\qquad
\left(\sum_i\|u_i\|_{\rm op}^2\right)^{1/2}\le a_0d.
\tag{36}
$$

All constants below are independent of rank after $a_0$ is fixed sufficiently small. The cross matrices satisfy $D=dI+O(a_0d)$ and $\sum_{r\ne e}\|U_r\|^2\le Ca_0^2d^2$. Thus $\mathsf G\asymp I$, the complete physical Hessian $\mathsf V\asymp d^2I$, and the physical fermion matrix has gap $cd$. The physical quadratic principal oscillator defined by (29)--(30) consequently has a smooth even neutral rank-one ground band, denoted $P_b^{\rm pr}$, and excitation operators $H_B^{\rm pr},H_F$ satisfying

$$
H_B^{\rm pr}+H_F\ge c d(1-P_b^{\rm pr}).
\tag{37}
$$

This projection differs from the flat-kinetic projection in (12). It uses the full frozen principal fast kinetic matrix, but remains only a quadratic reference band for the full interacting operator.

## Curvature trace estimate

On the tube (36), the full principal ground-energy defect obeys

$$
\boxed{
|e_G(b)|\le\frac C{d^3}
\sum_{i<j}\|[\Delta_i,\Delta_j]\|_{\rm HS}^2
=\frac C{d^3}\left(m\delta_n^2+n\delta_m^2\right),
}
\tag{38}
$$

where $\delta_k^2=\sum_{i<j}\|[u_i^{(k)},u_j^{(k)}]\|_{\rm HS}^2$. The bracket may be read as either the ordinary commutator inside the norm or the real Hermitian bracket; their norms agree. The final identity uses tracelessness of each child commutator, so the cross term in the Hom-space trace is zero.

Here is an algebraic proof with a dimension-independent coefficient. Write $\Delta_e=dI+Y_e$ and $\Delta_r=Y_r$ for $r\ne e$, with $\|Y\|_{\rm op,tuple}\le Ca_0d$. The inverse, square-root, and trace expressions in (30) admit absolutely convergent analytic expansions in these nine matrices, with word coefficients bounded geometrically in the word degree. All coefficients are real after taking the spin and spatial traces. For commuting $Y_i$, simultaneous diagonalization reduces each cross root to the ordinary exact scalar fast oscillator, so $e_G$ is identically zero. Every homogeneous trace polynomial in its expansion therefore has zero commutative image.

Sort each trace word into a fixed order of the letters. The commutative terms cancel, while each difference contains a commutator $C=[Y_i,Y_j]$. By cyclicity, a remaining term has the form $\operatorname{Re}\operatorname{Tr}(CW)$. Since $C^*=-C$,

$$
\operatorname{Re}\operatorname{Tr}(CW)
=\frac12\operatorname{Tr}\bigl(C(W-W^*)\bigr).
\tag{39}
$$

Reversing the word $W$ introduces a second commutator. Hilbert–Schmidt pairing bounds each resulting term by a product of two commutator Hilbert–Schmidt norms and the operator norms of the remaining letters. Thus a degree-$\ell$ coefficient is bounded by

$$
C^{\ell}\ell^4 d^{1-\ell}(Ca_0d)^{\ell-4}
\sum_{i<j}\|[Y_i,Y_j]\|_{\rm HS}^2,
\qquad \ell\ge4.
\tag{40}
$$

The coefficients of lower degree vanish. Taking $a_0$ small enough makes the sum converge and proves (38). No factor $M$ is introduced by a bound on a scalar trace: its rank dependence remains inside the actual commutator Hilbert–Schmidt norms. This proof needs only an absolute bound on the energy defect, not a sign for it.

When $Y_e=0$, the transverse sign symmetry makes the series even. Combining (34) with the same argument gives the sharper relative remainder

$$
\left|e_G-d^{-3}\sum_{r<s}\|[U_r,U_s]\|_{\rm HS}^2\right|
\le Ca_0^2d^{-3}\sum_{r<s}\|[U_r,U_s]\|_{\rm HS}^2.
\tag{41}
$$

In particular the frozen principal ground energy is nonnegative in this scalar-longitudinal subcase for sufficiently small $a_0$. The full theorem below uses the general bound (38).

## Exact annihilation factorization

Use real fast coordinates in this section. Write $A=\mathcal L_b$ and $B=\mathcal L_z$, so the exact kinetic form (5) is

$$
q_K=\tfrac12\|p_b\,\cdot\,\|^2
 +\tfrac12\|p_z\,\cdot\,\|^2
 +\tfrac12\|A p_z+Bp_{b_\perp}-\mathcal J_b\|^2.
\tag{42}
$$

Let $G=I+A^*A$ be the realification of (29), and let $O$ be the real physical potential Hessian (6). The positive Gaussian precision $R$ is the unique positive solution of

$$
RGR=O,
\qquad
R=G^{-1/2}(G^{1/2}OG^{1/2})^{1/2}G^{-1/2},
\quad
R\asymp dI.
\tag{43}
$$

Put $a_b=p_z-iRz$ and $E_B^{\rm pr}=\frac12\operatorname{Tr}_{\mathbb R}(GR)$. Then $H_B^{\rm pr}=\frac12a_b^*Ga_b$ is the bosonic excitation operator. Exact integration by parts gives

$$
\boxed{
K+\tfrac12\langle z,Oz\rangle-E_B^{\rm pr}
=K_s+\tfrac12a_b^*a_b
 +\tfrac12\bigl(Aa_b+Bp_{b_\perp}-\mathcal J_b\bigr)^*
                \bigl(Aa_b+Bp_{b_\perp}-\mathcal J_b\bigr)
 +W_b,
}
\tag{44}
$$

where

$$
W_b=\frac12\operatorname{div}_{b_\perp}(B^*ARz).
\tag{45}
$$

To verify every contribution, let $C_A$ denote one row of $A p_z+Bp_{b_\perp}-\mathcal J_b$, and let $v_A=(ARz)_A$. The row is symmetric: $A$ is independent of $z$, and the coefficients of $B$ depend only on $b_e,z$, while its derivatives are transverse slow derivatives. Hence

$$
\| (C_A-i v_A)u\|^2
=\|C_Au\|^2+\|v_Au\|^2
 -\langle u,(A_A\partial_z+B_A\partial_{b_\perp})v_A\,u\rangle.
\tag{46}
$$

The orbit-spin multiplier commutes with the real scalar $v_A$, so it adds no cross term to this identity. The direct fast square similarly contributes $\operatorname{Tr}R$. Summing the fast derivatives gives $\operatorname{Tr}(GR)=2E_B^{\rm pr}$, and the quadratic multiplication term cancels because $RGR=O$. The remaining slow derivative is exactly (45). Thus (44) retains the entire orbit spin and the slow–fast principal coupling; neither is bounded separately.

Since $\|A\|\le C$ on (36),

$$
\frac12a_b^*a_b\ge\frac1{1+\|A\|^2}H_B^{\rm pr}\ge cH_B^{\rm pr}.
\tag{47}
$$

The other square in (44) is nonnegative. This is why the raw-symbol minimization (28) does not force a zero-point loss after the potential is included.

## Derivative row

The scalar correction in (45) has the rank-explicit bound

$$
\boxed{\ |W_b(z)|\le\frac{CN}{d}|z|^2.\ }
\tag{48}
$$

No gate or occupation assumption on $z$ is needed. Here are the derivative estimates proving it. Let $q$ run through a trace-orthonormal basis of $\mathfrak k_0$, including its relative-center generator, and let $T_q=\operatorname{ad}(q)|_{\mathfrak n}$. The exact restricted Casimir is

$$
\sum_qT_q^*T_q=\sum_qT_qT_q^*=NI_{\mathfrak n}.
\tag{49}
$$

Index transverse slow directions by $h=(j,q)$, $j\ne e$. In the fixed slice,

$$
(\partial_hA)v=-K_e^{-1}T_qv_j,
\quad
(\partial_hA)^*w\text{ has only slot }j,
\quad
\sum_h\|(\partial_hA)v\|^2+\sum_h\|(\partial_hA)^*w\|^2
\le\frac{CN}{d^2}(\|v\|^2+\|w\|^2).
\tag{50}
$$

Consequently $\sum_h\|(\partial_hG)v\|^2\le CN d^{-2}\|v\|^2$. Every derivative of the complete Hessian $O$ inserts one $T_q$ into a fixed finite sum of products $K_iK_j$, including the curvature commutators. Using (49) before or after the other factor, whose operator norm is at most $Cd$, gives

$$
\sum_h\|(\partial_hO)v\|^2\le CN d^2\|v\|^2.
\tag{51}
$$

Differentiate (43) and put $S_h=\partial_hO-R(\partial_hG)R$. Then

$$
(\partial_hR)GR+RG(\partial_hR)=S_h,
\qquad
\sum_h\|S_hv\|^2\le CN d^2\|v\|^2.
\tag{52}
$$

With $Q=G^{1/2}RG^{1/2}\asymp dI$, the Sylvester inverse is

$$
\partial_hR
=G^{-1/2}\int_0^\infty e^{-tQ}G^{1/2}S_hG^{1/2}e^{-tQ}\,dt\,G^{-1/2}.
\tag{53}
$$

Minkowski in the $\ell^2(h)$ row norm, (52), and $\|e^{-tQ}\|\le e^{-cdt}$ imply

$$
\sum_h\|(\partial_hR)v\|^2\le CN\|v\|^2,
\qquad
\sum_h\|(\partial_h(AR))z\|^2\le CN|z|^2.
\tag{54}
$$

The columns of $B$ satisfy $B_h=\pm K_e^{-1}[z_j,q]$. Another application of (49) gives $\sum_h\|B_h\|^2\le CN d^{-2}|z|^2$. Also $\partial_hB_h=0$, because $B$ depends on $b_e,z$ and these derivatives are transverse. Thus
$2W_b=\sum_h\langle B_h,(\partial_h(AR))z\rangle$, and Cauchy–Schwarz proves (48).

## Absolute-width complement

The exact factorization, the physical fermion split, and (38) give an actual form estimate before imposing a complement condition. The oscillator covariance on (36) obeys

$$
|z|^2\le Cd^{-2}H_B^{\rm pr}+CM/d.
\tag{55}
$$

Use (55) both in (48) and in the actual-polarization mixed-Yukawa bound (17), with $g\asymp d$. Retaining the complete slow Hamiltonian yields, when $d^3\ge CN$,

$$
\boxed{
q_H\ge q_{H_s}+cH_B^{\rm pr}+cH_F+V_4
 -\frac C{d^3}(m\delta_n^2+n\delta_m^2)
 -\frac{CNM}{d^2}.
}
\tag{56}
$$

The constants absorb the fixed coefficient in (47). This estimate keeps arbitrary fast occupation, all slow derivatives, and the complete child curvature. The negative scalar term arises from actual oscillator moments, not from discarding an extensive bosonic zero-point energy.

Localize the slow variables only in an annulus $d\in[d_0,2d_0]$ and the open tube (36), with Dirichlet slow boundary. Put

$$
\epsilon_n=\frac{Cm}{d_0^3},
\qquad \epsilon_m=\frac{Cn}{d_0^3},
\qquad V_k=\frac12\delta_k^2.
\tag{57}
$$

After adjusting the absolute constant, the curvature loss in (56) is at most $\epsilon_nV_n+\epsilon_mV_m$. For each child,

$$
H_k-\epsilon_kV_k
\ge(1-\epsilon_k)H_k-\epsilon_k\|F_k\|,
\qquad \|F_k\|\le Ck^2a_0d_0
\quad\text{on the tube}.
\tag{58}
$$

The first inequality follows from $H_k=K_k+V_k+F_k$ and $K_k\ge0$. The second uses the one-body bound $\|\gamma\cdot\operatorname{ad}(u)\|\le Ca_0d_0$ and the $O(k^2)$ fermion modes. Thus the total extra loss is

$$
\epsilon_n\|F_n\|+\epsilon_m\|F_m\|
\le\frac{Ca_0(mn^2+nm^2)}{d_0^2}
=\frac{Ca_0NM}{d_0^2}.
\tag{59}
$$

It has the same separation dependence as the last term in (56). Combining (37), (56), and (59) proves the unrestricted inequality

$$
\begin{aligned}
q_H[u]\ge{}&q_{K_c}[u]
 +(1-\epsilon_n)q_{H_n}[u]+(1-\epsilon_m)q_{H_m}[u]
 +c d_0\|(1-P_b^{\rm pr})u\|^2
 +\langle u,V_4u\rangle
 -\frac{CNM}{d_0^2}\|u\|^2.
\end{aligned}
\tag{60}
$$

Choose $d_0^3\ge C NM$ with a sufficiently large absolute constant. Then $\epsilon_n,\epsilon_m<1$, and the last term is absorbed on the complement. This proves the main theorem:

$$
\boxed{
P_b^{\rm pr}u=0\quad\Longrightarrow\quad
q_H[u]\ge q_{K_c}[u]
 +(1-\epsilon_n)q_{H_n}[u]+(1-\epsilon_m)q_{H_m}[u]
 +c' d_0\|u\|^2.
}
\tag{61}
$$

The local core and form-closure statement is the same as after (21), now with the smooth Gaussian precision (43). The original positive square remains in the exact identity (44), so neither an orbit-spin truncation nor a separate estimate on $Bp_bu$ is needed. There is no rank-dependent reduction of the tube width $a_0$, and no restriction on the fast coordinate $z$.

For balanced blocks, $d_0^3\asymp NM\asymp N^3$ corresponds to $d_0\asymp N$ and mass-normalized center radius $\rho\asymp N^{3/2}$. The permitted internal operator radius is $a_0d_0\asymp N$, so the preceding narrow-tube full-child small-ball obstruction does not carry over. This geometric fact does not assert actual channel capture.

The completed result is the absolute-width actual quadratic ground-band complement theorem (61), with the explicit unrestricted error (60), and the complementary unrestricted-longitudinal theorem (3). The later [enlarged normal-band estimate](binary-interacting-band.md#retained-bosonic-band) retains the number coercivity before the final ground-band projection: at $d_0^3\ge CN$, it gives an actual complement gap after retaining bosonic occupations $K\gtrsim(N/d_0^3)M$, with all fermions unrestricted. Thus the $d_0^3\ge CNM$ requirement here concerns this quadratic ground-band complement, not every enlarged-band complement. To use these estimates for a parent spectral vector requires controlled physical slow localization and an appropriate retained-band observation or channel norm. The collective loss remains explicit in (60), and neither result resolves the $N^{-1}$ positive point-spectrum question.
