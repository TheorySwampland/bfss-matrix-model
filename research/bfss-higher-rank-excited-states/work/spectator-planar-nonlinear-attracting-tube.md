# Spectator planar nonlinear attracting tube

Date: 2026-10-23. Batch: 081. Status: a full scalar nonlinear neighborhood of the oscillatory channel, with an exact asymptotic amplitude coordinate and a convergent complete Clifford endpoint transport on every trajectory in that neighborhood. The unit [ENTRY](../ENTRY.md) was read fully. The [complete normal cocycle certificate](spectator-planar-normal-cocycle-certificate.md), [full contact section](spectator-planar-oscillatory-normal-map.md), and [scalar symmetry map](spectator-planar-oscillatory-symmetry-map.md) are accepted inputs. No coefficient, trajectory, or interval certificate is rerun.

The certified forty-pair contraction supplies the missing nonlinear classical neighborhood. On the full normalized section, the only neutral directions are the three physical orientation directions. The other eighty-four directions contract in a suitable smooth metric. A sufficiently small neighborhood of the compact orientation orbit therefore has infinite forward residence under the actual four-port map. This conclusion is obtained in the ambient section, before imposing any singular moment reduction.

The lift back to the full section has one additional neutral amplitude coordinate. A convergent scalar cocycle straightens that coordinate exactly. Thus compact amplitude windows can be retained with summable padding while the transverse shape support contracts by a fixed factor. These are geometric support statements for the homogeneous quartic normal model. They do not construct an infinite quantum Poisson field or settle its endpoint domain.

## Full fixed orbit

Write \(F\) for the actual four-port shape map on the zero-energy section, and \(\mathcal B\) for its amplitude multiplier:

$$
P_4(R,\zeta)=\bigl(R\mathcal B(\zeta),F(\zeta)\bigr),
\qquad
F^*\alpha=\mathcal B^{-3}\alpha.
\tag{1}
$$

The amplitude is \(R=|s|>0\), and the shape section has dimension eighty-seven. Every map in (1) includes four actual cubic returns. No symmetry of the Clifford coefficient is used to replace this map by two returns.

Let \(\zeta_*\) be the fixed axial shape, and put

$$
b=\mathcal B(\zeta_*)=A(\eta_*)^2,
\qquad
9<b<16,
\qquad
d=b^{-3}.
\tag{2}
$$

The compact physical orientation orbit is

$$
\mathcal M=SO(3)\cdot\zeta_*\simeq SO(3)/D_3.
\tag{3}
$$

The spatial \(SO(6)\) fixes every axial point. Equivariance gives \(F|_{\mathcal M}=I\) and \(\mathcal B|_{\mathcal M}=b\). The orbit has dimension three. Its finite stabilizer and the residual spatial stabilizer are kept throughout.

At \(m\in\mathcal M\), let \(\mathcal C_m=\ker\alpha_m\), and let \(j=(j_1,j_2,j_3)\) be the normalized moment for the physical \(SO(3)\) action. Exact scalar conservation gives

$$
j(F\zeta)=\mathcal B(\zeta)^{-3}j(\zeta).
\tag{4}
$$

The three moment differentials have rank three on \(\mathcal C_m\). The full derivative \(D_mF\) preserves the filtration

$$
0\subset T_m\mathcal M
\subset\mathcal C_m\cap\ker dj_m
\subset\mathcal C_m
\subset T_m\Sigma_{\mathrm{sh}},
\tag{5}
$$

whose dimensions are \(0,3,83,86,87\). On its successive quotients, the induced maps are respectively

$$
I_3,\qquad N_{\mathrm{red}},\qquad dI_3,\qquad d.
\tag{6}
$$

The eighty-dimensional map \(N_{\mathrm{red}}\) is exactly the forty-pair physical quotient in the certificate. The last quotient follows from (1); the moment quotient follows from (4). Hence

