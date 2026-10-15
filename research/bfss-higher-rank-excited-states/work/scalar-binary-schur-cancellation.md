# Scalar binary Schur cancellation

Date: 2026-10-16. Status: exact leading static coefficient at the scalar point of every fixed binary partition $N=n+m$. The complete coefficient of $r^{-2}$ vanishes on the full slow Clifford module after the virtual Yukawa term is included. This generalizes the scalar SU(3) calculation in [binary vacuum coefficient](binary-vacuum-coefficient.md) and supplies explicit SU(4) $3+1$ and $2+2$ values. The assertion is at $B_n=B_m=0$ and zero slow momentum. It is not an assertion on the whole commuting-child locus or a uniform estimate for a dressed channel. The unit [ENTRY](../ENTRY.md) was read in full.

## Normalization

Use Hermitian matrices, the trace metric, the real bracket $[X,Y]=(XY-YX)/i$, and the Clifford convention $\{\theta_A,\theta_B\}=\delta_{AB}$. Set the semiclassical parameter to one:

$$
H=-\frac12\Delta+\frac12\sum_{i<j}|[X_i,X_j]|^2+V_F.
\tag{1}
$$

The slow color space is

$$
\mathfrak k_0=\mathfrak{su}(n)\oplus\mathfrak{su}(m)\oplus\mathbb RC,
\qquad
C=\operatorname{diag}\left(
\sqrt{\frac{m}{nN}}I_n,
-\sqrt{\frac{n}{mN}}I_m\right).
\tag{2}
$$

Thus $|C|=1$. Write the scalar background as $ceC$, $|e|=1$, and use the common external root separation

$$
r=\omega c,\qquad \omega=\sqrt{\frac{N}{nm}}.
\tag{3}
$$

The real external color space $\mathfrak n$ is the realification of $\operatorname{Mat}_{n\times m}(\mathbb C)$ and has dimension $2nm$. Its eight transverse copies give $16nm$ real fast bosons. Each orthonormal real boson has vacuum variance $1/(2r)$. All $16\dim\mathfrak k_0$ slow Majorana generators are retained, including both complete child modules.

For a trace-orthonormal slow basis $q$, let $R_q$ be its Hermitian complex representation on the rectangular matrices and let $K_q$ be the corresponding real skew representation:

$$
R_qZ=q_nZ-Zq_m,\qquad R_C=\omega I_{nm},\qquad
K_q=\operatorname{Re}_{\mathbb R}(-iR_q),
\qquad
I_q=\operatorname{Tr}_{\mathfrak n}K_q^*K_q
=2\operatorname{Tr}_{\mathbb C}R_q^2.
\tag{4}
$$

Here the first formula includes the scalar parts of the two diagonal blocks when $q=C$. The trace-orthonormal fundamental Casimir identity gives

$$
\begin{aligned}
\sum_qR_q^2
&=\left(\frac{n^2-1}{n}+\frac{m^2-1}{m}
+\frac{N}{nm}\right)I_{nm}=NI_{nm},\\
I:=\sum_q I_q&=2nmN,\\
\sum_q(\operatorname{Tr}_{\mathbb C}R_q)^2
&=(nm\omega)^2=nmN
=\sum_q\operatorname{Tr}_{\mathbb C}R_q^2.
\end{aligned}
\tag{5}
$$

The traceless summands have zero complex trace, so only $C$ contributes to the last squared-trace sum. The formula also covers $n=1$ or $m=1$, with the corresponding traceless summand absent.

## Vacuum derivative

Choose $e$ as the ninth spatial direction and use the fixed-$e$ spectral slice. A parallel displacement in slow color $q$ changes the fast frequency from $rI$ to $rI+\varepsilon R_q$ and leaves its filled fermion projector unchanged. The normalized real Gaussian metric is one eighth of the real trace of the squared relative frequency derivative, for each transverse direction. Hence

$$
\|\partial_{b_e^q}\chi\|^2
=\frac{8}{8r^2}\operatorname{Tr}_{\mathfrak n}R_q^2
=\frac{I_q}{r^2}.
\tag{6}
$$

In a transverse spatial direction $i$, the bosonic frequency has zero first variation at the scalar point. The complex one-particle negative fermion projector and its derivative are

$$
P_- = I_{nm}\otimes\frac{1-\gamma^9}{2},
\qquad
\partial_{b_i^q}P_-=-\frac{R_q\otimes\gamma^i}{2r}.
\tag{7}
$$

The Slater determinant quantum metric is $\frac12\operatorname{Tr}(\partial P_-)^2$. Since the spin trace of $(\gamma^i)^2$ is $16$, it too is $I_q/r^2$. The Berry form vanishes at this point in the real covariant frame. Summing all nine directions and including the kinetic factor $1/2$ gives the full Born–Huang coefficient

$$
V_{\mathrm{BH}}=\frac{9I}{2r^2}.
\tag{8}
$$

