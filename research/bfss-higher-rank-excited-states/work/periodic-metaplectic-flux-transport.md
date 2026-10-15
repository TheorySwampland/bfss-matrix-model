# Periodic metaplectic flux transport

Date: 2026-10-16. Batch: 049. Status: actual periodic quadratic and full finite-fiber transport, a positive Liouville half-density, and longitudinal derivative estimates for the first mixed-cubic interaction. This closes the periodic-transport derivative requirement of the preceding transport reduction. The physical graph realization and differentiated entry comparison are supplied separately. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full for this batch.

Inputs are the exact [outgoing eikonal](exact-periodic-outgoing-eikonal.md), the complete Hessian and moment estimates in [nonlinear transverse flux transport](nonlinear-transverse-flux-transport.md), and the complete periodic entry primitive in [growing tube profile transfer](growing-tube-profile-transfer.md#periodic-correction). All statements retain the 25 massive modes, seven flat modes, fixed ordinary representation, and entire Clifford fiber. No Clifford eigenspace is selected.

## Statement and boundary

Put

$$
h=\varepsilon^3,\qquad r_0=\varepsilon L,\qquad
L=h^{-1/30},\qquad r_0\le r\le\delta,
\qquad d\mathfrak m=\frac{\varepsilon\,dr}{r^2}.
\tag{1}
$$

The fixed small $\delta$ is independent of $r_0$. The exact outgoing graph has velocities $v_r=c_*r^2(1+O(r))$, $v_\theta=\Omega+O(r^5)$, where $c_*=1/\sqrt{21}$. Coefficients are smooth and periodic in $\theta$ through $r=0$ after the stated weighted substitutions. The boundary profile is independent of $\theta$ in the prepared periodic chart, with the accepted bounded scaled Schwartz seminorms. This chart includes the entire order-four primitive, including its linear Clifford term. The exact correction below changes that boundary by a small, retained angular factor.

After removing the longitudinal phase and separating the scalar Liouville factor, let $v_2$ be the exact quadratic and central matrix transport. In any fixed finite set of the transported polynomial-moment norms,

$$
\begin{aligned}
\|\partial_r v_2\|&\le C(r^{-1}+\varepsilon^{-1}),\\
\|\partial_r^2 v_2\|&\le C(r^{-2}+\varepsilon^{-2}),\\
\|\partial_r^3 v_2\|&\le C\left[(r^{-1}+\varepsilon^{-1})^3
+r^{-4}+\varepsilon^{-1}r^{-3}\right].
\end{aligned}
\tag{2}
$$

The same estimates hold after restoring the exact periodic metaplectic factor and the matched finite-fiber micromotion. They also include the connection of the transverse dilation. The full mixed-cubic first interaction $v_1$ satisfies the estimates below; in particular,

$$
\left\|\frac{h^2}{\varepsilon^4}\partial_r^2(v_2+v_1)
\right\|_{L^2(d\mathfrak m)}=O(L^{-1/2})=o(1).
\tag{3}
$$

The analogous terms with two angular derivatives or one radial and one angular derivative are $o(1)$. A third radial momentum has

$$
\left\|\frac{h^3}{\varepsilon^4}\partial_r^3v_2
\right\|_{L^2(d\mathfrak m)}
\le C\left(\varepsilon L^{-7/2}+\varepsilon^2L^{-1/2}\right)=o(1).
\tag{4}
$$

The estimate for $v_1$ is smaller and is stated below. These are estimates for the actual finite-correction transport with its complete smooth remainder, not for a truncated central trajectory.

## Canonical correction

The variables $Z=(\sqrt r\,x,p_x/\sqrt r)$ are canonical on the massive transverse fiber, while $Y=(c,p_c/r)$ is not. Introduce instead

$$
W=(\sqrt r\,c,p_c/\sqrt r)=\sqrt r\,Y,\qquad X=(Z,W).
\tag{5}
$$

The complete variational equation in $\tau=\log r$ then has the genuinely Hamiltonian form

$$
X'=[A_0+rA_1(\theta)+r^2A_2(\theta,r)]X,
\quad
A_0=A_m\oplus
\begin{pmatrix}\tfrac12I&\sqrt{21}G_c\\0&-\tfrac12I\end{pmatrix}.
\tag{6}
$$

Both mixed blocks are $O(r)$ in these variables. Every coefficient belongs to the symplectic Lie algebra. The flat block has eigenvalues $\pm1/2$; the forward moment estimate continues to use the original $Y$ scaling and does not assume a bounded full canonical group.

Let $C$ be the periodic zero-mean Hamiltonian matrix solving

$$
C_\theta=\frac{c_*}{\Omega}
(A_1-\langle A_1\rangle).
\tag{7}
$$

The exact substitution $X=e^{r^2C(\theta)}\widetilde X$ gives

$$
\widetilde X'=[A_0+r\langle A_1\rangle
+r^2\widetilde A_2(\theta,r)]\widetilde X.
\tag{8}
$$