$$
\det(\lambda-D_mF)
=(\lambda-1)^3(\lambda-d)^4
\det(\lambda-N_{\mathrm{red}}),
\qquad
\rho(N_{\mathrm{red}})<\frac{49}{64}.
\tag{7}
$$

Equation (7) determines the full spectrum, including possible off-diagonal extensions between the pieces of (5). In particular, eigenvalue one has algebraic multiplicity exactly three and already has the three-dimensional eigenspace \(T_m\mathcal M\). It is semisimple. There is no uncounted neutral moment or shape direction.

The spectral complement \(E_m^s\) of that eigenspace has dimension eighty-four and is invariant under \(D_mF\). It consists of the forty transverse pairs, the three moment-dual directions, and the remaining axial shape direction. It depends smoothly and equivariantly on \(m\) and on the accepted compact coefficient box. This construction is on the smooth ambient section; it makes no regularity assertion about the quotient of the residual \(SO(6)\) moment cone.

## Adapted metric and nonlinear contraction

Put \(L_m=D_mF|_{E_m^s}\). The strict uniform spectral bound in (7) allows the fixed choice \(q_0=4/5\). Starting with any smooth invariant positive metric on \(E^s\), define

$$
\langle v,w\rangle_{G_m}
=\sum_{k=0}^{\infty}q_0^{-2k}
\langle L_m^kv,L_m^kw\rangle.
\tag{8}
$$

The series and every fixed derivative converge locally uniformly. To see this without choosing eigenvectors, use a circle strictly between \(49/64\) and \(q_0\) in the resolvent formula for \(L_m^k\). The family and the coefficient box are compact, so the resolvent bound is uniform; differentiating it any fixed number of times preserves an exponential power bound. The resulting metric is smooth, positive, uniformly equivalent to the original one, and equivariant. Moreover,

$$
\|L_mv\|_{G_m}^2
=q_0^2\bigl(\|v\|_{G_m}^2-\|v\|^2\bigr)
\le q_0^2\|v\|_{G_m}^2.
\tag{9}
$$

An equivariant tubular chart identifies a neighborhood of \(\mathcal M\) with a neighborhood of the zero section in \(E^s\). The complement need not be orthogonal for this purpose. In these coordinates write

$$
F(m,v)=\bigl(m+f(m,v),L_mv+g(m,v)\bigr),
\qquad
f(m,v)=O(\|v\|^2),
\quad
g(m,v)=O(\|v\|^2).
\tag{10}
$$

The first expression is interpreted in a local chart on \(\mathcal M\), with parallel transport between nearby fibers in the second expression. There is no linear term in the first component because \(E^s\) is the invariant spectral complement. All second derivative bounds are uniform over the compact orbit and coefficient box.

Choose

$$
q_0=\frac45<q=\frac78<1.
\tag{11}
$$

After shrinking a single radius \(\delta>0\), the quadratic errors and the metric comparison in (10) give

