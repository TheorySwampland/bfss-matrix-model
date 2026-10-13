# Common kinetic highest weight and interacting variance

The thirty-seventh-batch [high-color construction](core-high-color-family.md) extends the scalar mean to every homogeneous holomorphic gauge-invariant polynomial of degree $\ell$. Color-harmonic invariants give exact auxiliary Casimir $\ell(\ell+d-2)$ and exponentially many common kinetic directions at some order-$d$ degrees. The pointwise variance bound below still gives their complete potential variance at least $3\mu/2$ and large natural-annulus energy; no low-state family follows.

## Result

The thirty-fifth-batch [color observation](core-color-observation.md) strengthens the restricted energy conclusion: this family and the common negative family lie in the combined color-invariant sector, whose component in the actual global low spectral range inside a fixed natural-radius ball has norm $O(N^{-1})$. The proof keeps its coupling to the rest of the physical space. Its squared observation is $O(N^{-2})$; it is not a global spectral exclusion or a count of the remaining angular sector.

The thirty-fourth-batch [angular-mean extension](core-angular-mean.md#common-negative-construction) constructs a nonzero common negative branch of the same Spin(9) type by applying all sixteen free derivatives to a scalar Kelvin transform. It has degree $2k+16$, the same order-$N^{14}$ dimension and a scalar-potential quotient at most $4N/[9(d-1)]$. Its exact potential coefficient and full interacting variance have not been evaluated. Its natural-annulus centrifugal energy is still large.

The common positive angular branch of all sixteen free BFSS charges contains an explicit physical Spin(9) representation whose dimension is of order $N^{14}$ in the natural angular regime. Its scalar-potential compression is of order $N^{-1}$. Nevertheless its interacting sixteen-charge variance is strictly of order $N^{-1}$ before multiplication by $r^4$, and its actual restricted radial Hamiltonian has energy of order $N^{7/3}$. Thus even a large exact common kernel of the kinetic variance does not identify low BFSS states.

Put $d=N^2-1$, $D=9d$, $a=(D-1)/2$, and let $k\ge0$ be an integer. There is a gauge-invariant, even-fermion angular space $\mathcal U_k$ with

$$
\begin{gathered}
\ell|_{\mathcal U_k}=2k,\qquad
A_\alpha|_{\mathcal U_k}=(a+2k)I,\quad \alpha=1,\ldots,16,\\
\mathcal U_k\simeq V_{L e_1}^{\operatorname{Spin}(9)},\qquad
L=2(k+d),\\
\boxed{\displaystyle
\dim\mathcal U_k=\frac{(2L+7)(L+6)!}{7!\,L!}.}
\end{gathered}
\tag{1}
$$

For the full angular mean $\overline B=16^{-1}\sum_\alpha B_\alpha$, write $S_B=2v-\overline B^2$ and $q=9d+4k$. Orthogonal compression to $\mathcal U_k$ gives

$$
\begin{aligned}
P_{\mathcal U_k}vP_{\mathcal U_k}
&=\mu_{k,N}P_{\mathcal U_k},
&\mu_{k,N}&=\frac{N(36d+30k)}{q(q+2)},\\
P_{\mathcal U_k}\overline B^2P_{\mathcal U_k}
&=\beta_{k,N}P_{\mathcal U_k},
&\beta_{k,N}&=
\frac{N(d+2k)(71d+2k+65)}{2q(q+2)(q+4)},\\
P_{\mathcal U_k}S_BP_{\mathcal U_k}
&=\nu_{k,N}P_{\mathcal U_k},
&\nu_{k,N}&=
\frac{N(1225d^2+1512dk+476k^2+511d+350k)}
{2q(q+2)(q+4)}.
\end{aligned}
\tag{2}
$$

In particular $\nu_{k,N}=2\mu_{k,N}-\beta_{k,N}>0$. For $k/d\to\eta\ge0$,

$$
\nu_{k,N}=\frac Nd
\left[
\frac{1225+1512\eta+476\eta^2}{2(9+4\eta)^3}+o(1)
\right].
\tag{3}
$$

These are direct thirty-third-batch derivations, pending independent review. They concern an actual physical angular family, unlike a pointwise full-fiber kernel. They do not assert that the common low-potential spectral projection constructed in [Common radial transport](core-joint-radial-transport.md) preserves $\mathcal U_k$.

## Common physical vacuum

Let $\gamma^i$ be the real symmetric sixteen-dimensional spatial gamma matrices, and use the canonical fermions $\theta_\alpha^b$ with anticommutator $\delta_{\alpha\beta}\delta_{bc}$. Define

$$
\gamma^+=\gamma^1+i\gamma^2,\qquad
\mathcal L=\operatorname{im}\gamma^+
=\ker\gamma^+,\qquad
J_0=I_d\otimes\gamma^{12}.
\tag{4}
$$

The complex space $\mathcal L$ is eight dimensional and isotropic for the complex bilinear spinor inner product: $(\gamma^+)^2=0$ and $(\gamma^+)^{\mathsf T}=\gamma^+$. It is the $+i$ eigenspace of $\gamma^{12}$. Therefore $\mathbb C^d\otimes\mathcal L$ defines a complete annihilation polarization of the canonical Clifford module. Let $\Omega$ be its normalized Fock vacuum:

$$
\theta^b(w)\Omega=0
\quad\hbox{for every }w\in\mathcal L,\quad b=1,\ldots,d.
\tag{5}
$$

The color adjoint action preserves this polarization. Its induced generator on the Fock space is an exterior action with zero vacuum constant, because the adjoint generator is traceless. Hence $\Omega$ is a gauge singlet. Give the vacuum even fermion parity; the spatial Spin(9) action preserves this parity.

For

$$
z_b=x_1^b+i x_2^b,\qquad
p_k(x)=\left(\sum_bz_b^2\right)^k
=\left[\operatorname{Tr}(X_1+iX_2)^2\right]^k,
\tag{6}
$$

the polynomial is gauge invariant, harmonic, and homogeneous of ordinary degree $2k$. The free charge derivative with any real label $\xi$ annihilates $p_k\Omega$:

$$
\begin{aligned}
\sum_{i,b}\sqrt2\,\theta^b(\gamma^i\xi)
\partial_{x_i^b}(p_k\Omega)
&=2\sqrt2\,k\left(\sum_bz_b^2\right)^{k-1}
\sum_bz_b\,\theta^b(\gamma^+\xi)\Omega\\
&=0.
\end{aligned}
\tag{7}
$$

This uses the same vacuum for every label. Restriction to the unit sphere and the [actual polar convention](core-angular-transfer.md#chiral-angular-pencil) give $A_\xi(p_k\Omega)=(a+2k)p_k\Omega$ for every real unit $\xi$. Simultaneous spatial rotation takes the full family of free charge equations into itself. The Spin(9) cyclic span of this vector therefore retains this common angular eigenvalue.

## Highest weight and multiplicity

Use the spatial angular momentum convention in which $x_1+i x_2$ has first Cartan weight $+1$. The fermion generator is

$$
J^{\rm F}_{12}=-\frac i4
\sum_{b,\alpha,\beta}
\theta_\alpha^b(\gamma^{12})_{\alpha\beta}\theta_\beta^b.
\tag{8}
$$

Each of the eight polarized modes per color contributes $1/4$ on its vacuum. Thus $J^{\rm F}_{12}\Omega=2d\,\Omega$. Rotations among coordinates $3,\ldots,9$ preserve the polarization, and their action on its determinant line is trivial: their infinitesimal trace is zero. Hence $\Omega$ is a Spin(7) singlet and has the other three Cartan weights zero.

The raising generators containing the first Cartan direction have fermion bilinear coefficient $(\gamma^1+i\gamma^2)\gamma^j$, $j\ge3$. This coefficient kills $\mathcal L$ and has image in $\mathcal L$, so its quadratic Clifford action is a sum of products of annihilators and kills $\Omega$. The corresponding bosonic raising field kills $p_k$, since

$$
\left[
(x_1+i x_2)\cdot\partial_{x_j}
-x_j\cdot(\partial_{x_1}+i\partial_{x_2})
\right]p_k=0.
\tag{9}
$$

Consequently $p_k\Omega$ is a highest-weight vector of weight $2(k+d)e_1$. It lies in the finite-dimensional degree-$2k$ angular harmonic space tensored with the finite Clifford module. Complete reducibility implies that its cyclic span is one irreducible copy of that highest-weight representation, even if the ambient representation has multiplicity. The representation with highest weight $Le_1$ is the harmonic symmetric tensor representation of degree $L$ on $\mathbb R^9$. Its dimension is

$$
\binom{L+8}{8}-\binom{L+6}{8}
=\frac{(2L+7)(L+6)!}{7!\,L!},
\tag{10}
$$

proving (1). In particular $k\asymp d$ gives $\dim\mathcal U_k\asymp d^7\asymp N^{14}$. All vectors have the same ordinary degree; the larger total Spin(9) label also includes the fermion contribution.

Both $v$ and $\overline B^2$ commute with simultaneous Spin(9). Their compressions to the invariant irreducible space $\mathcal U_k$ are scalar by Schur's lemma, regardless of their couplings out of this space. It is therefore enough to compute their Rayleigh quotients on $p_k\Omega$.

There is a corresponding scalar-potential counting consequence even after all sixteen positive free branches are imposed. Let $\mathcal C_k$ be the physical degree-$2k$ space on which every $A_\alpha$ equals $a+2k$, and let $E_k$ project onto it. Since $\mathcal U_k\subset\mathcal C_k$, min--max gives

$$
\operatorname{rank}\mathbf1_{[0,\mu_{k,N}]}
\left(E_kvE_k\big|_{\mathcal C_k}\right)
\ge\frac{(2L+7)(L+6)!}{7!\,L!}.
\tag{10a}
$$

For $k/d\to\eta$, this applies at any fixed threshold $CN/d$ with $C>(36+30\eta)/(9+4\eta)^2$, for all sufficiently large rank. It does not apply to arbitrarily small $C$ and is not a Hamiltonian low-level count.

## Vacuum Clifford reduction

Use the real Lie bracket $[X,Y]_{\mathfrak g}=-i(XY-YX)$ and the actual angular frames

$$
(E\xi)^c=\sum_i n_i^c\gamma^i\xi,\qquad
(b\xi)^c=-\sum_{i<j}[n_i,n_j]_{\mathfrak g}^c
\gamma^{ij}\xi.
\tag{11}
$$

Here $n$ is a unit angular configuration. The identities proved in [Full potential variance](core-potential-variance.md#actual-frame) are $E^{\mathsf T}E=I$, $b^{\mathsf T}b=2vI$, and $E^{\mathsf T}b$ skew. Set

$$
\mathscr A=Eb^{\mathsf T}-bE^{\mathsf T},\qquad
\mathcal J_{\rm Cl}(\mathscr A)
=-\frac i2\theta^{\mathsf T}\mathscr A\theta,\qquad
\overline B=\frac18\mathcal J_{\rm Cl}(\mathscr A).
\tag{12}
$$

The vacuum covariance is $(I+iJ_0)/2$ up to the harmless common sign convention for $J_0$. For a real skew matrix $\mathscr A$, Wick contraction gives

$$
\begin{gathered}
\langle\Omega,\mathcal J_{\rm Cl}(\mathscr A)\Omega\rangle
=-\frac14\operatorname{Tr}(\mathscr A J_0),\\
\operatorname{Var}_\Omega\mathcal J_{\rm Cl}(\mathscr A)
=\frac14\|\mathscr A_{\rm anti}\|_{\rm HS}^2,\qquad
\mathscr A_{\rm anti}=\frac12(\mathscr A+J_0\mathscr A J_0).
\end{gathered}
\tag{13}
$$

The sign of the first equality can change with the covariance convention; below its value is zero. The matrix $\mathscr A$ has only spin Clifford grades one and three, so $\operatorname{Tr}(\mathscr A J_0)=0$. Thus

$$
\langle\Omega,\overline B^2\Omega\rangle
=\frac1{256}\|\mathscr A_{\rm anti}\|_{\rm HS}^2.
\tag{14}
$$

There is already a useful pointwise lower bound. The frame identities give

$$
\|\mathscr A\|_{\rm HS}^2
=64v+2\|E^{\mathsf T}b\|_{\rm HS}^2
\le128v,
\qquad
\boxed{\langle\Omega,S_B\Omega\rangle\ge\frac32v.}
\tag{15}
$$

This explains why the fixed common kinetic vacuum does not lie in the potential-variance kernel wherever $v>0$.

For the exact average define $u\wedge w=uw^{\mathsf T}-wu^{\mathsf T}$ and $u\odot w=uw^{\mathsf T}+wu^{\mathsf T}$. Direct expansion of (12) gives

$$
\begin{aligned}
\mathscr A&=\sum_r C_r\otimes\gamma^r
+\sum_{i<j<l}D_{ijl}\otimes\gamma^{ijl},\\
C_r&=\sum_j n_j\wedge[n_j,n_r]_{\mathfrak g},\\
D_{ijl}&=n_i\odot[n_j,n_l]_{\mathfrak g}
-n_j\odot[n_i,n_l]_{\mathfrak g}
+n_l\odot[n_i,n_j]_{\mathfrak g}.
\end{aligned}
\tag{16}
$$

The terms anticommuting with $J_0$ are exactly $C_1,C_2$ and $D_{rjl}$ with $r=1,2$ and $3\le j<l\le9$. Orthogonality of the Clifford matrices, each with squared trace norm sixteen, yields

$$
\langle\Omega,\overline B^2\Omega\rangle
=\frac1{16}\left[
\|C_1\|_{\rm HS}^2+\|C_2\|_{\rm HS}^2
+\sum_{\substack{r=1,2\\3\le j<l\le9}}\|D_{rjl}\|_{\rm HS}^2
\right].
\tag{17}
$$

## Weighted Gaussian evaluation

Let $\mathbb E_k$ denote normalized Gaussian expectation with density proportional to $e^{-|X|^2}|p_k(X)|^2$ on $\mathbb R^{9d}$. Put $x=X_1$, $y=X_2$, and $t=|x|^2+|y|^2$. The other seven vectors are independent real Gaussians with covariance $I/2$. The [preceding polynomial calculation](core-potential-multiplicity.md#exact-spherical-moment) gives normalization $4^k k!(d/2)_k$, and common-color invariance gives

$$
\begin{gathered}
\mathbb E_k t=d+2k,\qquad
\mathbb E_k\|[x,y]_{\mathfrak g}\|^2=\frac N2(d+2k),\\
\mathbb E_k\big[t\|[x,y]_{\mathfrak g}\|^2\big]
=\frac N2(d+2k)(d+2k+2).
\end{gathered}
\tag{18}
$$

For completeness the second formula follows by averaging the squared commutator over common color rotations: its mean is $2N(|x|^2|y|^2-(x\cdot y)^2)/(d-1)$. The weighted Gaussian Gram minor has expectation $(d-1)(d+2k)/4$. Multiplication by $t$ supplies the factor $d+2k+2$, since this minor has degree four in the $2d$ coordinates and their weighted radial square is gamma distributed with shape $d+2k$.

For an independent vector $z$ of covariance $I/2$, define $K(x)_{ab}=f_{abe}x_e$. Using $\sum_{a,b}f_{abe}f_{abf}=2N\delta_{ef}$ gives

$$
\begin{gathered}
\mathbb E_z[z\wedge[z,x]_{\mathfrak g}]=-K(x),\qquad
\|K(x)\|_{\rm HS}^2=2N|x|^2,\\
\mathbb E_z\|z\wedge[z,x]_{\mathfrak g}\|_{\rm HS}^2
=N(d+2)|x|^2,\\
\langle y\wedge[y,x]_{\mathfrak g},K(x)\rangle_{\rm HS}
=-2\|[y,x]_{\mathfrak g}\|^2.
\end{gathered}
\tag{19}
$$

Expand $C_1,C_2$ into the $x,y$ term and seven independent terms. The cross terms between distinct independent vectors have their conditional mean given by the first identity in (19). This gives

$$
\begin{aligned}
\mathbb E[\|C_1\|^2+\|C_2\|^2\mid x,y]
&=2t\|[x,y]_{\mathfrak g}\|^2
+56\|[x,y]_{\mathfrak g}\|^2+7N(d+14)t,\\
\mathbb E_k(\|C_1\|^2+\|C_2\|^2)
&=N(d+2k)(8d+2k+128).
\end{aligned}
\tag{20}
$$

To evaluate the $D$ terms, average the fixed color three-form $f$ under common $O(d)$ rotations. Its covariance is

$$
\mathbb E_{\rm color}[f_{abc}f_{def}]
=\frac{2N}{(d-1)(d-2)}
\det\!\begin{pmatrix}
\delta_{ad}&\delta_{ae}&\delta_{af}\\
\delta_{bd}&\delta_{be}&\delta_{bf}\\
\delta_{cd}&\delta_{ce}&\delta_{cf}
\end{pmatrix}.
\tag{21}
$$

This follows from orthogonal invariance on the third exterior power and $\sum f_{abc}^2=2Nd$. Symmetric-dyad contraction in (16) then gives, for the three-vector spatial Gram matrix $G_{ijl}$,

$$
\mathbb E_{\rm color}\|D_{ijl}\|_{\rm HS}^2
=\frac{12N}{d-2}\det G_{ijl}.
\tag{22}
$$

Each of the forty-two terms in (17) contains one of $x,y$ and two independent Gaussian vectors. Their conditional Gram determinant has mean $|x|^2(d-1)(d-2)/4$, or its $y$ analogue. Since $\mathbb E_k|x|^2=\mathbb E_k|y|^2=(d+2k)/2$,

$$
\mathbb E_k\sum_{\substack{r=1,2\\3\le j<l\le9}}
\|D_{rjl}\|_{\rm HS}^2
=63N(d-1)(d+2k).
\tag{23}
$$

Combining (20) and (23) gives $N(d+2k)(71d+2k+65)$ for the bracket in (17). The total weighted radial square has gamma shape $q/2$, so its degree-six radial moment is $q(q+2)(q+4)/8$. Dividing the Gaussian expectation by this moment and retaining the factor $1/16$ from (17) proves the formula for $\beta_{k,N}$ in (2). The quartic calculation in the preceding note proves $\mu_{k,N}$. Subtracting $\beta_{k,N}$ from $2\mu_{k,N}$ gives the displayed positive numerator for $\nu_{k,N}$.

## Full radial consequence

Write $M_\alpha=A_\alpha/r+r^2B_\alpha$, $\overline M=16^{-1}\sum_\alpha M_\alpha$, and let

$$
\mathcal J_{\rm full}(r)=\frac1{16}
\sum_\alpha(M_\alpha-\overline M)^2.
\tag{24}
$$

Since every $A_\alpha$ equals $\tau=a+2k$ on $\mathcal U_k$, the centered kinetic columns vanish on this space. The mixed term has zero compression, and (2) gives

$$
P_{\mathcal U_k}\mathcal J_{\rm full}(r)P_{\mathcal U_k}
=r^4\nu_{k,N}P_{\mathcal U_k}.
\tag{25}
$$

For $\mathfrak s_N=d^{1/2}N^{-1/6}$, $r=\rho\mathfrak s_N$ with fixed $\rho>0$, and $k/d$ in a fixed compact interval, (25) is of order $N^{7/3}$. This lower bound applies to radial functions taking their angular values in $\mathcal U_k$. It is not a lower bound on arbitrary angular vectors or on the complement of the full variance kernel.

There is also an exact scalar description of the actual restricted Hamiltonian. The Yukawa multiplier is odd under $n\mapsto-n$, whereas the whole space has fixed even ordinary degree. Thus its diagonal compression vanishes. The unitary radial measure transformation gives

$$
q_H[f\,u]=
\frac12\int|f'|^2\,dr+
\int\left[\frac{\tau(\tau-1)}{2r^2}
+\mu_{k,N}r^4\right]|f|^2\,dr,
\quad u\in\mathcal U_k,\quad\|u\|=1.
\tag{26}
$$

The same formula holds componentwise for arbitrary vector-valued radial functions in this space. Minimizing the displayed positive potential on $r>0$ proves an order-$N^{7/3}$ lower bound when $k\asymp d$; a radial test supported near its minimum proves the matching upper order.

The outgoing mean drift must be distinguished from (25). For $P=P_{\mathcal U_k}$ one has $PB_\alpha P=0$ by angular parity. The retained variance in the convention of [Common radial transport](core-joint-radial-transport.md#exact-sixteen-charge-radial-form), which includes outgoing columns, is therefore $2\mu_{k,N}r^4P$. Its difference from (25) is exactly the outgoing mean contribution $\beta_{k,N}r^4P$. Dropping this column would change the radial Hamiltonian.

The family supplies a large joint free-charge kernel with small scalar-potential quotient and explicitly large interacting radial energy. It neither constructs an exact positive eigenvector of the unrestricted BFSS operator nor proves the desired uniform massive-window exclusion. The useful next question is the interaction of the complete kinetic and potential variance kernels and their radial transport on the actual common finite angular space.