Indeed, $\theta'=\Omega/(c_*r)+O(1)$, so differentiating $r^2C$ produces the required order-$r$ oscillation; all other exact exponential terms belong to the retained smooth $r^2\widetilde A_2$. This averages the single full Hamiltonian matrix. Averaging the two mixed blocks independently would not establish symplecticity.

Writing $K=-\mathbb JC$, the corresponding physical quadratic generator is

$$
g=\tfrac12r^3q^TK_{qq}q+r^2q^TK_{qp}p
+\tfrac12rp^TK_{pp}p,
\qquad q=(x,c),\quad p=(p_x,p_c).
\tag{9}
$$

Its exact Hamilton flow also changes the longitudinal momenta by the integrals of $-g_\theta$ and $-g_r$. Thus it extends the fiber map canonically. The dilation (5) has its own extension

$$
\Pi_r=p_r-\frac{x\cdot p_x+c\cdot p_c}{2r}.
\tag{10}
$$

Quantize (9) by the exact metaplectic unitary $M=\exp(-ig^w/h)$. For $a=r,\theta$, its full longitudinal connection is

$$
M^*(hD_a)M=hD_a-
\int_0^1 M_s^*(\partial_ag)^wM_s\,ds,
\qquad M_s=e^{-isg^w/h}.
\tag{11}
$$

There is no omitted longitudinal term. Real quadratic Weyl generators preserve the Schwartz space, and quadratic commutators and conjugations are exact. All operator identities here can first be read on that common space and then on the finite moment domains used in the estimates.

The lift $M$ is periodic because it is the exponential of the same periodic quadratic generator, continuously based at the identity as $r\to0$. It creates no additional metaplectic sign.

## Size of the correction

The accepted exact forward flow gives polynomial moments at the scales

$$
x_{\rm even}=O(\sqrt{h/r}),\quad p_{\rm even}=O(\sqrt{hr}),
\qquad x_{\rm odd},c=O(\varepsilon),\quad
p_{\rm odd},p_c=O(r\varepsilon).
\tag{12}
$$

The sharper flat momentum and odd displacement estimates in the preceding note are preserved. The loose bounds (12), valid since $r\ge\varepsilon L$, suffice here. In the canonical variables every fixed product is consequently controlled by the scale $\sqrt h+\sqrt r\,\varepsilon$. Put

$$
N(r)=1+\frac r\varepsilon,\qquad
\chi(r)=r^2N(r)=r^2+\frac{r^3}{\varepsilon}.
\tag{13}
$$

The generator $g^w/h$ has moment norm at most $C\chi(r)$. At entry its massive, mixed, and flat blocks respectively have sizes

$$
r_0^2,\qquad r_0^2\sqrt L,\qquad r_0^2L.
\tag{14}
$$

In particular the full correction is generally $O(\varepsilon^2L^3)$, rather than $O(r_0^2)$. The allowed $r^3c^2/h$ term gives this larger flat-sector contribution. At the chosen $L$ it is $O(h^{17/30})$. All fixed angular derivatives of the entry discrepancy have this bound, because $\chi(r_0)\to0$ and powers of the quadratic generator are controlled by the assumed fixed higher seminorms.

