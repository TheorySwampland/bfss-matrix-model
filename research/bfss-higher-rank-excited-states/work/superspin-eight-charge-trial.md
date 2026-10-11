# Eight-charge superspin trial

Date: 2026-10-12. Status: new constructive derivation, pending independent review. The construction gives a nonzero, local, exactly specified superspin trial. No favorable energy comparison or new eigenvalue is claimed.

## Result

Let $\psi_\omega(X)=e^{-\omega|X|^2/2}s_3$, where $s_3$ is the physical highest fermion seed of ordinary Spin(9) type $\lambda=(8,8,8,0)$ and $\omega>0$. There is an explicit eighth-order local supercharge operator $\mathcal T$ for which

$$
0\ne\mathcal T\psi_\omega\in\mathcal H^+_{3,\kappa},\qquad
\kappa=(9,9,9,0).
\tag{1}
$$

The image is also a physical ordinary highest vector of type $(10,10,10,0)$. Its norm and energy are finite Gaussian/Wick expressions. In particular this is an exact superspin construction, without evaluating $H^{-1/2}$ numerically or assuming that a nonlocal projection has appreciable norm.

For any smooth ordinary highest vector $\psi$ of type $\lambda=(8,8,8,0)$ in the domains used below,

$$
\boxed{
\begin{aligned}
\|\mathcal T\psi\|^2
&=\frac{399}{1196}\langle\psi,H^8P_\kappa^W\psi\rangle,\\
q[\mathcal T\psi]
&=\frac{399}{1196}\langle\psi,H^9P_\kappa^W\psi\rangle.
\end{aligned}}
\tag{2}
$$

Thus this local construction weights the selected spectral measure by $H^8$. It does not preserve its Rayleigh quotient; the weighted quotient is at least that of $P_\kappa^W\psi$.

## Source and convention

Use the charges and superspin action in [superspin-route.md](superspin-route.md), and the quasifree seed in [yukawa-dressed-trial.md](yukawa-dressed-trial.md). The exact local charge, including its sign convention, is the massless specialization of equation `eq:deformed-charge` in [source Section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex):

$$
D_v=-i\sum_{I,A,\alpha}(\gamma^Iv)_\alpha\theta_\alpha^A\partial_{IA}
-\sum_{I<J,A,\alpha}(\gamma^{IJ}v)_\alpha\theta_\alpha^A[X_I,X_J]^A.
\tag{3}
$$

The real Lie bracket is $(XY-YX)/i$, the color basis is orthonormal in the trace metric, and $\{\theta_r,\theta_s\}=\delta_{rs}$. On the physical space,

$$
\{D_\alpha,D_\beta\}=2\delta_{\alpha\beta}H.
$$

Complex linear combinations in (3) are understood by linear extension. Choose weight components by their actual commutator with the physical Cartan action; this fixes any dual-spinor indexing convention.

## Operator

Let $h=e_1+e_2+e_3$ in the orthogonal weight convention. The sixteen charge weights have $h$ values

$$
\tfrac32\ (2\text{ times}),\quad
\tfrac12\ (6\text{ times}),\quad
-\tfrac12\ (6\text{ times}),\quad
-\tfrac32\ (2\text{ times}).
$$

Choose the eight charge components $d_i^+=D_{v_i}$ with positive $h$ weight, with $v_i$ Hermitian orthonormal and bilinearly isotropic. Equivalently their weights are $\frac12(\epsilon_1,\epsilon_2,\epsilon_3,\epsilon_4)$ with $\epsilon_1+\epsilon_2+\epsilon_3>0$. Put $d_i^-=(d_i^+)^*$, so

$$
\{d_i^+,d_j^+\}=0,\qquad
\{d_i^-,d_j^+\}=2H\delta_{ij}.
$$

Fix an ordering and define

$$
\boxed{\quad\mathcal T=\frac1{16}d_1^+d_2^+\cdots d_8^+.\quad}
\tag{4}
$$

On positive spectral support, write $a_i^+=d_i^+/\sqrt{2H}$ and $T=a_1^+\cdots a_8^+$. Then

$$
\mathcal T=H^4T.
\tag{5}
$$

This is an identity on smooth common domains, extended spectrally where appropriate. The differential expression (4) itself has no inverse of $H$. It annihilates $\ker H$ and has range orthogonal to that kernel.

