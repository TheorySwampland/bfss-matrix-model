# Fixed-type shape operator at a collinear contact

Date: 2026-10-14. Status: exact Jacobi metric and rotation reduction of the finite-band Born–Oppenheimer kinetic form, with its leading singular angular operator and inherited radial domain. The unit [ENTRY](../ENTRY.md) was read in full. This supplies geometric operator data for a projected crossing calculation; it does not prove a projected propagation estimate or an exact BFSS eigenvalue statement.

## Result

For two orthonormal Jacobi vectors, use a body representative

\[
q=R e_1,\qquad y=C e_1+B e_2,
\qquad R>0,\quad B>0.
\]

The rotation quotient has three shape coordinates $(R,C,B)$, with metric

\[
\boxed{
ds_{\rm sh}^2=dR^2+dC^2+dB^2
-\frac{(C\,dB-B\,dC)^2}{I},
\qquad I=R^2+C^2+B^2.
}
\]

Its physical reduced measure, including orbit volume, is a constant multiple of

\[
\boxed{R^8B^7\,dR\,dC\,dB.}
\]

For fixed ordinary Spin(9) type $V_\lambda$, the body coefficient space is $\operatorname{Hom}_{\mathrm{Spin}(7)}(V_\lambda,\mathcal F)$, with the actual retained fast and Clifford fiber $\mathcal F$. It is not generally the scalar space $V_\lambda^{\mathrm{Spin}(7)}$.

At a collinear contact the stabilizer enlarges to Spin(8). On the contact fiber define the diagonal action on $\mathcal F_0\otimes V_\lambda^*$ by

\[
T_A F=S_A^{\rm fast}F-FJ_A^\lambda,
\qquad A\in\mathfrak{spin}(8).
\]

The leading singular angular term is the Casimir of this action. With unit normal radius $\rho=B/\sqrt{1+C^2/R^2}$, its radial kinetic operator is

\[
\boxed{
-\frac{h^2}{2}\left[
\partial_\rho^2+\frac7\rho\partial_\rho
-\frac{C_8(T)}{\rho^2}
\right].
}
\]

The Spin(7)-fixed part decomposes into spherical Spin(8) channels with $C_8(T)=l(l+6)$, $l\in\mathbb Z_{\ge0}$. In a channel of degree $l$, smooth physical sections have radial coefficient $\rho^l g(\rho^2)$. After the radial density unitary, the inverse-square coefficient is

\[
(l+3)^2-\frac14.
\]

The other local radial solution is not square integrable. Thus the Cartesian physical realization determines the endpoint; there is no free radial boundary parameter at this regular collinear configuration. Full Spin(9) reduction and mere Spin(8) invariance are different operations, and total Spin(8) invariance does not require orbital degree $l=0$.

## Metric and volume

Complete $e_1,e_2$ to an orthonormal moving frame. Write

\[
de_1=\theta e_2+\sum_{a=3}^9\alpha_a e_a,
\qquad
de_2=-\theta e_1+\sum_{a=3}^9\beta_a e_a.
\]

The exact Euclidean Jacobi metric is

\[
\begin{aligned}
|dq|^2+|dy|^2
={}&dR^2+(dC-B\theta)^2+(dB+C\theta)^2+R^2\theta^2\\
&+\sum_{a=3}^9\bigl[R^2\alpha_a^2+(C\alpha_a+B\beta_a)^2\bigr].
\end{aligned}
\]

Completing the square in $\theta$ gives the displayed shape metric and the mechanical connection

\[
\mathfrak a=\frac{C\,dB-B\,dC}{I},
\qquad
I(\theta+\mathfrak a)^2.
\]

Its horizontal lift has $\theta=-\mathfrak a$, agreeing with zero-angular-momentum orientation reconstruction. The inverse shape metric is

\[
(g^{ij})=
\begin{pmatrix}
1&0&0\\
0&1+B^2/R^2&-CB/R^2\\
0&-CB/R^2&1+C^2/R^2
\end{pmatrix}.
\]

