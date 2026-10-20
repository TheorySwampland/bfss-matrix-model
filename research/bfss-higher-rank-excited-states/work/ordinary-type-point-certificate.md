# Ordinary-type point certificate

Date: 2026-10-20. Batch: 065. Status: a symmetry reduction of the finite-time physical point-exclusion certificate, together with an exact finite triangular transfer from ordinary Spin(9) counts to complete positive supermultiplet counts. The observation uses only support-preserving ordinary rotations. No numerical point count or exclusion is evaluated. The unit [ENTRY](../ENTRY.md) was read in full. The new deductions await independent review.

The analytic input is the [finite-time point-exclusion construction](finite-time-point-exclusion.md), whose finite physical observation space captures every vector in every eigenspace below a fixed ceiling. The representation input is the normalized physical Clifford action in [ordinary and superspin threshold relation](ordinary-superspin-threshold-relation.md). Its finite-dimensional algebra applies at every fixed rank because the same sixteen physical charges obey the same positive-energy Clifford relations. The present argument uses that algebra only on exact eigenspaces.

## Result

Fix a finite rank \(n\ge2\), a positive closed interval \(I=[a,b]\), and a nonnegative smooth filter \(f\) with compact positive support below \(M\), equal to one on \(I\). Choose the radial finite physical kinetic observation space of the earlier construction, with isometry \(S\), support radius \(r_*\), and capture fraction \(0<\kappa<1\):

$$
\|S^*\psi\|^2\ge\kappa\|\psi\|^2,
\qquad H_n\psi=E\psi,\quad 0\le E\le M.
\tag{1}
$$

Let \(d_\lambda=\dim V_\lambda\). Its ordinary Spin(9) decomposition is

$$
\operatorname{Ran}S
=\bigoplus_{\lambda\in\Lambda_S}
V_\lambda\otimes\mathbb C^{D_\lambda},
\qquad
D=\sum_{\lambda\in\Lambda_S}d_\lambda D_\lambda .
\tag{2}
$$

The set \(\Lambda_S\) is finite. There is a multiplicity observation \(s_\lambda:\mathbb C^{D_\lambda}\to\mathscr M_\lambda\), and a compact-domain version on the same source columns, such that

$$
\begin{gathered}
w_{\lambda,T}
=2\int_{\mathbb R}
\frac{e^{-t^2/(2T^2)}}{\sqrt{2\pi}\,T}
\left\|
s_\lambda^*f(h_\lambda)
\cos(t\sqrt{h_\lambda})s_\lambda
\right\|_{\rm HS}^2\,dt,\\
\kappa^2 n_\lambda(I)\le w_{\lambda,T},
\qquad
n_\lambda(I)
=\dim\mathbf1_I(h_\lambda)\mathscr M_{\lambda,{\rm p}} .
\end{gathered}
\tag{3}
$$

Here \(H_n|_\lambda=I_{V_\lambda}\otimes h_\lambda\); the integer \(n_\lambda\) counts ordinary copies, without their factor \(d_\lambda\). Every certified compact-domain upper enclosure \(U_\lambda\ge w_{\lambda,T}\) therefore gives

$$
n_\lambda(I)\le
u_\lambda:=\left\lfloor U_\lambda/\kappa^2\right\rfloor .
\tag{4}
$$

The finite-domain error is the earlier error with \(D_\lambda\) in place of the full dimension \(D\). If \(D_\lambda=0\), (1) already gives \(n_\lambda(I)=0\), without a wave calculation.

Write dominant Spin(9) highest weights in orthogonal coordinates, on either the integral or the half-integral lattice. For every possible exact superspin \(\sigma\), define

$$
\sigma^+=(\sigma_1+2,\sigma_2,\sigma_3,\sigma_4).
\tag{5}
$$

Only the finite candidate set

$$
\Gamma_S=\{\sigma:\sigma\text{ dominant},\ \sigma^+\in\Lambda_S\}
\tag{6}
$$

