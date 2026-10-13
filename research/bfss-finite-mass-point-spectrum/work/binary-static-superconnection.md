# Static binary superconnection obstruction

## Result

The nonlinear instantaneous outer sea is not an exactly invariant fast band of the physical binary Hamiltonian, even after multiplication by an arbitrary scalar bosonic amplitude. There is an exact four-fast-fermion normal column that no derivative of that amplitude, or of its full central Clifford coefficient, can cancel.

Write $N=n+m$, $M=nm$, and let $P$ be the instantaneous outer fermion vacuum projection, tensored with the identity on the complete central Clifford module. Use the exact sea frame and physical kinetic rows from [Exact binary sea connection](binary-sea-connection.md). Decompose their off-diagonal multiplier as

$$
Z_\rho=R_\rho+R_\rho^*,
\qquad
R_\rho=R_{\rho,1}+R_{\rho,2},
\tag{1}
$$

where $R_{\rho,j}$ increases outer fermion number by $j$. The index $\rho$ includes the reconstructed orbit rows. If $\Pi_4$ selects exactly four outer excitations, then

$$
\boxed{\quad
\Pi_4HP
=\mathcal T_4
:=\frac12\sum_\rho R_{\rho,2}^{\,2}P.
\quad}
\tag{2}
$$

The Hamiltonian and projections in (2) are written in the sea frame. The right side is a multiplication operator. In particular (2) holds on arbitrary smooth $P$-valued sections, with unrestricted coordinate derivatives and arbitrary central-spin dependence.

At a scalar binary axis with $z=0$, differentiation is performed before evaluating the background, and the exact value is

$$
\boxed{\quad
\mathcal T_4^*\mathcal T_4
=\frac{56M(M+1)}{d^4}P.
\quad}
\tag{3}
$$

This is an exact pointwise statement about the full nonlinear sea and the actual Hamiltonian, not a coefficient of a truncated expansion. It follows that no nonzero sea-valued section can have a sea-valued Hamiltonian image on a neighborhood where $\mathcal T_4$ remains injective.

There is a rank-explicit open-patch version. Let $\delta$ be the total operator-norm distance from the scalar binary axis, divided by $d$, including the fast operator norm. There are absolute constants $c,C>0$ such that

$$
\|\mathcal T_4(x)-\mathcal T_4^{\rm ax}(d)\|
\le\frac{C\delta N\sqrt M}{d^2}.
\tag{4}
$$

Consequently, on

$$
\boxed{\quad
\delta\le c\frac{\sqrt{M+1}}N,
\qquad
\mathcal T_4^*\mathcal T_4
\ge\frac{cM(M+1)}{d^4}P,
\quad}
\tag{5}
$$

the obstruction is uniform. For balanced blocks $n,m\ge\kappa N$, with fixed $\kappa>0$, (5) is a fixed absolute operator-width tube, with constants depending only on $\kappa$. No assumption on $N/d^3$ is needed for (2)–(5), beyond the one-body cluster separation supplied by the small operator width.

Supersymmetry does not cancel this column. For every physical selected charge, the exact block Ward identity identifies it with the four-fast part of the charge's off-diagonal square. Positivity constrains the diagonal square and does not force this off-diagonal term to vanish. A further band construction must contain genuine four-fermion dressing or an equivalent matrix-valued differential structure. The result does not exclude a differently dressed band with a gap governed by $N/d^3$.

The unit's [ENTRY.md](../ENTRY.md) was reread in full. The connection-casimir subagent supplied the charge block identity and the covariant normal-column formula. The color contraction in (3) is the one explicitly derived in [Vacuum correction](binary-vacuum-correction.md#slater-acceleration); the new points are its exact nonlinear-sea interpretation, its independence from the scalar amplitude, and the operator-width estimate (4). No independent proof audit was commissioned.

## Exact static block

Use the residual-gauge-equivariant polar Spin frame constructed from the three separated one-body clusters. In that frame $P$ and outer number $\mathcal N_F$ are constant projections and operators. Let $Q=1-P$. The exact physical kinetic form, including the missing gauge momentum, is

