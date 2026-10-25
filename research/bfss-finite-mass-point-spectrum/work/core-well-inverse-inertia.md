# Quantitative inverse inertia of the balanced well

Batch-94 update: the [adaptive block theorem](core-adaptive-block-inertia.md) treats every tuple on a stated native matrix cap through controlled recursive pinching and a stiff compression of its original inertia. The [flag-volume theorem](core-flag-tube-volume.md) pays the complete orbit cover and transverse volume, producing an integrated determinant bound. This complements the selected-well gap and local tube geometry below without asserting a uniform irreducible gap or source capture.

## Result and scope

The same eight-direction Gaussian well family can be chosen with a uniform positive active commutator gap after its natural rescaling. This bounds the full inverse inertia and the actual gauge-orbit kinetic cost of its balanced fermion section. The result concerns the original full-Fock witness, including its spectator color block and subsequent constant color deletion.

The gap also gives a quantitative orbit reach. The covariant section extends through an explicit tube of radius proportional to $N^{-1/2}$ with bounded native derivative energy. The preceding physical tube theorem then yields an actual source-mass bound with an additional factor $N^{-1}$ in front of the source energy. A low-energy section still cannot be obtained by confining the amplitude to that tube, and no global heat-capacity bound follows.

These batch-90 derivations await independent review. The imported external result is the Haar-unitary quantum-expander theorem stated below. Its transfer to the actual Gaussian matrix family, the inverse-inertia bound and the quantitative geometry are derived here.

## Actual Gaussian normalization

Use the active color rank $m$, $d_m=m^2-1$, and the Gaussian matrices from [the joint well construction](core-joint-gauge-well-limitation.md). Their real traceless Hermitian coordinates have variance $v/d_m$ with $v=3/8$. Define

$$
X_i=\sqrt m\,x_i\quad(1\le i\le8),\qquad
\mathscr L_X=\sum_{i=1}^8\operatorname{ad}_{X_i}^*\operatorname{ad}_{X_i},
\qquad
g_*:=v\left(4-\frac{\sqrt{15}}2\right)>\frac34.
\tag{1}
$$

The Hermitian Gaussian normalization differs from variance-$v$ normalized GUE only by a scalar trace removal and a factor tending to one. The limiting empirical eigenvalue law is the semicircle of variance $v$. We prove that, for every fixed $g<g_*$,

$$
\boxed{
\mathbb P\left\{
\mathscr L_X\big|_{\{B:\operatorname{Tr}B=0\}}\ge gI
\right\}\longrightarrow1.
}
\tag{2}
$$

The restriction in (2) is the complete complex traceless matrix space with its Hilbert--Schmidt inner product. In particular it covers the real Hermitian color space. It is not a statement about a finite truncation of the BFSS Hamiltonian.

## Quantile coupling to Haar unitaries

Let $F_v$ be the continuous semicircle distribution function, extended by zero and one outside its support. Put

$$
f_v(t)=\exp(2\pi iF_v(t)),\qquad
\operatorname{Lip}(f_v)\le\frac2{\sqrt v},\qquad
V_i=f_v(X_i).
\tag{3}
$$

The Lipschitz bound follows from $\sup F_v'=1/(\pi\sqrt v)$. It is a scalar Lipschitz bound; no operator-Lipschitz claim is required.

Here is a coupling using only empirical eigenvalue convergence. Write $X_i=W_i\operatorname{diag}(\lambda_{i1},\ldots,\lambda_{im})W_i^*$ with increasing eigenvalues. The eigenvector frames can be chosen Haar and independent of the eigenvalues. Independently draw an ordered circular-unitary eigenangle list $0\le\theta_{i1}\le\cdots\le\theta_{im}<2\pi$, and set $U_i=W_i\operatorname{diag}(e^{i\theta_{i1}},\ldots,e^{i\theta_{im}})W_i^*$. Then the $U_i$ are independent Haar unitaries.

The Gaussian empirical distribution functions converge uniformly to $F_v$ in probability. One way to obtain the needed weak convergence is the elementary Wick moment calculation: normalized even moments converge to the Catalan semicircle moments, odd moments vanish, and the fixed-moment variances tend to zero. Tightness follows from the second moment. Continuity of the limiting distribution upgrades weak convergence to uniform distribution-function convergence by a finite-grid argument. The trace removal in the present normalization does not alter that conclusion.

The Haar eigenangle empirical distribution functions likewise converge uniformly to $t/(2\pi)$. This can be seen directly from the Weyl density: expansion of its Vandermonde gives the projection kernel $(2\pi)^{-1}\sum_{j=0}^{m-1}e^{ij(\theta-\phi)}$, so every interval count has the uniform expected value and variance at most $m$. Chebyshev on a finite grid, followed by monotonicity, proves uniform convergence in probability.

