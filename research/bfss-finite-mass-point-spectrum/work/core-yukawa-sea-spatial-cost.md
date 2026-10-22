# Spatial derivative cost of the selected Yukawa sea

Batch 77 continuation: [integrated kinetic transfer](core-sea-integrated-kinetic-transfer.md) avoids the number inverse under explicit spatial band and excitation hypotheses. The independent [actual packet-width theorem](core-pauli-packet-width.md) excludes shrinking neighborhoods of the whole Pauli family. Broad-region spectral control remains required.

## Result

The balanced Pauli sea has a compulsory order-one spatial derivative cost, beyond its fiber variance and gauge-orbit derivative. The calculation retains the entire central one-particle cluster and its arbitrary Fock occupations.

Let $\mathcal P_{\rm sel,f}(y)$ be the local vacuum projection for the actual selected sixteen modes together with the nonzero fast bands of the compressed Yukawa matrix. The central cluster is unrestricted and may split away from zero nearby. At the balanced Pauli point with $x=2$, the normal derivative metric of this bundle satisfies

$$
\boxed{
h^2x^2\sum_{a=1}^{9d}
\bigl((1-\mathcal P_{\rm sel,f})\partial_a\mathcal P_{\rm sel,f}\bigr)^*
\bigl((1-\mathcal P_{\rm sel,f})\partial_a\mathcal P_{\rm sel,f}\bigr)
=
\left(\frac{669}{128}+O(\sqrt h)\right)\mathcal P_{\rm sel,f}
}
\tag{1}
$$

as a bounded quadratic form on its fiber. The error is uniform over the complete central Fock factor.

Thus every differentiable section obeying this exact vacuum constraint pays at least $669/128-o(1)$ in its ordinary angular kinetic density at the base point. This number already includes gauge-orbit directions. It must not be added again to the orbit cost in [the preceding calculation](core-yukawa-sea-orbit-cost.md).

The actual angular budget at this point is $47/4+O(h)$, leaving

$$
\frac{47}{4}-\frac{669}{128}
=\frac{835}{128}>0.
\tag{2}
$$

Therefore even this complete forced fermionic normal derivative does not exclude the radius-two sea.

The exact-vacuum hypothesis in (1) is stronger than the known condition on the actual packet. The final section derives the residual that obstructs transferring (1) from a small Yukawa excitation density alone. No native low-energy packet or eigenstate is constructed. These seventy-sixth-batch derivations are pending independent review.

## Gapped bundle with the central factor retained

Use the Pauli family and normalizations of [the fiber obstruction](core-yukawa-sea-current-obstruction.md):

$$
\begin{gathered}
N=2k,\quad d=N^2-1,\quad h=d^{-1},\\
y_1=\frac a{\sqrt N}\sigma_3\otimes I_k,\qquad
y_2=\frac b{\sqrt N}\sigma_1\otimes I_k,\qquad
a^2+b^2=x^2,\\
u=a/x,\qquad v=b/x,\qquad r=u^2v^2,\qquad
\nu_0=2x/\sqrt N.
\end{gathered}
\tag{3}
$$

The real skew one-particle Yukawa matrix $A_0$ has eigenvalues $+i\nu_0,-i\nu_0,0$. Write $P_+,P_-$ for its two nonzero complex spectral projections and $P_c=I-P_+-P_-$ for its complete real central projection. Let $E=P_++P_-$ and $T_0=A_0/\nu_0$.

Continue these three spectral clusters in a sufficiently small neighborhood of the point. Only the two nonzero clusters are assigned their ground-state fermion occupations. The central cluster is retained as a complete Fock factor; no gap or choice of occupation within it is required.

Denote the resulting fast-vacuum Fock projection by $\mathcal P_f(y)$. For a section $\Psi=\mathcal P_f\Psi$,

$$
(1-\mathcal P_f)\partial_a\Psi
=(1-\mathcal P_f)(\partial_a\mathcal P_f)\Psi.
\tag{4}
$$

The right side is the forced derivative perpendicular to the constrained fermionic fiber. An internal derivative, phase choice, or central occupation cannot cancel it.

