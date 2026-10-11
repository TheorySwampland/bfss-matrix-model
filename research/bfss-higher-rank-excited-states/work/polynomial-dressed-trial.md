# Harmonic polynomial Yukawa trial

Date: 2026-10-12. Status: a new exact variational reduction, not independently reviewed. This note extends the [Yukawa-dressed functional](yukawa-dressed-trial.md) to a complex homogeneous harmonic polynomial amplitude. It supplies an admissible trial and an exact evaluation formula at every fixed rank; no spectral or numerical threshold conclusion is asserted.

## Family and finite matrix

Let $d=N^2-1$, $D=9d$, and use the specified Hamiltonian $H=-\Delta/2+V_4+B$. Let $P:\mathbb R^D\to\mathbb C$ be a nonzero homogeneous polynomial of degree $p\geq0$ satisfying

$$
Y\cdot\nabla P=pP,\qquad \Delta P=0.
\tag{1}
$$

Choose the constant physical quasifree fermion seed $s_N$ of highest weight $(d,d,d,0)$ from [extremal-fermion-seed.md](extremal-fermion-seed.md). For real $s$ set

$$
\phi_s(Y)=e^{-sB(Y)}s_N,\qquad
\Psi_{P,s}(Y)=P(Y)e^{-|Y|^2/2}\phi_s(Y).
\tag{2}
$$

If $P$ is gauge invariant, the trial is physical. If in addition $P$ is a Spin(9) highest polynomial of weight $\nu$, the exact highest weight of (2) is $\nu+(d,d,d,0)$. Indeed the scalar Gaussian is invariant, the product of the two highest vectors has the summed weight, and the complete multiplication operator $e^{-sB}$ commutes with the simultaneous coordinate and fermion actions. Harmonicity alone does not impose a symmetry type on an arbitrary $P$.

The finite-matrix quantities needed below are the ones already derived in [yukawa-dressed-trial.md](yukawa-dressed-trial.md). To fix all conventions, write

$$
B(Y)=\frac i2\theta^tM(Y)\theta,\qquad E=e^{isM(Y)},
\qquad Q=E\bar U=VT,\quad V^\dagger V=I,
$$

where the columns of $U$ span the $+i$ eigenspace of the seed complex structure, $U^t\theta$ annihilates $s_N$, and the last equality is a thin QR factorization. The matrices $E$ and $T$ have sizes $16d$ and $8d$, respectively. For each real coordinate $k$ put

$$
L_k=\partial_kE=D\exp(isM)[isM_k],\qquad
S_k=L_k\bar U T^{-1},\qquad C_k=V^\dagger S_k.
$$

Then

$$
\begin{aligned}
\log\mathcal Z_s&:=\log\|\phi_s\|^2
=\sum_j\log|T_{jj}|,\\
\alpha_k&:=\frac{\langle\phi_s,\partial_k\phi_s\rangle}{\mathcal Z_s}
=\frac12\overline{\operatorname{tr}C_k},\\
\mathcal D_k&:=\frac{\|\partial_k\phi_s\|^2}{\mathcal Z_s}
=\frac12\|S_k-VC_k\|_F^2+\frac14|\operatorname{tr}C_k|^2,\\
g_k&:=\mathcal D_k-|\alpha_k|^2
=\frac12\|S_k-VC_k\|_F^2,\\
b_s&:=\frac{\langle\phi_s,B(Y)\phi_s\rangle}{\mathcal Z_s}
=-\frac12\partial_s\log\mathcal Z_s.
\end{aligned}
\tag{3}
$$

The inner product is antilinear in the first entry. In particular the conjugation in $\alpha_k$ is essential for a complex $P$. These quantities also obey the pointwise identities

$$
\nabla\log\mathcal Z_s=2\operatorname{Re}\alpha,
\qquad Y\cdot\alpha=-sb_s\in\mathbb R.
\tag{4}
$$

The second identity follows by differentiating $\phi_s$ along the dilation $Y\mapsto e^uY$. Only first Fréchet derivatives are required.

## Formula without polynomial division

Let

$$
w_s(Y)=e^{-|Y|^2}\mathcal Z_s(Y),\qquad
\mathcal N_{P,s}=\int w_s|P|^2\,dY.
$$

Writing $A=Pe^{-|Y|^2/2}$ in the general dressed-state form gives the exact nonnegative kinetic expression