The active Clifford module is $F=44\oplus84\oplus128$. Its maximal and minimal $h$ weights are $\pm3$, each on a unique line in the $84$, of orthogonal weights $\pm(1,1,1,0)$. The eight-mode creation product therefore has the rank-one form

$$
T=|84,\mathrm{hw}\rangle\langle84,\mathrm{lw}|
\tag{6}
$$

up to an irrelevant phase. Its operator norm is one. It is a physical Spin(9) highest operator of weight $(2,2,2,0)$ and commutes with the exact superspin action.

Grade eight is minimal for this Clifford type. The largest possible $h$ values in $\Lambda^r\mathbb C^{16}$ for even $r=0,2,4,6$ are $0,3,4,5$, below $h(2,2,2,0)=6$. At grade eight the unique wedge of the eight positive-$h$ weight vectors has weight $(2,2,2,0)$. A positive-root operator preserves their span or raises $h$; its action on this top exterior line is zero. Thus the displayed wedge is highest. Odd Clifford grades exchange active parity and cannot implement (6).

## Exact superspin selection

Let $\psi$ be an ordinary highest vector of type $\lambda$. The output $T\psi$ is ordinary highest of weight $\lambda+(2,2,2,0)$, when nonzero. Equation (6) also makes it highest for the active Clifford Spin(9), of weight $(1,1,1,0)$. Subtracting the active generators from the physical generators gives

$$
T\psi\text{ is superspin highest of weight }
\kappa=\lambda+(1,1,1,0).
\tag{7}
$$

Since $T$ commutes with superspin, it kills all other superspin components of this ordinary highest line. Multiplication by $H^4$ preserves both highest-weight statements. For the stated seed, (7) yields (1).

This argument does not require a list of all possible superspins. As a finite representation check, among the 31 superspins occurring in $F\otimes(8,8,8,0)$, the ordinary type $(10,10,10,0)$ occurs in $F\otimes\kappa$ only for $\kappa=(9,9,9,0)$, with multiplicity one. The exact weight enumeration reported during this construction agrees with the highest-weight proof.

## Norm identity

The representation $V_\kappa$ is the Cartan component of $V_\lambda\otimes V_{84}$. Normalize its embedding so that its highest vector maps to the product of normalized highest vectors. Frobenius transposition gives an embedding of $V_\lambda$ into $V_\kappa\otimes V_{84}^*$. Before normalization its squared norm is $\dim V_\kappa/\dim V_\lambda$, by taking the partial trace of the Cartan projection. Hence the normalized highest vector has coefficient

$$
\sqrt{\frac{\dim V_\lambda}{\dim V_\kappa}}
$$

on $|\kappa,\mathrm{hw}\rangle\otimes|84,\mathrm{lw}\rangle$. Equation (6) selects precisely this coefficient. The relevant dimensions are

$$
\dim V_{(8,8,8,0)}=61072935,\qquad
\dim V_{(9,9,9,0)}=183065740,
$$

whose ratio is $c=399/1196$. Since $H$ commutes with all compact-group and Clifford actions, this proves (2), including arbitrary energy and multiplicity distributions.

There is also a useful norm lower bound. If $n=\|\mathcal T\psi\|^2>0$ and $e=q[\mathcal T\psi]/n$, then

$$
\boxed{
\|P_\kappa^W\psi\|^2\geq\frac{n}{ce^8},\qquad
\frac{q[P_\kappa^W\psi]}{\|P_\kappa^W\psi\|^2}\leq e.
}
\tag{8}
$$

Indeed write $m_j=\langle\psi,H^jP_\kappa^W\psi\rangle$. Hölder gives $m_8\leq m_9^{8/9}m_0^{1/9}$, and positivity of the spectral measure makes its moment ratios increasing, so $m_1/m_0\leq m_9/m_8$. Thus all quantities on the right side of (8) are local finite moments. These inequalities need not be numerically strong.

## Nonvanishing on the Gaussian

The quasifree highest seed $s_3$ is annihilated by the positive-$h$ fermion components in each color. Negative-$h$ components are its creation operators. Its scalar Gaussian amplitude has ordinary weight zero.