At fixed outer radius $\chi(r)$ need not be small. The exact unitary is retained there. Its classical matrix changes odd/flat positions by $O(\varepsilon r^2)$ and momenta by $O(\varepsilon r^3)$, within the accepted tube estimates.

Let $\psi(\theta,r;r_0)$ be the fast characteristic footpoint at entry. The characteristic bounds proved below imply

$$
\|\partial_r^2[(M(r_0,\psi)-I)v_0]\|
\le C\frac{\chi(r_0)}{r^4}.
\tag{15}
$$

The isolated contributions of (14), after multiplication by $h^2/\varepsilon^4=\varepsilon^2$ and integration in $d\mathfrak m$, are respectively $O(L^{-5/2})$, $O(L^{-2})$, and $O(L^{-3/2})$. Thus the larger flat transient is harmless, but must not be identified with the massive estimate.

## Full finite fiber and monodromy

The normalization of the order-$h$ term is essential. The accepted transfer already includes the exact scalar Bohr/Maslov and full Clifford core-orbit transport; its post-gauge operator is $\varepsilon^{-1}D_\theta+K_4(\theta)+R_{\ge5}$, as displayed in growing tube profile transfer. There is no remaining weight-three order-$h$ constant on the core. The complete central order-$h$ coefficient, including the induced fixed-representation connection, therefore starts with $rF_1$; the order-$h^2$ bounded remainder is separate. The periodic order-four primitive vanishes on the core and preserves this normalization. An arbitrary unremoved constant matrix would not satisfy the lemma below.

After the accepted core Clifford gauge, the central finite-dimensional transport has $F(\theta,r)=rF_1(\theta)+O(r^2)$. Its leading mean is retained. For a precise periodic construction set $A=F/v_\theta$ and solve the frozen-radius equation

$$
i\partial_\theta W=A W,\quad W(0,r)=I,\quad
H(r)=W(T,r),\quad D(r)=\frac iT\operatorname{Log}_{\rm pr}H(r).
\tag{16}
$$

The accepted core holonomy is the identity, so the principal logarithm is smooth for small $r$. Then $P_b=W e^{i\theta D}$ is periodic and unitary. Fix its constant right-unitary freedom by $\langle\operatorname{Log}_{\rm pr}P\rangle=0$. The implicit function theorem applies near the identity because the derivative with respect to that constant skew-Hermitian matrix is the identity. This normalization is unique near the identity and gives

$$
P=I+rP_1+O_{C_\theta^m}(r^2),\qquad
(P_1)_\theta=-i(A_1-\langle A_1\rangle),
\qquad P_r=O(1),\quad P_{rr}=O(1).
\tag{17}
$$

The complete linear Clifford part of the accepted entry primitive solves exactly the same zero-mean equation: see growing transfer (2), (12), and the weight-four operator's full linear Clifford coefficient. Thus the resummed entry factor agrees with $P$ through order $r$. Their angular discrepancy is $O(r_0^2)$, not $O(r_0)$.

Under the actual radial motion, the remaining matrix generator in $\tau$ is

$$
B_f=B_{f,0}+rB_{f,1}(\theta)+O(r^2),\qquad
B_{f,0}=\langle F_1\rangle/c_*.
\tag{18}
$$

The term $-irP^*P_r$ is included here. A periodic matrix exponential of order $r^2$, with primitive as in (7), removes the oscillation of $rB_{f,1}$ and retains its mean and full $O(r^2)$ remainder. Noncommuting matrix terms are included in that remainder. This unitary commutes with the scalar metaplectic factor because they act on different fibers.

The mean $D(r)$ is generally nonzero. Erasing it with a periodic gauge would be a genuine Floquet obstruction. Nothing here erases it or selects a Clifford eigenvector. There is also no requirement that a radial characteristic return its amplitude after one fast period: it ends at a different radius. Periodic boundary data instead determine a periodic solution of the transport equation on the outgoing cylinder.