The shape metric determinant is $R^2/I$. Each $(\alpha_a,\beta_a)$ block has determinant $R^2B^2$, and the remaining orbit direction has coefficient $I$. Consequently the orbit-volume factor is $\sqrt I(RB)^7$ and the shape-volume factor is $R/\sqrt I$, producing $R^8B^7$.

The same Jacobian follows directly: polar coordinates for $q\in\mathbb R^9$ give $R^8dR\,d\sigma(e_1)$; resolving $y$ into its parallel coordinate $C$ and its eight-dimensional normal vector gives $dC\,B^7dB\,d\sigma(e_2|e_1)$. At $B=0$ the collapsed sphere is $S^7$, not $S^8$.

For a rotation-invariant scalar function with trivial fiber, the exact reduced Laplacian is therefore

\[
\boxed{
\Delta_{\rm sh}f
=\frac1{R^8B^7}\partial_i\bigl(R^8B^7g^{ij}\partial_jf\bigr).
}
\]

This formula fixes the differential ordering without an additional quantization convention. The quotient metric volume alone would give the wrong first-order radial coefficient.

## Full type and body coefficient

Let $G=\mathrm{Spin}(9)$, $K=\mathrm{Spin}(7)$ fixing $e_1,e_2$, and $G_0=\mathrm{Spin}(8)$ fixing $e_1$. The generic orbit is $G/K$ and the collinear orbit is $G/G_0$. Keep the entire residual-torus-neutral finite-occupation fiber, including all retained bosonic, fermionic, and Cartan Clifford factors, as in [regular band subprincipal form](regular-band-subprincipal.md).

For the ordinary $G$-type $V_\lambda$, evaluation of an intertwiner at a body point gives

\[
F(R,C,B):V_\lambda\longrightarrow\mathcal F_{R,C,B},
\qquad
F D_\lambda(k)=U_{\rm fast}(k)F\quad(k\in K).
\]

Conversely this covariance is precisely what permits lifting a body coefficient to the orbit. The fiber norm is the Hilbert–Schmidt norm, up to a constant depending on the representation normalization. Thus the shape multiplicity space is

\[
\mathcal M_\lambda(R,C,B)
=\operatorname{Hom}_K(V_\lambda,\mathcal F_{R,C,B}).
\]

This formula retains nontrivial stabilizer representations. A special packet with trivial $K$ action may have narrower angular support, as proved for the prepared seed in [full angular projected packet](full-angular-projected-packet.md), but that does not imply the same restriction for arbitrary decorated states or for all fixed ordinary labels.

At collinearity use a smooth $G_0$-equivariant identification of the nearby fast fibers with $\mathcal F_0=\mathcal F_{R,C,0}$, for example radial parallel transport in a smooth invariant connection. The infinitesimal $G_0$ action on $\operatorname{Hom}(V_\lambda,\mathcal F_0)$ is

\[
T_A=S_A^{\rm fast}\otimes I-I\otimes(J_A^\lambda)^t.
\]

It includes fast orbital and Clifford generators. Generators are normalized by unit-angle coordinate-plane rotations, so the eight-dimensional vector has Casimir seven. Omitting the fast term would replace the physical angular operator by a different one. Expanded on the tensor product, its Casimir contains the spin-coupling term

\[
C_8(T)=C_8(S^{\rm fast})+C_8(J^\lambda)
-2\sum_A S_A^{\rm fast}\otimes(J_A^\lambda)^t.
\]

The right representation is restricted from Spin(9) to Spin(8); this expression is not a scalar multiple of the full Spin(9) Casimir. On $K$-equivariant coefficients the generators in $\mathfrak k$ act by zero under this diagonal action.

## Angular kinetic form

There is an exact reduction of the retained covariant kinetic form, before any freezing of longitudinal shape variables. It is useful to state it as a quadratic form so all connection and divergence terms are retained.

Let $\mathscr V_{ij}$ denote the angular covariant derivative along the body-frame rotation in the $(i,j)$ plane, on the fixed-type multiplicity space, and write $\mathscr L_{ij}=-i\mathscr V_{ij}$. These finite matrix operators contain the prescribed ordinary representation and the actual fast-band connection. Away from the stabilizer they need not separately furnish a constant Spin(9) representation on the body fiber. Their collinear stabilizer limits agree, up to the common sign convention for angular differentiation, with $T_{ij}$ above.

