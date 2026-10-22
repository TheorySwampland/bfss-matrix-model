# Spectator planar nonlinear side

Date: 2026-10-22. Batch: 075. Status: actual nonlinear expanding observables, a signed side decomposition, and its exact conversion to the outgoing radial clock; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The new inputs are the [full nonlinear block](spectator-planar-hyperbolic-block.md) and [whole-family coisotropy](spectator-planar-nonlinear-coisotropic.md). The accepted inputs are the [planar escape family](spectator-planar-c-escape.md) and [full one-way factorization](spectator-planar-one-way-flux.md). No previous trajectory, Hessian, certificate, or numerical spectrum is rerun.

The construction uses the complete forty-five-coordinate scalar Hamiltonian. Its projective block has eighty-nine phase coordinates, and adjoining the radial scale restores all ninety. In particular, the perpendicular variables and their momenta remain present. The result supplies a positive unstable-side current and a separate positive stable-side input current for the actual nonlinear flow.

## Actual projective block

Write

$$
H(q,p)=\frac12p^{\mathsf T}Gp+V_4(q),\qquad
A=\sqrt{\frac2{3\mu}},\qquad \rho=|c|,
\qquad
X=\frac{Aq}{\rho},\quad P=\frac{A^2Gp}{\rho^2}.
\tag{1}
$$

Here \(G\) is the full constant kinetic matrix and \(V_4\) is the actual quartic, with all couplings retained. On \(|X_c|=A\), put

$$
g=\frac{\langle X_c,P_c\rangle}{A^2},\qquad
V=V_{\log\rho}
=\frac1g\left(P-gX,-G\nabla V_4(X)-2gP\right).
\tag{2}
$$

For physical time \(t_{\rm phys}\), the exact relation is

$$
\dot\rho=\frac{\rho^2g}{A},\qquad
X_Hf=\frac{\rho g}{A}Vf
\tag{3}
$$

for every degree-zero projective scalar \(f\). Work in the uniform neighborhood of the full compact planar orientation orbit supplied by the block note, where \(1/2<g<3/2\).

That note constructs smooth equivariant bundle coordinates
\((\theta,s_{\rm st},u_{\rm un})\), of respective dimensions \(3,83,3\), simultaneously straightening the actual center-stable and center-unstable manifolds. The stable and unstable symbols below denote bundle variables, not physical shear or remaining time. In invariant positive bundle metrics set

$$
f_s=|s_{\rm st}|_s^2,\qquad f_u=|u_{\rm un}|_u^2,
\qquad \delta_*:=\frac{15-\sqrt{105}}{10}>0.
$$

On a sufficiently small uniform neighborhood they satisfy the exact nonlinear inequalities

$$
\boxed{
-11f_s\le Vf_s\le-\delta_*f_s,\qquad
f_u\le Vf_u\le5f_u.
}
\tag{4}
$$

The normal factors are exact: after straightening both invariant manifolds, their covariant equations are \(\nabla s_{\rm st}=A_s s_{\rm st}\) and \(\nabla u_{\rm un}=A_u u_{\rm un}\). Thus (4) has no additive forcing term from the opposite bundle. Fixed small stable and unstable widths can be chosen independently, provided their product block lies inside the common neighborhood. The constants are uniform on the entire compact orientation orbit, which contributes no orientation boundary.

## Expanding observable and escape family

The physical lift of \(\{f_u=0\}\) is the local eighty-seven-dimensional escape family \(\mathscr E\). On the full neighborhood, (3)–(4) give the coercive scalar estimate

$$
\boxed{
\frac{\rho}{2A}f_u\le X_Hf_u
\le\frac{15\rho}{2A}f_u.
}
\tag{5}
$$

This is an actual nonlinear observable. The function \(f_u\) vanishes quadratically on \(\mathscr E\); its three bundle components provide local defining functions with independent differentials there.

The coisotropy note proves, throughout this local family,

$$
(T\mathscr E)^\omega\subset T\mathscr E,
\qquad \dim(T\mathscr E)^\omega=3.
\tag{6}
$$

