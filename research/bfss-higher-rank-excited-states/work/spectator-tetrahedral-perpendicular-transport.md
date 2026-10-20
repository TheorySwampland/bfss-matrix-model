# Spectator tetrahedral perpendicular transport

Date: 2026-10-20. Batch: 064. Status: an exact classification of the complete perpendicular variational flow on a free spin-three escape family, a quantitative exterior bound, and a finite-flight comparison with the occupied fast bundles; the new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Accepted inputs are the [complete transverse tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), [Cartan scalar reduction](spectator-cartan-instability.md#physical-scalar-equation), [diagonal rotating frame](spectator-full-polarization-neighborhood.md#diagonal-cartan-equation), [tetrahedral feedback identity](spectator-tetrahedral-feedback.md), and [exact occupied fast fibers](spectator-fast-asymptotic-fiber.md). No unchanged coefficient, certificate, or diagnostic is rerun.

The new companion [normal dichotomy](spectator-free-c-normal-dichotomy.md) treats the other coordinates of the free escape family, including the actual physical moment constraint. The [thin channel flight](spectator-thin-channel-flight.md) supplies the finite returning trajectories used below.

## Result

Take a diagonal Cartan shear circle of energy \(E>0\), a radial spin-one coordinate \(w\), and the tetrahedral spin-three coordinate \(v\):

$$
S(t)=\frac r{\sqrt2}
\left(E_0\cos\theta+E_{2c}\sin\theta\right),
\qquad
\theta=\Omega t+\theta_0,\qquad
\Omega=\sqrt\kappa\,r,\qquad
E=\frac{3\kappa r^4}{4},
$$

$$
a=\sqrt{\frac{3\mu}{2}}\,w e_3,\qquad
c=\sqrt\mu\,v e,\qquad b=0,
\qquad
\ddot w=-kw^3-gwv^2,\quad
\ddot v=-gw^2v,
$$

$$
k=\frac{12\mu^2}{25},\qquad
g=\frac{12\mu^2}{35},\qquad
\frac12(\dot w^2+\dot v^2)+\frac k4w^4+\frac g2w^2v^2=E.
\tag{1}
$$

These are the actual zero-energy, zero-charge trajectories of the preceding tetrahedral construction. All thirty perpendicular coordinates and all thirty conjugate momenta form an invariant variational block along every trajectory (1).

Their coefficients depend on \(w\) and the shear phase, but **not on \(v\)**. In the exact free channel \(w=0\), this entire sixty-dimensional block has twenty-four elliptic pairs and six nonsemisimple parabolic pairs. In particular,

$$
\boxed{
\|\Phi_b(t,s)\|
\le C_E(1+|t-s|)
\qquad(w=0).
}
\tag{2}
$$

There is no exponentially growing perpendicular pair on this free escape family. The complete scalar system is nevertheless strongly unstable: the companion note gives six physical stable and six physical unstable directions with Gaussian-in-time growth or decay in the shear–spin-three block.

Thus the eighteen occupied perpendicular hyperbolic pairs cannot be carried to this free exterior simply by retaining their occupied names. The actual perpendicular dynamics changes along the energy-transfer route.

For a finite symmetric thin-channel flight at fixed energy, the opposite comparison is available. If its spin-three apex amplitude is \(V\), its complete perpendicular transfer differs from the same-energy occupied transfer by \(O_E(V^2)\). In particular an incoming selected unstable vector exits within angle \(O_E(V^2)\) of the transported unstable bundle; it is not rotated into the selected stable bundle by this small finite flight.

## Exact perpendicular equation

Total \(b\)-parity makes the perpendicular Hessian decouple from every other variational coordinate at \(b=0\). The tetrahedral identity \(Q_0(c)=0\) removes the full \(c^2b^2\) Hessian, regardless of the size of \(c\). Since

$$
\frac{8\mu}{25}|a|^2=kw^2,
$$

the remaining actual perpendicular stiffness is exactly

$$
M_b(t)=M_s(t)-kw(t)^2I.
\tag{3}
$$

For each spatial copy, the three off-diagonal matrices \(O_{ij}\) remain separate scalar blocks. In the shear angle, each one obeys

$$
y''+
\left[
a_0+a_1\cos2(\theta+\delta_j)-\mathcal W(\theta)
\right]y=0,
$$

$$
a_0=\frac14+\frac1{3\kappa},\qquad
a_1=-\frac14+\frac1{3\kappa},\qquad
\mathcal W(\theta)=\frac{k}{\Omega^2}w(t)^2.
\tag{4}
$$

Primes in (4) and below denote \(\theta\)-derivatives. For the remaining diagonal plane, put

$$
d=\frac2{3\kappa},\qquad
n_\theta=(\cos\theta,\sin\theta)^{\mathsf T}.
$$

Its exact equation is

$$
b_D''+
\left[dI+(1-d)n_\theta n_\theta^{\mathsf T}
-\mathcal W I\right]b_D=0.
\tag{5}
$$

With \(b_D=R_\theta Y\), \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), and \(D=\operatorname{diag}(0,1)\), this becomes