Let $\mathscr D_i$ be the horizontal shape covariant derivative: it contains the band connection and subtracts $\mathfrak a_i\mathscr V_{12}$ from the coordinate derivative. With $d\mu=R^8B^7dR\,dC\,dB$, the exact reduced Born–Oppenheimer kinetic form is

\[
\begin{aligned}
\mathfrak t_{\lambda,h}[F]
=\frac{h^2}{2}\int d\mu\;\bigg[&
g^{ij}\langle\mathscr D_iF,\mathscr D_jF\rangle
+\frac1I\|\mathscr L_{12}F\|^2\\
&+\sum_{a=3}^9\left(
\frac1{R^2}\left\|\mathscr L_{1a}F-\frac CB\mathscr L_{2a}F\right\|^2
+\frac1{B^2}\|\mathscr L_{2a}F\|^2
\right)\bigg].
\end{aligned}
\]

The two terms for each $a$ are the inverse of the $(\alpha_a,\beta_a)$ inertia matrix. The formula retains the $B^{-1}$ angular cross terms as well as the leading $B^{-2}$ term; these should not be discarded when constructing the full reduced operator. It reduces to the preceding scalar divergence formula if the fiber and ordinary type are both trivial.

The fast-energy multiplier $H_f(R,C,B)$ and the complete retained subprincipal form are reduced by the same equivariant unitary. The already established expansion of the actual compressed form is $q_{{\rm BO},h}+hk_h+O_M(h^2)$ on its stated semiclassical graph. The formula here exactly reduces $q_{{\rm BO},h}$; it is not a claim that the microscopic BFSS Hamiltonian has no further terms. Smooth Cartesian Born–Huang and coefficient corrections must also be transported when a sharper crossing estimate requires them.

## Normal singularity and Clifford channel

Freeze a regular longitudinal contact $(R,C)$ and put

\[
\chi_J=1+\frac{C^2}{R^2},\qquad \rho=\frac B{\sqrt{\chi_J}}.
\]

The inverse normal metric is $g^{BB}=\chi_J$. The angular form has leading coefficient $\chi_J/B^2$ multiplying $\sum_{a=3}^9T_{2a}^2$. Since the $\mathfrak{spin}(7)$ generators annihilate body coefficients, this sum is exactly the diagonal Spin(8) Casimir $C_8(T)$. Its singular normal part is the operator displayed in the result, in measure $\rho^7d\rho$.

More explicitly, the body space has the finite decomposition

\[
\begin{aligned}
(\mathcal F_0\otimes\operatorname{Res}_{G_0}V_\lambda^*)^K
\simeq\bigoplus_{l\ge0}
\operatorname{Hom}_{G_0}\left(
\mathcal H_l,\mathcal F_0\otimes\operatorname{Res}_{G_0}V_\lambda^*
\right),
\end{aligned}
\]

where $\mathcal H_l$ is the space of degree-$l$ spherical harmonics on $S^7$. Each such irreducible has one $K$-fixed line; nonspherical irreducibles have none. Finiteness follows from fixed occupation and fixed $\lambda$. The eigenvalue $l(l+6)$ can also be obtained directly by applying the eight-dimensional Laplacian to the homogeneous harmonic polynomial $\rho^lY_l(n)$.

The relevant degree is an orbital harmonic degree in the compensated fast/ordinary tensor product. For a full ordinary singlet, a fast Spin(8) vector gives $l=1$, not $l=0$: the section $f(n)\propto n$ is invariant under simultaneous rotation of its argument and vector value, yet its angular Laplacian is $-7f$. This is the channel of a bend-vector coefficient such as $J_n$ in [angular projected crossing packet](angular-projected-crossing-packet.md). Scalar stabilizer projection does not erase this centrifugal term.

For comparison with the physical middle-center bend $z$ and short spacings $a,b>0$, let $s=a+b$. The Jacobi data give