can carry positive point spectrum below \(M\). Observing the ordinary rows \(\sigma^+\), for \(\sigma\in\Gamma_S\), is sufficient to exclude all point spectrum in \(I\). More precisely, if \(m_\sigma(I)\) is the exact superspin multiplicity count, then

$$
\boxed{
n_{\sigma^+}(I)
=m_\sigma(I)
+\sum_{\substack{\tau\in\Gamma_S\\\tau_1>\sigma_1}}
c_{\sigma^+,\tau}\,m_\tau(I),
\qquad c_{\lambda,\tau}\in\mathbb N_0 .
}
\tag{7}
$$

This is a finite triangular system with diagonal one when the labels are ordered by decreasing first coordinate. In particular,

$$
\boxed{
U_{\sigma^+}<\kappa^2\quad\text{for every }\sigma\in\Gamma_S
\ \Longrightarrow\
\sigma_{\rm p}(H_n)\cap I=\varnothing .
}
\tag{8}
$$

Exact ordinary multiplicity counts in these rows determine every \(m_\sigma(I)\) by descending substitution. Certified upper counts alone give the inequalities described below; a positive upper integer is not an existence certificate.

## Support-preserving ordinary projection

Let \(G=\operatorname{Spin}(9)\), with normalized Haar measure, and let \(U_J\) be its actual physical rotation action. The ordinary isotypic projection is

$$
P_\lambda^J
=d_\lambda\int_G
\overline{\chi_\lambda(g)}\,U_J(g)\,dg .
\tag{9}
$$

It preserves every centered spatial ball, commutes with radial multiplication, the physical gauge projection, the Dirichlet kinetic operator on a ball, and the actual BFSS Hamiltonian. The same statements hold for the supported-form Hamiltonian \(H_R\) on \(B_R\). Thus \(SS^*\) commutes with \(P_\lambda^J\), giving (2).

Choose a unitary intertwiner for each ordinary isotypic space:

$$
\mathscr H_{n,\lambda}
\simeq V_\lambda\otimes\mathscr M_\lambda,
\qquad
H_n|_\lambda=I_{V_\lambda}\otimes h_\lambda,
\qquad
S|_\lambda=I_{V_\lambda}\otimes s_\lambda .
\tag{10}
$$

The last identity uses the equivariant choice of basis in the finite source representation. It is an identity between intertwining isometries; it does not claim that a spatial coordinate itself factors into a representation coordinate and a multiplicity coordinate.

For a normalized multiplicity eigenvector \(v\) and any fixed unit vector \(e\in V_\lambda\), the physical vector \(e\otimes v\) is an exact eigenvector. Equation (1) gives

$$
\|s_\lambda^*v\|^2
=\|S^*(e\otimes v)\|^2\ge\kappa .
\tag{11}
$$

The same inequality holds for every vector in each complete multiplicity eigenspace. This is exactly the hypothesis needed in the earlier positive Gaussian correlation proof. The proof therefore gives (3) and its monotone limit

$$
w_{\lambda,T}\downarrow
\sum_{E>0}
f(E)^2
\operatorname{Tr}\left[
\bigl(s_\lambda^*P_{E,\lambda}s_\lambda\bigr)^2
\right].
\tag{12}
$$

The full observation splits exactly as

$$
\mathcal W_T=\sum_{\lambda\in\Lambda_S}d_\lambda w_{\lambda,T}.
\tag{13}
$$

No factor \(d_\lambda\) remains in the lower bound for \(n_\lambda\). Computing one multiplicity block is enough; the identical \(d_\lambda\) copies need not be stored separately.

## Compact-domain error in one ordinary type

Regard the source columns \(e\otimes s_\lambda\), for fixed unit \(e\in V_\lambda\), as actual compactly supported physical vectors. They are supported in \(B_{r_*}\). The full physical cosine-wave agreement, applied to these columns, proves the multiplicity compressed agreement. It is unnecessary to assert finite propagation for an abstract angular quotient operator.

For \(R>r_*\), set

$$
\tau_R=2\sqrt2(R-r_*),\qquad
F(\omega)=f(\omega^2),\qquad
\mathcal T_F(v)=\int_{|s|>v}|\widehat F(s)|\,ds .
\tag{14}
$$