Keeping only the center-color derivative would omit the child-color contributions in (5).

## Quartic expectation

Write a fast matrix in each transverse direction as

$$
Y_i=\begin{pmatrix}0&Z_i\\Z_i^\dagger&0\end{pmatrix},
\qquad
\mathbb E[(Z_i)_{a\alpha}\overline{(Z_j)_{b\beta}}]
=\sigma\delta_{ij}\delta_{ab}\delta_{\alpha\beta},
\qquad \sigma=\frac1{2r}.
\tag{9}
$$

For independent $Z,W$, the two diagonal blocks of their ordinary commutator are $ZW^\dagger-WZ^\dagger$ and $Z^\dagger W-W^\dagger Z$. Their squared norms have expectations $2n^2m\sigma^2$ and $2nm^2\sigma^2$, respectively. Consequently

$$
\mathbb E|[Y(Z),Y(W)]|^2
=2nm(n+m)\sigma^2=I\sigma^2.
\tag{10}
$$

There are $\binom82=28$ spatial pairs. Including the potential factor $1/2$ yields

$$
\langle V_4(Y)\rangle=\frac{28}{2}\frac{I}{4r^2}
=\frac{7I}{2r^2}.
\tag{11}
$$

The binary color decomposition has $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$ and $[\mathfrak k_0,\mathfrak n]\subset\mathfrak n$. Thus the pure-fast cubic bosonic term vanishes identically. At the scalar point there is also no child-curvature quadratic term.

## Gauge ordering and density

In this slice the positive square root of the orbit density is

$$
j^{1/2}=\det_{\mathbb C}L,
\qquad L=rI+\sum_q b_e^qR_q.
\tag{12}
$$

At the scalar point the relevant slow Laplacian satisfies

$$
\frac{\Delta j^{1/2}}{j^{1/2}}
=\frac1{r^2}\sum_q\left[
(\operatorname{Tr}_{\mathbb C}R_q)^2-
\operatorname{Tr}_{\mathbb C}R_q^2\right]=0.
\tag{13}
$$

Accordingly the conjugation potential $\frac12j^{-1/2}\Delta j^{1/2}$ contributes zero at this order. The cancellation includes the internal slow-color derivatives.

The longitudinal gauge momentum has both orbital and fermion parts. For an external gauge color $A$, its orbital part contains

$$
L_A^{\mathrm{orb}}
=\sum_{i\perp e,q,F}f_{AqF}
\left(b_i^q p_{Y_i^F}-Y_i^F p_{b_i^q}\right).
\tag{14}
$$

It must be squared before setting $b_i^q=0$ and the external slow momentum to zero. The derivative of $b_i^q$ in the second factor leaves $iY_i^Fp_{Y_i^F}$, whose vacuum mean is $-1/2$. The eight transverse directions therefore give the static coefficient

$$
\left\langle\sum_A(L_A^{\mathrm{orb}})^2\right\rangle_{
\mathrm{static}}=-4I,
\qquad
V_{\mathrm{orb,ordering}}=-\frac{2I}{r^2}.
\tag{15}
$$

This is a coefficient of the differential expression evaluated after ordering, not a negative expectation of a positive operator on a normalizable slow state.

The squared fermion gauge generator instead gives

$$
\left\langle\sum_A(S_A^f)^2\right\rangle_f=4I\,I_s,
\qquad
V_{\mathrm{Gauss,spin}}=\frac{2I}{r^2}I_s.
\tag{16}
$$

Here $I_s$ is the identity on the full slow Clifford module. To check that no slow Clifford matrix has been discarded, let $J$ be the commuting complex structure on $\mathfrak n$. For every two Hermitian representation matrices,