At the base point the bundle is invariant under radial scaling, so its radial normal derivative vanishes. Consequently $x^2$ times the complete Cartesian normal metric equals its angular normal metric there.

## Complete CAR derivative

Let $b_p=c(z_p)$ be a local orthonormal frame of fast annihilators. Their derivatives have three parts: an internal unitary frame connection, fast creation coefficients, and central Clifford coefficients. Differentiate $b_p\Psi=0$ and reconstruct the one-fast and two-fast occupations. Their orthogonality gives

$$
\sum_a\|(1-\mathcal P_f)\partial_a\Psi\|^2
=\mathcal B_2[\Psi]+\mathcal B_1[\Psi],
\tag{5}
$$

where $\mathcal B_2$ is the two-fast creation contribution and $\mathcal B_1$ retains the one-fast, one-central coefficients.

For a coordinate direction with one-particle derivative $D=\partial A$, spectral differentiation between $+i\nu_0$ and $-i\nu_0$ gives the exact pair coefficient

$$
\mathcal B_2(D)
=\frac1{8\nu_0^2}\|P_+DP_-\|_{\rm HS}^2\,\|\Psi\|^2.
\tag{6}
$$

The factor $1/8$ contains the spectral denominator $(2\nu_0)^2$ and the one-half from summing the antisymmetric pair matrix only once.

The mixed term is not initially scalar. Its scalar part is

$$
\frac1{4\nu_0^2}\|P_cDE\|_{\rm HS}^2\,\|\Psi\|^2,
\tag{7}
$$

and its remaining part is a central Clifford quadratic with coefficient proportional to $P_cDT_0DP_c$. It must be kept until the complete color sum is performed.

## Central quadratic cancellation

For an orthonormal color direction $X$ and spatial direction $j$,

$$
D_{Xj}=\operatorname{ad}_X\otimes\gamma_j.
\tag{8}
$$

Let $\mathcal L(Z)=\sum_XA_XZA_X$, with $A_X=\operatorname{ad}_X\otimes I_{16}$. The complete adjoint sandwich identity gives $\mathcal L(T_0)=-NT_0$. Since every $A_X$ commutes with the spin gamma matrices,

$$
\sum_XD_{Xj}T_0D_{Xj}
=-N\Gamma_jT_0\Gamma_j.
\tag{9}
$$

For $j=3,\ldots,9$, the unused gamma anticommutes with $T_0$, so the central compression of (9) vanishes.

It vanishes for $j=1,2$ as well. On the Pauli triplet, $T_0$ connects the middle color component $\sigma_2$ to the leaf components $\sigma_1,\sigma_3$. The central subspace has no middle component. The reflected matrix $\Gamma_jT_0\Gamma_j$ has the same middle-to-leaf structure, and hence

$$
\boxed{
P_c\left(\sum_XD_{Xj}T_0D_{Xj}\right)P_c=0
\qquad(j=1,\ldots,9).
}
\tag{10}
$$

Thus the complete mixed metric, after summing over color, equals (7) for every central Fock state, Gaussian or otherwise. The cancellation is an exact complete-current calculation; it is not a choice of a convenient zero-mode vacuum.

## Finite Pauli trace

Define the summed traces for one spatial direction:

$$
T_j=\sum_X\|P_+D_{Xj}P_-\|_{\rm HS}^2,\qquad
Z_j=\sum_X\|P_cD_{Xj}E\|_{\rm HS}^2.
\tag{11}
$$

The exact values are

| Spatial direction | $T_j$ | $Z_j$ |
| --- | --- | --- |
| $j=3,\ldots,9$ | $2N^3(2+r)+8Nr$ | $8N^3-8(N^3+4N)r$ |
| $j=1$ | $4N^3v^2-2N^3r+8Nr$ | $8N^3(1+r)-32Nr$ |
| $j=2$ | $4N^3u^2-2N^3r+8Nr$ | $8N^3(1+r)-32Nr$ |

These traces involve the complete color algebra. Removing its scalar identity line changes nothing because every adjoint generator annihilates that line.

Here are finite-matrix data that give the table directly. On the Pauli triplet,

