# Chronological Gaussian overlap in the physical heat kernel

Batch-98 update: the [finite-endpoint commutator theorem](core-opposite-band-heat.md) converts this exact Gaussian metric to an anisotropic endpoint determinant after legitimate potential symmetrization. The accepted sharp force gap and actual fourth moment give a deficit of at least $0.0149718676d$ at $t=M=r=2$, while retaining the original weighted spatial integral and gauge displacement. That integral still has no strict capacity evaluation.

## Result and scope

The actual two-slice physical Dirichlet certificate has an upper bound containing the affinity of the two full Yukawa thermal densities. An exact noncommuting Gaussian determinant expresses that affinity as the distance between two orthogonal matrices built from the original-time covariance and mixedness. It retains changes of eigenvectors as well as changes of frequencies.

On the native matrix cap, this determinant gives an explicit extensive improvement over the free one-slice comparison without a fermionic character. Retaining its quadratic logarithmic term gives a further extensive improvement after the actual endpoint convolution. Both gains hold at the unchanged physical time, kinetic normalization and scalar potential. An opposite-sign spectral witness retains an order-one coefficient at low temperature, but its weighted endpoint distribution remains to be controlled.

The Gaussian calculation is on the full fermion space. A proper constant color compression enters only through a preceding comparison of the true Dirichlet forms. No Gaussian identity is assigned to an exponential of a compressed Yukawa field. These batch-97 derivations do not prove a negative complete spatial exponent, strict source capacity or absence of positive point spectrum; they await independent review.

## The actual two-slice interface

Let $\Omega\subset\mathbb R^{9d}$ be bounded, open and gauge invariant, with

$$
\begin{gathered}
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad \beta=td,\qquad t>0,\\
D_{\Omega,P}=-h^2\Delta_\Omega^D+2U+2\Phi_P,\qquad
\Phi_P=P\Phi P\big|_{P\mathcal F_N}.
\end{gathered}
\tag{1}
$$