The factor two in \(\tau_R\) follows from the compressed half-time cosine identity in the original construction. For \(0<u<\tau_R\),

$$
\boxed{
|w_{\lambda,T}-w_{\lambda,T,R}|
\le
8D_\lambda\|f\|_\infty\mathcal T_F(\tau_R-u)
+2D_\lambda\|f\|_\infty^2
\operatorname{erfc}\!\left(\frac{u}{\sqrt2T}\right).
}
\tag{15}
$$

The exact compact observation is the finite sum

$$
\begin{aligned}
w_{\lambda,T,R}
={}&
\sum_{E,E'\in\sigma(h_{\lambda,R})\cap\operatorname{supp}f}
f(E)f(E')\mathcal K_T(E,E')\,
\operatorname{Tr}(G^\lambda_EG^\lambda_{E'}),\\
G^\lambda_E
={}&s_\lambda^*P^R_{E,\lambda}s_\lambda,\\
\mathcal K_T(E,E')
={}&
e^{-T^2(\sqrt E-\sqrt{E'})^2/2}
+e^{-T^2(\sqrt E+\sqrt{E'})^2/2}.
\end{aligned}
\tag{16}
$$

All terms are nonnegative. The earlier spectral-cluster enclosure, including its projection exhaustion and complementary-gap requirements, applies to these \(D_\lambda\)-dimensional matrices verbatim. Its source error, frequency-mesh error, and explicit comparison-radius formula all use \(D_\lambda\). An unresolved compact eigenspace cannot simply be omitted.

Neither \(H_R\) nor its finite kinetic source space is required to preserve the normalized supercharges. Dirichlet restriction generally does not preserve that positive-energy Clifford action. Consequently no factor 256 is assigned to a compact-domain eigenspace. Supersymmetry is used only after (4) has bounded the actual infinite-volume ordinary counts.

## Exact positive supermultiplet count

On a positive eigenspace, the normalized physical supercharges generate the full matrix algebra of the irreducible complex Clifford module

$$
F_{256}=V_{(2,0,0,0)}
\oplus V_{(1,1,1,0)}
\oplus V_{(3/2,1/2,1/2,1/2)}
=44\oplus84\oplus128 .
\tag{17}
$$

The exact ordinary rotation action is its tensor product with the commuting superspin action. At every fixed rank this gives, on the finite positive point space in \(I\),

$$
\mathbf1_I(H_n)\mathcal H_{n,{\rm p}}
\simeq
F_{256}\otimes
\bigoplus_\sigma
V_\sigma\otimes\mathbb C^{m_\sigma(I)} .
\tag{18}
$$

Both fermion parities are included. We do not impose a color-conjugation sign. Local finiteness of the full point multiplicity ensures that the direct sum in (18) is finite.

Define the representation integers

$$
c_{\lambda,\sigma}
=\dim\operatorname{Hom}_G
(V_\lambda,F_{256}\otimes V_\sigma).
\tag{19}
$$

Then

$$
\boxed{
n_\lambda(I)=\sum_\sigma c_{\lambda,\sigma}m_\sigma(I),
\qquad
N_{\rm p}(I)=256\sum_\sigma d_\sigma m_\sigma(I).
}
\tag{20}
$$

This uses complete eigenspaces and then adds over their actual energies. It is not an assertion that every individual vector in a supermultiplet has nonzero projection to every ordinary constituent.

The Cartan product of \(44\) with \(V_\sigma\) contains \(V_{\sigma^+}\) once. Thus \(m_\sigma(I)>0\) implies \(n_{\sigma^+}(I)>0\). Equations (1) and (11) then require \(D_{\sigma^+}>0\), proving the finite candidate restriction (6). In particular the finite spatial observation itself supplies an exhaustive superspin list; a separate exact superspin projection or exact point-energy list is not needed.

## Triangular Cartan row

The first-coordinate maxima of the weights in \(44\), \(84\), and \(128\) are \(2\), \(1\), and \(3/2\), respectively. Every constituent \(V_\lambda\) of \(F_{256}\otimes V_\tau\) therefore satisfies

$$
\lambda_1\le\tau_1+2.
\tag{21}
$$

If \(\lambda_1=\tau_1+2\), only the \(44\) summand can contribute. The face of \(44\) on which the first coordinate equals 2 consists of the single weight \(2e_1\), with multiplicity one. It is a trivial representation of the Levi \(\operatorname{Spin}(7)\) acting on the other three weight coordinates.

The first-coordinate maximal face of \(V_\tau\) is the irreducible Levi representation with highest weight \((\tau_2,\tau_3,\tau_4)\). One way to see this directly is to lower a highest-weight vector with negative root operators. Roots having a positive \(e_1\) coordinate strictly lower the first coordinate; the roots with zero \(e_1\) coordinate generate precisely the Levi module. Thus the maximal face of \(44\otimes V_\tau\) is a single copy of that Levi representation.

Every full \(G\)-constituent attaining first coordinate \(\tau_1+2\) contributes its complete maximal-face Levi module to this face. Positivity of representation multiplicities and Levi irreducibility therefore force a unique such constituent:

$$
c_{\lambda,\tau}=
\begin{cases}
1,&\lambda=\tau^+,\\
0,&\lambda_1=\tau_1+2,\ \lambda\ne\tau^+.
\end{cases}
\tag{22}
$$

This proves both the uniqueness of the Cartan row and the absence of equal-first-coordinate mixing. In (20), set \(\lambda=\sigma^+\). Equation (21) rules out \(\tau_1<\sigma_1\), and (22) leaves only \(\tau=\sigma\) at equality. Equation (7) follows. The argument includes both weight lattices. Contributions from \(128\) may connect the two lattices, but occur strictly above the diagonal in this ordering.

If all exact row counts are available, descending substitution reads

$$
m_\sigma(I)=
n_{\sigma^+}(I)
-\sum_{\tau_1>\sigma_1}
c_{\sigma^+,\tau}m_\tau(I).
\tag{23}
$$

For true counts these are nonnegative integers. Negative values from purported exact numerical data would signal inconsistent enclosures or representation data. Applying (23) to upper bounds alone, with uncontrolled subtraction of upper bounds, would not be valid.

## Finite upper-count constraint

Let \(\mathcal L\) be any finite set of observed ordinary labels, and include known zero rows when \(D_\lambda=0\). Equations (4) and (20) give the finite integer constraint

$$
\mathscr F(u)=
\left\{
m\in\mathbb N_0^{\Gamma_S}:
\sum_{\sigma\in\Gamma_S}
c_{\lambda,\sigma}m_\sigma\le u_\lambda
\quad(\lambda\in\mathcal L)
\right\}.
\tag{24}
$$

The actual vector of superspin counts belongs to this set. Its zero vector always belongs too. Because every coefficient and every count is nonnegative, a nonzero feasible vector exists if and only if at least one single-column vector is feasible. Hence

$$
\boxed{
\mathscr F(u)=\{0\}
\iff
\text{for every }\sigma\in\Gamma_S
\text{ there is }\lambda\in\mathcal L
\text{ with }u_\lambda<c_{\lambda,\sigma}.
}
\tag{25}
$$

For the forward implication, any feasible single column is already a nonzero vector. Conversely, if \(m\ne0\) is feasible, choose \(\sigma\) with \(m_\sigma\ge1\); its single column is bounded componentwise by \(Cm\), hence feasible. This proves (25) without an integer search.

Equation (25) is an exact characterization of when these particular upper-count constraints exclude every positive supermultiplet. It does not state that failure of the test creates a physical atom. The simple Cartan-row criterion (8) follows by using \(c_{\sigma^+,\sigma}=1\). Other ordinary rows can be more efficient when their representation multiplicity exceeds one.

For a nonzero upper count, a valid full multiplicity bound is

$$
N_{\rm p}(I)\le
\max_{m\in\mathscr F(u)}
256\sum_{\sigma\in\Gamma_S}d_\sigma m_\sigma .
\tag{26}
$$

The maximum is finite when every Cartan row is included, because \(m_\sigma\le u_{\sigma^+}\). Without that coverage it may be unbounded. A simple explicit, possibly loose, consequence is

$$
N_{\rm p}(I)\le
256\sum_{\sigma\in\Gamma_S}d_\sigma u_{\sigma^+}.
\tag{27}
$$

Certified lower counts from a separate genuine point-spectrum argument could be added as further constraints. The present construction supplies only upper counts.

There is also an immediate supersymmetry improvement of the unseparated earlier certificate. Since a nonempty positive eigenspace has dimension at least 256, the full observation satisfies

$$
\mathcal W_T<256\kappa^2
\quad\Longrightarrow\quad
\sigma_{\rm p}(H_n)\cap I=\varnothing .
\tag{28}
$$

The same is true with any certified upper enclosure of \(\mathcal W_T\) in place of its exact value. This factor concerns the actual physical point space, not the multiplicity of finite-volume levels.

## Explicit finite label ceiling

The support set \(\Lambda_S\) can be bounded before constructing its exact physical representation decomposition. Put \(d=9(n^2-1)\), and let \(\Lambda_{\rm kin}\) be the kinetic cutoff on the ball \(B_{r_*}\). For a spherical harmonic of total Cartesian degree \(\ell\), its angular kinetic form is bounded below by

$$
\frac{\ell(\ell+d-2)}{2r_*^2}.
\tag{29}
$$

This follows by the polar Dirichlet form and \(r^{-2}\ge r_*^{-2}\) inside the ball. Every harmonic degree occurring in the source therefore satisfies

$$
\ell\le L_*:=
\left\lfloor
\frac{\sqrt{(d-2)^2+8r_*^2\Lambda_{\rm kin}}-(d-2)}2
\right\rfloor .
\tag{30}
$$

A degree-\(\ell\) polynomial on the bosonic coordinate representation has ordinary Spin(9) first weight at most \(\ell\): every coordinate is a copy of its vector representation. The fermion Clifford module is, as a rotation representation before imposing gauge invariance, a tensor product of \(n^2-1\) copies of \(F_{256}\). Its first weight is at most \(2(n^2-1)\). Gauge projection can remove representation components but cannot introduce new ones. Thus

$$
\lambda\in\Lambda_S
\quad\Longrightarrow\quad
\lambda_1\le L_*+2(n^2-1),
\tag{31}
$$

and the necessary superspin ceiling is

$$
\sigma_1\le L_*+2(n^2-1)-2.
\tag{32}
$$

This gives an explicit finite overlist from the selected observation parameters. The exact list (6) may be much smaller. It does not require knowing the actual multiplicity Hamiltonians.

Using the polynomial moment construction with fixed capture accuracy, \(r_*=O((1+M)^{k_n/4})\) and \(\Lambda_{\rm kin}=O((1+M)^{k_n/4})\), so (30) gives \(L_*=O((1+M)^{3k_n/8})\). The number of candidate highest weights is consequently at most \(O((1+M)^{3k_n/2})\), with rank-dependent constants. This is an upper budget; it is not a numerical dimension or a feasible-resource claim.

## Remaining spectral task

The construction removes redundant ordinary representation copies from each compact correlation and replaces a nonlocal exact-superspin observation with a finite set of ordinary rows. The Cartan-row transfer is exact on complete physical eigenspaces. No threshold regularity or limiting-absorption estimate enters it.

If a fixed positive band has no actual point energy, shrinking the transition support of \(f\) eventually removes exterior atoms, by local finiteness. Every one of the finitely many selected row correlations then tends to zero. Sufficiently accurate compact spectral data at a sufficiently large finite time would make (8) succeed. Neither the required time nor a successful value is supplied here.

An affirmative answer to the original question still requires actual unbounded positive eigenvalues at every fixed rank \(n\ge3\). A negative answer could follow from successful exclusion in every sufficiently high band at one rank. The symmetry reduction gives finite certificates for such an analysis; it proves neither of those global outcomes.
