# Internal color transfer

Date: 2026-10-12. Status: new complete inequalities and an explicit limitation, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note concerns the specified ungauged SU(2) internal Hamiltonian and its charged rotation sectors. It preserves a direct column-conditioning proof of an inverse-Gram estimate and uses it to construct a norm-preserving transfer from a color representation to nearby physical rotation types. It does not assert that one of the resulting types is admitted by a prescribed rectangular SU(3) channel.

## Inverse-Gram estimate

Write the internal bosonic coordinate as $B=(B_1,B_2,B_3)\in\mathbb R^{9\times3}$, put $G=B^tB$, and let

$$
T[\psi]=\frac12\sum_{a=1}^3\int|\nabla_{B_a}\psi|^2\,dB.
$$

The wavefunction takes values in the fixed internal fermion space $F_2$, possibly tensored with an auxiliary color representation on which spatial rotations act trivially. Suppose its total ordinary Spin(9) type is $\mu$. Define

$$
m=(\mu_3-6)_+.
$$

Then

$$
\boxed{
T[\psi]\ge\frac{m(m+5)}2
\int\operatorname{tr}(G^{-1})|\psi(B)|^2\,dB.
}
\tag{1}
$$

The inverse is used on the full-rank set; its complement has measure zero. The estimate is useful when $\mu_3>6$, is independent of the color representation, and imposes no Gauss constraint.

### Column conditioning

Fix a color index $a$ and fix the other two columns $B_b,B_c$ at a linearly independent pair. Their orthogonal complement is a seven-dimensional Euclidean space. Decompose

$$
B_a=B_a^\parallel+y_a,
\qquad y_a\perp\operatorname{span}(B_b,B_c),
\qquad r_a=|y_a|.
$$

The subgroup fixing the two columns is Spin(7). Evaluation at this fixed pair is equivariant for that subgroup. Repeated branching through Spin(8) shows that every Spin(7) highest weight $\zeta$ in the restriction of $V_\mu$ satisfies

$$
\zeta_1\ge\mu_3.
\tag{2}
$$

Indeed, if $\xi$ is the intermediate Spin(8) weight, then $\zeta_1\ge\xi_2\ge\mu_3$.

Each one-color fermion module is $44\oplus84\oplus128$, whose first Spin(9) highest coordinate is at most two. The internal module has three colors, so all its Spin(7) weights have first coordinate at most six. In the spherical harmonic decomposition of the conditional function of $y_a\in\mathbb R^7$, degree $\ell$ can therefore contribute only Spin(7) highest weights with

$$
\zeta_1\le\ell+6.
$$

Consequently every nonzero conditional harmonic has $\ell\ge m$. The angular Laplacian of $S^6$ has eigenvalue $\ell(\ell+5)$, so the conditional kinetic inequality is

$$
\frac12\int|\nabla_{B_a}\psi|^2\,dB_a
\ge\frac{m(m+5)}2\int r_a^{-2}|\psi|^2\,dB_a.
\tag{3}
$$

The longitudinal and radial derivative terms are nonnegative. Integrate over the fixed columns and sum over $a$. The Schur-complement identity for the Gram matrix gives

$$
r_a^{-2}=(G^{-1})_{aa},
$$

which proves (1). This proof uses the original columns, so no derivative of a moving singular-value decomposition is introduced.

For precision, first apply the argument to smooth compactly supported vectors projected to the ordinary isotype. Evaluation and conditional angular decomposition are then literal. Compact-group projection commutes with the kinetic form, and form approximation plus monotone truncation of the inverse-Gram weight extends (1) to the kinetic form domain. Auxiliary color multiplicities do not change the argument.

## Polar isometry

All color representations of the specified internal Hilbert space have integral spin: the adjoint coordinate action factors through SO(3), and the lift of the color $2\pi$ loop on the sixteen adjoint fermion copies has sign $(-1)^{16}=1$. Let the color spin be $j\in\mathbb Z_{\ge0}$. Realize its carrier as

$$
V_j=\operatorname{STF}^j(\mathbb R^3),
\qquad W_j=\operatorname{STF}^j(\mathbb R^9)=\mathcal H_j(\mathbb R^9),
$$

with the norms inherited from tensor powers. On full-rank coordinates define

$$
U(B)=B(B^tB)^{-1/2},\qquad U^tU=I_3,
\qquad I_j(B)=U(B)^{\otimes j}|_{V_j}:V_j\longrightarrow W_j.
\tag{4}
$$