$$
\boxed{
\mathsf T_P(s)=\frac1{2\mathcal N_{P,s}}
\int w_s\left[
\sum_k|\partial_kP-Y_kP+\alpha_kP|^2
+|P|^2\sum_kg_k
\right]dY.
}
\tag{5}
$$

The remaining dimensionless coefficients are

$$
\mathsf V_P(s)=\frac{\int w_s|P|^2V_4\,dY}{\mathcal N_{P,s}},
\qquad
\mathsf b_P(s)=\frac{\int w_s|P|^2b_s\,dY}{\mathcal N_{P,s}}.
\tag{6}
$$

No division by $P$ occurs in (5)–(6). All integrands are regular at its zeros. At fixed rank $\|B(Y)\|\leq C_N|Y|$, and each derivative of its exponential is bounded by a constant times $e^{|s|C_N|Y|}$. A polynomial times the Gaussian therefore gives a smooth trial with square-integrable derivatives of every order and polynomial multiplication terms. Invariant compact cutoffs converge in graph norm to the trial. This places (2) in the operator domain whenever it is physical.

For compact notation only, off the zero set of $P$ write

$$
g_P=\frac{\nabla P}{P}=u+iv,\qquad
\alpha=a+ic,
\quad u,v,a,c\in\mathbb R^D.
\tag{7}
$$

Angle brackets below denote normalized averages in $|P|^2w_s$. A nonzero complex polynomial has a real zero set of measure zero, and every weighted expression used below has an integral defined without division. In particular

$$
|P|^2|g_P|^2=|\nabla P|^2,\qquad
|P|^2u=\operatorname{Re}(\bar P\nabla P),\qquad
|P|^2v=\operatorname{Im}(\bar P\nabla P).
\tag{8}
$$

These identities define the respective numerators everywhere, including at a zero. No integration by parts over a punctured domain or boundary around a nodal set is needed.

## Harmonic reduction

Integrating the divergence of the globally smooth vector field $Y|P|^2w_s$ yields

$$
0=\int |P|^2w_s(D+2p-2|Y|^2-2sb_s)\,dY,
$$

and hence

$$
\boxed{\langle|Y|^2\rangle=\frac D2+p-s\langle b_s\rangle.}
\tag{9}
$$

Next integrate the complex vector field $\bar P\nabla P\,w_s$ and take its real part. Harmonicity removes $\bar P\Delta P$, leaving

$$
\begin{aligned}
0
&=\int w_s\left[
|\nabla P|^2-2\operatorname{Re}(\bar P Y\cdot\nabla P)
+2a\cdot\operatorname{Re}(\bar P\nabla P)
\right]dY\\
&=\int w_s\left[
|\nabla P|^2-2p|P|^2
+2a\cdot\operatorname{Re}(\bar P\nabla P)
\right]dY.
\end{aligned}
$$

Thus the second exact identity is

$$
\boxed{\langle|g_P|^2\rangle=2p-2\langle u\cdot a\rangle.}
\tag{10}
$$

Expanding (5), and using $Y\cdot u=p$ and $Y\cdot a=-sb_s$, gives

$$
\mathsf T_P(s)=\frac12\left\langle
|g_P|^2+|Y|^2-2p+2sb_s+\sum_k\mathcal D_k
+2u\cdot a+2v\cdot c
\right\rangle.
$$

Substitute (9)–(10). The real logarithmic-gradient cross term cancels, but the phase term remains:

$$
\boxed{
\mathsf T_P(s)
=\frac D4+\frac p2
+\frac s2\langle b_s\rangle
+\frac12\left\langle\sum_k\mathcal D_k\right\rangle
+\left\langle\operatorname{Im}g_P\cdot\operatorname{Im}\alpha\right\rangle.
}
\tag{11}
$$

The sign of the last term is plus. Its numerator can and should be computed as

$$
\boxed{
\left\langle\operatorname{Im}g_P\cdot\operatorname{Im}\alpha\right\rangle
=\frac{\int w_s\,
\operatorname{Im}(\bar P\nabla P)\cdot\operatorname{Im}\alpha\,dY}
{\mathcal N_{P,s}}.
}
\tag{12}
$$

It cannot generally be dropped for a holomorphic highest polynomial. If $P$ is real up to a constant phase, its numerator vanishes. At $s=0$, both $\alpha$ and $\mathcal D$ vanish and (11) reduces to the familiar exact harmonic-polynomial kinetic value $D/4+p/2$. Unlike (5), the integrated expression (11) is not pointwise nonnegative; its value equals the nonnegative integral (5).