Apply the eight local charges to the Gaussian. After removing the Gaussian, the result is a fermion-valued polynomial of degree at most sixteen. Its degree-sixteen term comes only from taking the quadratic potential term in every charge. The component with eight created seed fermions is the exterior product of the eight creation projections of those potential terms. It is enough to show that these eight vectors are linearly independent at one configuration.

Choose an orthonormal embedded SU(2) triple $T_1,T_2,T_3$ in $\mathfrak{su}(3)$ and set

$$
X_1=T_1,\qquad X_3=T_2,\qquad X_5=T_3,
\qquad X_I=0\quad(I\notin\{1,3,5\}).
\tag{9}
$$

The three color brackets $[T_1,T_2]$, $[T_2,T_3]$, $[T_3,T_1]$ are linearly independent. Use the spinor weight basis for the spatial planes $(12),(34),(56),(78)$.

* Six positive-$h$ charge weights have one minus sign among their first three signs, and either fourth sign. For a charge whose minus sign is in position $k$, the gamma product for the other two active spatial planes maps it to the all-minus first-three-sign fermion weight. Its coefficient is the corresponding color bracket. The three independent brackets and two fourth signs therefore give six independent creation vectors in the color-triple tensor the two-dimensional bottom spinor space.
* The other two charge weights have three plus signs. The same gamma products map them to negative-$h$ middle weights with two minus signs. Their creation projections are nonzero, retain distinct fourth signs, and lie in a spinor subspace disjoint from the bottom space just used. They supply two further independent vectors.

Consequently the eight-fold creation wedge is nonzero at (9). The degree-sixteen polynomial is not identically zero. Every term involving at least one kinetic charge has degree at most fifteen, including terms where a derivative hits another coefficient, and cannot cancel it. This proves $\mathcal T\psi_\omega\ne0$ for every $\omega>0$.

The [exact rank certificate](eight-charge-rank-certificate.py) makes the coefficient calculation explicit. In the Jordan–Wigner spinor weight basis, with the three nonzero bracket directions normalized to unit length, the $24\times8$ creation matrix has mutually orthogonal columns and Gram matrix $\operatorname{diag}(3,3,1,1,1,1,1,1)$. Its Gram determinant is $9$. Restoring the common nonzero embedded-SU(2) bracket length preserves rank. The integer-arithmetic script passed and can be run from the unit root with `uv run --no-project python work/eight-charge-rank-certificate.py`.

The purely kinetic term is nevertheless zero. The two charge components with first-three signs $+++$ become annihilation operators on the seed after multiplication by any single spatial gamma matrix. The eight free positive-weight charges mutually anticommute, so one of these two can be moved to the right and kills the scalar Gaussian seed. The potential terms in the full charges are essential to (1).

## Finite scale functional

Put $Y=\sqrt\omega X$ and $g=\omega^{-3/2}$. In the scaled variables,

$$
D_v=\sqrt\omega(K_v+gV_v),\qquad
H=\omega(T_0+gB_0+g^2V_4),\qquad T_0=-\tfrac12\Delta_Y,
$$

where $K_v$ is the first term of (3) in $Y$ and $V_v$ its quadratic second term. Therefore

$$
\mathcal T\psi_\omega
=\omega^4e^{-|Y|^2/2}\sum_{r=0}^8g^rF_r(Y),
\qquad \deg F_r\leq8+r,\quad F_r(-Y)=(-1)^rF_r(Y),
\quad F_0=0.
\tag{10}
$$

Set $\Phi_g=e^{-|Y|^2/2}\sum_rg^rF_r$ and define finite Gaussian integrals

$$
N_0(g)=\|\Phi_g\|^2,\quad
N_T(g)=\tfrac12\|\nabla\Phi_g\|^2,\quad
N_B(g)=\langle\Phi_g,B_0\Phi_g\rangle,\quad
N_V(g)=\langle\Phi_g,V_4\Phi_g\rangle.
$$

Here $N_0,N_T,N_V$ are even polynomials of degree at most sixteen, and $N_B$ is an odd polynomial of degree at most fifteen. All coefficients are finite Wick contractions, and the nonvanishing argument proves $N_0(g)>0$ for $g>0$. The exact one-parameter Rayleigh quotient is