$$
T_0=uL_3\gamma_1+vL_1\gamma_2,\qquad
P_c=\operatorname{diag}(v^2,0,u^2)+uvL_2\gamma_{12},
\tag{12}
$$

with the identity on the separate scalar Pauli component included in $P_c$. Also $E=-T_0^2$ and $P_\pm=(E\mp iT_0)/2$, up to the sign labeling of the bands.

For $X=\tau_r\otimes t_\mu$ use

$$
A_X=\frac1{\sqrt2}
\left(L_r\otimes\{t_\mu,\cdot\}
+S_r\otimes(-i[t_\mu,\cdot])\right),
\tag{13}
$$

as in the orbit calculation. The two complete Hermitian-color sums are $2k(k^2+1)$ and $2k(k^2-1)$, with zero mixed trace. Insertion of (12) reduces all entries to the sixteen-dimensional gamma traces. For a spectator, $\Gamma_j$ exchanges $P_+$ and $P_-$, so the pair trace is equivalently the squared compressed color action on $P_+$. For the active directions, the reflected $T_0$ changes the sign of one Pauli term, producing the separate $u^2,v^2$ entries above.

Summing the table gives

$$
\sum_jT_j=32N^3+10N^3r+72Nr,\qquad
\sum_jZ_j=72N^3-40N^3r-288Nr.
\tag{14}
$$

Equations (5)--(10) therefore make the full fast-vacuum normal metric exactly scalar:

$$
\boxed{
h^2x^2\sum_a
\bigl((1-\mathcal P_f)\partial_a\mathcal P_f\bigr)^*
\bigl((1-\mathcal P_f)\partial_a\mathcal P_f\bigr)
=\mathfrak b_N\,\mathcal P_f,
}
\tag{15}
$$

where

$$
\mathfrak b_N
=\frac{N^4(88-35r)-252N^2r}{16d^2}.
\tag{16}
$$

The seven spectator directions alone contribute

$$
\frac{7N^4(10-7r)-196N^2r}{16d^2}.
\tag{17}
$$

At the balanced radius-two seed, $r\to1/8$. Equations (16)--(17) tend to $669/128$ and $511/128$, respectively.

## The actual selected vacuum

The selected-plus-compressed-fast bundle has the same leading metric as (15). This is a derivative estimate; the earlier pointwise $O(h)$ compression bound alone would not justify it.

At the Pauli point, let

$$
\mathcal L
=(\text{Pauli triplet})\otimes
\operatorname{span}(I_k)\otimes\mathbb R^{16},
\qquad \dim\mathcal L=48.
\tag{18}
$$

The selected real space $W$ lies in $\mathcal L$. It consists of the full middle $\sigma_2$ spin space and a sixteen-dimensional position space in the two leaves. Consequently

$$
\Pi A_0\Pi|_{\mathcal L}=0,
\tag{19}
$$

while outside $\mathcal L$ it equals $A_0$. The inactive nonzero bands therefore lose sixteen complex fast modes. The selected vacuum restores exactly sixteen constrained complex modes. The total partial vacuum rank equals the rank of the original fast vacuum.

Let $K_{\rm sel}(y)$ be the selected real complex structure, zero outside $W(y)$. Introduce the auxiliary real skew matrix

$$
A_{\rm eff}(y)=\Pi(y)A(y)\Pi(y)+\nu_0K_{\rm sel}(y).
\tag{20}
$$

It represents the selected-plus-compressed-fast bundle only; it is not substituted for the physical Hamiltonian. At the base point,

$$
A_{\rm eff}=OA_0O^*,
\tag{21}
$$

where $O=I$ outside $\mathcal L$ and $O$ can be chosen in $SO$ by an orientation adjustment within the retained central space.

Let $D_a=\partial_aA$ and, with $O$ frozen at the base point, put

$$
E_a=\partial_aA_{\rm eff}-OD_aO^*.
\tag{22}
$$

Every $E_a$ has uniformly bounded rank, and

$$
\boxed{\sum_a\|E_a\|_{\rm HS}^2\le CN.}
\tag{23}
$$