If these two distribution-function errors are $\delta_{i,m}$ and $\widetilde\delta_{i,m}$, ordered quantiles therefore give

$$
\boxed{
\|V_i-U_i\|
\le2\pi\left(\delta_{i,m}+\widetilde\delta_{i,m}+\frac2m\right)
\longrightarrow0
\quad\text{in probability}.
}
\tag{4}
$$

This step does not require an eigenvalue rigidity rate or control of extreme Gaussian eigenvalues: the bounded function in (3) is constant outside the semicircle interval. The coupling is performed independently for the eight matrix labels.

## Transfer of the actual commutator gap

For eight independent Haar unitaries define the self-adjoint channel $\mathcal H_U=(1/16)\sum_{i=1}^8(\operatorname{Ad}_{U_i}+\operatorname{Ad}_{U_i^*})$. The primary theorem of [Hastings, *Random Unitaries Give Quantum Expanders*, arXiv:0706.0556v1, page 2, equation (3) and the following main statement](https://arxiv.org/pdf/0706.0556v1) implies

$$
\left\|\mathcal H_U\big|_{I^\perp}\right\|
\le\frac{\sqrt{15}}8+o_{\mathbb P}(1).
\tag{5}
$$

Its Hermitian model uses eight independent unitaries and their eight adjoints, hence degree sixteen. No claim for independent left and right Gaussian tensor factors is substituted for this model.

The bound $\|\operatorname{Ad}_U-\operatorname{Ad}_V\|_{2\to2}\le2\|U-V\|$ and (4) give the same upper bound for $\mathcal H_V$. For any Hermitian $X$ and any matrix $B$, diagonalization of $X$ gives the exact entrywise inequality $\|[f_v(X),B]\|_{\rm HS}\le(2/\sqrt v)\|[X,B]\|_{\rm HS}$. Therefore, on the whole traceless space,

$$
\begin{aligned}
\sum_{i=1}^8\|[X_i,B]\|_{\rm HS}^2
&\ge\frac v4\sum_{i=1}^8\|[V_i,B]\|_{\rm HS}^2\\
&=4v\langle B,(I-\mathcal H_V)B\rangle_{\rm HS}\\
&\ge\bigl(g_*-o_{\mathbb P}(1)\bigr)\|B\|_{\rm HS}^2.
\end{aligned}
\tag{6}
$$

This proves (2). The error here means that each fixed smaller positive constant holds with probability tending to one. An increasing-rank deterministic sequence may be selected with constants tending to $g_*$ by a diagonal choice. The existing radius, quartic-energy, field-ground-energy and matrix-cap events all have probability tending to one, so they can be imposed simultaneously. The resulting tuple is the same kind of actual well tuple used previously, with an additional proved geometric property.

## Mixed-block inertia

The active gap already controls the matrix needed for the spectator coupling. Let $w\in\mathbb C^m$ be a unit vector and apply (2) on a realization with constant $g$ to $B=ww^*-I_m/m$. Since $\|B\|_{\rm HS}^2=1-1/m$,

$$
\begin{aligned}
g(1-1/m)
&\le2\sum_{i=1}^8
\left(\langle w,X_i^2w\rangle-|\langle w,X_iw\rangle|^2\right)\\
&\le2\left\langle w,\left(\sum_iX_i^2\right)w\right\rangle.
\end{aligned}
\tag{7}
$$

Thus $\sum_iX_i^2\ge g(1-1/m)I_m/2$. No separate strong-convergence theorem for a polynomial in Gaussian matrices is needed.

Embed the chosen tuple as $y_i=x_i\oplus0_k$ with $k=N-m$ and $m/N\to\alpha=63/64$, retaining $d=N^2-1$ and $h=d^{-1}$. The active inertia is $m^{-1}\mathscr L_X$; the mixed inertia is multiplication by $A_x=\sum_i x_i^2$; and the actual stabilizer block is its kernel. Consequently its smallest positive eigenvalue obeys

$$
\boxed{
\lambda_N:=\min\sigma(\Lambda_y\big|_{(\ker\Lambda_y)^\perp})
\ge\frac{g(1-1/m)}{2m}.
}
\tag{8}
$$

In particular the active common commutant is scalar, so the exact stabilizer and its connectedness used in the [orbit-section construction](core-joint-well-orbit-section.md) apply to this sequence.

The full inverse-inertia decomposition in that note now gives the finite-rank bound

$$
\boxed{
\operatorname{Tr}\Lambda_y^+
\le\frac{m(m^2-1)}g
+\frac{4km^2}{g(1-1/m)}.
}
\tag{9}
$$

This keeps all mixed spectator directions. Discarding those directions would lose the second term, even though the spectator block itself lies in the stabilizer kernel.

## Uniform actual orbit cost

Choose the stabilizer-invariant balanced full-Fock eigenvector $\psi_N$ from the preceding note. Its occupation error remains $O(\sqrt h)$, its field eigenvalue tends to $-8$, and its exact quasifree orbit-cost bound is $\mathcal E_{\rm orb}(\psi_N;y)\le8Nh^2\operatorname{Tr}\Lambda_y^+$. Equations (9) and the diagonal choice $g\to g_*$ therefore prove

$$
\boxed{
\limsup_{N\to\infty}\mathcal E_{\rm orb}(\psi_N;y_N)
\le C_{\rm orb}:=\frac{8\alpha^2(4-3\alpha)}{g_*}
\approx10.48742.
}
\tag{10}
$$

This is a rank-uniform upper bound for the actual inverse-inertia kinetic cost. It is not a sharp value and does not prove that this cost vanishes or exceeds the missing scalar-well coefficient. The conservative fixed gap $g=3/4$ would give the exact upper coefficient $88641/8192$ instead.

For the same constant color deletion as in [the surviving joint well](core-surviving-joint-well.md), write $p_N=\|P_N\psi_N\|^2$ and $v_N=Q_N\psi_N/\sqrt{1-p_N}$. Its exact projection identity gives

$$
\boxed{
\mathcal E_{\rm orb}(v_N;y_N)
\le\frac{\mathcal E_{\rm orb}(\psi_N;y_N)}{1-p_N},
\qquad
\limsup\mathcal E_{\rm orb}(v_N;y_N)
\le\frac{C_{\rm orb}}{1-s_c^2},
}
\tag{11}
$$

where $s_c^2=(15/4)a_\star c<1$ is the established discarded-mass bound in its stated admissible range. No Gaussian assumption is made for $v_N$ after projection.

## Curvature from the positive inertia

The gap in (8) also controls the actual geometry, not only the fermion variance. Let $\mathcal O=U(N)y=SU(N)y$, and let $\lambda$ denote its smallest positive inertia eigenvalue. For a unit tangent $u=i[A,y]$, choose the Hermitian generator $A$ orthogonal to the stabilizer. Then $\|A\|_{\rm HS}\le1/\sqrt\lambda$. The normal part of the second orbit derivative is its second fundamental form. The commutator norm bound gives

$$
\|\mathrm{II}(u,u)\|
\le\|[A,[A,y]]\|
\le2\|A\|_{\rm op}\|[A,y]\|
\le\frac2{\sqrt\lambda}.
\qquad
\boxed{\kappa\le\frac2{\sqrt\lambda}.}
\tag{12}
$$

Here the norms on tuples are the complete Cartesian Hilbert--Schmidt norm. Taking scalar products with a unit normal vector proves the same bound for each shape-operator norm.

## Global orbit reach

The positive inertia also rules out a close return of a distant group element. Let $\mathcal A=\{y_i\}'$ be the complete matrix commutant and let $\mathbb E_{\mathcal A}$ be Hilbert--Schmidt orthogonal projection onto it. For a unitary $U$, put $s=\|UyU^*-y\|$. Extension of the inertia gap to complex matrices gives

$$
\|U-\mathbb E_{\mathcal A}U\|_{\rm HS}\le\frac{s}{\sqrt\lambda}.
\tag{13}
$$

Choose a unitary polar factor $V\in\mathcal A$ of $\mathbb E_{\mathcal A}U$, extending over its kernel inside each matrix block. A polar unitary minimizes Frobenius distance to the ambient unitary group, so $\|U-V\|_{\rm HS}\le2s/\sqrt\lambda$. Since $V$ commutes with the tuple, $W=UV^*$ gives the same orbit point and satisfies the same distance bound from $I$.

If $s\le\sqrt\lambda/4$, then $\|W-I\|_{\rm op}\le1/2$. Its principal Hermitian logarithm $A$ satisfies

$$
W=e^{iA},\qquad
\|A\|_{\rm op}\le1,\qquad
\|A\|_{\rm HS}\le\frac{4s}{\sqrt\lambda},\qquad
\|[A,y]\|\le2s.
\tag{14}
$$

The last bound follows by diagonalizing $A$: on eigenvalue differences of magnitude at most two, $|e^{it}-1|/|t|\ge\sin1>1/2$. The first orbit derivative $i[A,y]$ is tangent. The integral Taylor remainder therefore implies

$$
\begin{aligned}
\|\operatorname{Proj}_{N_y\mathcal O}(UyU^*-y)\|
&\le\|e^{iA}ye^{-iA}-y-i[A,y]\|\\
&\le\|A\|_{\rm op}\|[A,y]\|
\le\frac{8s^2}{\sqrt\lambda}.
\end{aligned}
\tag{15}
$$

For $s\ge\sqrt\lambda/4$, the elementary upper bound by $s$ is at most $4s^2/\sqrt\lambda$. Hence the final bound in (15) holds for every pair of orbit points, by covariance.

For completeness this chord bound directly gives a reach estimate. If $z=p+n$ with $n$ normal to the orbit at $p$ and $|n|<\sqrt\lambda/16$, then for every other orbit point $q$, $|z-q|^2-|z-p|^2\ge|q-p|^2(1-16|n|/\sqrt\lambda)>0$. Compactness supplies a nearest point for every nearby $z$, and its displacement is normal, so the nearest point is unique. The curvature bound (12) prevents a singular normal derivative within this radius. Thus

$$
\boxed{\operatorname{reach}(\mathcal O)\ge\frac{\sqrt\lambda}{16}.}
\tag{16}
$$

This argument uses the actual commutant and the complete orbit distance. It does not infer reach from a curvature estimate alone, which would leave possible close returns uncontrolled.

## Explicit physical tube and section

Use the fixed gap $g=3/4$, valid eventually on the selected sequence. Equation (8) gives $\lambda_N\ge3/(16m)$ for $m\ge2$. Set

$$
\boxed{
\eta_N=\frac{\sqrt3}{128\sqrt m},\qquad
\operatorname{reach}(\mathcal O_N)\ge2\eta_N,
\qquad\kappa_N\eta_N\le\frac1{16}.
}
\tag{17}
$$

For large rank this also has $\eta_N\le1/4$ and the entire tube lies in $|y|\le2$. Its radius is now specified in terms of rank, rather than merely asserted to exist at each rank.

Let $\pi$ be nearest-point projection and extend the genuine color-cut orbit section by $\widetilde v_N(z)=v_N(\pi(z))$. This is a normalized smooth physical covariant section throughout the tube and lies in the same constant color complement. The projection derivative has norm at most $(1-\kappa_N\eta_N)^{-1}\le16/15$. Therefore

$$
\boxed{
h^2\|\nabla\widetilde v_N(z)\|_{\rm HS}^2
\le\left(\frac{16}{15}\right)^2
\mathcal E_{\rm orb}(v_N;y_N),
\qquad z\in T_{\eta_N}(\mathcal O_N).
}
\tag{18}
$$

For an invariant scalar amplitude $a$, the real derivative cross term in $\nabla(a\widetilde v_N)$ vanishes because $\|\widetilde v_N\|=1$. Its kinetic form consequently splits into the scalar amplitude energy and the displayed section energy. This gives an actual physical section with bounded native internal variation. It does not control the scalar amplitude energy needed to normalize and confine it.

Indeed the [normal-codimension and physical IMS theorem](core-joint-well-orbit-section.md#actual-tube-gap-and-source-observation) applies with the explicit radius (17). For every physical form vector in the original nonnegative native domain, including the ordinary constant-color compressed domain, it gives

$$
\boxed{
\left\|\mathbf1_{\{\operatorname{dist}(z,\mathcal O_N)\le\eta_N/2\}}\Psi\right\|^2
\le\frac{q_L[\Psi]}{65536m}
+\frac{\pi^2h^2}{12}\|\Psi\|^2.
}
\tag{19}
$$

The tube Dirichlet gap itself is at least $65536m$. On a source map with full form matrix at most $e_NI$ and squared norm at most $M^2I$, (19) gives the corresponding observation-Gram bound $e_N/(65536m)+\pi^2h^2M^2/12$. In particular the energy contribution is $o(h/N)$ for an original source with $e_N=o(h)$. Both the actual source and its full color-compressed version are retained.

## Remaining core problem

The former unspecified inverse-inertia cost is now bounded for an actual sequence realizing the negative joint-potential well. Its covariant orbit section and a uniform local derivative bound are explicit. This strengthens the status of that witness without turning it into an eigenstate or a low-energy source.

The same geometry makes its narrow orbit tube energetically expensive. A successful low-energy core construction would have to spread its scalar amplitude over more transverse geometry, while a successful exclusion would have to control that geometry together with its full multiplicity. Neither the bounded orbit cost nor the single-tube observation supplies such a global cover, its overlap cost, or the strict compressed heat capacity below $256$. The original finite-mass positive point-spectrum question remains unresolved.

## Provenance

The own-unit entry was reread in full. Accepted inputs are the actual Gaussian well concentration and moment construction, the stabilizer-compatible balanced occupation, the exact full-Fock orbit variance and color-projection identity, and the preceding physical tube/source theorem. Hastings' primary arXiv version was read at the stated main theorem and normalization; its proof was not re-audited. The bounded spectral-quantile coupling, commutator transfer, mixed inertia estimate, quantitative reach, section bound and explicit source radius are derived above. The numerical values printed for $g_*$ and $C_{\rm orb}$ are evaluations of displayed exact formulas, not spectral simulations. The Markdown style skill is applied. No other unit, forum, AGENTS2.md, shared metadata edit or commit is part of this focused derivation.