Its characteristic leaves preserve \(H\) and all physical moments. Locally one can choose three exactly Poisson-commuting canonical defining functions. Alternatively, degree-zero geometric defining components \(f_1,f_2,f_3\) have the exact identities

$$
\{f_i,f_j\}=\rho^{-3}\sum_k C_{ij}^{\,k}f_k,
\qquad Vf=Bf,
\tag{7}
$$

with smooth degree-zero coefficients. Equations (5) and (7) use the geometric metric; an arbitrary Darboux defining triple need not preserve its Euclidean growth bound. The same positive observable can be written in canonical definers with a transported positive metric on a finite patch. No uniform canonical chart at infinity is needed for the scalar side construction.

## Signed side

Choose a smooth nonnegative decreasing profile \(\vartheta\), equal to one on \([0,1]\) and zero on \([4,\infty)\). Fix \(a,b>0\) so that the closed block \(f_s\le4a^2,\ f_u\le4b^2\), including its padding, lies in the neighborhood of (4). Put

$$
\theta_s=\frac{f_s}{a^2},\quad
\theta_u=\frac{f_u}{b^2},\qquad
\chi=\vartheta(\theta_s)\vartheta(\theta_u).
\tag{8}
$$

Define the actual stable input and unstable output symbols by

$$
\begin{aligned}
j_{\rm in}
&=[-\vartheta'(\theta_s)]\frac{-Vf_s}{a^2}
\vartheta(\theta_u),\\
j_{\rm out}
&=[-\vartheta'(\theta_u)]\frac{Vf_u}{b^2}
\vartheta(\theta_s).
\end{aligned}
\tag{9}
$$

Both are smooth and nonnegative, and direct differentiation gives

$$
\boxed{
V\chi=j_{\rm in}-j_{\rm out},\qquad
X_H\chi=\frac{\rho g}{A}
(j_{\rm in}-j_{\rm out}).
}
\tag{10}
$$

For the transition weights

$$
\omega_s=[-\vartheta'(\theta_s)]\theta_s\vartheta(\theta_u),
\qquad
\omega_u=[-\vartheta'(\theta_u)]\theta_u\vartheta(\theta_s),
$$

the full nonlinear bounds (4) imply

$$
\boxed{
\delta_*\omega_s\le j_{\rm in}\le11\omega_s,
\qquad
\omega_u\le j_{\rm out}\le5\omega_u.
}
\tag{11}
$$

Flat profiles may be chosen with smooth square roots of both \(\vartheta\) and \(-\vartheta'\). On the respective transitions, \(-Vf_s/a^2\) and \(Vf_u/b^2\) are strictly positive smooth functions. Hence \(\chi,j_{\rm in},j_{\rm out}\) can be used with smooth positive square-root symbols. The companion [oriented quantum current](spectator-planar-oriented-side-flux.md) implements that quantization.

The signs are opposite at the two physical sides. Stable directions enter the block as physical time increases, while unstable directions leave it. Thus (10) does not make the whole side outgoing. Any further genuine cutoff \(\beta\) contributes its exact term

$$
V(\beta\chi)=\beta(j_{\rm in}-j_{\rm out})+\chi V\beta.
\tag{12}
$$

An additional stable or other incoming port remains an input. A transition outside the support controlled by (11) requires its own sign analysis or a retained source. A radial onset also gives a separate finite interface. No one of these terms is removed by naming an unstable face.

## Radial clock conversion

For comparison with the one-way operator, use canonical polar coordinates in the spin-three variable and denote the radial covector by \(p_\rho\). On the zero-energy outgoing branch write

$$
H=e_0^2q_0,\qquad q_0=p_\rho+k_0,
\qquad e_0^2\big|_{q_0=0}=\mu k_0,
\qquad k_0>0.
\tag{13}
$$

The tangential symbol \(k_0\) retains all forty-four tangential canonical pairs. Restrict any full scalar observable to the graph \(p_\rho=-k_0\). The Hamilton field on this graph, acting on the restricted function, is

$$
X_H=\mu k_0(\partial_\rho+H_{k_0}),
\qquad
V=\rho(\partial_\rho+H_{k_0}).
\tag{14}
$$

The radial derivative here includes the derivative of the substituted root. Indeed, the physical radial velocity is \(\mu k_0=\rho^2g/A\), which also verifies agreement with (3).

Use the inverse-radius clock \(t=A/\rho\), distinct from physical time, and the scalar one-way generator \(K_t=-\rho^2k_0/A\). The exact transport identity is

$$
\boxed{
\partial_t+H_{K_t}=-\frac\rho A V=-\frac1tV,
\qquad
(\partial_t+H_{K_t})\chi
=\frac1t(j_{\rm out}-j_{\rm in}).
}
\tag{15}
$$

Increasing physical forward time decreases \(t\). Equation (15) explains the sign reversal in the one-way current and contains no further radial-speed factor. The quantum companion keeps these zero-energy face symbols and treats the real spectral shift and matrix corrections separately; no such term is implicitly absorbed into this scalar identity.

## Finite exit or escape

Consider the sharp inner block \(\mathcal B_{a,b}=\{f_s\le a^2,f_u\le b^2\}\) at an initial radius \(\rho_0\). While a trajectory stays in this block, integrating (4) yields

$$
f_s(\rho)\le f_s(\rho_0)
\left(\frac\rho{\rho_0}\right)^{-\delta_*},
\qquad
f_u(\rho)\ge f_u(\rho_0)\frac\rho{\rho_0}.
\tag{16}
$$

The field is strictly inward at the stable side and strictly outward at the unstable side. If \(f_u(\rho_0)>0\), its first forward exit is through the unstable side, and it occurs no later than

$$
\rho_{\rm exit}\le
\rho_0\frac{b^2}{f_u(\rho_0)}.
\tag{17}
$$

The exit is at finite physical time. This conclusion classifies residence in the local block; the subsequent trajectory is not classified.

If \(f_u(\rho_0)=0\), invariance keeps it zero. The stable norm decreases, the full compact orientation variable stays available, and the trajectory remains in the block for all increasing \(\rho\). It has finite physical escape time \(T\), with

$$
\frac{2A}{3\rho_0}\le T-t_{{\rm phys},0}
\le\frac{2A}{\rho_0}.
\tag{18}
$$

Thus the nonlinear face geometry identifies the codimension-three escape family and its finite-radius transverse exit mechanism. It supplies no open basin of escape and no return classification after the exit.

## Uniform symbol and physical constraint

The block, metrics, and scalar profiles are homogeneous of degree zero under \((q,p)\mapsto(\lambda q,\lambda^2p)\). For each fixed admissible \(a,b\), compactness of the normalized support gives

$$
\left|\partial_q^\alpha\partial_p^\beta\chi\right|
\le C_{\alpha\beta}(a,b)\,
\rho^{-|\alpha|-2|\beta|},
\tag{19}
$$

and the same type of bound for the currents. The effective shell parameter is consequently \(h/\rho^3\). The constants in (19) depend on the fixed widths. No optimization over arbitrary shrinking widths depending on \(h\) is claimed.

All these scalar functions can be chosen invariant under \(SO(3)\times SO(6)\). In particular,

$$
\{J_\xi,\chi\}=\{J_\xi,j_{\rm in}\}
=\{J_\xi,j_{\rm out}\}=0.
\tag{20}
$$

The exact normalized identities \(V\mathcal E=-4\mathcal E\) and \(V\mathcal J=-3\mathcal J\) from the block note retain all physical conserved levels after restoring their radial weights. The side estimates hold on the full neighborhood and therefore restrict to \(H=J=0\) without a regularity assumption on that level. The actual \(SO(5)\) isotropy and its residual quadratic moment constraint remain present. These scalar estimates do not replace that singular geometry by an unconstrained symplectic quotient.

The common normalized radius is obtained by smoothness and compactness, without a numerical lower bound. The accepted attached trajectory enters this neighborhood sufficiently late because its normalized tail converges to the planar orbit; membership of its previously recorded finite cap is not certified here. The results are classical nonlinear geometry and the exact face symbols needed for the companion quantum calculation. They do not supply unrestricted nonlinear quantum propagation to the endpoint, eliminate stable incoming data, or impose an endpoint operator domain.