All primitives are chosen with zero mean. The normalized logarithm construction and uniqueness commute with inherited conjugations, stabilizer actions, and half-return shifts. Therefore the previously imposed scalar, Maslov, and finite-isotropy conditions persist without a new phase or eigenseed.

## Characteristic and Liouville density

Write

$$
\frac{v_\theta}{v_r}=\frac A{r^2}+\frac{B(\theta)}r+C(\theta,r),
\qquad A=\Omega/c_*>0.
\tag{19}
$$

Two finite periodic changes $\phi=\theta+rk_1(\theta)+r^2k_2(\theta)$, with the second made after the first, give the exact equation

$$
\frac{d\phi}{dr}=\frac A{r^2}+\frac{\overline B}r+\overline C
+r\,a_1(\phi,r).
\tag{20}
$$

Here $k_1'=-(B-\overline B)/A$; $k_2$ is obtained by the same zero-mean primitive for the remaining order-one oscillation. The residual in (20) is retained, smooth, and uniformly bounded with every fixed derivative. Removing its angle-independent drift leaves an ordinary circle flow whose angular derivatives are controlled by $\int_{r_0}^r Cs\,ds$. Thus every fixed derivative of its angular map and inverse is bounded uniformly in $r_0$, and

$$
|\partial_r\psi|\le Cr^{-2},\qquad
|\partial_r^2\psi|\le Cr^{-4},\qquad
|\partial_r^3\psi|\le Cr^{-6}.
\tag{21}
$$

This proves the characteristic bounds used above without a logarithmic Gronwall loss.

An exact positive Liouville density is obtained by transporting its entry value $\mu(\theta,r_0)=r_0^{-2}$ under

$$
\partial_r(v_r\mu)+\partial_\theta(v_\theta\mu)=0.
\tag{22}
$$

To see its uniform size, write $v_r=c_*r^2[1+rb(\theta)+O(r^2)]$. Then $B=-Ab$ and

$$
\frac{\partial_\theta\phi}{v_r/(c_*r^2)}
=1-r\overline b+O_{C_\theta^m}(r^2).
\tag{23}
$$

The flux density in the $\phi$ coordinate is $\widetilde\eta=v_r\mu/(\partial_\theta\phi)$. Its entry value is a scalar constant plus $O_{C_\phi^m}(r_0^2)$, because the order-$r_0$ angular terms cancel in (23). Equation (20) transports this density by an exact positive circle-flow Jacobian; its nonconstant source is $O(r)$. Consequently

$$
\mu=r^{-2}m,\qquad C^{-1}\le m\le C,\qquad
\partial_\theta^j m=O(r^2)\ (j\ge1),\quad
\partial_rm=O(1),\quad
\partial_r^2m=O(r^{-2}+r_0^2r^{-4}).
\tag{24}
$$

These are bounds for the exact transported density. They also follow directly by differentiating its circle-flow formula; the last term records the entry angular transient. Therefore $a_0=\sqrt\mu\asymp r^{-1}$ has the required unit-flux normalization. Its relative second derivative is $O(r^{-2}+r_0^2r^{-4})$, contributing $O(L^{-5/2})$ after the physical scaling and flux integration. Its first derivative has relative size $O(r^{-1})$, so cross terms with (2) are harmless. This argument applies to the remaining scalar density after the exact transverse dilation and tube Jacobian have been extracted.

## Derivative estimate

In the corrected canonical and fiber frame, the exact amplitude equation takes the form

$$
(r\partial_r+\omega(\theta,r)\partial_\theta)v_2=-iB_2v_2,
\qquad \omega=A/r+O(1),
\tag{25}
$$

where the $\theta$-dependent part of $B_2$ is $r^2$ times a smooth quadratic Weyl operator divided by $h$, plus a bounded finite matrix. Its moment norm, including any fixed angular derivative, is at most $C\chi(r)$. The angle-independent part has norm at most $CN(r)$. The characteristic change (20) does not change these orders.

Unitarity, the exact forward moment estimates, and differentiation of Duhamel's formula give, for every fixed $j\ge1$,