$$
\operatorname{Tr}_{\mathfrak n}(K_qK_{q'}J)
=2\operatorname{Re}\left(\pm i
\operatorname{Tr}_{\mathbb C}(R_qR_{q'})\right)=0.
\tag{17}
$$

The sign depends on the convention for $J$ and is immaterial. The complex trace is real even when $R_q$ and $R_{q'}$ do not commute. Equation (17) removes the imaginary part of the fast Clifford covariance. Its scalar part, the slow Clifford relation, and the spin trace give $16/4=4$ times $I$ in (16). The orbital-spin cross term has zero static vacuum contraction. Thus (13), (15), and (16) give a net zero gauge and density contribution.

## Virtual Yukawa contraction

The complete leading static coupling to the fast complement is the fast-linear slow-fast Yukawa term

$$
W=-i\sum_{i=1}^{8}\sum_{q,a,b,\mu,\nu}
(K_q)_{ab}Y_i^a
\theta_{s,\mu}^{q}\gamma^i_{\mu\nu}\theta_{f,\nu}^{b}.
\tag{18}
$$

The scalar binary scaling is the same as in the explicit coupling calculation in [positive-threshold Schur coefficient](positive-threshold-schur-coefficient.md): this term has size $r^{-1/2}$ on the vacuum, while slow differentiation of its frame has size $r^{-1}$, and the static longitudinal gauge terms have size $r^{-2}$. Pure-fast Yukawa and cubic terms vanish by the binary color grading. Thus no other static source contributes to the virtual coefficient at order $r^{-2}$.

Let $J_0f=\chi f$ and $P=J_0J_0^*$. The source $WJ_0f$ has one bosonic and one fermionic excitation, each of energy $r$. Therefore

$$
PWJ_0=0,\qquad H_fWJ_0=2rWJ_0.
\tag{19}
$$

For the positive symmetric color Gram matrix

$$
G_{qq'}=-\operatorname{Tr}_{\mathfrak n}(K_qK_{q'}),
\qquad \operatorname{Tr}G=I,
\tag{20}
$$

the bosonic covariance supplies $1/(2r)$ and the scalar fast Clifford covariance supplies $1/2$. Equation (17) kills its remaining part. The full slow contraction is consequently

$$
\begin{aligned}
J_0^*W^2J_0
&=\frac1{4r}\sum_{i=1}^{8}\sum_{\mu=1}^{16}
\sum_{q,q'}G_{qq'}
\theta_{s,\mu}^{q}\theta_{s,\mu}^{q'}\\
&=\frac1{4r}\,8\cdot16\cdot\frac12\operatorname{Tr}G\,I_s
=\frac{16I}{r}I_s.
\end{aligned}
\tag{21}
$$

Symmetry of $G$ and the anticommutator replace the slow Clifford product by $\frac12\delta_{qq'}$. No child singlet, child spectral projection, or occupation choice is used. Equations (19) and (21) give the actual leading Hamiltonian Schur contraction

$$
-J_0^*W(H_f|_{P^\perp})^{-1}WJ_0
=-\frac{8I}{r^2}I_s.
\tag{22}
$$

This calculation uses the frozen fast inverse appropriate to the leading static coefficient. It does not replace the full complement resolvent by this inverse in an operator estimate involving unbounded child Hamiltonians.

## Cancellation and first dressing

The complete static coefficient is

$$
\boxed{
\frac1{r^2}
\left(\frac92 I+\frac72 I-2I+2I+0-8I\right)I_s=0.
}
\tag{23}
$$

For the two scalar SU(4) binary channels the nonzero terms are:

| Partition | $I$ | Born–Huang | Quartic | Virtual Yukawa |
| --- | ---: | ---: | ---: | ---: |
| $3+1$ | $24$ | $108/r^2$ | $84/r^2$ | $-192/r^2$ |
| $2+2$ | $32$ | $144/r^2$ | $112/r^2$ | $-256/r^2$ |

The real-parameter first dressed embedding is explicit:

$$
\eta=-\frac1{2r}WJ_0,
\qquad
\eta^*\eta=\frac{4I}{r^3}I_s,
\qquad
J_{\mathrm d}=(J_0+\eta)
\left(1+\frac{4I}{r^3}\right)^{-1/2}.
\tag{24}
$$

It is a fiberwise isometry on the full slow Clifford space, with $\|\eta\|=2\sqrt I\,r^{-3/2}$. Its leading energy correction is

$$
J_0^*W\eta+\eta^*WJ_0+\eta^*H_f\eta
=-J_0^*W(H_f|_{P^\perp})^{-1}WJ_0.
\tag{25}
$$

Thus the first real dressing realizes exactly the virtual term in (23). The adjective real refers to the deformation parameter and self-adjoint fiber problem; it does not require the Majorana-coordinate components of the vacuum to be real.

## Scope of the remainder

The calculation proves cancellation of a specific coefficient, including all slow Clifford contractions. It does not prove that the normalized embedding (24), extended away from the scalar point, intertwines the actual operator with the product channel to order $r^{-5/2}$. In particular:

* Nonzero commuting child matrices split the external frequencies. The common denominator $2r$ used in (19) is then unavailable, even though the child curvature is zero.
* Three or more coarse blocks admit triangle cubic terms. They require additional virtual contractions that are absent in a binary split.
* Actual slow derivatives of the dressing and the child operator require graph estimates. A fiber norm estimate for $\eta$ does not supply them.
* For noncommuting children, [normal vacuum curvature contraction](normal-vacuum-curvature-contraction.md) gives diagonal quadratic curvature size $\kappa^2/r^3$, but the mixed source can still have size $\kappa/r$. Its virtual scale is again $\kappa^2/r^3$. The weighted child-form estimate alone can reduce this only to an annular $R^{-2}$ scalar error, together with an $R^{-3}$ child-form error. It does not yield an $R^{-5/2}$ scalar bound.

Accordingly the explicit cancellation above can be used as a scalar coefficient check for an all-rank charge or dressed-channel construction. Any stronger uniform remainder must be proved for that construction, with the actual child and gauge graph norms retained.