Here $P$ is a constant orthogonal fermion projection commuting with the gauge representation. All operator traces below are on the physical subspace. Write $Z_{\Omega,P}(t)=\operatorname{Tr}_{\rm phys}e^{-tD_{\Omega,P}/h}$, and use $P=I$ for the full fermion space. Form restriction and the [dyadic heat comparison](core-dyadic-dirichlet-heat.md#monotonicity-and-the-exact-heat-limit) give

$$
\boxed{
Z_{\Omega,P}(t)\le Z_{\Omega,I}(t)\le Z_{2,\Omega,I}(t).
}
\tag{2}
$$

The first inequality follows from the min--max principle on the restricted physical form domain and summation of the ordered heat eigenvalues. It is not an operator-monotonicity claim for the exponential. In particular, (2) does not assert $Z_{2,\Omega,P}\le Z_{2,\Omega,I}$.

Let $k_s^D$ be the scalar kernel of $e^{hs\Delta_\Omega^D}$, and let $U_g$ implement the physical gauge action on $\mathcal F_N$. Put

$$
\begin{gathered}
\mathcal K_s(x,y)=\int_{SU(N)}k_s^D(x,gy)U_g\,dg,\\
B_x=e^{-\beta\Phi(x)},\qquad
Z_x=\operatorname{Tr}B_x^2=Z_F(x,\beta),\qquad
\rho_x=B_x^2/Z_x,\\
E_t(x)=e^{-\beta U(x)}B_x,\qquad
W(x)=e^{-\beta U(x)}\sqrt{Z_x}.
\end{gathered}
\tag{3}
$$

Haar measure is normalized. The [positive endpoint formula](core-dyadic-dirichlet-heat.md#the-physical-endpoint-formula) is

$$
Z_{2,\Omega,I}(t)
=\int_{\Omega^2}
\left\|E_t(x)^{1/2}\mathcal K_{t/2}(x,y)E_t(y)^{1/2}\right\|_{\rm HS}^2\,dx\,dy.
\tag{4}
$$

Define the Petz affinity, which is real and nonnegative, by

$$
\mathcal A(x,z)
=\operatorname{Tr}\sqrt{\rho_x}\sqrt{\rho_z}
=\frac{\operatorname{Tr}B_xB_z}{\sqrt{Z_xZ_z}},
\qquad 0\le\mathcal A(x,z)\le1.
\tag{5}
$$

Gauge covariance gives $B_{gy}=U_gB_yU_g^*$. Therefore

$$
\|B_x^{1/2}U_gB_y^{1/2}\|_{\rm HS}^2
=\operatorname{Tr}B_xB_{gy}
=\sqrt{Z_xZ_y}\,\mathcal A(x,gy).
\tag{6}
$$

The triangle inequality in the finite-dimensional Hilbert--Schmidt space, applied inside (4), proves

$$
\boxed{
Z_{2,\Omega,I}(t)
\le\int_{\Omega^2}W(x)W(y)
\left[\int_{SU(N)}k_{t/2}^D(x,gy)\sqrt{\mathcal A(x,gy)}\,dg\right]^2dx\,dy.
}
\tag{7}
$$

This is an inequality for the actual physical two-slice kernel. The two gauge integrations remain in one square. No sign is assigned to an individual chronological trace, and no independent static-character factor is multiplied into (7).

## Exact noncommuting Gaussian affinity

For even Gaussian densities on $2m$ Majoranas, use the [accepted real covariance convention](core-thermal-mixedness-character.md#gaussian-determinant-with-orientation): $K^T=-K$ and $0\preceq I+K^2\preceq I$. Define

$$
R_K=\sqrt{I+K^2},\qquad Q_K=R_K+K\in SO(2m),\qquad
\mathscr W(K,L)=\|Q_K-Q_L\|_{\rm HS}^2.
\tag{8}
$$

Then the exact affinity is

$$
\boxed{
\mathcal A(K,L)
=\det\!\left[I-\frac14(Q_K-Q_L)^T(Q_K-Q_L)\right]^{1/4}.
}
\tag{9}
$$

Every determinant root in (9) is the nonnegative real root. The matrix inside the determinant is positive semidefinite because it equals $[(Q_K+Q_L)/2]^T[(Q_K+Q_L)/2]$.

Here is a direct reduction to the squared Gaussian spin-trace identity already used in the accepted covariance note. The normalized positive square root of $\rho_K$ has covariance

$$
H=K(I+R_K)^{-1},\qquad
Q_K=(I+H)(I-H)^{-1}.
\tag{10}
$$

Write $J=L(I+R_L)^{-1}$. The two-density overlap and purity obtained from that trace identity are

$$
\operatorname{Tr}\rho_H\rho_J
=2^{-m}\det(I-HJ)^{1/2},\qquad
\operatorname{Tr}\rho_H^2=2^{-m}\det(I-H^2)^{1/2}.
\tag{11}
$$

For clarity, (11) follows by inserting the positive Gaussian one-particle matrices $E_H=(I-iH)(I+iH)^{-1}$ and $E_J$ into the squared product trace. Multiplication of $I+E_HE_J$ on the left by $I+iH$ and on the right by $I+iJ$ gives $2(I-HJ)$, while $\det(I+E_H)=2^{2m}/\det(I+iH)$. Positivity of the density overlap chooses the root. This argument makes no commutation assumption.

Since $\rho_K$ is the normalized square of $\rho_H$, (11) gives

$$
\begin{aligned}
\mathcal A(K,L)
&=\frac{\det(I-HJ)^{1/2}}
{[\det(I-H^2)\det(I-J^2)]^{1/4}},\\
(I-H)(Q_K+Q_L)(I-J)&=2(I-HJ),\\
\mathcal A(K,L)^2&=\det\frac{Q_K+Q_L}{2}.
\end{aligned}
\tag{12}
$$

The last equality uses $\det(I-H^2)=\det(I-H)^2$ for real antisymmetric $H$, and similarly for $J$. Squaring it and using the Gram identity after (9) proves (9). Full-rank densities suffice for the derivation; continuity gives boundary covariances. The definitions in (8) and (10) themselves remain regular at the boundary.

The symmetric and antisymmetric parts of $Q_K-Q_L$ are orthogonal in Hilbert--Schmidt inner product. Thus

$$
\mathscr W(K,L)
=\|K-L\|_{\rm HS}^2+\|R_K-R_L\|_{\rm HS}^2,
\qquad
\mathcal A(K,L)\le e^{-\mathscr W(K,L)/16}.
\tag{13}
$$

The coefficient $1/16$ is sharp for infinitesimal covariance changes at the maximally mixed state. More information is retained at the actual Majorana dimension $2m=16d$. Arithmetic--geometric mean on the eigenvalues in (9), followed by $\log(1-v)\le-v-v^2/2$, gives

$$
\boxed{
\sqrt{\mathcal A(K,L)}
\le\left(1-\frac{\mathscr W(K,L)}{64d}\right)^{2d}
\le\exp\!\left[-\frac{\mathscr W(K,L)}{32}
-\frac{\mathscr W(K,L)^2}{4096d}\right].
}
\tag{14}
$$

Here $0\le\mathscr W\le64d$ by orthogonality. The endpoint where the first factor vanishes is interpreted by continuity.

## Original-time Yukawa metric

Use the [actual one-body matrix and time](core-thermal-inertia-correlation.md#actual-matrix-and-time):

$$
\begin{gathered}
\mathsf A_y=\sum_{i=1}^9\gamma_i\otimes\operatorname{ad}_{y_i},\qquad
c=t\sqrt{d/N},\\
K_y=-i\tanh(c\mathsf A_y),\qquad R_y=\operatorname{sech}(c\mathsf A_y),\\
\operatorname{Tr}_{16d}\mathsf A_z^2=32N|z|^2.
\end{gathered}
\tag{15}
$$

An overall sign change of the real covariance convention does not change any metric here. The last identity follows from $\operatorname{Tr}_{\rm spin}\gamma_i\gamma_j=16\delta_{ij}$ and $\operatorname{Tr}_{\rm ad}(\operatorname{ad}_z)^2=2N\operatorname{Tr}z^2$.

If $\mathsf A_xu_a=\nu_au_a$ and $\mathsf A_zv_b=\mu_bv_b$, the exact metric in (8) is

$$
\boxed{
\mathscr W(x,z)
=\sum_{a,b}
\frac{4\sinh^2[c(\nu_a-\mu_b)/2]}
{\cosh(c\nu_a)\cosh(c\mu_b)}
|\langle u_a,v_b\rangle|^2.
}
\tag{16}
$$

This follows by adding the two squared functional differences in (13), using the scalar identity $(\tanh a-\tanh b)^2+(\operatorname{sech}a-\operatorname{sech}b)^2=4\sinh^2[(a-b)/2]/(\cosh a\cosh b)$. All frequencies and relative spectral projections are retained.

Suppose now that the actual domain is contained in the matrix cap

$$
\sum_i y_i^2\preceq\frac{M^2}{N}I
\quad(y\in\Omega),\qquad
B_*:=\frac{6tM\sqrt d}{N},\qquad
\lambda:=t^2\operatorname{sech}^2B_*.
\tag{17}
$$

Indeed $\Lambda_y=\sum_i\operatorname{ad}_{y_i}^2\preceq4M^2I/N$. The row operator with entries $\gamma_i\otimes I$ has norm $3$, so $\|\mathsf A_y\|\le3\|\Lambda_y\|^{1/2}\le6M/\sqrt N$. Thus every scaled frequency in (16) lies in $[-B_*,B_*]$. Using $4\sinh^2[(a-b)/2]\ge(a-b)^2$ and (15) proves

$$
\mathscr W(x,z)
\ge c^2\operatorname{sech}^2B_*\|\mathsf A_x-\mathsf A_z\|_{\rm HS}^2
=32d\lambda|x-z|^2.
\tag{18}
$$

Combining (14) and (18) yields the endpoint penalty

$$
\boxed{
\sqrt{\mathcal A(x,z)}
\le\exp\!\left[-d\lambda|x-z|^2
-\frac{d\lambda^2}{4}|x-z|^4\right],\qquad x,z\in\Omega.
}
\tag{19}
$$

The scalar spectral comparison in (18) has the sharp constant for arbitrary frequencies in $[-B_*,B_*]$: pairs converging to the same endpoint of that interval attain its limiting ratio. This is not an assertion that the entire BFSS spatial bound is sharp.

## Endpoint convolution and an extensive heat gain

Write $k_s(v)=(4\pi hs)^{-n/2}e^{-|v|^2/(4hs)}$ for the free scalar heat kernel. Introduce only as comparison parameters

$$
a=1+2t\lambda,\qquad b=\frac{d\lambda^2}{4},\qquad
f(v)=k_{t/2}(v)e^{-d\lambda|v|^2-b|v|^4},\qquad
F(x,y)=\int_{SU(N)}f(x-gy)\,dg.
\tag{20}
$$

The scalar killed-kernel domination $k_{t/2}^D(x,z)\le k_{t/2}(x-z)$ and (19) bound the bracket in (7) by $F(x,y)$. The function $F$ is nonnegative and symmetric. Applying $W(x)W(y)\le[W(x)^2+W(y)^2]/2$ inside the actual endpoint integral gives

$$
\begin{aligned}
Z_{2,\Omega,I}(t)
&\le\int_\Omega W(x)^2\int_\Omega F(x,y)^2\,dy\,dx\\
&\le\int_\Omega W(x)^2
\int_{SU(N)}(f*f)(x-gx)\,dg\,dx.
\end{aligned}
\tag{21}
$$

The second line extends only a nonnegative intermediate $y$ integral to $\mathbb R^n$. The exact identity $\int_{\mathbb R^n}F(x,y)^2dy=\int_g(f*f)(x-gx)dg$ follows by Haar invariance, orthogonality of the gauge action and radiality of $f$. The final spatial point remains in the original domain $\Omega$, which may be nonconvex or have block tubes removed.

Dropping the quartic factor in $f$ gives $f(v)\le a^{-n/2}k_{t/(2a)}(v)$ and therefore the simple bound

$$
\boxed{
Z_{\Omega,P}(t)
\le a^{-9d/2}(4\pi ht)^{-9d/2}
\int_\Omega e^{-2tdU(x)}Z_F(x,td)
\int_{SU(N)}e^{-a|x-gx|^2/(4ht)}\,dg\,dx.
}
\tag{22}
$$

The native operator and physical time $t$ are unchanged. The auxiliary time $t/a$ appears only in a pointwise majorization of the scalar endpoint kernel. Relative to the corresponding free one-slice expression with no fermionic gauge character, (22) gains the factor $a^{-9d/2}$ and strengthens the gauge displacement.

The quartic factor gives a further explicit gain. Define

$$
\begin{gathered}
\kappa(t,\lambda)
=\sup_{u\ge0}\left\{
\frac92\log\left(1+\frac{\lambda^2tu}{a}\right)
-\frac{\lambda^2u^2}{2}\right\},\\
u_*=
\frac{9t}{a+\sqrt{a^2+18\lambda^2t^2}},\qquad
u_*\left(1+\frac{\lambda^2tu_*}{a}\right)=\frac{9t}{2a}.
\end{gathered}
\tag{23}
$$

For $t,\lambda>0$, the strictly concave objective has the unique maximizer $u_*$ and $\kappa>0$. The convolution satisfies the pointwise inequality

$$
\boxed{
(f*f)(\delta)
\le a^{-n/2}(4\pi ht)^{-n/2}
\exp\!\left[-\frac{a|\delta|^2}{4ht}
-\frac{d\lambda^2|\delta|^4}{32}
-d\kappa(t,\lambda)\right].
}
\tag{24}
$$

To prove it, set $c_0=da/(2t)$. In the convolution centered at $\delta/2$, use

$$
|r+\delta/2|^4+|r-\delta/2|^4
\ge2|r|^4+|\delta|^4/8.
\tag{25}
$$

After integrating the quadratic Gaussian, the remaining radial factor is $\mathbb E e^{-2b|R|^4}$ for a centered Gaussian $R$ of covariance $htI/(2a)$. The pointwise inequality $s^2\ge2us-u^2$, with $s=|R|^2$, gives

$$
\mathbb E e^{-2b|R|^4}
\le\exp\!\left[\frac{d\lambda^2u^2}{2}\right]
\left(1+\frac{\lambda^2tu}{a}\right)^{-9d/2}
\quad(u\ge0).
\tag{26}
$$

Optimizing yields (24). This integrates a pointwise scalar convolution majorant after the actual potential symmetrization in (21); it does not replace a potential-weighted endpoint variance by a free Gaussian variance.

Equations (2), (21) and (24) prove the strengthened true heat estimate

$$
\boxed{
\begin{aligned}
Z_{\Omega,P}(t)
\le{}&a^{-9d/2}e^{-d\kappa(t,\lambda)}(4\pi ht)^{-9d/2}\\
&\times\int_\Omega e^{-2tdU(x)}Z_F(x,td)
\int_{SU(N)}
\exp\!\left[-\frac{a|x-gx|^2}{4ht}
-\frac{d\lambda^2|x-gx|^4}{32}\right]dg\,dx.
\end{aligned}
}
\tag{27}
$$

For fixed finite $t,M>0$, both $\log a$ and $\kappa$ have positive rank-independent limits. Thus the factors displayed outside the spatial integral are extensive. The remaining spatial integral still contains the full Yukawa partition function and quartic potential, so these factors alone do not settle its sign at scale $d$.

## An opposite-sign witness without the cap derivative loss

The exact metric (16) remains useful when $B_*$ is large. For $\nu_0>0$, let $P_x^{\ge\nu_0}$ and $P_x^{\le-\nu_0}$ be the corresponding spectral projections of $\mathsf A_x$, and define

$$
\mathcal O_{\nu_0}(x,z)
=\operatorname{Tr}(P_x^{\ge\nu_0}P_z^{\le-\nu_0})
+\operatorname{Tr}(P_x^{\le-\nu_0}P_z^{\ge\nu_0}).
\tag{28}
$$

The covariance difference alone in (13) gives

$$
\mathscr W(x,z)
\ge4\tanh^2(c\nu_0)\mathcal O_{\nu_0}(x,z),\qquad
\boxed{
\sqrt{\mathcal A(x,z)}
\le\exp\!\left[-\frac{\tanh^2(c\nu_0)}8
\mathcal O_{\nu_0}(x,z)\right].
}
\tag{29}
$$

The coefficient tends to $1/8$ when $c\nu_0\to\infty$. This witness can be retained inside (7), with $z=gy$, or used on a rigorously controlled subset of that endpoint integral. A lower bound $\mathcal O_{\nu_0}\ge wd$ on a relevant endpoint region would give an extensive penalty there. No such statement is asserted uniformly: identical endpoints have affinity one, and weighted Brownian or gauge endpoint concentration requires additional analysis on the actual retained domain.

## Remaining interface

The new comparison uses genuine chronological information already at two slices. It reaches a proper-compressed true heat trace through the valid form lift in (2), preserves the physical gauge kernel through (7), and performs the endpoint integration explicitly in (21)--(27). It does not transfer a deficit between different Golden--Thompson references or independently multiply a static thermal character into the chronological estimate.

The uniform cap gain decays at very large $t$ because $\lambda=t^2\operatorname{sech}^2B_*$. The orientation witness (29) avoids that particular coefficient loss, but a useful integrated bound on its actual endpoint distribution remains open. The full spatial phase, source occupation and any proper-color improvement beyond the initial form lift remain separate tasks.

## Provenance

The unit entry was read in full and the current state relevant to the true Dirichlet heat route was inspected. The accepted own-unit inputs are the dyadic positive endpoint formula, Gaussian squared spin-trace identity, full Yukawa covariance convention and exact one-body second moment. The noncommuting affinity reduction, full-time metric, physical kernel inequality, cap gain, retained-determinant convolution and opposite-sign witness are derived above. A focused helper independently checked the determinant and convolution constants. The Markdown style skill remains applied. Work is confined to this research unit and temporary files; no shared metadata, AGENTS2.md, other research unit, forum or commit is involved.