$$
q_K=\frac12\sum_\rho\|(D_\rho+Z_\rho)\,\cdot\,\|^2.
\tag{6}
$$

Each $D_\rho$ has a scalar first-order principal vector field, is formally symmetric, and preserves $\mathcal N_F$. Its zeroth-order part retains the complete cluster-diagonal Spin connection and orbit-spin matrix. Each $Z_\rho$ is the off-diagonal quantization of a real one-body skew matrix and has only number changes $\pm1,\pm2$.

The exact transformed fermionic multiplier is

$$
F=E_{\rm sea}+F_{\rm out}^{\rm exc}+F_{\rm cent}^{\rm eff},
\qquad
F_{\rm out}^{\rm exc}\ge cd\mathcal N_F.
\tag{7}
$$

It preserves $P$. Denote the full physical bosonic potential by $V_B$. Put

$$
C_\rho=QZ_\rho P,
\qquad
D_{\rho,P}=PD_\rho P,
\qquad
D_{\rho,Q}=QD_\rho Q.
\tag{8}
$$

Direct block multiplication in (6) gives

$$
\boxed{
PHP
=\frac12\sum_\rho
 \left(D_{\rho,P}^{\,2}+C_\rho^*C_\rho\right)
 +(V_B+E_{\rm sea}+F_{\rm cent}^{\rm eff})P.
}
\tag{9}
$$

Thus the exact diagonal static term left by the sea transformation is the full central matrix plus the positive Born matrix $\frac12\sum C_\rho^*C_\rho$. It is not automatically scalar, and the negative scalar sea energy has not been subtracted from the physical Hamiltonian.

The corresponding normal block is

$$
\boxed{
QHP
=\sum_\rho C_\rho D_{\rho,P}+\mathcal S,
\qquad
\mathcal S
=\frac12\sum_\rho
 \left(D_{\rho,Q}C_\rho-C_\rho D_{\rho,P}
       +QZ_\rho^2P\right).
}
\tag{10}
$$

The difference $D_{\rho,Q}C_\rho-C_\rho D_{\rho,P}$ is multiplication. It differentiates the actual connection and reconstructed coefficients and includes their matrix commutator. Therefore $\mathcal S$ is the exact static normal column, while the first term in (10) retains every coefficient derivative.

Equivalently, with the notation of the sea-connection note,

$$
P\mathcal EP=0,
\qquad
Q\left(\mathcal E+\frac12\sum_\rho Z_\rho^2\right)P=\mathcal S.
\tag{11}
$$

The first identity follows because the covariant commutator of a number-preserving $D_\rho$ with $R_\rho$ changes number by $+1$ or $+2$, and its adjoint changes number by the opposite amount. Equation (11) does not say that $\mathcal E$ has a zero normal block.

## Charge identity

Let $\mathscr Q_v$ be the actual selected BFSS supercharge, after the exact slice, half-density transformation, and sea Spin transformation. Its cubic orbit-spin term, its slow curvature, and all slow derivatives are retained. Define its differential blocks by

$$
\mathscr A_v=P\mathscr Q_vP,
\qquad
\mathscr B_v=Q\mathscr Q_vP,
\qquad
\mathscr D_v=Q\mathscr Q_vQ.
\tag{12}
$$

The derivatives in these definitions act on the moving sea before the frame is fixed. On the physical equivariant core, the selected-charge identity $\mathscr Q_v^2=H$ gives

$$
\boxed{
PHP=\mathscr A_v^2+\mathscr B_v^*\mathscr B_v,
\qquad
QHP=\mathscr B_v\mathscr A_v+\mathscr D_v\mathscr B_v.
}
\tag{13}
$$

The averaged sixteen-charge identity gives the same formulas after averaging the right sides. No central Clifford trace is involved.