## Invariant shape

The same reduction allows the homogeneous shape function

$$
f(Y)=V_4(Y)/|Y|^2\quad(Y\ne0),\qquad f(0)=0,
\qquad \eta\geq0,
$$

with amplitude

$$
P(Y)\exp[-|Y|^2/2-\eta f(Y)].
\tag{13}
$$

Here $f$ is invariant, nonnegative, $C^1$, and has bounded weak Hessian. Its gradient satisfies

$$
\nabla f=\frac{\nabla V_4}{|Y|^2}-\frac{2V_4Y}{|Y|^4},\qquad
\nabla f(0)=0,\qquad Y\cdot\nabla f=2f.
\tag{14}
$$

The smooth invariant functions $f_\varepsilon=V_4/(|Y|^2+\varepsilon^2)$ have uniform bounds of orders $|Y|^2$, $|Y|$, and one on their values, gradients, and Hessians. Their derivatives through order two converge almost everywhere. Multiplying by $P$ preserves the Gaussian domination in the graph-norm argument from [the shape construction](yukawa-dressed-trial.md). Therefore (13) is in the same physical operator domain and carries the same exact type as (2).

Replace $w_s$ by $w_{s,\eta}=e^{-|Y|^2-2\eta f}\mathcal Z_s$, and let all averages in this section use $|P|^2w_{s,\eta}$. The completely regular local formula is now

$$
\mathsf T_P(s,\eta)=\frac1{2\mathcal N_{P,s,\eta}}
\int w_{s,\eta}\left[
|\nabla P-(Y+\eta\nabla f)P+\alpha P|^2
+|P|^2\sum_kg_k
\right]dY.
\tag{15}
$$

The two integration-by-parts identities become

$$
\begin{aligned}
\langle|Y|^2\rangle
&=\frac D2+p-2\eta\langle f\rangle-s\langle b_s\rangle,\\
\langle|g_P|^2\rangle
&=2p+2\eta\langle\nabla f\cdot u\rangle
-2\langle u\cdot a\rangle.
\end{aligned}
\tag{16}
$$

Both follow from globally defined vector fields involving $|P|^2$ or $\bar P\nabla P$, just as above. Their $C^1$ coefficients cause no origin boundary term; alternatively one may pass from the smooth approximation $f_\varepsilon$.

On expanding (15), the additional term $-2\eta\nabla f\cdot u$ cancels exactly with the $+2\eta\langle\nabla f\cdot u\rangle$ in the second identity (16). The result is

$$
\boxed{
\begin{aligned}
\mathsf T_P(s,\eta)
={}&\frac D4+\frac p2
+\frac s2\langle b_s\rangle
+\frac12\left\langle\sum_k\mathcal D_k\right\rangle
+\langle\operatorname{Im}g_P\cdot\operatorname{Im}\alpha\rangle\\
&+\eta\langle f\rangle
+\frac{\eta^2}{2}\langle|\nabla f|^2\rangle
-\eta\langle\nabla f\cdot\operatorname{Re}\alpha\rangle.
\end{aligned}}
\tag{17}
$$

There is no further surviving polynomial–shape cross term. The phase numerator is still the regular expression (12), with $w_{s,\eta}$ replacing $w_s$.

## Scale and evaluation

For $\omega>0$ the physical-coordinate family is

$$
\Psi_{\omega,s,\eta}(X)
=P(X)e^{-\omega|X|^2/2-\eta\omega f(X)}
e^{-s\sqrt\omega B(X)}s_N.
\tag{18}
$$

Under $Y=\sqrt\omega X$, the polynomial contributes the common scalar $\omega^{-p/2}$, which cancels from the energy quotient. With $\mathsf V_P=\langle V_4\rangle$ and $\mathsf b_P=\langle b_s\rangle$ in the shaped density, the exact scale law is

$$
\mathcal E_P(\omega,s,\eta)
=\omega\mathsf T_P(s,\eta)
+\omega^{-2}\mathsf V_P(s,\eta)
+\omega^{-1/2}\mathsf b_P(s,\eta).
\tag{19}
$$

Both $\mathsf T_P$ and $\mathsf V_P$ are strictly positive for the nonzero trials above. The global minimizing width is consequently