$$
\|\partial_\theta^jv_2\|
\le C_j\sum_{\ell=1}^j\chi(r)^\ell.
\tag{26}
$$

This assertion includes the initial $O(\chi(r_0))$ discrepancy. In detail, a differentiated quadratic insertion at a radius $s$ has size $\chi(s)$ and the integration measure is $ds/s$. Since $\int_{r_0}^r\chi(s)ds/s\le C\chi(r)$, ordered multiple insertions give precisely the polynomial in (26). Products are controlled by exact metaplectic conjugation and the fixed higher initial moments. The angular derivatives of the characteristic maps are uniformly bounded by (20). No operator norm bound for an unbounded quadratic generator is being asserted.

Let $b=v_\theta/v_r=O(r^{-2})$ and $K=B_2/r$. Then $\partial_rv_2=-b\partial_\theta v_2-iKv_2$. On the transported moment domain,

$$
K=O(r^{-1}+\varepsilon^{-1}),\quad
K_\theta=O(r+r^2/\varepsilon),\quad
K_r=O(r^{-2}+\varepsilon^{-1}r^{-1}).
\tag{27}
$$

These are bounds after removing the fast characteristic term; differentiating coefficients at fixed angle does not differentiate the transported state. One more differentiation expresses $\partial_r^2v_2$ as a sum of

$$
b^2v_{2,\theta\theta},\quad
(bb_\theta-b_r)v_{2,\theta},\quad
bK_\theta v_2,\quad bK v_{2,\theta},\quad
K_rv_2,\quad K^2v_2.
\tag{28}
$$

Equations (13), (26), and (27) bound each term by $C(r^{-2}+\varepsilon^{-2})$, proving the first two lines of (2). Three differentiations give the last line: the term linear in the angular insertion is bounded by $\chi(r)/r^6=r^{-4}+\varepsilon^{-1}r^{-3}$, while products of insertions and the remaining differentiated coefficients are bounded by the other displayed terms. This also explains why a third derivative need not have only the naive cubic power of $r^{-1}+\varepsilon^{-1}$.

The parameter derivatives of $M$, $P$, and the dilation have the same bounds. For $M$, this follows from (11): one derivative inserts a quadratic generator bounded by $\chi/r$, and a second inserts $\chi/r^2$ or a product $(\chi/r)^2$. The finite matrix $P$ has bounded direct radial derivatives; its matched entry discrepancy has already been included in (26).

Since $\|1\|_{L^2(d\mathfrak m)}=O(L^{-1/2})$ and $\varepsilon/r\le L^{-1}$, the first two radial estimates imply (3) for $v_2$. Directly integrating the last line of (2) gives (4). Equations (26)--(28) also give

$$
\left\|\frac{h^2}{\varepsilon^4}\partial_\theta^2v_2\right\|_{L^2(d\mathfrak m)}
+\left\|\frac{h^2}{\varepsilon^4}\partial_r\partial_\theta v_2\right\|_{L^2(d\mathfrak m)}
\le C L^{-1/2}.
\tag{29}
$$

For example the largest purely angular polynomial is $\varepsilon^2\chi^2$, and the largest mixed one is $\varepsilon^2\chi^2/r^2$; both are bounded on the fixed interval, with integrable vanishing powers of $r$ for their terms containing $\varepsilon^{-2}$. The lower terms are controlled by $\varepsilon/r\le L^{-1}$. Restoring the Liouville factor only adds the already estimated scalar derivatives.

## First cubic interaction

Use the actual first interaction, with zero boundary value,

$$
v_1(r)=-i\int_{r_0}^r U_2(r,s)B_3(s)v_2(s)\,\frac{ds}{s}.
\tag{30}
$$

Here $B_3$ is the full even-massive times odd-quadratic cubic generator, not a frozen-flat approximation. Its moment bound is

$$
f(r)=C\sqrt{\varepsilon/r},\qquad
\|v_1\|\le CL^{-1/2}.
\tag{31}
$$

