# One-loop fermion normalization

Date: 2026-10-14. Status: direct evaluation of the leading fermion observable compression in the actual SU(3) binary fast graph, together with a local one-loop calculation for an arbitrary noncommuting SU(2) child. The calculation identifies a concrete canonical normalization behind the equation-of-motion term at order $d^{-3}$. It does not evaluate the full on-threshold Schur coefficient. The unit [ENTRY](../ENTRY.md) was read in full. No independent review is claimed.

Subsequent result: [positive threshold static virial](positive-threshold-static-virial.md), together with [positive threshold dressed charge](positive-threshold-dressed-charge.md), completes the actual operator calculation left open here. That route obtains $\mathcal E_3=[H_2,K]$, with $K=-id_0^{-3}(D_e+\tfrac12D_\perp)$, and hence zero compression of $\mathcal C_3(\tau)$ on every complete child threshold eigenspace. This is an additional finite-order operator result, not a consequence of the one-loop action argument alone; it has not been independently reviewed and does not establish threshold continuation.

## Result

Use the normalization and complete finite child window of [positive threshold Schur coefficient](positive-threshold-schur-coefficient.md). The block separation is $d=\sqrt{3/2}|y|$. Before the high child space is eliminated, let $N$ be the positive-overlap normalized fast graph through its first nonzero complementary coefficient. For the 64 real slow Clifford generators, indexed by $A=(q,\mu)$, put

$$
a_q=(1,1,1,3),\qquad q=1,2,3,0,\qquad \mu=1,\ldots,16.
$$

The three equal weights refer to the internal SU(2) colors; the last refers to $q_0=\operatorname{diag}(1,1,-2)/\sqrt6$. The direct graph calculation gives

$$
\boxed{N^*\theta_A N=(1-a_qd^{-3})\theta_A+O(d^{-4}).}
\tag{1}
$$

More generally, for an antisymmetrized Clifford word with distinct indices,

$$
\boxed{
N^*(\theta_{A_1}\cdots\theta_{A_k})N
=\left(1-d^{-3}\sum_{j=1}^k a_{q_j}\right)
\theta_{A_1}\cdots\theta_{A_k}+O(d^{-4}).
}
\tag{2}
$$

These are coefficient identities on the same fixed smooth annular source class as the Schur calculation. The unscaled child coordinate is retained, so noncommuting child configurations are allowed. The displayed leading coefficient uses the scalar-center fast fiber; child dependence enters the subsequent source jets. Single fermion components are equivariant objects before the residual Gauss constraint, rather than physical observables preserving that constraint. Gauge-invariant combinations can be compressed afterwards.

The same color weights occur in the local one-loop equation-of-motion term. With Grassmann background fermions, its removal rescales the child fermions by $1-d^{-3}$ and the central fermion by $1-3d^{-3}$ in terms of canonically normalized variables. Thus (1) is an operator-level match to the relevant field normalization. It is not a proof that the remaining normalized Hamiltonian jet vanishes.

## Background-field coefficient

For a block pair of sizes $2$ and $1$, the complex cross-block representation is $\mathbb C^2$. Let $B_i=\sum_{a=1}^3B_i^aq_a$ with $q_a=\sigma_a/\sqrt2$. The background entering a mixed fast boson–fermion loop is

$$
L_\mu=\sum_{a=1}^3\vartheta_\mu^a q_a
+\sqrt{3/2}\,\vartheta_\mu^0 I_2.
\tag{3}
$$

Its color trace is consequently

$$
\operatorname{tr}_2(L_\mu L_\nu)
=\sum_{a=1}^3\vartheta_\mu^a\vartheta_\nu^a
+3\vartheta_\mu^0\vartheta_\nu^0.
\tag{4}
$$

Here the $\vartheta$ are Grassmann symbols, not Clifford operators. Color matrices retain their order. In particular $[B_i,L]$ is not set to zero.