$$
\|v'\|_{G_{m'}}\le q\|v\|_{G_m},
\qquad
d_{\mathcal M}(m',m)\le C\|v\|_{G_m}^2,
\qquad
0\le\|v\|_{G_m}\le\delta.
\tag{12}
$$

The same shrinkage ensures that every one of the four finite flights and every selected transverse event lies in its original smooth domain. Thus the first inequality is a genuine forward-invariance statement, and induction is now valid for one fixed nonzero initial perturbation:

$$
\boxed{
\|v_n\|_{G_{m_n}}\le q^n\|v_0\|_{G_{m_0}},
\qquad
\sum_{n\ge0}d_{\mathcal M}(m_{n+1},m_n)
\le C\|v_0\|_{G_{m_0}}^2.
}
\tag{13}
$$

The sequence \(m_n\) converges to \(m_\infty\in\mathcal M\), with

$$
d_{\mathcal M}(m_n,m_\infty)\le Cq^{2n}\|v_0\|_{G_{m_0}}^2.
\tag{14}
$$

This is nonlinear attraction to a rotated oscillatory shape in the full ambient section. The balanced symplectic dynamics may still have its thirty-six hyperbolic pairs. Those pairs do not contradict (12), because (12) concerns the normalized shape variables with their changing physical scale.

## Smooth asymptotic orientation

Define

$$
\pi(\zeta)=\lim_{n\to\infty}F^n(\zeta)\in\mathcal M.
\tag{15}
$$

Equations (13)–(14) prove convergence and \(\pi F=\pi\), with \(\pi|_{\mathcal M}=I\). The limit is smooth on a slightly smaller tube. An elementary derivative argument is useful here because a continuous asymptotic phase would not suffice for symbol cutoffs.

In (10), all derivatives of \(f\) involving only \(m\) are \(O(\|v\|^2)\), those with one \(v\) derivative are \(O(\|v\|)\), and the higher derivatives are bounded. The corresponding first derivative bounds for the stable component are \(D_m(L_mv+g)=O(\|v\|)\) and a uniformly contracting \(D_v\), after making the radius smaller if needed. For the iterated maps, the first derivative recurrence therefore has a bounded neutral part and an exponentially decreasing stable part. More explicitly, with any fixed \(q<\widehat q<1\), the bounds close in the form

$$
\|D m_n\|\le C,\qquad
\|D v_n\|\le C\widehat q^{\,n}.
\tag{16}
$$

Differentiate the recurrence once more. Every inhomogeneous stable term contains either \(v_n\), one derivative of \(v_n\), or a product containing such a factor. Every derivative of the increment \(m_{n+1}-m_n=f(m_n,v_n)\) has the same property. Induction on the derivative order gives, for each finite \(r\) and a slightly larger rate \(\widehat q_r<1\),

$$
\|D^r v_n\|\le C_r\widehat q_r^{\,n},
\qquad
\sum_{n\ge0}\|D^r(m_{n+1}-m_n)\|<\infty.
\tag{17}
$$

Possible factors polynomial in \(n\) are absorbed by enlarging the rate within \((q,1)\). This proves convergence in every fixed \(C^r\) norm, hence smoothness of \(\pi\). The same argument includes fixed coefficient derivatives.

At the zero section \(D\pi\) is the spectral projection onto \(T\mathcal M\). The constant-rank theorem consequently supplies smooth local coordinates \((\pi,v)\), with \(v\) in a rank-eighty-four bundle over \(\mathcal M\), in which the orientation coordinate is exactly fixed. These coordinates are support coordinates, not an asserted canonical transformation.

## Exact amplitude correction

Since \(\mathcal B\) is smooth and constant equal to \(b\) on \(\mathcal M\), the series

$$
\ell(\zeta)
=\exp\left(
\sum_{j=0}^{\infty}
\log\frac{\mathcal B(F^j\zeta)}b
\right)
\tag{18}
$$

converges to a positive function, with \(\ell|_{\mathcal M}=1\) and \(\ell=1+O(\|v\|)\). The derivative argument (16)–(17), together with constancy of \(\mathcal B\) on \(\mathcal M\), proves smooth convergence of the series in every fixed derivative order. Shifting its index gives the exact identity

$$
\ell(F\zeta)=\frac b{\mathcal B(\zeta)}\ell(\zeta).
\tag{19}
$$

Define the corrected amplitude

$$
\mathcal A(R,\zeta)=R\ell(\zeta).
\tag{20}
$$

Equations (1) and (19) give

$$
\boxed{
\mathcal A\circ P_4=b\mathcal A,\qquad
\pi\circ F=\pi.
}
\tag{21}
$$

Thus one may use \((\mathcal A,\pi,v)\) as full-section support coordinates. The neutral directions are precisely the corrected amplitude and the three orientation directions; the other eighty-four directions contract. The canonical form is still the original one and is not replaced by the coordinate product form.

For a fixed-shape central scale \(R_n^{\mathrm c}=R_0b^n\), the quantity

$$
\Lambda_n
=\frac{R_n}{R_n^{\mathrm c}}\ell(\zeta_n)
\tag{22}
$$

is exactly independent of \(n\). It is the appropriate compact amplitude coordinate when a quantum chart uses the deterministic central scale. The uncorrected ratio \(R_n/R_n^{\mathrm c}\) need not be invariant.

The actual distinguished axial trajectory also has a deterministic scale \(R_n^{\mathrm c}\), with

$$
D_n=\frac{R_n^{\mathrm c}}{R_0b^n}
\longrightarrow D_\infty>0.
\tag{23}
$$

For native amplitudes \(\lambda_n=R_n/R_n^{\mathrm c}\), the exactly fixed coordinate is now

$$
\Lambda_n=D_n\lambda_n\ell(\zeta_n).
\tag{24}
$$

The factors \(D_n\) and their inverses are uniformly bounded. Therefore the compact corrected-amplitude support remains in one compact native-amplitude interval. No reset of the trajectory or independently prepared packet is involved.

## Padded support

The stable estimate (12) gives fixed positive padding: a support tube of stable radius \(\delta_1<\delta\) maps into radius \(q\delta_1\). Choose the next plateau radius strictly between \(q\delta_1\) and \(\delta_1\). The gap is independent of the cycle number.

Retain the whole compact orientation orbit; there is then no orientation boundary. For the neutral amplitude, choose a compact interval \(I_0\Subset(0,\infty)\) in the invariant coordinate \(\Lambda\). Let \(\varepsilon_n=h/(R_n^{\mathrm c})^3\), and choose

$$
\sigma_n=c_\sigma\varepsilon_n^\alpha,
\qquad
0<\alpha<\frac12,
\qquad
\sum_{n\ge0}\sigma_n<\infty.
\tag{25}
$$

Successive support and plateau intervals may be chosen by adding a fixed multiple of \(\sigma_n\) to their two endpoints. The sum is made smaller than the original compact-window margin by choosing \(c_\sigma\) and \(\varepsilon_0\) sufficiently small. Since \(\Lambda\) is exactly invariant, the image of the \(n\)-th support lies inside the next plateau with amplitude gap comparable to \(\sigma_n\). Together with the fixed stable gap, this supplies the full classical support mapping condition used in the [quantum aperture criterion](spectator-planar-oscillatory-quantum-aperture.md).

Every finite flight, event map, amplitude correction, and coordinate chart used here is evaluated on a common compact normalized tube. Its fixed-order derivatives are uniformly bounded. The only growing cutoff derivatives in this construction are the declared powers of \(\sigma_n^{-1}\). This is a classical symbol-support conclusion. Bounds for the complete physical quantum transfer, its retained and discarded output, and its operator remainders remain an additional argument.

## Energy and moment

The construction extends to a small nonzero normalized scalar energy. On the union of nearby energy sections set

$$
e=\frac{H}{R^4}.
\tag{26}
$$

The same port is transverse, so its full hitting map is smooth in \(e\). Quartic homogeneity and exact energy conservation give

$$
e'=\frac e{\mathcal B(\zeta,e)^4}.
\tag{27}
$$

At \(e=0\), its derivative is triangular over the preceding shape derivative, with the one extra eigenvalue \(b^{-4}\). It is strictly stable. Repeating (8)–(21) in this enlarged shape space gives the same invariant tube, asymptotic orientation, and amplitude correction, with eighty-five stable directions before restriction to a fixed physical energy. The restriction \(R^4e=E\) is invariant and recovers the original fixed-energy section with forty-four canonical pairs.

For the scalar spectral shift \(E=\zeta h^{4/3}\), with \(\zeta\) in a fixed compact interval,

$$
|e_0|\le C\frac{h^{4/3}}{R_0^4}
=C\varepsilon_0^{4/3}.
\tag{28}
$$

It lies in the same geometric tube for sufficiently small \(\varepsilon_0\). This extension concerns the scalar energy parameter. The Clifford and quantum subprincipal terms are not discarded by it.

The complete physical moment \(J_K\) is conserved on each actual scalar flight. Every normalized moment obeys \(j_K'= \mathcal B^{-3}j_K\). Thus the tube may be intersected with the exact zero-moment equations, including the residual \(SO(6)\) equation whose leading term is

$$
J_6=Y^{\mathsf T}\Pi-\Pi^{\mathsf T}Y.
\tag{29}
$$

No smooth quotient of (29) is needed. All forty transverse pairs remain in the ambient construction. A nonzero perturbation with \(SO(5)\) point stabilizer keeps that stabilizer at every finite iterate, because the scalar flow and dilation are equivariant diffeomorphisms. Its normalized limit may have the larger \(SO(6)\) stabilizer without any finite-step identification of the two strata.

## Original entrance and full classical escape

The actual axial direction in the accepted interval converges to \(\eta_*\). It therefore enters the new tube after some finite number \(J\) of actual four-port cycles. The preceding finite maps are smooth local diffeomorphisms. Pulling the tube back through that fixed prefix yields an open full-coordinate neighborhood of the distinguished original entrance whose entire forward itinerary is defined. This uses the existing axial contraction and transversality, with no new trajectory calculation.

The tube may be shrunk so that the established scale and duration bounds persist:

$$
9<\mathcal B<16,\qquad
\frac52<S_4<4.
\tag{30}
$$

Every trajectory in it then has

$$
R_n>9^nR_0,\qquad
T=t_0+\sum_{n\ge0}\frac{S_4(\zeta_n)}{R_n}<\infty,
\qquad
\frac83<R_n(T-t_n)<\frac92.
\tag{31}
$$

The central compact four-port flight has nonzero configuration at every time. On a sufficiently small full tube that lower bound persists, together with a uniform upper configuration and momentum bound. Scaling gives

$$
\frac{c}{T-t}\le |q(t)|\le\frac C{T-t},
\qquad
|p(t)|\le\frac C{(T-t)^2}.
\tag{32}
$$

Thus there is a full nonlinear scalar finite-time escape neighborhood. The shape converges to the rotated fixed orbit, and (18) gives

$$
R_n=R_\infty b^n[1+O(q^n)],
\qquad
\zeta_n=\pi(\zeta_0)+O(q^n),
\qquad
R_\infty=R_0\ell(\zeta_0).
\tag{33}
$$

These are normalized asymptotics. They do not assert that the absolute coordinate difference from a discrete self-similar orbit tends to zero, since the physical amplitude grows.

## Smooth remaining clock

The actual remaining physical time has a smooth expression on the tube. At a port write

$$
\tau(R,\zeta)=\frac{\mathfrak t(\zeta)}R,
\qquad
\mathfrak t(\zeta)=
\sum_{n=0}^{\infty}
\frac{S_4(F^n\zeta)}
{\prod_{j=0}^{n-1}\mathcal B(F^j\zeta)}.
\tag{34}
$$

Use the empty product one when \(n=0\). The amplitude identity (19) rewrites this as

$$
\mathfrak t(\zeta)
=\ell(\zeta)^{-1}
\sum_{n=0}^{\infty}b^{-n}
S_4(F^n\zeta)\ell(F^n\zeta).
\tag{35}
$$

The iterated shape maps have bounded derivatives of every fixed order by (16)–(17). Thus the geometric factor \(b^{-n}\) makes (35) converge in every fixed \(C^r\) norm. The same formula holds with the enlarged variable \((\zeta,e)\) on nearby energy sections. It defines a positive smooth clock, uniformly comparable to \(R^{-1}\).

Inside each finite flight extend the clock by subtracting the elapsed physical time from its incoming value. The series identity matches the values at successive ports, so these definitions give one smooth function on the union of the full finite flight tubes. With \(H_H\) denoting the Hamiltonian vector field of the scalar quartic Hamiltonian,

$$
\boxed{
H_H\tau=-1,\qquad
\tau(\mathcal D_R(q,p))=R^{-1}\tau(q,p).
}
\tag{36}
$$

The second equality is the quartic time scaling. The first is an exact physical-time identity, not an approximate radial clock. It may be used in a subsequent scalar principal-current calculation; it alone supplies no bounded quantum clock operator or endpoint trace.

There is also a useful geometric separation from the pure planar endpoint manifold

$$
\mathcal P=\{s=p_s=a=p_a=b=p_b=0\}.
\tag{37}
$$

On the normalized central trajectory, \(s=xe_s\) and \(p_s\) is a fixed nonzero multiple of \(\dot x\,e_s\). The scalar equation for \(x\) has the factor \(x\) in its force. If \(x=\dot x=0\) occurred at a finite time, uniqueness would make \(x\) identically zero, contrary to its incoming value one. The compact normalized four-port path therefore has

$$
\inf_{\text{central four-port path}}
\bigl(|s|^2+|p_s|^2\bigr)>0.
\tag{38}
$$

This is a phase-space separation, even at a configuration crossing \(x=0\). After shrinking the full flight tube, it remains at a fixed positive normalized phase distance from \(\mathcal P\). The new oscillatory endpoint consequently differs from the pure planar endpoint. This separation does not by itself control any broader planar cover's side source or verify the hypotheses of an existing endpoint observation theorem.

## Full Clifford endpoint

Let \(\mathcal U_4(\zeta,e)\) be the complete finite Clifford transport along one actual scalar four-port segment. The coefficient is homogeneous of degree one in configuration, while the flight time scales inversely with amplitude. Therefore \(\mathcal U_4\) depends on normalized shape and normalized energy but not on the initial amplitude. Smooth finite-flow dependence makes it a smooth unitary matrix on the compact tube.

The accepted central cancellation gives \(\mathcal U_4(\zeta_*,0)=I\). By equivariance,

$$
\mathcal U_4(m,0)=I
\qquad (m\in\mathcal M).
\tag{39}
$$

Consequently the nonlinear contraction proves

$$
\|\mathcal U_4(\zeta_n,e_n)-I\|\le Cq^n.
\tag{40}
$$

The endpoint products, with their actual order retained, converge in matrix norm:

$$
\boxed{
\mathcal U_4(\zeta_{n-1},e_{n-1})\cdots
\mathcal U_4(\zeta_0,e_0)
\longrightarrow\mathcal U_\infty,
\qquad
\|\mathcal U^{(n)}-\mathcal U_\infty\|\le Cq^n.
}
\tag{41}
$$

Indeed a telescoping product of unitary factors differs from the identity by at most the sum of their distances from the identity, and the tail of (40) is geometric. The matrices need not commute. The conclusion keeps the entire inherited Clifford fiber and applies to full-coordinate nonlinear trajectories in the tube, including the finite nonzero perturbations that retain their \(SO(5)\) stratum.

This remains transport on a prescribed scalar trajectory. Within-cycle Clifford motion need not have a limiting value, and the diverging scalar action has not been removed. Equation (41) supplies neither a strong endpoint of the complete quantum propagator nor a quantum reducing sector.

## Scope

The new result closes the full nonlinear classical support condition left open by the earlier linear certificate. It also supplies the amplitude coordinate needed to describe that support in deterministic semiclassical charts. The constants \(\delta\) and the finite entrance length are proved to exist uniformly over the accepted coefficient box; no numerical radius or extra interval certificate is claimed.

An infinite physical quantum aperture still requires uniform finite-transfer symbol estimates on this tube, a nonzero inherited physical initial class, and control of every complete rest output with the original \(h\sqrt R\) source weight. A reconstructed infinite field must separately satisfy the original endpoint-domain and matching conditions. The homogeneous quartic model's unbounded scales do not establish uniform validity of the original BFSS normal approximation there. No higher-rank positive eigenvalue follows from the nonlinear classical tube.