\[
R=\frac{s}{\sqrt2},\qquad C^2=\frac{(a-b)^2}{6},
\qquad |z|=\sqrt{\frac32}B.
\]

Consequently

\[
\rho=\frac{|z|}{\sqrt\chi},
\qquad
\chi=\frac32\chi_J
=1+\frac{a^2+b^2}{(a+b)^2}.
\]

This agrees with the unit normal coordinate used for the transverse crossing calculation. The triangle–pair principal detuning becomes

\[
W_\triangle-W_P
=\frac\chi2\left(\frac1a+\frac1b\right)\rho^2+O(\rho^4)
\]

along the fixed-endpoint shape slice. The known linear bend vertex becomes $h\sqrt\chi\,\rho$ times its unit-direction matrix. These substitutions fix the mass and Jacobian normalization of the local radial problem; they do not replace the complete decorated resonant cluster by two scalar channels.

## Inherited endpoint

In the degree-$l$ channel the leading radial differential expression is

\[
-\frac{h^2}{2}\left(
\partial_\rho^2+\frac7\rho\partial_\rho
-\frac{l(l+6)}{\rho^2}
\right).
\]

Smooth Cartesian equivariant sections select

\[
f_l(\rho)=\rho^l g_l(\rho^2),
\]

with smooth multiplicity-valued $g_l$. This follows by decomposing the Taylor series in the eight normal Cartesian variables into harmonic polynomials and powers of $|z|^2$. The regularity condition continues to make sense for the operator/form closure inherited from the physical Cartesian realization.

Under the radial density unitary $u_l=\rho^{7/2}f_l$, up to the constant sphere-volume normalization, the operator becomes

\[
\boxed{
\frac{h^2}{2}\left[-\partial_\rho^2
+\frac{(l+3)^2-1/4}{\rho^2}\right].
}
\]

The two indicial powers of $f_l$ are $\rho^l$ and $\rho^{-l-6}$, or $\rho^{l+7/2}$ and $\rho^{-l-5/2}$ after the unitary. The second is never locally square integrable. All channels are therefore in the limit-point case at zero; the Cartesian/Friedrichs realization introduces no additional endpoint parameter. For $l=0$ the original radial coefficient can approach a nonzero limit, whereas for $l=1$ it vanishes linearly. Imposing the same vanishing order on all components would be incorrect.

In particular the collinear trace lies in

\[
\operatorname{Hom}_{\mathrm{Spin}(8)}
\left(\operatorname{Res}_{\mathrm{Spin}(8)}V_\lambda,\mathcal F_0\right).
\]

If this space vanishes, every smooth component in that type vanishes at the collinear stratum, with positive harmonic order. This is a representation-dependent condition, not a universal restriction to scalar stabilizer data.

The endpoint is a regular point of the unreduced three-center configuration space as long as all pair separations remain nonzero. The singular coefficients arise because the rotation orbit shrinks. A signed planar bend crossing is represented in the quotient by approaching and leaving $\rho=0$, with harmonic covariance and Cartesian regularity fixing the continuation.

## Crossing scope

The inverse-square term is of order $h$ on transverse packet scale $\rho\sim\sqrt h$, the same order as the retained internal matrix generator. At the smaller scale $\rho\sim h$ it can be of principal size. Thus fixed ordinary angular type cannot be implemented by retaining the Cartesian packet unchanged and dropping angular terms afterward.

A direction-independent Spin(8)-equivariant internal matrix preserves the degree-$l$ decomposition, while a linear bend vertex carries vector covariance and couples the spherical degrees allowed by the corresponding Clebsch maps. The complete Berry and shape connection terms must be kept as specified by the covariant form; the Bessel expression alone is its singular normal part, not the whole fixed-type Hamiltonian.

The geometric [zero-angular constraint](zero-angular-crossing-geometry.md) restricts principal rays to a plane. The present operator still has quantum transverse angular channels and their Clifford compensation. Full Spin(9) projection, local Spin(8) invariance, and a scalar radial model therefore remain distinct. Establishing normalized propagation for the resulting finite radial matrix system is the remaining analytic task; no transition probability or positive point-spectrum conclusion is inferred here.