Because $U$ is an isometry, it preserves both tensor norms and tracelessness. Thus

$$
I_j(B)^*I_j(B)=I_{V_j}.
\tag{5}
$$

The right color and left spatial covariance are

$$
I_j(BR)=I_j(B)\rho_j(R),
\qquad
I_j(gB)=\rho_{W_j}(g)I_j(B),
\tag{6}
$$

for $R\in\mathrm{SO}(3)$ and $g\in\mathrm{SO}(9)$; the spatial action lifts to Spin(9) in the usual way.

Represent a charged internal color-$j$ multiplet as a diagonally color-invariant vector $\psi(B)\in F_2\otimes V_j$. This is the standard equivalent realization of its multiplicity space; the Hamiltonian acts as $H_2^{\mathrm{ung}}\otimes I_{V_j}$. Define

$$
\Phi(B)=(I_{F_2}\otimes I_j(B))\psi(B)\in F_2\otimes W_j.
\tag{7}
$$

In a fixed orthonormal basis of $W_j$, every component of $\Phi$ is a physical color-singlet internal wavefunction. Equations (5)--(6) give

$$
\|\Phi\|=\|\psi\|,
\qquad
\langle\Phi,V_4\Phi\rangle=\langle\psi,V_4\psi\rangle,
\qquad
\langle\Phi,V_F\Phi\rangle=\langle\psi,V_F\psi\rangle.
\tag{8}
$$

The Yukawa equality holds because the isometry acts only on the auxiliary color carrier, while $V_F(B)$ acts on $F_2$. There is no estimate or loss in either multiplication potential.

## Derivative estimate

Let $\sigma_{\min}(B)>0$ be the smallest singular value. The polar isometry satisfies the pointwise operator inequality

$$
\boxed{
\sum_{I,a}(\partial_{Ia}I_j)^*(\partial_{Ia}I_j)
\le\frac{j(j+13)}{2\sigma_{\min}(B)^2}I_{V_j}.
}
\tag{9}
$$

To derive it, write $B=US$ with $S=G^{1/2}$. The differential of the polar frame is

$$
dU=(I-UU^t)dB\,S^{-1}+U\Omega,
\qquad
S\Omega+\Omega S=U^t dB-dB^tU.
\tag{10}
$$

By left and right covariance, take $U=(I_3;0)$ and $S=\operatorname{diag}(s_1,s_2,s_3)$. A normal coordinate $B_{\alpha a}$, $4\le\alpha\le9$, gives $\partial_{\alpha a}U=E_{\alpha a}/s_a$. In differentiating a tensor power, the outputs from distinct tensor slots are orthogonal, since their normal factor lies in different slots. Therefore the summed normal derivative square is

$$
6\sum_{a=1}^3\frac{N_a}{s_a^2}
\le\frac{6j}{\sigma_{\min}^2}I,
\qquad \sum_aN_a=jI.
\tag{11}
$$

Here $N_a$ counts the occurrences of the color basis vector $e_a$ in the tensor slots, with compression to the symmetric trace-free subspace understood. For each pair $a<b$, the coordinates $B_{ab},B_{ba}$ contribute

$$
\frac{2\rho_j(J_{ab})^*\rho_j(J_{ab})}{(s_a+s_b)^2}.
$$

Their sum is at most $j(j+1)/(2\sigma_{\min}^2)$, by the spin-$j$ SO(3) Casimir. Diagonal variations contribute zero. Adding the normal and tangential contributions proves (9).

## Actual form comparison

Let $q_2$ denote the sum of the component physical internal forms after the transfer and the ungauged internal form before it. The product rule, (8), and (9) give, for every $\epsilon>0$,

$$
\boxed{
q_2[\Phi]\le q_2^{\mathrm{ung}}[\psi]+\epsilon T[\psi]
+\frac{(1+\epsilon^{-1})j(j+13)}4
\int\sigma_{\min}^{-2}|\psi|^2.
}
\tag{12}
$$

For $\mu_3>6$, use $\sigma_{\min}^{-2}\le\operatorname{tr}G^{-1}$ and (1). Put

$$
A_{j,\mu}=\frac{j(j+13)}{2m(m+5)}.
$$

Optimizing the derivative cross term yields the more useful exact inequality

$$
\boxed{
q_2[\Phi]\le q_2^{\mathrm{ung}}[\psi]
+\bigl(2\sqrt{A_{j,\mu}}+A_{j,\mu}\bigr)T[\psi].
}
\tag{13}
$$