To see the scale, the terms involving a color derivative with one leg in $\mathcal L$ are controlled collectively by $\sum_aD_a^*D_a=18NI$. The terms containing $\partial_a\Pi$ have total squared norm bounded by $\|A_0\|^2\sum_a\|\partial_a\Pi\|_{\rm HS}^2\le C d/N$. The selected term has the same bound: $\nu_0^2\sum_a\|\partial_aK_{\rm sel}\|_{\rm HS}^2\le Cd/N$. The finite active-frame derivative estimates give both sums of projection derivatives at most $Cd$. Since $d/N=O(N)$, these prove (23).

Apply the locally constant three-band spectral function with values $+i,-i,0$ to $A(y)$ and $A_{\rm eff}(y)$. Its divided differences at the base point are bounded by $C/\nu_0$. Only nine spectral blocks occur. Thus the partial complex structures $K_f,\bar K$ obey

$$
\sum_a
\|\partial_a\bar K-O(\partial_aK_f)O^*\|_{\rm HS}^2
\le CN^2,
\tag{24}
$$

and each difference still has uniformly bounded rank. The entire central spectral cluster remains present, so no gap inside that cluster is used.

At a fixed partial complex structure with spectrum $\{+i,-i,0\}$, its normal orthogonal connection is a linear function of its derivative, with denominators of magnitude one or two. Its Fock spin lift gives the normal derivative in (4). A bounded-rank error has spin-lift norm at most a constant times its Hilbert--Schmidt norm, by the Clifford trace-norm estimate. Therefore (24) yields an $O(N)$ error for the complete Fock source column, uniformly on the central Fock factor.

The original column has norm $O(N^2)$ by (15). Its squared metric changes by at most $CN^3$ before multiplication by $h^2x^2$. Hence

$$
\boxed{
\left\|
h^2x^2\mathfrak B_{\rm sel,f}
-\mathfrak b_N\mathcal P_{\rm sel,f}
\right\|\le C\sqrt h,
}
\tag{25}
$$

where $\mathfrak B_{\rm sel,f}$ is the normal metric in (1). This proves the claimed selected-vacuum result.

## Orbit and horizontal part

The complete coordinate sum in (15) or (25) includes the gauge-orbit directions. For the chosen pure central covariance in the sea construction, the internal central-sector orbit generator commutes with its complex structure. Thus its internal orbit derivative vanishes; the previously computed orbit cost is precisely its fermionic normal orbit contribution.

For the unmodified full sea, the horizontal normal contribution at the balanced seed is therefore

$$
\frac{669}{128}-\frac{23}{32}
=\frac{577}{128}+O(h).
\tag{26}
$$

The selected bundle has the same leading value, with an $O(\sqrt h)$ metric error. For an arbitrary central state one should retain the full normal metric and its orbit component rather than assume this particular internal-orbit cancellation.

All costs here are ordinary derivative costs. They enter the original full Hamiltonian together with its negative Yukawa term and the remaining covariant derivative within the bundle. They are not independent nonnegative contributions to the normalized supersymmetric Hamiltonian after those terms have been dropped.

## Necessary budget for exact sea sections

At a general fixed balanced radius, $a^2b^2=xN^3/d^{3/2}$, so $r\to x^{-3}$. The complete forced normal angular cost tends to

$$
\frac{88-35x^{-3}}{16}.
\tag{27}
$$

If an actual packet were constrained to this exact bundle and localized to the specified sea geometry with the accepted radial source, a necessary budget comparison would be

$$
4x^3-\frac{81}{4}
\ge\frac{88-35x^{-3}}{16}.
\tag{28}
$$

On the feasible branch $x^3\ge4$, this requires

$$
x^3\ge\frac{103+\sqrt{10049}}{32}.
\tag{29}
$$

This is stronger for the exact sea family than the orbit-only comparison. It still permits $x=2$. It is not an unconditional localization theorem for the original actual packet, because that packet is not yet known to satisfy the exact fast-vacuum constraint.

## Actual excitation and derivative residual

The missing transfer can be stated exactly. At the balanced Pauli point,

$$
B=g_N\mathcal N_f,\qquad
g_N=\delta\nu_0=\frac{2x}{N\sqrt d}\asymp h,
\tag{30}
$$