$$
X'=\mathcal B(\theta)X,\qquad
X=\binom{Y}{Y'},\qquad
\mathcal B=
\begin{pmatrix}
0&I\\
\mathcal W I+(1-d)D&-2J
\end{pmatrix}.
\tag{6}
$$

The accepted coefficient interval implies

$$
0<1-d,\qquad
\frac12\le a_0+a_1\cos2\theta\le d<1.
\tag{7}
$$

All changes between the displayed velocity coordinates and the actual canonical variables \(p_b=2\dot b\) are uniformly bounded with bounded inverses on a compact positive energy band.

## Free-channel classification

First set \(\mathcal W=0\). The scalar off-diagonal equation has a positive \(\pi\)-periodic coefficient \(V(\theta)\) satisfying \(0<V<1\). Here is a direct proof of strict ellipticity, without a numerical Floquet calculation.

Consider the homotopy

$$
y''+\lambda V(\theta)y=0,\qquad 0\le\lambda\le1,
$$

and let \(\Delta(\lambda)\) be the trace of its period-\(\pi\) monodromy. At \(\lambda=0\), direct differentiation of the integral equations for the two fundamental solutions gives

$$
\Delta(0)=2,\qquad
\Delta'(0)=-\pi\int_0^\pi V(\theta)\,d\theta<0.
\tag{8}
$$

For \(0<\lambda\le1\), an antiperiodic nonzero solution is impossible: integration by parts and the antiperiodic Poincaré inequality would give

$$
\int_0^\pi |y'|^2
=\lambda\int_0^\pi V|y|^2
<\int_0^\pi |y|^2
\le\int_0^\pi |y'|^2.
$$

A periodic nonzero solution is impossible as well. Integration of the equation forces it to change sign. Between two consecutive zeros within one period, on an interval of length at most \(\pi\), the Dirichlet Poincaré inequality gives the same contradiction. Therefore \(\Delta(\lambda)\) never reaches \(2\) or \(-2\) for \(0<\lambda\le1\). Equation (8) and continuity imply

$$
-2<\Delta(1)<2.
\tag{9}
$$

The two scalar Floquet multipliers are distinct complex conjugates of unit modulus, so the full scalar phase propagator is bounded for all positive and negative time. Compactness gives a uniform bound over the accepted \(\kappa\)-interval, and changing \(\delta_j\) only changes the phase origin.

For the diagonal equation, (6) is now a constant matrix \(\mathcal B_0\). Its characteristic polynomial is

$$
\det(\lambda I-\mathcal B_0)
=\lambda^2(\lambda^2+3+d).
\tag{10}
$$

The zero eigenspace has dimension one: \(Y'=0\) and \(DY=0\), so \(Y\) is proportional to \((1,0)\). Thus the double zero is one Jordan block of size two. The other two eigenvalues are the simple imaginary pair

$$
\lambda=\pm i\sqrt{3+d}.
$$

Consequently its propagator is bounded by \(C(1+|\theta-\sigma|)\). The periodic rotation back to \(b_D\) does not change that bound. For the period-\(\pi\) lab monodromy, the parabolic pair has multiplier \(-1\); it remains nonsemisimple.

Each spatial copy therefore contains three elliptic off-diagonal pairs, one elliptic diagonal pair, and one parabolic diagonal pair. Repeating the same five-pair block in all six copies proves the count and (2). In particular all sixty perpendicular Lyapunov exponents on this free family are zero; this statement does not apply to the other thirty phase directions.

## Large-channel propagation

The energy identity in (1) gives, on any interval on which \(|v|\ge R\),

$$
0\le\mathcal W(\theta)
\le\delta_R:=
\frac{2kE}{g\Omega^2R^2}.
\tag{11}
$$

The change in the first-order perpendicular matrix relative to the free channel has norm at most \(C\delta_R\). On a fixed compact positive energy band the constants below are uniform. Let \(L\) be the interval length in \(\theta\), and suppose \(R\) is large enough that \(\delta_R\le1\).

The bounded off-diagonal reference propagator and Duhamel's formula give

$$
\|\Phi_{\mathrm{off}}\|
\le C\exp(C\delta_R L).
\tag{12}
$$

For the complete block, the parabolic reference estimate gives

$$
u(\ell)\le C(1+\ell)u(0)
+C\delta_R\int_0^\ell(1+\ell-s)u(s)\,ds.
\tag{13}
$$

To bound this scalar Volterra inequality, replace it by equality with \(a=C\delta_R\). The majorant satisfies \(f''=a(f'+f)\), with \(f(0)\) and \(f'(0)\) bounded by constant multiples of \(u(0)\). Its two characteristic roots have positive maximum \(O(\sqrt{\delta_R})\). Equivalently, removing \(e^{a\ell/2}\) leaves a hyperbolic cosine and sine with frequency \(\sqrt{a+a^2/4}\). The elementary bound \(\sinh x\le xe^x\) then gives

$$
\boxed{
\|\Phi_b\|
\le C(1+L)\exp(C\sqrt{\delta_R}\,L)
\le C(1+L)\exp(C_E L/R).
}
\tag{14}
$$

This controls every perpendicular coordinate and momentum during an actual large-\(|v|\) passage. It neither bounds the length of that passage nor yields a uniformly bounded full return map: the preceding return theorem allows arbitrarily long passages near the exact free channel.

## Finite thin-flight comparison

Use the symmetric flight of the companion note at fixed \(E>0\):

$$
w(0)=A_V,\qquad
\dot w(0)=0,\qquad
v(0)=V,\qquad
\dot v(0)=0.
\tag{15}
$$

Here \(A_V>0\) is the unique solution of \(kA_V^4/4+gA_V^2V^2/2=E\), and \(A_V=A+O_E(V^2)\) with \(A=(4E/k)^{1/4}\). Both coordinates are even in time. The same argument also applies to the companion construction with \(w(0)=0\) and \(\dot w(0)=\sqrt{2E}\).

For small nonzero \(V\), its two neighboring spin-three zero crossings occur at

$$
t_\pm(V)=\pm T(V),\qquad
T(V)=T_0+O_E(V^2),
\tag{16}
$$

where \(T_0\) is finite and positive. The same-energy occupied reference is obtained by setting \(V=0\) in (15), keeping the same shear circle. Denote its spin-one coordinate by \(w_0(t)\), its occupied phase point by \(m_0(t)\), and its complete perpendicular propagator by \(\Phi_{b,0}\).

The exact equations are even in \(V\) for \(w\), and smooth dependence on initial data on a fixed finite interval gives

$$
\|w_V-w_0\|_{C^1([-T_0-1,T_0+1])}
\le C_E V^2.
\tag{17}
$$

Equations (3)–(6) therefore give the stronger coefficient comparison

$$
\|A_{b,V}(t)-A_{b,0}(t)\|\le C_E V^2.
\tag{18}
$$

There is no linear-in-\(V\) error from the spin-three motion, and no direct \(V^2\) spin-three coefficient either: the displayed error comes through the change in \(w\).

All propagators on the finite interval are bounded. Applying Duhamel's formula at the actual endpoints \(t_\pm(V)\) yields

$$
\boxed{
\left\|
\Phi_{b,V}(t_+(V),t_-(V))
-\Phi_{b,0}(t_+(V),t_-(V))
\right\|
\le C_E V^2.
}
\tag{19}
$$

The endpoint momenta satisfy \(|p_c(t_\pm)|=d_E|V|+O_E(V^3)\), with \(d_E=(\sqrt{k}A/\sqrt{\mu})d_*>0\), by the companion flight theorem. Thus the right side in (19) is also \(O_E(\eta^2)\) when \(\eta=|p_c(t_\pm)|\).

Let \(P_u(t),P_s(t)\) be the accepted smooth selected unstable and stable projectors of the occupied reference \(m_0(t)\). The middle projector is \(P_0=I-P_u-P_s\). Their invariance under \(\Phi_{b,0}\), followed by (19), gives

$$
\left\|
(I-P_u(t_+))\Phi_{b,V}(t_+,t_-)P_u(t_-)
\right\|
\le C_E\eta^2,
\tag{20}
$$

and the analogous estimate with \(u\) replaced by \(s\). The reference transfer restricted to either selected bundle has a uniformly bounded inverse on this finite interval. Hence, after reducing \(\eta\),

$$
\left|P_u(t_+)\Phi_{b,V}(t_+,t_-)\xi_u\right|
\ge c_E|\xi_u|,
\qquad \xi_u\in E^u(m_0(t_-)).
\tag{21}
$$

In particular,

$$
\frac{
\left|P_s(t_+)\Phi_{b,V}(t_+,t_-)\xi_u\right|
}{
\left|P_u(t_+)\Phi_{b,V}(t_+,t_-)\xi_u\right|
}
\le C_E\eta^2.
\tag{22}
$$

This is an actual variational matching statement for all thirty perpendicular pairs along the returning nonzero-\(c\) trajectory. It uses the occupied selected bundles at the two nearby reference phase points; it does not identify them with invariant bundles over an arbitrary spin-three trajectory.

## Fiber and metric scope

The exact nonlinear occupied fast fibers previously constructed lie in the invariant submanifold

$$
c=p_c=0.
$$

A nontrivial tetrahedral flight cannot meet that submanifold at any finite time. Its equation \(\ddot v=-gw^2v\) and uniqueness imply that \(v=\dot v=0\) at one time would force \(v\equiv0\). Consequently these flights do not join the existing exact fast fibers by an actual finite-time intersection. Equations (19)–(22) give the relevant nearby linear transfer, rather than such an intersection.

Likewise the all-perpendicular bound (2) at the free exterior does not extend the occupied fast-fiber theorem there. The disappearance of the occupied exponential pairs is a concrete reason an exterior construction needs new invariant information.

The flight theorem distinguishes a physical Euclidean \((c,p_c)\) collar from an energy-normalized collar. Quartic energy scaling uses

$$
c_{\mathrm{eff}}=E^{-1/4}c,\qquad
(p_c)_{\mathrm{eff}}=E^{-1/2}p_c.
$$

Thus a physical configuration-to-momentum amplification ratio is multiplied by \(E^{1/4}\) after this scaling. Selecting a smaller occupied energy cannot by itself create an arbitrarily large normalized exterior excursion. The finite-time comparison (19) holds in either fixed metric on a fixed positive energy band, but a claim about crossing a particular quantum annulus requires its actual normalized cutoff geometry.

For the double-turning flight (15), the companion's new first-zero enclosure gives \(1/2<d_*<27/50\). Its normalized apex-to-endpoint ratio tends, as \(V\to0\), to

$$
\mathcal A_*=\frac{\mu}{(4k)^{1/4}d_*},
\qquad
\mathcal A_*^2>\frac{625}{567}>
\left(\frac{26}{25}\right)^2.
\tag{23}
$$

Consequently these actual flights leave a normalized radius-\(\eta_{\mathrm{eff}}\) collar, reach radius greater than \((26/25)\eta_{\mathrm{eff}}\), and return to the same radius, for every sufficiently small \(\eta_{\mathrm{eff}}>0\) at fixed positive \(E\). The factor \(26/25\) comes from that new dynamical enclosure, not from energy scaling. It does not certify traversal of an arbitrarily larger annulus or the particular large overlap constant in an independently chosen quantum cutoff.

The Gaussian instability in the companion normal calculation, the polynomial perpendicular propagation here, and the finite thin-channel return all concern the complete scalar variational or classical flow in their stated regions. No coordinate or momentum derivative is deleted from the quantum operator, and none of these exact scalar families is asserted to define a quantum reducing subspace.