In general $\mathscr B_v$ is first order. The selected charge's Clifford principal coefficient need not preserve the outer sea subspace; its off-diagonal coefficient multiplies the retained derivative. Hence replacing $\mathscr B_v$ by its static multiplier changes both identities in (13). This is why the nonnegative expression $\mathscr A_v^2+\mathscr B_v^*\mathscr B_v$ cannot be reinterpreted as positivity of a separately frozen scalar sea Hamiltonian.

The physical four-fast Ward identity is

$$
\boxed{\quad
\Pi_4\left(\mathscr B_v\mathscr A_v
              +\mathscr D_v\mathscr B_v\right)
=\mathcal T_4.
\quad}
\tag{14}
$$

It holds for every selected physical charge. Supersymmetry therefore retains the column in (2); it does not impose its vanishing.

## Four-fast component

Since $D_\rho$ preserves $\mathcal N_F$, the covariant derivative term in (10) creates at most two outer excitations from $P$. The same is true of $C_\rho D_{\rho,P}$. The physical bosonic potential is scalar and (7) preserves $P$. Thus the only four-fast part is

$$
\Pi_4\mathcal S
=\frac12\Pi_4\sum_\rho Z_\rho^2P
=\frac12\sum_\rho R_{\rho,2}^{\,2}P.
\tag{15}
$$

A two-fast creation component is a scalar-coefficient pair creator; it contains no central Clifford generator. It follows that $\mathcal T_4$ is a four-creation tensor tensored with the identity on the entire central module. No choice of a central state can remove a nonzero value of this tensor.

The exact independence from a bosonic scalar amplitude can be stated directly. Write the scalar principal vector field of $D_\rho$ as $-iv_\rho\cdot\partial$. For any smooth nonzero scalar $\phi$ and any smooth sea-valued central section $\eta$,

$$
QH(\phi\eta)
=\phi\left[
 \sum_\rho C_\rho D_{\rho,P}\eta
 +\left(\mathcal S-i\sum_\rho
       (v_\rho\cdot\partial\log\phi)C_\rho\right)\eta
 \right].
\tag{16}
$$

The term changed by $\phi$ creates at most two outer fermions. Therefore

$$
\boxed{\quad
\Pi_4H(\phi\eta)=\phi\mathcal T_4\eta.
\quad}
\tag{17}
$$

This applies in particular to the normalized positive, non-Gaussian scalar ground state $\phi_b(z)$ of the nonlinear Dirichlet scaffold. Its slow derivatives are included in (16). Its scalar ground equation does not alter (17).

## Exact axis value

At

$$
b_e=c_eT_{n,m},\qquad b_r=0\ (r\ne e),
\qquad z=0,\qquad d=\sqrt{N/M}\,c_e,
\tag{18}
$$

the outer one-body matrix is the scalar cross-block matrix $d\Gamma^e$. Let $p^*$ create a positive-energy particle and $h^*$ a negative-energy hole. If $q$ runs through the trace-orthonormal basis of
$\mathfrak{su}(n)\oplus\mathfrak{su}(m)\oplus\mathbb RT_{n,m}$, set

$$
\gamma_r=P_+\Gamma^rP_-,
\qquad
E_{r,q}=p^*(\gamma_r\otimes\Delta_q)h^*,
\qquad r\ne e.
\tag{19}
$$

The exact first derivative of the outer Slater vacuum in a transverse slow direction is $-(2d)^{-1}E_{r,q}$ times that vacuum. Consequently the Hermitian momentum connection has increasing pair component $iE_{r,q}/(2d)$, with the consistent common choice of phase. Its square contributes $-E_{r,q}^2/(4d^2)$.

At (18), a fast-coordinate derivative mixes the central and outer one-body spaces and creates only one outer excitation. A longitudinal slow derivative does not change the outer polarization. The coefficients $A$ and $B$ of the reconstructed derivative vanish at the axis; its remaining orbit-spin generator is fast-central and also creates only one outer excitation. These statements use the full differentiated operator evaluated at (18), rather than a restriction made before differentiating.

It follows exactly that