where $\mathcal N_f$ counts excitations of the full nonzero Yukawa modes. Hence the known actual condition only implies

$$
\|B\psi\|=O(\sqrt h)
\quad\Longrightarrow\quad
\|\mathcal N_f\psi\|=O(h^{-1/2}).
\tag{31}
$$

The fast mode count is $4N^2$. This controls excitation density but not norm distance to their vacuum. The central factor is entirely uncontrolled by (31).

There is useful algebraic stability. Let $\beta_a$ be the fast creation coefficient matrix in the derivative of the annihilator frame, and define

$$
K_a^*=\frac12\sum_{r,s}(\beta_a)_{rs}b_r^*b_s^*,\qquad
W=\sum_a\beta_a\beta_a^*.
\tag{32}
$$

The complete CAR identity gives

$$
\sum_a\left(\|K_a^*\psi\|^2-\|K_a\psi\|^2\right)
=\frac12\operatorname{Tr}(W)\|\psi\|^2
-\langle\psi,d\Gamma(W)\psi\rangle.
\tag{33}
$$

The spectral denominator and the complete derivative column give

$$
\|W\|\le\frac{9N^2}{8x^2}=O(d).
\tag{34}
$$

Thus the $h^2$-scaled excitation deficit in (33) is $O(\sqrt h)$ under (31). The collective pair-creation commutator itself survives the allowed excitation density.

The spatial reconstruction has an additional source. Put $D_a^{\rm kin}=h\partial_a$, $f_r=b_r\psi$, and let $\mathcal R_a$ be the covariant derivative of this annihilator residual after subtracting its internal fast-frame connection. Then

$$
b\,D_a^{\rm kin}\psi
=\mathcal R_a-h(\nabla_ab)\psi.
\tag{35}
$$

The derivative $\nabla_ab$ retains both fast creation and central Clifford terms. With

$$
C_f=\mathcal N_f^\dagger b^*,\qquad
C_fb=1-\mathcal P_f,
\tag{36}
$$

the exact reconstructed equation is

$$
\boxed{
(1-\mathcal P_f)D_a^{\rm kin}\psi
=C_f\mathcal R_a-hC_f(\nabla_ab)\psi.
}
\tag{37}
$$

No estimate making $C_f\mathcal R_a$ small follows from (31). For the pair term specifically,

$$
hC_f(\beta_ab^*)\psi
=2hK_a^*(\mathcal N_f+2)^{-1}\psi.
\tag{38}
$$

The elementary number-cutoff route therefore retains only a factor comparable to $(R+2)^{-2}$ of the vacuum lower bound on $\mathcal N_f\le R$. At the available scale $R\asymp h^{-1/2}$, this reduces an order-one bound to order $h$. This is a limitation of that reconstruction route, not a proof that every possible transfer must lose the same factor.

Pointwise cancellation illustrates the residual explicitly: a constant local fiber vector equal to a sea value at one point has zero spatial derivative there, while the derivative of $b_r\psi$ cancels the Born source in (35). This is not a low-energy packet. It shows why an integrated source estimate is needed before using the exact bundle metric for the actual sequence.

## Remaining mechanism and provenance

The exact selected-plus-fast bundle has a complete, central-state-uniform order-one spatial cost. Its leading value is affordable at the current radius-two obstruction. The unresolved issue is both the remaining internal/localization energy and the transfer from small actual Yukawa excitation density to controlled derivative residuals.

The most concrete next source target is an integrated estimate for $C_f\mathcal R_a$, or an identity that controls the spatial derivative without the number denominator in (38). Kernel modes and their mixed derivative terms must remain in such an estimate.

The new derivations are the complete mixed central cancellation, full Pauli trace, selected-bundle derivative comparison, exact-sea budget constraint, and actual residual analysis. The one-particle normalization, actual selected frame, and orbit cost are accepted inputs from the linked notes. One targeted helper derived the full metric and selected comparison; a second derived the excitation and residual transfer identities. The original physical Gauss relation and all central modes were retained. No neighborhood low-energy packet or eigenstate was inferred. No external source, forum, partner, other research unit, metadata edit, or git action was used.
