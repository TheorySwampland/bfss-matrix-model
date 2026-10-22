# Spectator planar oscillatory normal map

Date: 2026-10-23. Batch: 079. Status: the exact full normal contact and Jacobi structure of the newly certified oscillatory channel, with finite-iteration persistence and an exact Clifford cancellation on the actual axial orbit. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the new [return-window certificate](spectator-planar-return-window-certificate.md), its [source](spectator-planar-return-window-079.cpp) and [output](spectator-planar-return-window-079.txt), the [global oscillatory channel](spectator-planar-oscillatory-channel.md), the [certified second port](spectator-planar-certified-normal-return.md), and the [finite canonical map](spectator-planar-finite-canonical-map.md). No additional integration, earlier review, or normal-monodromy computation is performed.

The new invariant interval proves an infinite oscillatory channel inside the exact axial sector. Its full normal consequence is a genuine four-port canonical map with forty-four pairs. Its normalized derivative is conformally symplectic, and a precise amplitude balance produces the finite normal symplectic cocycle. This structure supplies every fixed finite full-system composition; the uncomputed transverse multipliers still matter for infinite full-system residence.

## Actual four-port convention

The certified two-port map starts at

$$
x>0,\qquad z=0,\qquad \dot z>0,\qquad
\eta=\frac{p_x}{x^2}<0.
$$

After two subsequent zero crossings of \(z\), its actual endpoint has \(x<0\), \(p_x>0\), and \(\dot z>0\). The sector map \(g\) then applies the canonical coordinate reflection

$$
R_x:(x,p_x)\longmapsto(-x,-p_x)
\tag{1}
$$

to express the next datum with positive shear amplitude. This reflection is a symmetry of the restricted two-coordinate Hamiltonian. It has not been established as a symmetry of the full forty-five-coordinate Hamiltonian or its full Clifford coefficient.

Use the following outward coarsenings of the new certificate:

$$
I=[-0.96,-0.925],\qquad
g(I)\subset[-0.951542,-0.926224]\Subset I,
$$

$$
A\in[3.2128285,3.2584890],\qquad
S\in[2.5857689,2.6427200],\qquad
g'\in[0.0289035,0.0301535].
\tag{2}
$$