At $j=0$ the map is the identity and the correction is exactly zero.

The transfer is defined on the actual form domain in the stated high-third-row sector. Here is one direct way to handle the rank-deficient locus. Cut off at $\sigma_{\min}>\varepsilon$, using a Lipschitz cutoff with $|\nabla\chi_\varepsilon|\le C/\sigma_{\min}$ on its transition shell. Equation (1) makes the shell error tend to zero as $\varepsilon\downarrow0$, while (9) makes the derivative of the transferred vector square integrable. Consequently the cutoff transfers converge in the kinetic form norm. The multiplication-potential convergence follows from (8) and the original form-domain integrability. A subsequent ordinary spatial cutoff gives a compact core if needed. Thus (12)--(13) do not rely on silently ignoring a singular multiplier or imposing support away from rank deficiency.

## Energy scale and angular label

The [charged-sector coercivity](charged-su2-semiclassical-lower.md#coercivity-before-the-gauss-restriction) gives $T\le2q_2^{\mathrm{ung}}$ once the second ordinary angular coordinate is sufficiently large. Suppose $\mu_3\ge c_0k$, $j\le C_0k$, and a normalized source has energy at most $E_0k^{4/3}$. Equation (13) then gives an actual, uniform estimate

$$
q_2[\Phi]\le q_2^{\mathrm{ung}}[\psi]
+C\left(jk^{1/3}+j^2k^{-2/3}\right)
\le q_2^{\mathrm{ung}}[\psi]+C'jk^{1/3}.
\tag{14}
$$

The constants depend on $c_0,C_0,E_0$ and the fixed internal fermion representation, not on the color dimension. This supplies the requested scale for color removal without an additional inverse-radius hypothesis.

The transfer is Spin(9)-equivariant when the output carries the diagonal action on $W_j$ and its physical internal component. If the source has ordinary type $\mu$, every physical internal type $\lambda$ present in the output satisfies

$$
V_\mu\subset V_\lambda\otimes\mathcal H_j,
\qquad
\|\lambda-\mu\|_1\le j.
\tag{15}
$$

The second statement follows directly from the least-degree term of the [exact harmonic multiplicity formula](minimal-channel-orbit.md#exact-statement). In particular, the central character is unchanged. Orthogonal ordinary-type decomposition commutes with the physical Hamiltonian, so at least one output type of nonzero norm has Rayleigh quotient no larger than the total quotient in (13). Equivalently, for a charged ground state in this energy range,

$$
e_2(\mu,j)\ge
\min_{\lambda:\,V_\mu\subset V_\lambda\otimes\mathcal H_j}
e_2(\lambda,0)-C'jk^{1/3}.
\tag{16}
$$

Types absent from the physical internal Hilbert space can be assigned bottom $+\infty$ in this minimum. Compactness of the high rotation sector ensures that the charged bottom is attained; one can also apply (13) to a minimizing sequence.

## Admitted-type limitation

For the four-row superspin rectangle $\kappa=(k,k,k,k)$, the exact scalar-channel admission condition requires the physical internal type to have

$$
\lambda_1\ge k,\qquad \lambda_2=\lambda_3=k,\qquad 0\le\lambda_4\le k,
\tag{17}
$$

with the corresponding integral central character and an allowed relative parity. Closeness in (15) does not imply (17). Equation (16) consequently cannot replace its minimum by the exact rectangular threshold.

A concrete zero-projection example occurs already at $j=0$. The established physical seed $D^{k-2}\eta$, with $\eta$ of weight $(2,1,1,1)$ as in [rectangular-threshold-remainder.md](rectangular-threshold-remainder.md#exact-sector-and-sign), has internal type

$$
\mu=(k,k-1,k-1,1).
$$

It lies only a bounded distance from the dropped rectangle, but has no scalar orbital channel to $\kappa=(k,k,k,k)$. The color transfer at $j=0$ is the identity, so its projection onto all internal types satisfying (17) is exactly zero. Thus a uniform admitted-projection norm does not follow from polar color removal, even for nearby high-three-row types. An independent angular-label operation would be required to upgrade (16) to that particular threshold comparison.

The proved contribution of this route is the exact inverse-Gram Hardy inequality, the globally defined norm-preserving color transfer, and its $O(jk^{1/3})$ energy cost into nearby physical types. The separate optimized scalar internal lower bound and the full exterior Schur comparison are outside this note.
