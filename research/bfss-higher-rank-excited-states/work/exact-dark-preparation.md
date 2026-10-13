# Exact local dark preparation

Date: 2026-10-14. Status: a finite-dimensional exact preparation theorem for the divided contact evolution. It strengthens the first source correction in [the next-contact theorem](next-dark-passage-coefficient.md) to an exact zero of the selected outgoing block. It does not construct an exact BFSS eigenstate, remove another outgoing occupation, or establish a normalized angular packet theorem. The deduction awaits independent review.

## Result

Use the smooth finite-dimensional evolution

$$
ih\dot v=H_h^{\mathrm d}(t)v,
\qquad
H_h^{\mathrm d}=\Lambda(t)+hA(t)+h^2E(t)+h^3R_h(t),
\qquad
\Lambda=\bigoplus_\ell\lambda_\ell I_\ell
\tag{1}
$$

from the next-contact theorem. The coefficients and the required derivatives are uniformly bounded on a fixed interval. Let $k$ be the incoming block, $P$ an observed outgoing block, and $J:\mathcal D\to\mathcal E_k$ an isometry. Assume

$$
A(0)=0,\qquad A(t)J=0,\qquad
\delta(t)=\lambda_P(t)-\lambda_k(t)=\kappa t^2+O(t^3),
\qquad \kappa\ne0,
\qquad E_{Pk}(0)J=0.
\tag{2}
$$

The additional hypothesis is that the bright first derivative

$$
L=\dot A_{Pk}(0):\mathcal E_k\longrightarrow\mathcal E_P
\tag{3}
$$

is onto. Since $LJ=0$, its canonical right inverse

$$
B=L^*(LL^*)^{-1}
\tag{4}
$$

satisfies $LB=I_P$ and $J^*B=0$. The letter $B$ in this note denotes this right inverse, not the second-order Hamiltonian coefficient used in the earlier contact note.

Put $\rho=h^{1/4}$ and define the exact selected passage map

$$
\mathcal F_h=
P_PD_\Lambda(0,\rho)U_h^{\mathrm d}(\rho,-\rho)
D_\Lambda(-\rho,0)\big|_{\mathcal E_k}.
\tag{5}
$$

Then for all sufficiently small $h>0$ there is an exactly isometric incoming inclusion $\mathcal J_h:\mathcal D\to\mathcal E_k$ such that

$$
\boxed{
\mathcal F_h\mathcal J_h=0,\qquad
\mathcal J_h=J-hBD+O(h^{13/12}),
\qquad
D=\dot E_{Pk}(0)J.
}
\tag{6}
$$

In particular, the local long-pair amplitude can be made exactly zero by an $O(h)$ change of the physical incoming source. This holds even if the canonical coefficient $D$ is nonzero. It is stronger than canceling a finite asymptotic coefficient, but its meaning remains local and preparation-dependent.

## Bright passage

Let

$$
c_\kappa=3^{1/6}\Gamma(2/3)\operatorname{sgn}(\kappa)|\kappa|^{-2/3}.
\tag{7}
$$

The needed bright estimate is

$$
\boxed{\mathcal F_h B=c_\kappa h^{2/3}I_P+O(h^{3/4}).}
\tag{8}
$$

Here no assumption that $B$ is dark is made. Pass to the exact principal interaction frame. Its generator is

$$
K_h=A^{\mathrm I}+hE^{\mathrm I}+O(h^2),
\qquad
\int_{-\rho}^{\rho}\|K_h(t)\|\,dt=O(\rho^2+h\rho).
\tag{9}
$$

The norm of the entire Duhamel remainder after the first action is therefore $O(\rho^4+h\rho^3+h^2\rho^2)$. The first action of $hE$ costs $O(h\rho)$. Both are smaller than $h^{3/4}$ at the stated window. For the first $A$ action,

$$
A_{Pk}(t)B=tI_P+O(t^2),
\qquad
\mathcal F_hB=-i\int_{-\rho}^{\rho}
e^{i\Phi(t)/h}\bigl(tI_P+O(t^2)\bigr)\,dt
+O(\rho^4+h\rho),
\quad
\Phi(t)=\int_0^t\delta(s)\,ds.
\tag{10}
$$

Use the smooth exact phase coordinate $\tau=(3\Phi/\kappa)^{1/3}=t+O(t^2)$. Its transformed amplitude is $\tau I_P+O(\tau^2)$ and its endpoints are $\pm\rho+O(\rho^2)$. The full-line linear cubic moment is $ic_\kappa h^{2/3}$. Integration by parts bounds either omitted tail by $O(h/\rho)$; integrating the quadratic amplitude error absolutely costs $O(\rho^3)$. Hence