$$
\boxed{
\omega_*^{3/2}
=\frac{8\mathsf V_P}
{\sqrt{\mathsf b_P^2+32\mathsf T_P\mathsf V_P}-\mathsf b_P}.
}
\tag{20}
$$

For Gaussian importance integration, use weights $|P|^2e^{-2\eta f}\mathcal Z_s$. The phase contribution may be accumulated with $e^{-2\eta f}\mathcal Z_s\operatorname{Im}(\bar P\nabla P)\cdot\operatorname{Im}\alpha$ directly. This avoids division near polynomial zeros. The matrices in (3) do not depend on $\eta$ or on $P$; changing either requires only the scalar polynomial and shape data. Monte Carlo integration produces statistical estimates of the exact functional, not certified variational inequalities unless the integration error is controlled.

## Exact polynomial sampling

For the determinant family, the polynomial part of the sampling density can be included exactly. Let $Z\in\mathbb C^{m\times d}$ contain $m$ complex coordinate rows, with $m\leq d$, and let

$$
P_n(Z)=\det(ZZ^t)^n,\qquad n\in\mathbb Z_{\geq0}.
\tag{21}
$$

In the nine-dimensional BFSS setting one may use $m\leq\min(4,d)$. The degree is $p=2mn$. Fix a Gaussian rate $\beta>0$, and consider first the exactly normalized probability law proportional to $|P_n|^2e^{-\beta|Y|^2}dY$, without the shape or Yukawa weight.

Use the complex polar decomposition

$$
Z=A^{1/2}\mathcal U,\qquad A=ZZ^\dagger>0,
\qquad \mathcal U\mathcal U^\dagger=I_m.
\tag{22}
$$

Under the unweighted complex Gaussian, the positive matrix $A$ and the complex Stiefel frame $\mathcal U$ are independent. Polar coordinates give the matrix density $e^{-\beta\operatorname{tr}A}\det(A)^{d-m}dA$ and normalized invariant measure on $\mathcal U$. This is the complex Wishart law with $d$ columns and covariance $I_m/\beta$. Since transpose does not conjugate the positive square root,

$$
\det(ZZ^t)=\det(A)\det(\mathcal U\mathcal U^t),
\qquad
|P_n|^2=\det(A)^{2n}|\det(\mathcal U\mathcal U^t)|^{2n}.
\tag{23}
$$

The tilt therefore factorizes exactly:

$$
\boxed{
\begin{aligned}
A&\sim\text{complex Wishart}_m(d+2n,I_m/\beta),\\
\mathcal U&\sim
\frac{|\det(\mathcal U\mathcal U^t)|^{2n}}
{c_{m,d,n}}\,d\mu_{\mathrm{Stiefel}}(\mathcal U),
\end{aligned}}
\qquad A\text{ and }\mathcal U\text{ independent},
\tag{24}
$$

where $c_{m,d,n}$ is the Stiefel expectation of the displayed weight. Every singular value of $\mathcal U\mathcal U^t$ is at most one, because $\|\mathcal U\|_{\rm op}=\|\mathcal U^t\|_{\rm op}=1$. Thus $0\leq|\det(\mathcal U\mathcal U^t)|^{2n}\leq1$, giving the following exact rejection sampler.

1. Draw an $m\times(d+2n)$ matrix $G$ of independent circular complex Gaussians with $\mathbb E|G_{ja}|^2=1/\beta$, and set $A=GG^\dagger$.
2. Independently draw an $m\times d$ standard circular complex Gaussian matrix $W$, and set $\mathcal U=(WW^\dagger)^{-1/2}W$. This is Haar on the complex Stiefel manifold.
3. Accept this $\mathcal U$ with probability $|\det(\mathcal U\mathcal U^t)|^{2n}$, repeating step 2 if rejected.
4. Set $Z=A^{1/2}\mathcal U$. Its real and imaginary entries give the active coordinates. Draw every remaining real coordinate independently with variance $1/(2\beta)$.

The integer condition on $n$ makes $d+2n$ a literal Gaussian column count. The acceptance probability is positive: a neighborhood of a real orthonormal frame has nonzero determinant and positive Haar measure. The passive coordinates remain independent because the polynomial uses only $Z$. This sampler incorporates the polynomial exactly, so there is no residual importance weight $|P_n|^2$.

For the dressed shape trial at the dimensionless unit Gaussian rate, the remaining importance weight is