The leading weight-four coefficient is independent of the fast angle in the prepared chart. Thus $B_3=B_{30}(r)+rB_{31}(\theta,r)$, where the required polynomial moment bounds for $B_{31}$ and its weighted radial derivatives are $O(f)$. The exact metaplectic correction preserves this statement and the cubic degree.

A crude angular differentiation of (30) would lose a power of $r$. Instead let $G_3$ be the periodic cubic primitive

$$
(G_3)_\theta=\frac{c_*}{\Omega}r^2
(B_{31}-\langle B_{31}\rangle),\qquad
\|G_3v_2\|\le C\kappa(r),\quad
\kappa(r)=r^2f(r)=\sqrt\varepsilon\,r^{3/2}.
\tag{32}
$$

This is an integration-by-parts device, not an exponential of an arbitrary cubic operator. Its covariant derivative obeys the exact identity

$$
(r\partial_r+\omega\partial_\theta)G_3+i[B_2,G_3]
=r(B_{31}-\langle B_{31}\rangle)+R_3,
\tag{33}
$$

with $R_3$ and its fixed angular derivatives bounded by $C\kappa$ in the same polynomial moments. The quadratic--cubic commutator remains cubic and equals the corresponding Poisson bracket; the linear equations (6), with the accepted weighted forward moments, bound it at this same order. This avoids estimating the commutator by the much larger product of two separate operator norms.

Substitution of (33) into (30) gives local $G_3v_2$, its transported entry value, and an integral with the improved $R_3$ source. Thus angular derivatives of $v_1$ are bounded by $L^{-1/2}$ times the polynomial in (26), plus $\kappa(r)$ times a polynomial in $\chi(r)$ of the appropriate fixed degree. The entry term has size $\kappa(r_0)$ and is retained. In particular its second radial contribution has physical flux norm $O(L^{-3})$.

Differentiating (30) now keeps its actual endpoint term $B_3v_2/r$. Combining it with (32)--(33) gives

$$
\begin{aligned}
\|\partial_rv_1\|&\le C L^{-1/2}(r^{-1}+\varepsilon^{-1})
+C\sqrt\varepsilon\,r^{-3/2},\\
\|\partial_r^2v_1\|&\le C L^{-1/2}(r^{-2}+\varepsilon^{-2})
+C\sqrt\varepsilon\left(r^{-5/2}+\varepsilon^{-1}r^{-3/2}\right).
\end{aligned}
\tag{34}
$$

Consequently its contribution to (3) is at most $C(L^{-1}+L^{-3}+L^{-2})$. Mixed and angular second derivatives satisfy the same vanishing conclusion. A sufficient third-derivative bound is $L^{-1/2}$ times the last line of (2), plus

$$
C\sqrt\varepsilon\left(r^{-9/2}+\varepsilon^{-1}r^{-7/2}
+\varepsilon^{-2}r^{-3/2}\right).
\tag{35}
$$

After multiplication by $h^3/\varepsilon^4$ and flux integration, the three additional terms are respectively $O(\varepsilon L^{-5})$, $O(\varepsilon L^{-4})$, and $O(\varepsilon^2L^{-2})$. This controls the fixed third longitudinal moment without requiring existence of a separate cubic-polynomial unitary evolution.

## Scope

The construction gives an exact periodic quadratic and central-fiber amplitude and a well-defined first cubic correction with uniform longitudinal derivative estimates. The full finite-fiber mean, full flat coupling, canonical longitudinal connections, and shifted entry factors are retained. The order-$r$ Clifford micromotion must be matched at entry; omitting it would produce an uncontrolled order-$r_0$ transient. The full quadratic correction has the larger flat size (14), which is nevertheless admissible.

The resulting longitudinal defects are $o(1)$ in the original-energy unit-flux norm and can be combined with the preceding transverse residual estimate. The actual physical FIO application, differentiated source-pair comparison, and Green identity remain logically separate parts of the full construction. This note does not compute a reflection coefficient, choose a normal self-adjoint extension, or infer a real-axis resonance width.