$$
\mathcal F_hB=c_\kappa h^{2/3}I_P+
O(\rho^3+h/\rho+\rho^4+h\rho),
\tag{11}
$$

which is (8). This argument retains the finite endpoints and does not estimate the quartic phase perturbation by its absolute size.

The block $\mathcal F_hB:\mathcal E_P\to\mathcal E_P$ is consequently invertible, with

$$
(\mathcal F_hB)^{-1}
=c_\kappa^{-1}h^{-2/3}\bigl(I_P+O(h^{1/12})\bigr).
\tag{12}
$$

The next-contact theorem for the canonical source gives

$$
\mathcal F_hJ=c_\kappa h^{5/3}D+O(h^{7/4}).
\tag{13}
$$

The same scalar $c_\kappa$ occurs in (8) and (13), since both leading terms use the linear cubic moment.

## Exact kernel graph

Define the incoming correction by the exact, finite matrix expression

$$
\eta_h=-B(\mathcal F_hB)^{-1}\mathcal F_hJ.
\tag{14}
$$

Then

$$
\mathcal F_h(J+\eta_h)=0,\qquad
J^*\eta_h=0,\qquad
\eta_h=-hBD+O(h^{13/12}).
\tag{15}
$$

The last exponent follows from both $h\cdot h^{1/12}$ in (12) and $h^{7/4-2/3}=h^{13/12}$ in the remainder of (13). Set

$$
\boxed{
\mathcal J_h=(J+\eta_h)(I_{\mathcal D}+\eta_h^*\eta_h)^{-1/2}.
}
\tag{16}
$$

Orthogonality $J^*\eta_h=0$ proves $\mathcal J_h^*\mathcal J_h=I_{\mathcal D}$ exactly. Equation (14) proves the exact zero in (6), and the normalization changes the inclusion by $O(h^2)$, below the error recorded there.

This is a kernel graph for the exact finite propagator. No convergence of a formal dressing series or asymptotic expansion to all orders is needed. The sharp finite endpoints can make $\eta_h$ oscillatory in $h$, so the assertion is the displayed norm estimate and exact formula, rather than a power series in integer powers of $h$.

More generally, any leading isometry $J_0$ with $LJ_0=0$ and $\|\mathcal F_hJ_0\|=O(h^r)$, $r>2/3$, admits the same exact construction with

$$
\|\mathcal J_{0,h}-J_0\|=O(h^{r-2/3}).
\tag{17}
$$

When $J_0^*B=0$, normalization is again exactly as in (16). Thus the mechanism is not tied to the vanishing of one particular contact coefficient.

## BFSS application

For the actual symmetric decorated triangle source of the next-contact note,

$$
L=\nu L_{P,\eta},\qquad
LL^*=2\lambda\nu^2I_P,\qquad
B=\frac{L^*}{2\lambda\nu^2},
\qquad \lambda=4
\tag{18}
$$

at equal unit spacing. Equations (2) are the complete contact cancellation together with the specified divided preparation. Therefore (6) applies to that finite evolution with all decorated fast and Cartan coefficients retained. Its first correction $-hBD$ is exactly the preparation correction previously written at first order.

To return to the stated physical finite-ray convention, restore the exact within-block transport $U(t)$ and divided endpoint unitary $T_h(t)$. The incoming source is

$$
U(-\rho)T_h(-\rho)D_\Lambda(-\rho,0)\mathcal J_hc.
\tag{19}
$$

The corresponding outgoing extraction includes $T_h(\rho)^*U(\rho)^*$ and the principal phase. Equation (6) is exact for this pair of preparation and extraction maps. Replacing those maps with bare occupation projections defines a different experiment and does not preserve the zero assertion.

If a compact group acts on the entire finite evolution, commutes with its block projections, and $J$ is equivariant, then (3)–(16) are equivariant as well: adjoint, positive inverse, propagator and inverse square root all commute with that action. This preserves any stabilizer representation already present in the source. It does not provide a global Spin(9) packet evolution unless the finite-ray construction has first been lifted and compared to that physical evolution.

## Limitation

The selected observation in this note is only the long-pair block $P$. Other outgoing occupations can remain nonzero. The right inverse in (4) does not give a right inverse for their joint observation map; its surjectivity must be established separately and can fail by dimension alone.

The input is deliberately chosen using the complete finite-window propagator. A stationary eigenfunction cannot be assigned that incoming correction independently at each crossing. Its global matching, other passages, angular restrictions and square-integrability remain constraints. Thus (6) obstructs a uniform positive bound on this one local observation over all nearby preparations, but proves neither point spectrum nor its absence. A useful global transmission argument must use additional outgoing observations or compatibility of the incoming data along their full physical history.
