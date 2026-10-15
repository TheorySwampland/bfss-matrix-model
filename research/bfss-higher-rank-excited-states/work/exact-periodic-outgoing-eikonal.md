# Exact periodic outgoing eikonal

Date: 2026-10-16. Batch: 048. Status: an exact smooth outgoing Lagrangian for the constrained radial subsystem, periodic in the fast angle, with uniform derivative bounds at its parabolic endpoint. The proof uses a parabolic invariant-manifold theorem with its hypotheses checked below; it does not identify a formal series with a solution. The quantum stationary transport and final physical Green comparison remain separate. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full for this batch.

The exact subsystem and smooth weighted remainder are inputs from [nonlinear mixed polarization](nonlinear-mixed-polarization.md#floquet-coordinate-and-fixed-action-coefficient). The companion [nonlinear transverse transport](nonlinear-transverse-flux-transport.md) supplies the other directions of the proposed physical continuation. The earlier compact-deformation notes are unchanged.

## Statement

In the actual canonical radial chart, write

$$
H(\theta,J,r,p)=h_0(J)+\frac{p^2}{4}-\frac{r^4}{21}
+R_5(\theta,J,r,p),\qquad w(r)=1,\quad w(p)=2.
\tag{1}
$$

Here $r=2b$, $p=p_b/2$, the fast angle has period $T$, and $R_5$ is the complete smooth remainder of weighted order at least five. Fix $J_0$ in the positive-action interval and put $\Omega=h_0'(J_0)>0$. There is a fixed $\delta>0$ and an exact solution

$$
\boxed{
S(\theta,r)=J_0\theta+\frac{2r^3}{3\sqrt{21}}+s(\theta,r),
\qquad H(\theta,S_\theta,r,S_r)=h_0(J_0),
}
\tag{2}
$$

for $0<r\le\delta$. The correction $s$ is periodic in $\theta$, smooth through $r=0$, and vanishes there. For every fixed finite derivative order,

$$
\begin{aligned}
|\partial_r^k s|&\le C_k r^{4-k},\\
|\partial_\theta^j\partial_r^k s|&\le C_{j,k}r^{5-k},\qquad j\ge1.
\end{aligned}
\tag{3}
$$

Bounds with negative exponents are merely upper bounds; smoothness gives stronger boundedness after enough derivatives. All constants are independent of an entry radius $r_0\downarrow0$. Its outgoing velocity is

$$
\dot r=\frac{r^2}{\sqrt{21}}(1+O(r)),
\qquad J-J_0=S_\theta-J_0=O(r^5).
\tag{4}
$$

This is a central real Lagrangian inside the exact constrained symplectic subsystem. It does not replace the full transverse quantum germ by that subsystem.

## Smooth blown-up equation

Set

$$
a=\frac2{\sqrt{21}},\qquad c=\frac1{\sqrt{21}},
\qquad p=a r^2+r^3w.
\tag{5}
$$

Solve the exact energy equation for $J=J_E(\theta,r,p)$ by $H_J>0$. After (5), it has the smooth form $J_E=J_0+r^5\mathcal J(\theta,r,w)$ for bounded $w$.

The smooth extension at $r=0$ is essential. It follows from the weighted Taylor vanishing of the original smooth $R_5$, rather than a pointwise remainder estimate alone. Substituting $p=r^2(a+rw)$ makes its terms of weight at least five divisible by $r^5$ with a smooth quotient. The same argument applies to its derivatives needed below. The exact polynomial physical Hamiltonian and smooth canonical construction supply every finite order required here.

Define the periodic leading coefficient

$$
P_5(\theta)=\left.r^{-5}R_5(\theta,J_0,r,a r^2)\right|_{r=0}.
\tag{6}
$$

The weighted Euler identity for the weight-five part gives

$$
\left.r^{-4}R_{5,r}\right|_{p=ar^2,r=0}
+2a\left.r^{-3}R_{5,p}\right|_{p=ar^2,r=0}
=5P_5(\theta).
\tag{7}
$$

In physical Hamilton time, differentiating (5) and using (7) gives

$$
\dot r=c r^2+O(r^3),\qquad
\dot w=-5c r w-5rP_5(\theta)+O(r^2),
\qquad \dot\theta=\Omega+O(r^5).
\tag{8}
$$

Every remainder here is smooth in $(\theta,r,w)$ near bounded $w$, with its corresponding derivative bounds. The coefficient $5c$ includes both the derivative of the leading $ar^2$ and the derivative of the factor $r^3w$; omitting the latter would change the graph problem.

Let $\overline P_5$ be the angular average, and choose

$$
w_0=-\overline P_5/c,
\qquad W_1'= -\frac5\Omega(P_5-\overline P_5),
\qquad \langle W_1\rangle=0.
\tag{9}
$$

Use $\theta$ as time and put $w=w_0+rW_1(\theta)+z$. The exact periodic system becomes

$$
\frac{dr}{d\theta}=\frac c\Omega r^2+r^3A(\theta,r,z),
\qquad
\frac{dz}{d\theta}=-\frac{5c}\Omega rz+r^2B(\theta,r,z),
\tag{10}
$$

with smooth periodic $A,B$. No infinite averaging or truncation of (10) is made.

## Exact invariant graph

The one-period map of (10) has the form

$$
F_1(r,z)=r+\beta r^2+r^3A_*(r,z),\qquad
F_2(r,z)=z-5\beta rz+r^2B_*(r,z),
\qquad \beta=Tc/\Omega>0.
\tag{11}
$$

Let $b_*=B_*(0,0)$ and shear $q=z-d_*r$, where $d_*=b_*/(6\beta)$. The quadratic jet in these coordinates is

$$
\widetilde F(r,q)=(r+\beta r^2,\ q-5\beta rq)+O(|(r,q)|^3).
\tag{12}
$$

The factor six is from the five in the transverse equation and the one from the longitudinal shear. The inverse map consequently has

$$
\widetilde F^{-1}(r,q)
=(r-\beta r^2,\ q+5\beta rq)+O(|(r,q)|^3).
\tag{13}
$$

Apply [Baldomá–Fontich–de la Llave–Martín, *The parameterization method for one-dimensional invariant manifolds of higher dimensional parabolic fixed points*, Theorem 2.1, pp. 837–838](https://zeus.maia.ub.es/dsg/2007/0717baldoma.pdf) to (13). Its indices are $N=M=2$: the differential is the identity, the second longitudinal derivative is $-2\beta<0$, the pure second longitudinal derivative of the transverse component is zero, and the mixed transverse derivative has spectrum $\{5\beta\}\subset(0,\infty)$. These are the theorem's nontrivial jet hypotheses. It supplies an exact invariant curve tangent to the $r$ axis, stable for the inverse map. For a $C^s$ map with integer $s>3$, its endpoint regularity is $C^{s-2}$; the smooth input gives a smooth curve. Inverting its first coordinate gives $q=O(r^2)$ and therefore $z=d_*r+O(r^2)$.

This application uses the complete map $F$. Polynomial jets identify its hypotheses, but the resulting curve satisfies exact invariance.

The relevant graph is locally unique among invariant $C^1$ graphs with bounded slopes. Indeed, for two graphs $Z_1,Z_2$, let $\Delta=Z_1-Z_2$ and $f_1(r)=F_1(r,Z_1(r))$. Since $\partial_zF_1=O(r^3)$ and $\partial_zF_2=1-5\beta r+O(r^2)$, invariance and bounded slopes give, after shrinking $\delta$,

$$
|\Delta(f_1(r))|\le(1-4\beta r)|\Delta(r)|.
\tag{14}
$$

Backward iterates $r_n=f_1^{-n}(r)$ tend to zero with $r_n\asymp1/(\beta n)$. Iteration of (14) makes its product tend to zero, proving uniqueness. This also makes the construction compatible with every inherited symmetry preserving the outgoing branch.

Flow the invariant curve over one fast period using the exact smooth system (10). Its return agrees by invariance, producing a periodic smooth graph

$$
p(\theta,r)=ar^2+r^3W(\theta,r),\qquad
W(\theta,r)=w_0+O(r).
\tag{15}
$$

The projection to $(\theta,r)$ is nonsingular for small $\delta$ because its radial derivative is $1+O(\delta)$ over one period. The leading value of $W$ at $r=0$ is the constant $w_0$, so every positive-order angular derivative of $W$ is $O(r)$. All these statements retain arbitrary fixed finite derivative orders from the smooth graph theorem and finite-time smooth flow.

## Lagrangian and action

The graph (15), together with $J=J_E(\theta,r,p(\theta,r))$, is an invariant two-dimensional surface inside the exact energy hypersurface. The nonzero Hamilton field is tangent to it. For any other tangent vector $Y$,

$$
\sigma(X_H,Y)=-dH(Y)=0.
\tag{16}
$$

Since these two vectors span its tangent plane, the surface is Lagrangian. Thus the pullback of $J\,d\theta+p\,dr$ is closed, or $\partial_rJ=\partial_\theta p$. Its fast-cycle action tends to $TJ_0$ as $r\to0$ and is constant in $r$, so no new angular holonomy is introduced.

More explicitly set

$$
s(\theta,r)=\int_0^r\bigl[p(\theta,u)-au^2\bigr]du.
\tag{17}
$$

This is periodic. Closedness and $J(\theta,0)=J_0$ imply $s_\theta=J-J_0$, while $s_r=p-ar^2$. Therefore (17) proves the exact Hamilton–Jacobi identity (2). It also gives $s=r^4\widetilde s(\theta,r)$ with smooth $\widetilde s$. The exact energy equation gives $J-J_0=r^5\widetilde J(\theta,r)$ with smooth $\widetilde J$, proving (3). In particular,

$$
s(\theta,r)=-\frac{\overline P_5}{4c}r^4+O(r^5),
\qquad
s_\theta=-\frac{P_5(\theta)-\overline P_5}{\Omega}r^5+O(r^6).
\tag{18}
$$

Uniqueness makes the associated surface invariant under the actual half-return and compact group lifts: their images are outgoing graphs with the same endpoint and asymptotic jet. Accordingly $s$ adds no new phase-line monodromy to the existing fast Bohr and Maslov condition. This is a statement about the scalar phase; the full Clifford transport remains that of the quantum construction.

## Entry estimate and scope

For $r_0=\epsilon L$, $h=\epsilon^3$, (3) implies

$$
\frac{s}{h}=O(\epsilon L^4),\qquad
\frac{s_r}{\epsilon^2}=O(\epsilon L^3),\qquad
\frac{s_\theta}{h}=O(\epsilon^2L^5)
\tag{19}
$$

on an entry shell comparable to $r_0$. At $L=h^{-1/30}$ all three quantities tend to zero. Higher differentiated versions follow from (3); no uncontrolled derivative of an entry-angle shift is used in obtaining these phase estimates.

The fixed small $\delta$ and all finite constants were chosen before $r_0$. The result therefore closes the exact central eikonal requirement in the transverse transport note. It does not by itself establish a periodic quantum amplitude, its longitudinal second-order remainder, the full physical FIO realization, or the final Green-pairing transfer. Those steps must use their own operator estimates. No reflected component, outgoing normal extension, or real-axis width has been selected here.
