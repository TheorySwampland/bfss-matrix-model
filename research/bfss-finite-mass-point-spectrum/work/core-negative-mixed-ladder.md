# The actual mixed ladder at the negative endpoint

## Result

The actual multiplication annihilators and the normalized native charges have a nontrivial mixed action. Write $t=\chi u$, retain the dilation seed $r$, the coordinate companions $e_\alpha$, and the finite native charge operations $\Gamma_\alpha$ from [the Clifford response](core-negative-clifford-response.md), and put

$$
\mathsf A=L/h,\qquad H=I+iM,\qquad W=6\nu_y/x.
\tag{1}
$$

Then, in the actual native form norm,

$$
\boxed{
a_\beta\Gamma_\alpha r
=i x\sqrt W\,H_{\beta\alpha}t+o_{\mathcal H}(1),
\qquad q_{\mathsf A}[a_\beta\Gamma_\alpha r]=o(1).
}
\tag{2}
$$

Thus the annihilator sends these particular $W$-band charge companions back to the original low-energy band. The corresponding commutator is not small:

$$
\boxed{
[\mathsf A,a_\beta]\Gamma_\alpha r
=-W a_\beta\Gamma_\alpha r+o_{\mathcal H'}(1).
}
\tag{3}
$$

Its total energy response has an explicit negative limit,

$$
\boxed{
\sum_{\alpha,\beta}\operatorname{Re}
\langle a_\beta\Gamma_\alpha r,
[\mathsf A,a_\beta]\Gamma_\alpha r\rangle
=-36\langle u,\chi^2\nu_y^2
(16+\|M\|_{\rm HS}^2)u\rangle+o(1).
}
\tag{4}
$$

There is also an actual reverse creation step from $t$ into the $W$ band. It gives sixteen orthogonal creation states when $H$ has a uniform positive gap, and at least eight on one positive-mass patch without that assumption. A second creation step retains an explicit mixed source; its smallness is not established. These statements provide energy and occupation information beyond the abstract native Clifford dimension, but do not exclude the negative endpoint.

This is a fifty-fifth-batch analytic derivation, pending independent review. Its hypotheses are those of the accepted [finite hierarchy](core-negative-iterated-charge.md) and [Clifford response](core-negative-clifford-response.md). The present batch uses no new external source, search snippet, download, or numerical computation.

## Native form control

Use

$$
\|z\|_{\mathcal H}^2=\|z\|^2+q_{\mathsf A}[z].
\tag{5}
$$

All observations below have finitely many enclosing physical scalar cutoffs in the same balanced positive-potential region. Their derivatives are $O(s)$, and $\sqrt h\,s=o(1)$. The accepted estimates give

$$
\|t\|\le C,\qquad q_{\mathsf A}[t]=o(1),\qquad
\|a_\beta t\|_{\mathcal H}=o(1).
\tag{6}
$$

The final statement uses the endpoint IMS estimate, not only the $L^2$ endpoint defect. The compact multipliers $a_\beta,a_\beta^*$ preserve $\mathcal H$ uniformly, and their commutators with $\mathsf A$ map $\mathcal H$ to $L^2$ uniformly, as established in the finite hierarchy. The same applies to a fixed product of them. The coordinate multipliers $C_\alpha$ preserve $\mathcal H$ uniformly. Scalar coefficients such as $x$, $\nu_y$, and entries of $H$ have the required bounded derivatives on the observation.

A useful form upgrade is the following. Suppose $z,z'$ are bounded in $\mathcal H$, have the same weak equation

$$
(\mathsf A-W)z=o_{\mathcal H'}(1),\qquad
(\mathsf A-W)z'=o_{\mathcal H'}(1),
\tag{7}
$$

and $z-z'=o_{L^2}(1)$. Testing their difference against itself gives

$$
q_{\mathsf A}[z-z']
=\langle z-z',W(z-z')\rangle+o(1)=o(1).
\tag{8}
$$

This uses a bounded form vector as a test; it does not apply an unbounded charge to an uncontrolled error.

Both sides of the accepted companion relation

$$
\Gamma_\alpha r=\frac i2\sqrt W\,e_\alpha+o_{L^2}(1)
\tag{9}
$$

satisfy (7). Scalar multiplication by $\sqrt W$ has an $o(1)$ form commutator. Hence (9) holds in $\mathcal H$ as well.

## The first lowering step

The exact multiplication CAR are

$$
\{a_\beta,a_\gamma^*\}=4H_{\beta\gamma},\qquad
\{a_\beta,a_\gamma\}=0,\qquad
C_\alpha=\frac x2(a_\alpha+a_\alpha^*).
\tag{10}
$$

They imply the exact local identity

$$
a_\beta e_\alpha
=2xH_{\beta\alpha}t-C_\alpha a_\beta t.
\tag{11}
$$

The last term is $o_{\mathcal H}(1)$ by (6). Apply the form-bounded multiplier $a_\beta$ to the form version of (9); equation (2) follows. The right side of (2) has vanishing $q_{\mathsf A}$ because it is a smooth bounded scalar multiplier of the low-energy vector $t$.

For every fixed bounded continuous real $f$, the complete lowering Gram is

$$
\boxed{
\sum_\beta
\langle a_\beta\Gamma_\alpha r,
f(\mathsf A)a_\beta\Gamma_\gamma r\rangle
=f(0)\langle u,\chi^2x^2W
(H^2)_{\alpha\gamma}u\rangle+o(1).
}
\tag{12}
$$

The occurrence of $f(0)$ is essential: these images have returned to the zero band. Since

$$
H^2=I+2iM-M^2,\qquad
\operatorname{tr}H^2=16+\|M\|_{\rm HS}^2,
\tag{13}
$$

their total norm is

$$
\sum_{\alpha,\beta}\|a_\beta\Gamma_\alpha r\|^2
=\langle u,\chi^2x^2W
(16+\|M\|_{\rm HS}^2)u\rangle+o(1).
\tag{14}
$$

To obtain (3), use the weak $W$ equation for $\Gamma_\alpha r$, the vanishing form energy of its lowered image, and the dual extension of the form-bounded multiplier $a_\beta$. Pairing with that image is legitimate in $\mathcal H\times\mathcal H'$. Equations (13)--(14), with $x^2W^2=36\nu_y^2$, then prove (4). More generally, a smooth scalar weight $b(W)$ can be inserted on both sides, giving the corresponding weighted response with $b(W)$ multiplying the right side of (4).

## The reverse creation step

Equation (10) also gives

$$
\boxed{
a_\alpha^*t=\frac2x e_\alpha-a_\alpha t
=\frac2x e_\alpha+o_{\mathcal H}(1).
}
\tag{15}
$$

The actual creation images are therefore bounded form vectors satisfying

$$
(\mathsf A-W)a_\alpha^*t=o_{\mathcal H'}(1),\qquad
[\mathsf A,a_\alpha^*]t
=W a_\alpha^*t+o_{\mathcal H'}(1).
\tag{16}
$$

Their weighted Gram retains the original configuration distribution:

$$
\boxed{
\langle a_\alpha^*t,f(\mathsf A)a_\gamma^*t\rangle
=4\langle u,\chi^2 f(W)H_{\alpha\gamma}u\rangle+o(1).
}
\tag{17}
$$

Here the factor is $f(W)$, in contrast to (12). Equation (17) follows either from (15) and the coordinate Gram, or directly from the CAR, (6), and native spectral matching.

For a compact full Gram gap $H\ge\gamma_0I$, put

$$
b_\beta=\frac12\sum_\gamma
(H^{-1/2})_{\beta\gamma}a_\gamma.
\tag{18}
$$

Then $\{b_\beta,b_\gamma^*\}=\delta_{\beta\gamma}$, $b_\beta t=o_{\mathcal H}(1)$, and the sixteen actual creation states $b_\beta^*t$ satisfy the $W$ equation and

$$
\langle b_\beta^*t,f(\mathsf A)b_\gamma^*t\rangle
=\delta_{\beta\gamma}\langle u,\chi^2f(W)u\rangle+o(1).
\tag{19}
$$

The smoothly varying matrix coefficients cause only scalar form-commutator errors. If the observation mass has a positive lower bound, ordinary finite Gram correction makes these states exactly orthogonal with a uniformly bounded correction tending to the identity.

## Eight creations without a full Gram gap

The eigenvalues $\lambda_j$ of $H$ obey $0\le\lambda_j\le2$ and $\sum_j\lambda_j=16$. Pairwise redistribution toward the endpoints $0,2$, preserving the sum, cannot increase any elementary symmetric polynomial: the only variable quadratic term is $\lambda_i\lambda_j e_{k-2}$ with a nonnegative coefficient. Consequently

$$
e_8(H)\ge2^8.
\tag{20}
$$

Since the eighth elementary symmetric polynomial is the sum of all eighth principal minors, at every point there is an index set $I\subset\{1,\ldots,16\}$ with $|I|=8$ for which

$$
\det H_I\ge\frac{256}{\binom{16}{8}}.
\tag{21}
$$

Construct a fixed finite smooth partition $\sum_I\theta_I^2=1$ subordinate to the sets where
$\det H_I>128/\binom{16}{8}$. These sets cover the observation by (21); fixed smooth functions of the determinants construct the partition. On the support of each $\theta_I$, the largest seven eigenvalues are at most two, so

$$
H_I\ge\frac1{\binom{16}{8}}I_8.
\tag{22}
$$

The partition and the block inverse square roots have uniformly bounded first derivatives in the balanced scaling. Use the eight annihilators indexed by $I$ and replace $t$ by $t_I=\theta_I t$ in (18). This yields eight canonical creation states satisfying (19) with $\chi$ replaced by $\theta_I\chi$.

If the original observation is nonvanishing, a fixed index set along a subsequence has

$$
\|t_I\|^2\ge\frac{\|t\|^2}{\binom{16}{8}}.
\tag{23}
$$

Thus eight nonzero, asymptotically orthogonal actual $W$-band creation states exist on a positive-mass patch without any full endpoint Gram gap. They carry the selected patch's original configuration distribution. Summing all patch measures recovers the full original distribution. This does not assert sixteen independent states when $H$ is singular.

## The multiplication occupation response

Define the bounded multiplication operator

$$
\mathcal N_a=\sum_\beta a_\beta^*a_\beta.
\tag{24}
$$

Combining (2), (9), and (15) gives the stronger finite-family identity

$$
\boxed{
\mathcal N_a\Gamma_\alpha r
=4\sum_\beta H_{\beta\alpha}\Gamma_\beta r
+o_{\mathcal H}(1).
}
\tag{25}
$$

In particular, $\mathcal N_a\Gamma_\alpha r$ remains in the $W$ weak band, and

$$
[\mathsf A,\mathcal N_a]\Gamma_\alpha r
=o_{\mathcal H'}(1).
\tag{26}
$$

This is consistent with the non-small individual lowering commutator (3): a lowering step goes to zero energy and the subsequent creation restores $W$. On a full Gram-gap patch, the canonical occupation operator $\sum_\beta b_\beta^*b_\beta$ acts as the identity on these sixteen coordinate-charge companions up to $o_{\mathcal H}(1)$. The raw operator $\mathcal N_a$ instead acts by the geometrically determined matrix $4H$.

## The second creation source

For the actual second creation image

$$
p_{\beta\gamma}=a_\beta^*a_\gamma^*t,
\qquad
\mathcal R_{\gamma\beta}
=\{a_\gamma^*,[\mathsf A,a_\beta^*]\},
\tag{27}
$$

the exact commutator expansion and (16) give

$$
\boxed{
(\mathsf A-2W)p_{\beta\gamma}
=\mathcal R_{\gamma\beta}t+o_{\mathcal H'}(1).
}
\tag{28}
$$

Indeed, expand $\mathsf A a_\beta^*a_\gamma^*t$, move $[\mathsf A,a_\beta^*]$ past $a_\gamma^*$ using (27), and use $a_\gamma^*a_\beta^*=-a_\beta^*a_\gamma^*$. The two first-step terms each supply $W p_{\beta\gamma}$. The identity $[\mathsf A,\{a_\beta^*,a_\gamma^*\}]=0$ also gives

$$
\mathcal R_{\gamma\beta}=-\mathcal R_{\beta\gamma}.
\tag{29}
$$

The accepted compact commutator estimate makes $\mathcal R_{\gamma\beta}:\mathcal H\to L^2$ bounded. It does not make this source small. In the differential expression, it retains the derivative of the varying annihilator frame and the physical fermion contribution to $[\mathsf A,a_\beta^*]$.

These second images have a definite total norm. Two uses of the CAR and (6) give, with the sum over all ordered pairs,

$$
\boxed{
\sum_{\beta,\gamma}\|p_{\beta\gamma}\|^2
=16\langle u,\chi^2
(240-\|M\|_{\rm HS}^2)u\rangle+o(1)
\ge3584\|t\|^2+o(1).
}
\tag{30}
$$

Thus the second creation family is not vacuous. Its membership in a $2W$ weak band would require the corresponding source in (28) to vanish. This has not been proved, and no higher equally spaced ladder is claimed.

## The angular charge Gram

There is a complementary consequence for the retained actual angular response

$$
b_{mn}=\frac\chi{\sqrt h}
(32hL_{{\rm total},mn}-36hJ_{mn})u.
\tag{31}
$$

At this point only its established $L^2$ comparison
$b_{mn}=-8\widehat J(\gamma^{mn})r+o(1)$ is needed. Let $F$ be the fixed smooth spectral filter equal to one on the compact range of $W$, and define the actual regularized angular charge row

$$
z_{\alpha,mn}=\chi_{\rm out}S_\alpha F(\mathsf A)b_{mn}.
\tag{32}
$$

The operator $S_\alpha F(\mathsf A)$ is locally bounded on $L^2$, so this definition transports the established comparison without differentiating its error. It gives

$$
z_{\alpha,mn}
=-8\sqrt W\,\Gamma_\alpha
\widehat J(\gamma^{mn})r+o(1).
\tag{33}
$$

The full skew-matrix sandwich has coefficient $128$ on its quadratic part. For an elementary skew orthonormal basis, the double adjoint Casimir on $\mathfrak{so}(16)$ is $28$; the gamma basis has scale factor eight, giving $224$. Subtracting half from the scalar Clifford Casimir $240$ gives $128$. Subtract the previously established grade-three sandwich coefficients $84$ and $92$. The remaining grade-two sandwich coefficients are therefore $44$ on gamma grade two and $36$ on gamma grade three. The scalar coefficient is $72$.

Only the grade-three imaginary covariance survives in the dilation seed. The same native spectral matching as before consequently yields

$$
\boxed{
\begin{aligned}
\sum_{m<n}\langle z_{\alpha,mn},f(\mathsf A)z_{\beta,mn}\rangle
={}&41472\delta_{\alpha\beta}
\langle u,\chi^2\nu_y^2f(W)u\rangle\\
&+20736i\langle u,\chi^2\nu_y^2f(W)M_{\alpha\beta}u\rangle
+o(1).
\end{aligned}
}
\tag{34}
$$

The constants are $64\cdot72\cdot9$ and $64\cdot36\cdot9$. For $f\ge0$, this complete complex Gram is bounded below by
$20736\langle u,\chi^2\nu_y^2f(W)u\rangle I_{16}+o(1)$. Also

$$
\langle r,f(\mathsf A)b_{mn}\rangle=o(1),
\tag{35}
$$

because the seed covariance has no grade-two part. The nonzero angular response is orthogonal to the dilation seed in this weighted sense. Both (34) and (35) retain the physical fermion-spin source in (31); neither separates $L_{\rm total}$ and $J$ or sets either to zero.

## Native energy of the raw angular row

The raw angular row in fact admits an additional native form estimate. This is a new extension of the negative-branch source identity to a general fixed real skew matrix $K$, and does not assume a form bound for a differentiated $L^2$ comparison. Define

$$
\begin{aligned}
\mathcal B_K&=\sum_{\alpha,\beta}K_{\beta\alpha}
\{C_\beta,Q_\alpha\},\qquad
\mathcal Z_K=\sum_{\alpha,\beta}K_{\beta\alpha}
\{T_\beta,Q_\alpha\},\qquad \kappa=x/\nu_y,\\
\mathcal D_K&=\sum_{\alpha,\beta}K_{\beta\alpha}
\bigl(xa_\beta Q_\alpha+Q_\alpha(xa_\beta)\bigr),\\
\mathcal E_K&=-i\sum_{\alpha,\beta}K_{\beta\alpha}
[Q_\alpha,\kappa]T_\beta.
\end{aligned}
\tag{36}
$$

The compact balanced multiplication estimate gives $\|\mathcal E_K\|\le Ch$. The accepted exact commutator $[L,C_\beta]=-2ihQ_\beta+6ihT_\beta$, interior supersymmetry, and skewness of $K$ give

$$
[L,\mathcal B_K]=6ih\mathcal Z_K.
\tag{37}
$$

The contribution of $\{Q_\alpha,Q_\beta\}$ vanishes in the skew contraction. Since $xa_\beta=C_\beta-i\kappa T_\beta$, the exact identities are

$$
\boxed{
\begin{aligned}
\mathcal D_K-\mathcal E_K
&=\mathcal B_K+\frac{\kappa}{6h}[\mathcal B_K,L],\\
(L-hW)\mathcal B_Ku
&=\mathcal B_KLu-hW(\mathcal D_K-\mathcal E_K)u.
\end{aligned}
}
\tag{38}
$$

On an enclosing observation, the endpoint IMS estimate controls $Q_\alpha(xa_\beta u)$, while $xa_\beta Q_\alpha u$ is controlled by the original small charge norm. Thus

$$
\|\eta\mathcal D_Ku\|
\le C\bigl(\sqrt\varepsilon+\sqrt{hD}+hs\bigr)
=o(\sqrt h).
\tag{39}
$$

The coordinate form bound and the anticommutator definition give, for every compact physical form vector $z$,

$$
\|\mathcal B_Kz\|
\le C\bigl(q_L[z]+h\|z\|^2\bigr)^{1/2}.
\tag{40}
$$

In particular, $\|\eta\mathcal B_Ku\|=O(\sqrt h)$. Scalar IMS on an enclosing observation of $Lu$ gives
$q_L[\eta Lu]\le C(\varepsilon^3+h^2s^2\varepsilon^2)$ and $\|\eta Lu\|\le\varepsilon$. Use locality on the smaller support in (40) to obtain

$$
\|\chi_{\rm out}\mathcal B_KLu\|
\le C\sqrt h\,\varepsilon=o(h^{3/2}).
\tag{41}
$$

Equations (38)--(41) yield the strong interior residual
$\|\chi_{\rm out}(L-hW)\mathcal B_Ku\|=o(h^{3/2})$. For each fixed $N$, the original spectrally bounded vector belongs to every power domain of $L$; interior elliptic regularity therefore legitimizes compact form IMS on the differential expression $\mathcal B_Ku$. No uniform elliptic constant is used. Its energy is

$$
\begin{aligned}
q_L[\chi\mathcal B_Ku]
&=\operatorname{Re}\langle\chi^2\mathcal B_Ku,
L\mathcal B_Ku\rangle
+h^2\|\,|\nabla\chi|\mathcal B_Ku\|^2\\
&=O(h^2)+o(h^2)+O(h^3s^2)=O(h^2).
\end{aligned}
\tag{42}
$$

For $K=\gamma^{mn}$, the actual differential expression is exactly
$\mathcal B_K=32hL_{{\rm total},mn}-36hJ_{mn}$. Hence the raw $b_{mn}$ in (31) is bounded in $\mathcal H$ and satisfies
$(\mathsf A-W)b_{mn}=o_{\mathcal H'}(1)$. The cutoff commutator is retained in this dual form space; it is not claimed small in $L^2$.

It follows from native form-small filtering that (34) holds also for the actual unfiltered first-charge row

$$
\boxed{
y_{\alpha,mn}=S_\alpha b_{mn}
=\frac1h Q_\alpha
\bigl(\chi(32hL_{{\rm total},mn}-36hJ_{mn})u\bigr).
}
\tag{43}
$$

Indeed $(F(\mathsf A)-1)b_{mn}=o_{\mathcal H}(1)$, so $y_{\alpha,mn}-z_{\alpha,mn}=o_{L^2}(1)$ after the standard enclosing-cutoff comparison. Thus the angular Gram is an actual native differential response, in addition to its regularized formulation.

The explicit unresolved BFSS object in the mixed ladder is now $\mathcal R_{\gamma\beta}t$. The actual first lowering and reverse creation steps are closed, including their native form energy and their full geometric Gram, while a second energy-raising step depends on this retained source.

## Fifty-sixth-batch continuation

The [finite creation ladder](core-negative-second-creation.md) gives the actual retained second source explicitly and proves that it tends to zero in the native form dual, without asserting small $L^2$ norm. It closes every finite creation band and its determinant-Gram spectral measure and adds a physical angular constraint.