Here \(A\) is the positive two-port amplitude ratio, and \(S\) is its time multiplied by its initial positive amplitude. Exact canonical homogeneity gives \(g'=A^{-3}\). In particular, one may use

$$
3<A<4,\qquad 2<S<3,\qquad
0<g'\le d:=\frac{31}{1000}<1.
\tag{3}
$$

The unique fixed direction \(\eta_*\in I\), its global axial basin, and its finite-time oscillatory blowup are established in the channel note. The previously certified actual \(\eta_2\) belongs to this interval.

For the full system, take four actual subsequent ports. Its axial restriction is

$$
h=g^2,\qquad
B(\eta)=A(\eta)A(g\eta),\qquad
S_4(\eta)=S(\eta)+\frac{S(g\eta)}{A(\eta)}.
\tag{4}
$$

It ends with \(x>0\) and the original sign of \(\dot z\), so no full-system reflection is needed. The bounds imply

$$
9<B<16,\qquad \frac52<S_4<4.
\tag{5}
$$

At the fixed direction put

$$
a_*=A(\eta_*),\qquad b_*=a_*^2.
\tag{6}
$$

The actual four-port endpoint is the quartic dilation \(\mathcal D_{b_*}(q,p)=(b_*q,b_*^2p)\) of the starting point. Its literal logarithmic period is \(\log b_*=2\log a_*\). Every full normal object below uses this actual four-port segment.

## Full section and contact form

Work first on the unreduced zero-energy section, with all forty-four canonical pairs. An equivariant choice of port is the specified crossing of

$$
\psi(q,p)=\langle c,p_c\rangle=0.
$$

At every axial port, \(c=0\), \(p_c\ne0\), and \(X_H\psi=-\mu|p_c|^2<0\). The selected port neighborhoods distinguish these events from the additional zeros at radial extrema. Their finite compositions are therefore smooth full hitting maps. A local short flow to \(\langle e,c\rangle=0\) supplies the explicit forty-four canonical pairs from the preceding note.

Let

$$
\lambda=p\cdot dq,\qquad D=q\cdot p,\qquad
\beta_0=\lambda-\frac13dD,\qquad \omega=-d\beta_0.
\tag{7}
$$

Every zero-energy finite hitting map preserves \(\beta_0\) exactly. Choose the full symmetry-invariant amplitude

$$
R=|s|>0.
$$

It equals \(x\) on the positive axial port. The dilation field \(E=q\partial_q+2p\partial_p\) is tangent to the zero-energy section, and

$$
\beta_0(E)=0,\qquad \mathcal D_R^*\beta_0=R^3\beta_0.
$$

Consequently, in amplitude and shape coordinates \((R,\zeta)\),

$$
\beta_0=R^3\alpha(\zeta),\qquad
\omega=-3R^2dR\wedge\alpha-R^3d\alpha.
\tag{8}
$$

The shape section has dimension eighty-seven. Nondegeneracy of \(\omega\) gives

$$
\omega^{44}=132R^{131}dR\wedge\alpha\wedge(d\alpha)^{43}\ne0,
\tag{9}
$$

so \(\alpha\) is a contact form. This description retains orientation and every normal direction; it is not a reduction to the axial shape variable.

The actual full four-port map has the homogeneous form

$$
P_4(R,\zeta)=\bigl(R\mathcal B(\zeta),F_4(\zeta)\bigr).
$$

On the axial sector, \(\mathcal B=B\) and \(F_4\) restricts to \(h\). Exact preservation of (7) yields the full relation

$$
\boxed{F_4^*\alpha=\mathcal B^{-3}\alpha.}
\tag{10}
$$

On the one-dimensional axial shape line, \(\alpha=-d\eta/3\); hence \(h'=B^{-3}\). On the full contact distribution \(\mathcal C=\ker\alpha\), of dimension eighty-six, let \(N\) be the restriction of \(DF_4\). Differentiating (10), with both arguments in \(\mathcal C\), gives

$$
N^*\bigl(d\alpha|_{\mathcal C_{F_4\zeta}}\bigr)
=\mathcal B^{-3}d\alpha|_{\mathcal C_\zeta}.
\tag{11}
$$

The extra derivative of \(\mathcal B\) vanishes on these two contact arguments. Thus the normal derivative is conformally symplectic, with the exact multiplier \(\mathcal B^{-3}\).

## Balanced normal cocycle

After choosing compatible symplectic frames on the contact fibers, define

$$
C(\zeta)=\mathcal B(\zeta)^{3/2}N(\zeta).
\tag{12}
$$

Equation (11) says \(C\in\mathrm{Sp}(86,\mathbb R)\). At the actual fixed shape,

$$
N_*=b_*^{-3/2}C_*,\qquad
C_*=b_*^{3/2}N_*=a_*^3N_*.
\tag{13}
$$

This is the forty-three-pair normal cocycle. The axial canonical pair is the remaining pair in the full section.

There is also a direct unreduced formula. Let \(DP_4\) be the full fixed-energy derivative along the actual four-port fixed-shape segment, and use the constant endpoint dilation \(\mathcal D_{b_*}\) to compare its tangent spaces. Then

$$
C_{\mathrm{full}}
=b_*^{3/2}(D\mathcal D_{b_*})^{-1}DP_4
\in\mathrm{Sp}(88,\mathbb R).
\tag{14}
$$

The axial invariant pair and its symplectic orthogonal complement are preserved; the latter is (13). In constructing \(DP_4\), the full ninety-dimensional fixed-time Jacobi equation and the actual event projections are retained. No reflected two-port derivative is substituted for this four-port derivative.

For a finite sequence of full shape points \(\zeta_j\), let \(R_{j+1}=R_j\mathcal B(\zeta_j)\). The exact products satisfy

$$
N^{(n)}=N(\zeta_{n-1})\cdots N(\zeta_0),
\qquad
C^{(n)}=C(\zeta_{n-1})\cdots C(\zeta_0)
=\left(\frac{R_n}{R_0}\right)^{3/2}N^{(n)}.
\tag{15}
$$

The first product has conformal multiplier \((R_n/R_0)^{-3}\); the second is symplectic. Each finite balanced product has a continuous metaplectic lift for the quadratic normal dynamics. The metaplectic operator is unitary in \(L^2\). Its classical matrix norm, and the corresponding moment or derivative bounds, need not be uniformly bounded as the number of cycles grows.

## Forced symmetry multiplier

The invariant port and \(R=|s|\) make \(F_4\) equivariant under the full compact symmetry group. The normalized moment is

$$
j_K=R^{-3}J_K,
\qquad
j_K(F_4\zeta)=\mathcal B(\zeta)^{-3}j_K(\zeta).
\tag{16}
$$

At the axial fixed shape the physical \(SO(3)\) orbit has dimension three. Its tangent vectors lie in \(\ker\alpha\) and are fixed by \(DF_4\). Their moment duals have multiplier \(b_*^{-3}\). Thus \(N_*\) has the forced multipliers

$$
1\quad\text{and}\quad b_*^{-3},
\qquad\text{three pairs},
\tag{17}
$$

or, in the balanced matrix, \(b_*^{3/2}\) and \(b_*^{-3/2}\). This statement does not assume an absence of Jordan couplings at coincident multipliers.

Accordingly, a strict spectral-radius test on the entire balanced eighty-six-dimensional matrix would count known symmetry directions. The appropriate linear normal quotient first imposes the three moment differentials and quotients their rotation directions. It has dimension eighty. On it,

$$
N_{\mathrm{red}}=b_*^{-3/2}C_{\mathrm{red}},
\qquad C_{\mathrm{red}}\in\mathrm{Sp}(80,\mathbb R).
\tag{18}
$$

The axial limit has spatial stabilizer \(SO(6)\), so its residual quadratic moment condition remains. The eighty-dimensional linear quotient is not a declaration of a smooth fully reduced physical neighborhood.

A future actual four-port Jacobi calculation could test (18). A balanced multiplier \(\lambda\) gives a normalized multiplier and logarithmic growth rate

$$
\gamma=b_*^{-3/2}\lambda,\qquad
\frac{\log|\gamma|}{\log b_*}
=-\frac32+\frac{\log|\lambda|}{\log b_*}.
\tag{19}
$$

Strict \(|\lambda|<b_*^{3/2}\) for all remaining multipliers is a linear contraction criterion after the forced rotation pairs are removed. A multiplier above that threshold is a normal expansion; equality requires further analysis. No such multiplier enclosure is obtained from the one-dimensional estimate \(h'=B^{-3}\). The full contact-volume contraction in (10) likewise does not control every individual normal direction.

## Finite full-system iteration

The compact validated axial interval and its transverse four-port crossings have an open full shape neighborhood on which \(F_4\) is smooth. After shrinking that neighborhood, the strict bounds \(9<\mathcal B<16\) and \(5/2<S_4<4\) persist there. This is an existence statement for a sufficiently small full neighborhood, not a numerically enclosed normal radius.

Choose a uniform tube radius \(\delta>0\) and a finite Lipschitz constant \(K>1\) for this full map. If a full initial datum is at normalized distance \(e_0\) from its axial reference, then, while both iterates stay in this tube,

$$
e_n\le K^ne_0.
\tag{20}
$$

In particular, \(e_0\le\delta K^{-n}/2\) suffices for the first \(n\) compositions. The actual attached-tail perturbations from the preceding construction have \(e_0\le C_0\varepsilon^\nu\) for some \(\nu>0\). They therefore realize every fixed finite number of actual four-port cycles when \(\varepsilon\) is sufficiently small. A conservative growing count is obtained by choosing

$$
n\le
\frac{\nu\log(1/\varepsilon)+\log(\delta/(2C_0))}{\log K}.
\tag{21}
$$

This proves \(\forall n\,\exists\varepsilon_n\), and permits a count tending to infinity as \(\varepsilon\to0\). It does not prove that one fixed nonzero perturbation stays in the channel for all cycles.

For those finite full compositions, the amplitude and elapsed-time bounds are

$$
R_n>9^nR_0,\qquad
t_n-t_0<\frac4{R_0}\sum_{j=0}^{n-1}9^{-j}
<\frac9{2R_0}.
\tag{22}
$$

Every finite map preserves \(H,J_K\), the point isotropy, and the full canonical form. In particular, the original rank-one family retains its \(SO(5)\) stabilizer and its seventy-two-dimensional linear constraint slice. Its residual quadratic moment is preserved by the equivariant symplectic slice transport, as in the preceding note. It does not become the \(SO(6)\) axial-limit stratum at a finite nonzero perturbation parameter. No uniform regular slice chart across that stabilizer jump is assumed.

## Classical action

At an axial four-port point, \(D=q\cdot p=R^3\eta\). The exact zero-energy action identity gives

$$
W(t_0,t_n)=\int_{t_0}^{t_n}p\cdot\dot q\,dt
=\frac{R_n^3\eta_n-R_0^3\eta_0}{3}.
\tag{23}
$$

The global axial orbit has \(R_n\to\infty\) and \(\eta_n\in I\subset(-\infty,0)\). Therefore its action along the four-port sequence tends to \(-\infty\). At the fixed direction the action of one actual four-port cycle is precisely

$$
W_4(R)=\frac{\eta_*}{3}(b_*^3-1)R^3<0.
\tag{24}
$$

Thus the classical action does not have a finite improper endpoint value. A limiting or renormalized quantum phase is an additional construction; it is not supplied by the finite-cycle action formula.

## Actual Clifford cancellation

The inherited full Clifford coefficient has the form \(F(q)=F_1(s)+F_r(b)\). On the actual axial orbit, \(b=0\) and \(s=x e_s\), with a fixed orientation. Hence

$$
F(q(t))=x(t)M_s,\qquad M_s:=F_1(e_s),
\tag{25}
$$

where \(M_s\) is one constant matrix on the full Clifford fiber. No eigenprojection is taken. In the convention \(\dot U=-iF(q(t))U\), all its generators commute.

Let \(x_\eta(s)\) be the normalized two-port axial flight starting with positive amplitude one, and set

$$
\Theta(\eta)=\int_0^{S(\eta)}x_\eta(s)\,ds.
\tag{26}
$$

The finite transverse event and its compact smooth family make \(\Theta\) smooth on \(I\). Scaling the amplitude by \(R\) leaves this integral unchanged: the factor \(R\) in \(x\) cancels the factor \(R^{-1}\) in time.

The second two-port portion of the actual four-port axial flight has negative shear sign. Its integral is \(-\Theta(g\eta)\). This uses the reflection relation between the two actual restricted-sector trajectories, not an assertion that \(R_x\) conjugates the full operator. Thus the exact full-matrix result along this base orbit is

$$
\boxed{
U_4(\eta)=
\exp\!\left[-iM_s\bigl(\Theta(\eta)-\Theta(g\eta)\bigr)\right].
}
\tag{27}
$$

At the fixed direction,

$$
\boxed{U_4(\eta_*)=I.}
\tag{28}
$$

The cancellation is exact for the full Clifford matrix, even though the corresponding full normal Jacobi monodromy has not been computed.

For the actual axial orbit entering the certified interval, write \(\eta_m=g^m\eta_0\). The four-port phases are

$$
\theta_n=\Theta(\eta_{2n})-\Theta(\eta_{2n+1}).
$$

The contraction in (3) and bounded \(\Theta'\) imply

$$
|\theta_n|\le C d^{2n},\qquad
\sum_{n=0}^{\infty}|\theta_n|<\infty.
\tag{29}
$$

Consequently the actual four-port endpoint Clifford products converge in matrix operator norm:

$$
U^{(n)}=
\exp\!\left[-iM_s\sum_{j=0}^{n-1}\theta_j\right]
\longrightarrow
\exp\!\left[-iM_s\sum_{j=0}^{\infty}\theta_j\right],
$$

$$
\|U^{(n)}-U^{(\infty)}\|=O(d^{2n}).
\tag{30}
$$

This is stronger than a general boundedness statement for arbitrary matrix products. It is specific to the actual fixed-orientation axial orbit and its single matrix in (25).

The within-cycle factor remains phase dependent. At the limiting fixed shape, its initial generator is \(-iM_s\) because the normalized initial shear amplitude is one. If \(M_s\ne0\), its small-time matrix exponential is nonconstant, while the same phase repeats at arbitrarily late scaled cycles. Thus the four-port endpoint convergence does not give a single continuous-time matrix limit; on vectors annihilated by \(M_s\) the factor is of course constant. The original full \(SO(5)\) perturbations do not satisfy (25) identically, and their infinite residence has not been proved, so (30) is not an infinite-product statement for those perturbed trajectories.

The exact classical, Jacobi, contact, and Clifford statements above leave the infinite full quantum aperture and nonlinear remainder problem separate. No ambient attracting channel, quantum endpoint, or operator-domain conclusion is inferred here.