$$
\boxed{
\exp[(\beta-1)|Y|^2-2\eta f(Y)]\mathcal Z_s(Y).
}
\tag{25}
$$

For $\beta=1$, it is simply $e^{-2\eta f}\mathcal Z_s$. This removes the polynomial contribution to importance-weight variation; it does not remove the variation caused by the dressing or shape. The expectation identities (11) and (17) still refer to the final target density.

For completeness the polynomial normalization follows from the same factorization. With $(a)_k=a(a+1)\cdots(a+k-1)$,

$$
\mathbb E_{\beta,\mathrm{Gaussian}}|P_n|^2
=\beta^{-2mn}c_{m,d,n}
\prod_{j=1}^m(d-j+1)_{2n}.
\tag{26}
$$

Indeed, multiplying the Wishart density by $\det(A)^{2n}$ changes its determinant exponent from $d-m$ to $d+2n-m$; the ratio of its gamma-integral normalizations is the product in (26). No Fock-space computation enters this sampling construction.

## SU(2) specialization

For the proposed internal trial, $d=3$ and $D=27$. Form the complex $2\times3$ matrix

$$
Z_{qa}=y_{2q-1}^a+iy_{2q}^a,\qquad q=1,2,
\qquad G=ZZ^t,\qquad \delta=\det G,
\qquad P=\delta^2.
\tag{27}
$$

This is gauge invariant under the real adjoint color rotations, holomorphic, homogeneous of degree $p=8$, and harmonic in the real coordinates. Its highest weight is $(4,4,0,0)$. Multiplication by the physical seed of highest weight $(3,3,3,0)$ and by the invariant dressing therefore gives the exact total type

$$
\boxed{\mu=(7,7,3,0).}
\tag{28}
$$

The relevant matrices have sizes $48\times48$ and $24\times24$, although the fermion space has dimension $2^{24}$. The first term in the reduced kinetic formula is

$$
\frac D4+\frac p2=\frac{43}{4}.
\tag{29}
$$

Polynomial derivatives can be evaluated without a matrix inverse. Set $H=\operatorname{adj}(G)$; since $G$ is symmetric,

$$
\frac{\partial P}{\partial Z_{qa}}=4\delta(HZ)_{qa},\qquad
\frac{\partial P}{\partial y_{2q-1}^a}=4\delta(HZ)_{qa},\qquad
\frac{\partial P}{\partial y_{2q}^a}=4i\delta(HZ)_{qa}.
\tag{30}
$$

All derivatives in the other spatial directions vanish. These are polynomial identities valid also when $G$ is singular. Away from $\delta=0$, one may equivalently use $\partial_{Z_{qa}}\log P=4(G^{-1}Z)_{qa}$, but (30) gives the globally regular numerator needed in (12). No conjugation belongs in $ZZ^t$, its adjugate, or these holomorphic derivative formulas.

Here the exact sampler uses $m=2$, $d=3$, $n=2$, so $A$ is a $2\times2$ complex Wishart matrix with seven columns. Its Stiefel rejection acceptance probability is exactly $1/3$. To see this, complete $\mathcal U$ to a Haar unitary $V\in U(3)$ and let $v$ be its last row. The symmetric unitary matrix $VV^t$ has upper principal block $\mathcal U\mathcal U^t$. Its cofactor identity gives

$$
|\det(\mathcal U\mathcal U^t)|
=|(VV^t)_{33}|=\left|\sum_{j=1}^3v_j^2\right|.
$$

For a uniformly distributed complex unit vector $v\in\mathbb C^d$, write $g=Rv$ with independent standard circular complex Gaussian entries. Independence of radius and direction, together with $\mathbb E|g_j|^{2k}=k!$, gives

$$
\mathbb E\left|\sum_jg_j^2\right|^4=8d(d+2),
\qquad \mathbb E R^8=d(d+1)(d+2)(d+3).
$$

Consequently $\mathbb E|\sum_jv_j^2|^4=8/[(d+1)(d+3)]=1/3$ at $d=3$, as claimed. Equation (26) also gives $\mathbb E_{\beta,\mathrm{Gaussian}}|P|^2=14400\,\beta^{-8}$ for this polynomial.

This construction gives a concrete exact-type SU(2) variational family for internal-channel comparisons. Channel admission and a rigorous comparison with a higher-rank trial are separate steps; neither is supplied by the kinetic reduction itself.