$$
\boxed{\quad
\mathcal T_4^{\rm ax}
=-\frac1{8d^2}\sum_{r,q}E_{r,q}^2P.
\quad}
\tag{20}
$$

For completeness, the contraction leading to (3) can be summarized without choosing a central state. For $E(A)=p^*Ah^*$,

$$
\langle E(A)^2\Omega_F,E(B)^2\Omega_F\rangle
=2\left[(\operatorname{Tr}A^*B)^2
        -\operatorname{Tr}((A^*B)^2)\right].
\tag{21}
$$

The transverse triality matrices obey $\operatorname{Tr}(\gamma_r^*\gamma_s)=8\delta_{rs}$ and $(\gamma_r^*\gamma_s)^2=-I$ for $r\ne s$. Define

$$
S_1=\sum_{q,q'}(\operatorname{Tr}\Delta_q\Delta_{q'})^2,
\qquad
S_2=\sum_{q,q'}\operatorname{Tr}
 (\Delta_q\Delta_{q'}\Delta_q\Delta_{q'}).
\tag{22}
$$

Fundamental color completeness gives

$$
S_1=m^2(n^2-1)+n^2(m^2-1)+N^2=2M(M+1),
\qquad S_2=S_1.
\tag{23}
$$

For the latter identity, the map $X\mapsto\sum_q\Delta_qX\Delta_q$ acts by $m,n,N$ on the first child, second child, and relative-center color subspaces. Summing (21) therefore gives

$$
\left\|\sum_{r,q}E_{r,q}^2\Omega_F\right\|^2
=1024S_1+768S_2=3584M(M+1).
\tag{24}
$$

Multiplication by $(8d^2)^{-2}$ proves (3). The tensor contains no central generator, so the equality is an operator identity on every central Clifford state and remains valid after residual gauge equivariance is imposed.

## Operator-width persistence

Let $x^{\rm ax}(d)$ denote the scalar reference with the same separation $d$ as $x$. Define

$$
\delta(x)
=\frac1d\left[
 \sum_I\|b_I-b_I^{\rm ax}(d)\|_{\rm op}^2
 +\sum_{r\ne e}\|z_r\|_{\rm op}^2
 \right]^{1/2}.
\tag{25}
$$

Choose the common polar frame of the sea-connection note so that all coefficients are compared in a fixed outer/central Clifford space. No smallness of the many-body Spin unitary is assumed.

Let $\mathscr L_2(x)=(\ell_{k\rho}(x))$ be the rectangular coefficient matrix in

$$
R_{\rho,2}(x)=\sum_kc_k^*\ell_{k\rho}(x),
\tag{26}
$$

where each $\ell_{k\rho}$ is linear in outer creation operators. The resolvent and completely contractive Clifford argument from the previous note gives the Lipschitz refinement

$$
\|\mathscr L_2(x)\|+\|\mathscr L_2^{\rm ax}(d)\|
\le\frac{C\sqrt N}{d},
\qquad
\|\mathscr L_2(x)-\mathscr L_2^{\rm ax}(d)\|
\le\frac{C\delta\sqrt N}{d}.
\tag{27}
$$

Here is the rank dependence of the second estimate. On the fixed relative contours, the resolvent identity gives

$$
\|\mathcal R_x-\mathcal R_{\rm ax}\|
\le C\delta/d,
\qquad
\|U(x)-I\|\le C\delta.
\tag{28}
$$

Subtract the two Riesz formulas for the Kato coefficient. Every difference has one factor of size $O(\delta)$ and the same total $O(d^{-1})$ resolvent integral as before. The completely contractive Clifford coefficient bound supplies $\sqrt N$, rather than a sum over all central Clifford generators. For the reconstructed row, $A,B=O(\delta)$; its orbit generator has no pair-creation part at the axis, and conjugation by $U=I+O(\delta)$ gives its pair coefficient the same extra $\delta$. Finally $\|K_e^{-1}\|\le C/d$. This proves (27) for the complete physical collection of rows.

The uncontracted vacuum columns satisfy

$$
\sum_\rho\|R_{\rho,2}(x)P\eta\|^2
\le\frac{CNM}{d^2}\|\eta\|^2,
\qquad
\sum_\rho\|(R_{\rho,2}(x)-R_{\rho,2}^{\rm ax})P\eta\|^2
\le\frac{C\delta^2NM}{d^2}\|\eta\|^2.
\tag{29}
$$

These follow from the full-Fock row-square argument: there are $32M$ real outer Clifford generators, and the coefficient matrix bound is (27). They do not presume small vacuum overlap between the two Spin frames.

The creation row $\sum_kc_k^*(\cdot)_k$ has norm $\sqrt{k+1}$ on inputs of fermion number $k$. In particular, the row $\sum_\rho R_{\rho,2}\eta_\rho$ has norm at most $2\|\mathscr L_2\|$ on two-excitation inputs. Expand the difference of the squares in (2), use (27) for the outer row, and use (29) for the inner vacuum column. This gives

$$
\begin{aligned}
\|\mathcal T_4(x)-\mathcal T_4^{\rm ax}(d)\|
&\le\frac12\left\|
 \sum_\rho (R_{\rho,2}-R_{\rho,2}^{\rm ax})R_{\rho,2}P
 +\sum_\rho R_{\rho,2}^{\rm ax}
              (R_{\rho,2}-R_{\rho,2}^{\rm ax})P
 \right\|\\
&\le\frac{C\delta N\sqrt M}{d^2}.
\end{aligned}
\tag{30}
$$

Combining (30) with the exact smallest singular value in (3) proves (5). For very unbalanced blocks this argument gives a width proportional to $\sqrt{M+1}/N$; it does not claim a rank-independent width for every split.

## Consequence and remaining term

For every smooth sea-valued section $\psi=P\psi$ supported in a patch satisfying (5), (2) gives the exact estimate

$$
\boxed{\quad
\|\Pi_4H\psi\|^2
\ge c\int\frac{M(M+1)}{d^4}\|\psi(x)\|^2\,dx.
\quad}
\tag{31}
$$

All central states and all coordinate momenta are included. For a section not supported in the patch, the same lower bound holds for its image restricted to the patch, without inserting a cutoff into $H$.

If $H\psi$ is also sea-valued, then $\mathcal T_4\psi=0$, so $\psi$ vanishes on that patch. In particular, the positive nonlinear scalar ground state times the instantaneous outer sea and an arbitrary nonzero central coefficient cannot define an exactly invariant physical band there. This is an obstruction to that ansatz, not an obstruction to an interacting band with additional outer fermion components.

The scale of the required fermionic correction is already extensive. On four outer excitations, $cd\le F_{\rm out}^{\rm exc}\le Cd$, with adjusted absolute constants. Hence (5) also implies

$$
\|(F_{\rm out}^{\rm exc}|_Q)^{-1}\mathcal T_4\eta\|
\ge\frac{c\sqrt{M(M+1)}}{d^3}\|\eta\|.
\tag{32}
$$

For balanced blocks this has size $\lambda\sqrt M$, where $\lambda=N/d^3$. Equation (32) uses only the inverse outer fermion multiplier on its four-excitation sector. It is not an inverse of the full physical normal Hamiltonian and does not by itself bound the distance to its true spectral band.

The exact remaining problem is to control the static superconnection column

$$
\mathcal S
=Q\left(\mathcal E+\frac12\sum_\rho Z_\rho^2\right)P,
\tag{33}
$$

together with its diagonal Born matrix, $F_{\rm cent}^{\rm eff}$, and the retained covariant kinetic form. The scalar sea ground equation cannot cancel the four-fast part of (33). The selected-charge square provides the Ward identity (14), but no positivity argument sets its right side to zero. A viable nonperturbative construction must therefore retain or resum this matrix column, instead of treating the scalar sea ground state as a complete physical dressing. The desired actual gap at $d^3\ge CN$ and Physics Atlas #70 remain unresolved.