$$
\boxed{
\mathcal E(\omega)
=\omega\frac{N_T(g)+gN_B(g)+g^2N_V(g)}{N_0(g)},
\qquad g=\omega^{-3/2}.
}
\tag{11}
$$

This finite expression has not been evaluated here. The existing explicit threshold bound is only $L(9)=1.312736823826338\ldots$; it is not asserted to be an adequate comparator for this trial.

## Exterior-algebra evaluation

There are $128$ real seed fermions and $64$ complex modes at SU(3). Let $U$ be the $128\times64$ annihilator frame used in [yukawa-dressed-trial.md](yukawa-dressed-trial.md):

$$
a=U^t\theta,\qquad a\,s_3=0,\qquad
\theta=\bar U a+Ua^\dagger.
$$

Represent $s_3$ as $1\in\Lambda^0\mathbb C^{64}$. For a fermion coefficient vector $w$, define

$$
\mathcal L_w=\varepsilon(U^tw)+\iota(\bar U^tw),
\tag{12}
$$

where $\varepsilon$ is exterior multiplication and $\iota$ is the complex-linear contraction in the canonical creation basis. For $w_{I,A}(v)=e_A\otimes\gamma^Iv$ and $w_{IJ,A}(v)=e_A\otimes\gamma^{IJ}v$, Gaussian conjugation of the exact charge gives the recurrence

$$
\mathscr D_vF
=-i\sum_{I,A}\mathcal L_{w_{I,A}(v)}(\partial_{IA}-\omega X_I^A)F
-\sum_{I<J,A}[X_I,X_J]^A\mathcal L_{w_{IJ,A}(v)}F.
\tag{13}
$$

Start with $F=1$, apply (13) in the right-to-left order of (4), and divide by sixteen at the end. After $j$ charges the exterior degrees are at most $j$ and have parity $j$. After eight they are $0,2,4,6,8$. Keeping a formal coefficient $g$ on the second term of (13) gives the $F_r$ in (10) directly.

For decomposable exterior terms the inner product is

$$
\langle u_1\wedge\cdots\wedge u_p,
v_1\wedge\cdots\wedge v_p\rangle
=\det(u_i^\dagger v_j)_{i,j=1}^p,
$$

and distinct exterior degrees are orthogonal. This permits a factored wedge representation or a normal-ordering computation. Expanding a dense array of all $\binom{64}{8}$ components is unnecessary and potentially prohibitive; this note makes no claim that the coefficient computation is cheap. Coordinate derivatives use the same polynomial recurrence. The Yukawa insertion is a quadratic composition of the operators (12), and the quartic potential is scalar. The remaining coordinate moments use the Gaussian covariance $\langle Y_iY_j\rangle=\delta_{ij}/2$. Thus both sampled pointwise evaluation and a fully exact finite coefficient calculation have explicit algorithms.

## Domain and variational use

The Gaussian times every polynomial produced by (13) is Schwartz. The polynomial-coefficient charges and Hamiltonian preserve this space; gauge-invariant cutoffs give the physical operator-domain approximation. Hence all moments in (2) and (11) are well defined for the Gaussian seed.

The all-power Yukawa trial $e^{-\omega r^2/2}e^{-tB(X)}s_3$ is also smooth with Gaussian decay after every fixed number of derivatives. Its image under (4) has the same exact superspin whenever nonzero. Its norm is continuous, in fact analytic, near $t=0$, so Gaussian nonvanishing persists for sufficiently small $|t|$. This does not assert nonvanishing or a favorable quotient at an arbitrarily selected nonzero dressing parameter.

The unsmoothed shape factor $e^{-\eta V_4/r^2}$ was previously justified only through two weak derivatives. That justification is insufficient for the eighth-order operator (4). Use the symmetry-preserving smooth replacement $V_4/(r^2+\varepsilon^2)$ with $\varepsilon>0$, or another established smooth amplitude, before applying the present construction.

If the quotient of a nonzero image is rigorously below the exact superspin threshold, the corresponding restriction has a positive eigenvalue by the already derived zero-edge and exterior results. Equations (2) and (8) then also certify a subthreshold Rayleigh quotient of the nonlocal projection of the original ordinary trial. Without that inequality, this construction supplies an exact admissible candidate and a finite computational target, not binding.