[Taylor and Van Raamsdonk, hep-th/9812239, equations (15)–(17) and Appendix A.2.1](https://arxiv.org/pdf/hep-th/9812239) calculate the general block background, including fermions. Their order-$d^{-3}$ term is $d^{-3}\operatorname{tr}_2(\bar L\slashed D L)$, which vanishes by the fermion equation of motion. Their zero-fermion sector cancels below $d^{-7}$ without imposing that equation. The first four-fermion diagrams start at $d^{-5}$, so at $d^{-3}$ the two-fermion term exhausts the Grassmann background dependence. Those statements concern a one-loop action, not a quantum spectral projection.

The needed radial integrals and the coefficient of $[B_i,L]$ can be derived directly. Set the separation along direction $9$, let $D_k=k^2+d^2$, and use $\gamma^0=-iI$ at the mixed vertices. Then

$$
\sum_{a=0}^9\gamma^a\gamma^i\gamma^a=-8\gamma^i,
\qquad
\int\frac{dk}{2\pi}D_k^{-2}=\frac1{4d^3}.
\tag{5}
$$

For $i\ne9$, one insertion of $B_i$ in the fast fermion propagator gives

$$
(d\gamma^9+ik)\gamma^i(d\gamma^9+ik)=-D_k\gamma^i.
$$

After the loop sign and the sum over ten mixed bosonic vertices, its coefficient is

$$
-8\int\frac{dk}{2\pi}D_k^{-2}
\operatorname{tr}_2(L_\mu B_iL_\nu)\gamma^i_{\mu\nu}
=-\frac2{d^3}
\operatorname{tr}_2(L_\mu B_iL_\nu)\gamma^i_{\mu\nu}.
\tag{6}
$$

For $i=9$, the fermion insertion alone gives $+d^{-3}$ times the same ordered trace. The bosonic mass insertion $2dB_9$ gives $-3d^{-3}$ after the Grassmann cyclic sign is included. This follows from

$$
\int\frac{dk}{2\pi}\frac{d^2}{D_k^3}
=\frac3{16d^3},\qquad
\int\frac{dk}{2\pi}\frac{k^2}{D_k^3}
=\frac1{16d^3}.
\tag{7}
$$

Their sum is again $-2d^{-3}$. Thus the longitudinal and transverse coefficients agree; retaining only the fermion insertion would give an incorrect anisotropic result. Since the spin matrices are symmetric and the $L$ entries anticommute,

$$
\operatorname{tr}_2(L_\mu[B_i,L_\nu])\gamma^i_{\mu\nu}
=2\operatorname{tr}_2(L_\mu B_iL_\nu)\gamma^i_{\mu\nu}.
\tag{8}
$$

Restoring the time component by background gauge covariance therefore produces

$$
\Gamma_{3}^{(1)}
=d^{-3}\int d\tau\,\operatorname{tr}_2
\{L(D_\tau-\gamma^i\operatorname{ad}B_i)L\}.
\tag{9}
$$

The displayed Euclidean spinor convention is the reduction of $\bar L\slashed D L$; the overall action convention must be continued together with the tree fermion form. Equivalently, the external-frequency integral has denominator

$$
\int\frac{dk}{2\pi}
\frac1{(k^2+d^2)((k-p)^2+d^2)}
=\frac1{d(p^2+4d^2)},
$$

and its term linear in external frequency has coefficient $d^{-3}$. The derivative coefficient and (8) constitute the complete fermion equation-of-motion bilinear.

The absence of a bosonic $F^2/d^3$ term is also independent of commutativity. In ten-dimensional background-field notation, the vector, chiral spinor, and ghost logarithms have coefficients $1/2,-1/4,-1$. The scalar terms cancel because $10/2-16/4-1=0$. With $M_v=-2iF$ and $M_s=-(i/2)\Gamma^{ab}F_{ab}$,

$$
\operatorname{tr}_{10}(M_v^2)=4F_{ab}F_{ab},\qquad
\operatorname{tr}_{16}(M_s^2)=8F_{ab}F_{ab}.
\tag{10}
$$

Hence the quadratic logarithm coefficients cancel. The spin traces impose the same ordered color contractions even with propagators inserted between the two $F$ factors. No interchange of noncommuting color matrices is needed. This includes $F_{ij}=i[B_i,B_j]$ and $F_{0i}=D_\tau B_i$.

## Canonical field normalization

Write the tree Grassmann quadratic form in canonical convention as

$$
S_{\mathrm f,0}
=\frac12\int d\tau\left[
\sum_{a=1}^3\vartheta^a(\mathscr D\vartheta)^a
+\vartheta^0\partial_\tau\vartheta^0\right],
\qquad
\mathscr D=D_\tau-\gamma^i\operatorname{ad}B_i.
\tag{11}
$$

The bilinear (9), with color trace (4), has weights $a_q=(1,1,1,3)$. In a quadratic form $S_{\mathrm f,0}+\Gamma_3^{(1)}$, the fixed-$d$ canonical change is

$$
\xi^a=(1+d^{-3})\vartheta^a,\qquad
\xi^0=(1+3d^{-3})\vartheta^0.
\tag{12}
$$

To the indicated order, the resulting form is just $S_{\mathrm f,0}[\xi]$. The internal rescaling commutes with the full nonabelian $\mathscr D$, since it is scalar on the three adjoint colors. The central field is decoupled from the commutator. Thus this argument does not require $[B_i,B_j]=0$ or a particular child state.

The inverse kinetic normalization associated with (1) is $Z_q=1+2a_qd^{-3}$, which independently fixes the sign in the canonical physical convention. The relation is $\vartheta^q=Z_q^{-1/2}\xi^q=(1-a_qd^{-3})\xi^q$. An overall Euclidean action sign by itself should not be used to reverse this physical residue normalization.

This rescaling changes the fermionic symplectic form before it is made canonical. It cannot be implemented as conjugation of all 64 fixed Clifford generators by one invertible operator: conjugation preserves their anticommutators. The Berezin Jacobian and endpoint convention of a local action also cannot be identified with a Hilbert-space Gram matrix without an explicit reconstruction.

## Actual fast graph

Here that reconstruction can be evaluated to its first nonzero order. Let $J$ embed the full slow fiber into the scalar-center fast vacuum, and write the mixed Yukawa coupling as

$$
W=-i\sum_A\theta_A F_A,
\qquad
F_{q\mu}=\sum_{i=1}^8\sum_{a,b,\nu}
(K_q)_{ab}Y_i^a\gamma^i_{\mu\nu}\theta_{f,\nu}^b.
\tag{13}
$$

Each $F_AJ$ has one fast boson and one fast fermion, and fast energy $2d$. The leading complementary graph is $D=-(2d)^{-1}WJ$. The Gaussian and Clifford contractions give

$$
\frac1{4d^2}J^*F_{q\mu}F_{q'\nu}J
=\kappa_{q\mu,q'\nu},\qquad
\kappa_{q\mu,q'\nu}
=\frac{G_{qq'}}{2d^3}\delta_{\mu\nu},
\tag{14}
$$

where $G=\operatorname{diag}(2,2,2,6)$. The imaginary fast covariance vanishes already before the slow Clifford contraction, by $\operatorname{Tr}_{\mathfrak n}(K_qK_{q'}J_{\mathfrak n})=0$. These are the same four-dimensional color identities used in [the Schur metric calculation](positive-threshold-schur-coefficient.md#explicit-schur-metric).

Since $\theta_A^2=1/2$,

$$
D^*D=M_d=\frac12\sum_A\kappa_{AA}I
=\frac{48}{d^3}I.
\tag{15}
$$

The positive-overlap normalized graph has endpoint normalization

$$
N=(J+D)(I-M_d/2)+\text{higher graph coefficients},
\qquad I-M_d/2=I-24d^{-3}.
\tag{16}
$$

For a slow Clifford generator the fast odd operator anticommutes with it. Consequently

$$
D^*\theta_BD
=-\sum_A\kappa_{AA}\theta_A\theta_B\theta_A
=(M_d-\kappa_{BB})\theta_B.
\tag{17}
$$

Subtracting $\{M_d,\theta_B\}/2$ proves (1). For a distinct-index word of degree $k$, the analogous expression is

$$
D^*OD=(-1)^k\sum_A\kappa_{AA}\theta_AO\theta_A.
$$

An index outside the word contributes $+\kappa_{AA}O/2$; an index in the word contributes $-\kappa_{AA}O/2$. Normalization removes $M_dO$ and proves (2). This is precisely the linear action of the field rescaling on a fermionic Weyl symbol. Compression is not multiplicative; for example, compression leaves $\theta_A^2=I/2$ fixed while the square of the compressed single generator is smaller.

The next complementary source coefficient has opposite fast-boson reflection parity. It does not cross the first one in (17), so the next error is $O(d^{-4})$ on fixed smooth annular profiles. The first variation of the scalar-center covariance in $B/d$ has the same later order. This uses finite source jets, not an operator-norm claim over arbitrary child energies.

For the bare child Yukawa term, which is a Clifford two-form, (2) gives the contribution $(1-2d^{-3})H_{2,F}$. For the bare child supercharge $S$, which is linear in internal Clifford generators, it gives $(1-d^{-3})S$. These are contributions from compressing those particular operators. The fast charge, moving slice, and subsequent graph coefficients contribute separately to the total dressed charge.

The calculation takes place before the high child space is eliminated. Complete finite child eigenspaces and all their multiplicities may be applied to the resulting coefficient identities. The full finite-window observable graph can have additional terms from high child reconstruction, since observable matrix elements can depend linearly on that reconstruction. The high child contribution to the Schur energy is quadratic and does not affect the established $d^{-3}$ coefficient. For $S$, the leading high-to-low matrix element vanishes because $S$ commutes with $H_2$ and the child projection retains whole eigenspaces.

## Schur limitation

In annular notation put $m(x)=48d_0(x)^{-3}I$, with $d=Rd_0(x)$. The known coefficient has

$$
\mathcal C_3(z)=\mathcal C_3(0)-zm.
$$

Gram normalization by $I-R^{-3}m/2$ therefore leaves the energy-independent coefficient

$$
\mathcal E_3
=\mathcal C_3(0)-\frac12\{m,H_2\}.
\tag{18}
$$

Center kinetic anticommutators enter later for the slowly varying annular profiles. At a child threshold $\tau$,

$$
\Pi_\tau\mathcal C_3(\tau)\Pi_\tau
=\Pi_\tau\mathcal E_3\Pi_\tau.
\tag{19}
$$

If the remaining actual jet were proved to have the form $\mathcal E_3=[H_2,K]$ with a legitimate skew-adjoint finite-source coefficient $K$, every complete equal-energy block in (19) would vanish. The classical field change (12) is not such a $K$: it rescales the fermionic symplectic form, whereas an operator commutator preserves the Clifford algebra. Equations (14)–(17) supply its correct leading physical realization but do not determine the full $\mathcal E_3$.

The step left by this calculation is the complete order-$R^{-3}$ normalized Hamiltonian or charge jet, including the intrinsic gauge kinetic ordering, density, child derivatives, and all higher graph terms of that order. The subsequent operator result linked above supplies that step. Inferring the on-threshold cancellation from the zero-fermion determinant, or identifying a classical equation-of-motion quotient directly with a quantum threshold projection, would skip it. No continuation across a positive threshold or statement about normalizable excited states follows here.

The exact integral and Clifford-word calculation is recorded in [one-loop-fermion-normalization.py](one-loop-fermion-normalization.py), with [execution output](one-loop-fermion-normalization-output.txt). It reproduces the color weights $(1,1,1,3)$, graph metric $48$, endpoint coefficient $24$, and the longitudinal insertion sum $1-3=-2$.
