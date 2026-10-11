# Corrected dilation of the exact Hamiltonian Schur form

## Result

A bounded correction of ordinary total dilation preserves the fast vacuum and controls the derivative of the actual closed-block resolvent on its entire fast space. Combining it with the finite-column estimates gives an explicit derivative bound for the exact Hamiltonian Schur form. On the localized states of [eigenstate-schur.md](eigenstate-schur.md), the resulting dilation defect is $o(N^{-1})$ when $\kappa=O(N^k)$ and $\rho=N^p$ with

$$
\boxed{p>\frac{5k+17}{2},\qquad k\ge1.}
\tag{1}
$$

For $\kappa=O(N)$, the sufficient condition is $p>11$. These are coarse sufficient exponents, not proposed physical scales. The estimate concerns moving Dirichlet domains. A fixed-domain virial identity has a signed boundary functional, and a localized physical eigenstate also has forcing. Both are retained below; neither has been bounded at the required scale here. Thus this result does not establish global positive-point-spectrum exclusion.

## Setting

Use the exact scalar chart and form realization of [channel-coercivity.md](channel-coercivity.md). The slow region $\Omega$ is bounded and smooth, its closure lies in an ordered separated chamber, and the entire neutral fast fiber is retained. Put $m=N(N-1)$, $d=N^2-1$, and assume uniform bounds

$$
\rho(c)\ge\rho>0,\qquad r_{\max}(c)\le\kappa\rho,
\qquad C:=QH_\Omega Q\ge a_0K_s+\Delta Q,
\qquad \Delta\asymp\rho,
\tag{2}
$$

where $a_0>0$ is independent of rank. The last form inequality follows in the sufficient regimes of the coercivity note. The upper scale in (2) is an absolute bound over the chart, stronger than a pointwise ratio bound when the chart has a large radial extent. Let $q(v,w)=\langle Dv,Dw\rangle$ be the Hamiltonian form. The charge is only a closed form map here; no self-adjoint Dirichlet charge is introduced.

Recall the columns from [schur-column.md](schur-column.md):

$$
\begin{gathered}
J_0a=\chi(c)a(c),\quad P=J_0J_0^*,\quad Q=1-P,
\quad J=J_0-W,\quad K=DJ-JD_s,\\
T=QH_\Omega J_0,\quad
r_\varepsilon=Q(H_\Omega-\varepsilon)J,\quad
R_\varepsilon=(C-\varepsilon)^{-1},\quad
\gamma=\Delta-\varepsilon,\\
Z_\varepsilon=J_0-R_\varepsilon T=J-R_\varepsilon r_\varepsilon.
\end{gathered}
\tag{3}
$$

Assume $0\le\varepsilon<\Delta$. Initial column identities hold on smooth compactly supported slow amplitudes. The established bounds extend the relevant quadratic forms to slow $H^2_0$. In particular,

$$
s_\varepsilon[a,b]
=q(Ja,Jb)-\varepsilon\langle Ja,Jb\rangle
-\langle r_\varepsilon a,R_\varepsilon r_\varepsilon b\rangle.
\tag{4}
$$

## Corrected total dilation

Let $A_c=-i(c\cdot\partial_c+n_s/2)$, $A_z=-i(z\cdot\partial_z+4m)$, and $A_s=A_c$ on slow amplitudes, where $n_s=9(N-1)$. Ordinary total dilation is $A_{\rm tot}=A_c+A_z$. The adapted dilation used for finite-column homogeneity is $A_{\rm ad}=A_c-A_z/2$. It obeys $A_{\rm ad}J_0=J_0A_s$, because the Gaussian precision has degree one in $c$ and the normalized fast spinor has degree zero.

Define the multiplication column and bounded self-adjoint operator

$$
B=\frac32 Q A_zJ_0,\qquad
L=J_0B^*+BJ_0^*,\qquad
\boxed{A_d=A_{\rm tot}-L.}
\tag{5}
$$

The real normalized Gaussian has $\langle\chi,A_z\chi\rangle=0$ and $\|A_z\chi\|^2=4m$. The slow spin module is unaffected. Consequently

$$
B^*B=9mI,\qquad \|L\|=3\sqrt m,
\qquad A_dJ_0=J_0A_s,\qquad [A_d,P]=0.
\tag{6}
$$

These identities also give strong commutation. On the full separated chamber, $A_{\rm tot}$ is self-adjoint; $L$ is bounded; and $[A_{\rm tot},P]=[L,P]$ is bounded. Thus $P$ preserves the domain of $A_d$, and the vanishing commutator makes its unitary group preserve $P$ and $Q$. Its compression to $P$ is exactly the slow dilation.

For comparison with the finite-column calculation, put

$$
F_d=A_d-A_{\rm ad}=\frac32A_z-L.
\tag{7}
$$

Then $F_dP=PF_d=0$. On any fixed bosonic Hermite degree $\ell$, independent of rank,

$$
\|F_du\|\le C_\ell N\|u\|.
\tag{8}
$$

Indeed Gaussian conjugation reduces $A_z$ to the sum of creation-pair and annihilation-pair operators in $8m$ real modes. On degree at most $\ell$, its norm is at most $C_\ell(1+\sqrt m)$. The anisotropic precision does not change this statement because $z\cdot\partial_z$ is invariant under an invertible linear coordinate change. Equation (6) controls the remaining term $L$.

## Closed-block form derivative

The exact ordinary dilation form is

$$
M_{\rm tot}:=i[H,A_{\rm tot}]=2K_{\rm phys}-4V-F_{\rm ferm}.
\tag{9}
$$

Here $K_{\rm phys}$ includes the missing-gauge-momentum square. Under simultaneous scaling of $c,z$, every term of that square has momentum degree one, so its square has the same weight as Euclidean kinetic energy. Thus (9) is an exact statement about the slice Hamiltonian, including its gauge and density terms.

The fermion estimate and $V\ge\rho^2|z|^2/2$ give

$$
|F_{\rm ferm}[v]|
\le\frac12V[v]+C_0\|v\|^2,
\qquad C_0=4m\kappa\rho+576Nd\rho^{-2}.
\tag{10}
$$

It follows that $K_{\rm phys}+V\le2q+2C_0\|\cdot\|^2$ and, on $Q$,

$$
|M_{\rm tot}[v]|
\le10\left(1+\frac{C_0}{\Delta}\right)q[v].
\tag{11}
$$

To control the correction, use the vacuum-column bounds

$$
\|\nabla_cB\|\le CN^2\rho^{-1},\qquad
\|DJ_0b\|
\le C(1+c_0)\|\nabla b\|
+C(v_0+c_0N/\rho)\|b\|,
\tag{12}
$$

where $c_0=C\kappa^{1/2}N^3\rho^{-3/2}$ and $v_0=C\kappa N^4\rho^{-1}$. The first inequality follows by commuting $A_z$ past slow derivatives and using the Gaussian derivative bound on a fixed Hermite degree. The second is the first vacuum-column estimate in the preceding notes.

For $v\in QD(q)$, $Lv=J_0b$ with $b=B^*v$. From (2), (6), and (12),

$$
\begin{aligned}
\|b\|&\le CN\Delta^{-1/2}\|C^{1/2}v\|,\\
\|\nabla b\|&\le C\left(N+\frac{N^2}{\rho\sqrt\Delta}\right)
\|C^{1/2}v\|,\\
\|DLv\|&\le M_L\|C^{1/2}v\|,
\end{aligned}
\tag{13}
$$

with

$$
M_L=C\left[
(1+c_0)\left(N+\frac{N^2}{\rho\sqrt\Delta}\right)
+\left(v_0+\frac{c_0N}{\rho}\right)\frac{N}{\sqrt\Delta}
\right].
\tag{14}
$$

Since $i[H,L]$ is the form commutator of a bounded self-adjoint form-preserving operator, its absolute value on $v$ is at most $2\|Dv\|\|DLv\|$. Therefore, with $M=i[H,A_d]$ and $M_Q=QMQ$ in form sense,

$$
|M_Q[v]|\le M_C\|C^{1/2}v\|^2,
\qquad
M_C=10(1+C_0/\Delta)+2M_L.
\tag{15}
$$

In the convenient far-field regime

$$
\eta=\kappa N^4\rho^{-3/2}\le1,
\tag{16}
$$

equations (2) and (14) give $M_L\le CN$, and hence

$$
\boxed{M_C\le C\kappa N^2.}
\tag{17}
$$

This is a form bound on the whole fast space, with no Hermite cutoff on $v$.

## Moving domain and exact derivative

Choose $U_t=e^{itA_d}$, so its slow support transport sends $\Omega$ to $\Omega_t=e^{-t}\Omega$. Reversing $t$ gives the equivalent convention $e^t\Omega$ and reverses every displayed dilation derivative. Define the pulled-back Dirichlet forms and closed blocks by

$$
H_t=U_t^*H_{\Omega_t}U_t,\qquad C_t=QH_tQ.
\tag{18}
$$

These have a common pulled-back form domain. To see this, ordinary total dilation maps the kinetic-plus-potential form domain between the indicated regions. On any bounded chamber chart and nearby dilates, both finite columns $J_0,B$, together with their slow derivatives and polynomial fast moments, are uniformly form bounded. Thus $L$ is bounded in the form norm there. Duhamel transport, viewed as a bounded perturbation on that form space, gives the same domain mapping for $U_t$. The coefficients depend smoothly on $t$ and (15) controls their first derivative on $Q$.

The derivative is $\dot C_0=M_Q$. Form-resolvent differentiation therefore yields the genuine bounded operator identity

$$
\dot R_\varepsilon=-R_\varepsilon M_QR_\varepsilon,
\qquad
\boxed{\|\dot R_\varepsilon\|\le M_C\frac{\Delta}{\gamma^2}.}
\tag{19}
$$

The spectral estimate used here is $\|C^{1/2}R_\varepsilon\|\le\sqrt\Delta/\gamma$, valid for $0\le\varepsilon<\Delta$. A sufficiently small interval of $t$ retains invertibility by the relative form bound, even if (2) is initially stated only at $t=0$.

Since $U_tJ_0=J_0e^{itA_s}$, the pulled-back vacuum projection stays fixed. Denote by $\dot s_\varepsilon$ the derivative of its Schur form, with $\varepsilon$ held fixed. Stationarity with respect to the eliminated $Q$ component gives

$$
\boxed{\dot s_\varepsilon[a,b]=M[Z_\varepsilon a,Z_\varepsilon b].}
\tag{20}
$$

Indeed the derivatives of $Z_\varepsilon$ are $Q$-valued, and their pairing with $(H_\Omega-\varepsilon)Z_\varepsilon$ vanishes. The same stationary calculation with respect to energy gives

$$
\boxed{\partial_\varepsilon s_\varepsilon[a,b]
=-\langle Z_\varepsilon a,Z_\varepsilon b\rangle.}
\tag{21}
$$

Thus the exact dilation defect is

$$
\begin{aligned}
\mathfrak d_\varepsilon[a,b]
&:=\dot s_\varepsilon[a,b]-2s_\varepsilon[a,b]
+2\varepsilon\partial_\varepsilon s_\varepsilon[a,b]\\
&=(M-2H_\Omega)[Z_\varepsilon a,Z_\varepsilon b].
\end{aligned}
\tag{22}
$$

The right side means the difference of quadratic forms; it does not require $Z_\varepsilon a$ to belong to the operator domain of $H_\Omega$.

## Differentiated graph estimate

Write $n=\|a\|$, $s=\|D_sa\|$, and use the established coefficient bounds

$$
\begin{aligned}
w&=C\kappa N^4\rho^{-3/2},\qquad j=\sqrt{1+w^2},\\
a_N&=C(\kappa N^5\rho^{-3/2}+\kappa^{3/2}N^7\rho^{-3}),\\
b_N&=C(\kappa^{5/2}N^8\rho^{-5/2}+\kappa^3N^9\rho^{-4}),\\
k(a)&=a_Ns+b_Nn,\\
E_g(a)&=w^2(s^2+\varepsilon n^2)+2jsk(a)+k(a)^2.
\end{aligned}
\tag{23}
$$

Then $\|Wa\|\le wn$, $\|Ka\|\le k(a)$, and the graph form $g_\varepsilon[a]=\|DJa\|^2-\varepsilon\|Ja\|^2$ obeys

$$
|g_\varepsilon[a]-(s^2-\varepsilon n^2)|\le E_g(a).
\tag{24}
$$

For a slow-to-full column $Y$, its transported derivative is $\delta Y=i(YA_s-A_dY)$. The finite-column homogeneities in [channel-remainder.md](channel-remainder.md) and (7) give

$$
\delta W=\frac32W-iF_dW,\qquad
\delta K=\frac52K_1+4K_2-iF_dK.
\tag{25}
$$

The degrees of all columns here are bounded independently of rank. Consequently

$$
\|\delta Wa\|\le CNwn,\qquad
\|\delta Ka\|\le CNk(a),\qquad
\delta J=-\delta W\in Q.
\tag{26}
$$

The derivative of the transported column $DJ=JD_s+K$ is

$$
\delta(DJ)=JD_s+(\delta J)D_s+\delta K,
\tag{27}
$$

because $i[D_s,A_s]=D_s$. Differentiating $g_\varepsilon$ and using (27) proves

$$
\boxed{|\dot g_\varepsilon[a]-2s^2|\le CN E_g(a).}
\tag{28}
$$

For clarity, the potentially dangerous term has an extra small factor: since $\delta J$ is $Q$-valued,

$$
|\langle JD_sa,(\delta J)D_sa\rangle|
=|\langle WD_sa,(\delta W)D_sa\rangle|
\le CNw^2s^2.
$$

The corresponding energy term is at most $CN\varepsilon w^2n^2$. All remaining terms are bounded by $CNjsk(a)$ or $CNk(a)^2$; the undifferentiated $\|JD_sa\|^2-s^2$ contributes $w^2s^2$. This proves (28) without estimating a full-space charge commutator.

## Differentiated residual and defect bound

Use the explicit residual budget from equations (25)–(27) of [schur-column.md](schur-column.md), denoted here by

$$
\mathcal R(a)=R_2\|\nabla_c^2a\|+R_1\|\nabla_ca\|+R_0\|a\|.
\tag{29}
$$

Under (16), one sufficient choice is

$$
\begin{aligned}
R_2&=C\kappa N^5\rho^{-3/2},\\
R_1&=C(\kappa^{3/2}N^6\rho^{-1}+\kappa^{5/2}N^9\rho^{-5/2}),\\
R_0&=C(\kappa^3N^9\rho^{-2}+\kappa^4N^{12}\rho^{-7/2}
+\varepsilon\kappa N^4\rho^{-3/2}).
\end{aligned}
\tag{30}
$$

The exact expression $r_\varepsilon=Q(DK+KD_s)-W(H_s-\varepsilon)$ consists of columns of slow order at most two and fixed bosonic degree. Under adapted dilation, its homogeneous terms have derivative weights among $3/2,2,7/2,5,13/2$. The coefficient estimates leading to (29) were termwise bounds, so multiplication by these fixed weights preserves the budget. Passing to $A_d$ adds $-iF_dr_\varepsilon$, which is bounded by (8). Hence

$$
\|r_\varepsilon a\|\le\mathcal R(a),\qquad
\boxed{\|\delta r_\varepsilon a\|\le CN\mathcal R(a).}
\tag{31}
$$

No third slow derivative is introduced. Differentiating the exact residual term in (4), using (19), now gives

$$
\left|\frac d{dt}\langle r_\varepsilon a,R_\varepsilon r_\varepsilon a\rangle\right|
\le\left(\frac{CN}{\gamma}+\frac{M_C\Delta}{\gamma^2}\right)\mathcal R(a)^2.
\tag{32}
$$

Furthermore, $Z_\varepsilon=J_0-W-R_\varepsilon r_\varepsilon$ with its last two terms in $Q$, so (21) gives

$$
0\le-\partial_\varepsilon s_\varepsilon[a,a]-n^2
=\|Wa+R_\varepsilon r_\varepsilon a\|^2
\le\left(wn+\gamma^{-1}\mathcal R(a)\right)^2.
\tag{33}
$$

Equations (24), (28), (32), and (33) establish the quantitative exact defect estimate

$$
\boxed{
\begin{aligned}
|\mathfrak d_\varepsilon[a,a]|
\le{}&CN E_g(a)
+\left(\frac{CN}{\gamma}+\frac{M_C\Delta}{\gamma^2}\right)\mathcal R(a)^2\\
&+2\varepsilon\left(wn+\gamma^{-1}\mathcal R(a)\right)^2.
\end{aligned}}
\tag{34}
$$

Constants have absorbed the additional undifferentiated remainder from $-2s_\varepsilon$. This is a bound for the exact Hamiltonian resolvent and Schur form, with the regularity cost fully displayed.

## Localized-state consequence

Assume the hypotheses of [eigenstate-schur.md](eigenstate-schur.md): $\psi\in D(H_\Omega)$ has interior slow support, $(H_\Omega-\varepsilon)\psi=f$, $\|\psi\|\le1$, $q(\psi)=O(N^{-1})$, $\varepsilon=O(N^{-1})$, and the stated source and interior-collar bounds hold. For $a=J_0^*\psi$, the actual equation supplies

$$
\|\nabla a\|=O(N^{-1/2}),\qquad
\|\nabla^2a\|=O(\kappa N^2\rho),\qquad
\mathcal R(a)\le C\kappa^2N^7\rho^{-1/2}.
\tag{35}
$$

Under (1), the earlier sufficient condition $p>2k+15/2$ holds, so these estimates apply. Equations (17), (34), and $\gamma\asymp\Delta\asymp\rho$ give the dominant residual contribution

$$
\left(\frac{CN}{\gamma}+\frac{M_C\Delta}{\gamma^2}\right)\mathcal R(a)^2
\le C\kappa^5N^{16}\rho^{-2}
=O(N^{5k+16-2p})=o(N^{-1}).
\tag{36}
$$

The graph contribution $NE_g(a)$ and the last term of (34) are also $o(N^{-1})$: directly, the graph's linear terms are bounded by $C[\kappa N^5\rho^{-3/2}+\kappa^{5/2}N^{17/2}\rho^{-5/2}]$, and its remaining terms have still smaller powers under (1). Therefore

$$
\boxed{\mathfrak d_\varepsilon[a,a]=o(N^{-1}).}
\tag{37}
$$

This is an absolute estimate for $\|\psi\|\le1$. A rank-independent lower bound for the retained localized norm is needed for a relative normalized-state statement. The estimate does not create such norm retention or control the physical cutoff source.

## Fixed-domain boundary and forced virial

The derivative in (20) is not automatically the fixed-$\Omega$ commutator with $A_s$. For compactly supported smooth slow amplitudes define the boundary functional by

$$
\mathcal B_\Omega[a,b]
:=\dot s_\varepsilon[a,b]
-i\bigl(s_\varepsilon[a,A_sb]-s_\varepsilon[A_sa,b]\bigr).
\tag{38}
$$

This definition is meaningful directly in the Schur forms and does not assume a weighted normal trace for $Z_\varepsilon a$. It is the boundary term produced by moving Dirichlet transport. For sufficiently regular lifts $\phi=Z_\varepsilon a$ with integrable weighted boundary trace, Green's formula gives its explicit diagonal representation

$$
\boxed{
\mathcal B_\Omega[a,a]
=\frac12\int_{\partial\Omega}\int
(c\cdot n_c)\left(1+\|L_z(n_c,0)\|^2\right)
\|\partial_{n_c}\phi(c,z)\|_{\mathcal F}^2\,dz\,d\sigma(c).
}
\tag{39}
$$

Here $n_c$ is the outward unit normal in the slow trace metric, and $L_z$ is the exact missing-momentum coefficient in equation (6) of the coercivity note. The factor $1+\|L_z(n_c,0)\|^2$ is the normal principal kinetic coefficient. The fast part of total dilation is tangential to this boundary; the bounded correction $L$ preserves zero trace and creates no additional boundary flux. Formula (39) can be obtained first after a fast truncation and then passed to the limit when the indicated trace is integrable. Without that regularity, (38) remains the boundary functional to retain. Its value cannot be discarded because $a$ has compact support: the eliminated component $R_\varepsilon Ta$ generally reaches the boundary.

Suppose the exact reduced equation is $s_\varepsilon[b,a]=g[b]$. For an $L^2$ source, $g[b]=\langle Z_\varepsilon b,f\rangle$. On amplitudes for which the test $A_sa$ is admissible, (38) yields

$$
\dot s_\varepsilon[a,a]
=\mathcal B_\Omega[a,a]+2\operatorname{Im}g[A_sa].
\tag{40}
$$

Combining this with (21)–(22) and $s_\varepsilon[a,a]=\operatorname{Re}g[a]$ gives the exact Hamiltonian mass identity

$$
\boxed{
2\varepsilon\|Z_\varepsilon a\|^2+\mathfrak d_\varepsilon[a,a]
=\mathcal B_\Omega[a,a]
+2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a].
}
\tag{41}
$$

For $g=0$ on a fixed Dirichlet chart, the right side is still the boundary flux. It is zero only when a separate domain or boundary argument establishes that fact. In particular, one cannot use an abstract virial theorem for unrestricted slow dilation on an arbitrary bounded Dirichlet region.

For a localized physical state, the exact lift identity is $\psi=Z_\varepsilon a+R_\varepsilon Qf$. If $\psi$ vanishes in a slow boundary collar and the traces in (39) exist, the boundary flux of $Z_\varepsilon a$ equals that of $R_\varepsilon Qf$. This identifies its source but provides no small bound by itself. For a physical cutoff $\eta$, the established charge-form forcing estimate is

$$
|g[b]|\le\alpha_\eta\bigl(\|DZ_\varepsilon b\|
+\sqrt\varepsilon\|Z_\varepsilon b\|\bigr),\qquad
\alpha_\eta^2=\frac12\int|\nabla_X\eta|^2|\Psi|^2.
\tag{42}
$$

The term $g[A_sa]$ needs the corresponding dilation-weighted control; a small unweighted $g[a]$ does not supply it. For amplitudes with only the proved $H^2$ regularity, use of $A_sa$ additionally requires a valid regularization or test-domain argument. No such extension is silently assumed in (41).

Consequently the proved defect estimate excludes a fixed window $\varepsilon\in[\alpha/(2N),\beta/(2N)]$, $\alpha>0$, only if one also obtains $\|Z_\varepsilon a\|\ge c>0$ and bounds the entire right side of (41) by $o(N^{-1})$. The subsequent [boundary proof](boundary-flux.md) and [variational test/source calculation](dilation-localization.md) close the boundary and test-domain interfaces and give a concrete sufficient physical-source bound. The [combined local exclusion theorem](local-mass-exclusion.md) records their consequence using improved actual regularity. Global chart exhaustion and source control on a norm-retaining physical localization remain unproved.

## Why the adapted generator is insufficient

The use of (5) is essential. The adapted dilation preserves the vacuum but its kinetic derivative is not relatively form bounded on the whole fast space, even at fixed rank $N=3$ and on a fixed separated chart. In the exact missing momentum write $X=L_cp_z$, $Y_c=L_zp_c$, and $Y_z=L_zp_z$. Under adapted scaling,

$$
\mathcal M_t=e^{t/2}X+e^{-5t/2}Y_c+e^{-t}(Y_z-J).
\tag{43}
$$

The differently weighted $Y_c,Y_z$ may cancel at $t=0$. For an explicit symbol construction, take collinear centers and one transverse fast direction with

$$
z=RZ,\quad
Z=\begin{pmatrix}0&1&2\\1&0&0\\2&0&0\end{pmatrix},\quad
Z^2-\frac{10}{3}I=D+O,\quad
D=\operatorname{diag}(5/3,-7/3,2/3).
$$

Then $[Z,D+O]=0$ but $[Z,D]\ne0$. Choose slow and fast covectors $\xi_c=(1+\sigma/R)D$, $\xi_z=O$, with $\sigma=\pm1$, and put $b=L_ZD\ne0$. Their principal missing momenta are

$$
\mathcal M_0=\sigma b,\qquad
\mathcal M_t=R(e^{-5t/2}-e^{-t})b+\sigma e^{-5t/2}b.
\tag{44}
$$

The kinetic symbol is bounded at $t=0$, whereas its derivative is $-3\sigma R|b|^2/2+O(1)$. This symbol construction gives neutral packets using the invariant phase

$$
\varphi_R(c,z)=\frac{\operatorname{Tr}(c_1+z_1)^3}{3R^2}
+\frac\sigma R\operatorname{Tr}(c_1D).
\tag{45}
$$

Localize near the torus orbit of $RZ$ and multiply by $e^{iR^3\varphi_R}$. The cubic gradient commutes with $c_1+z_1$, so the leading missing-momentum cancellation is exact. With fixed smooth neutral envelopes, $q[v_R]\asymp R^6$ while $\dot q[v_R]=-\sigma cR^7+O(R^6)$, $c>0$. The potential and envelope terms have lower order. Projecting with $Q$ changes the estimates exponentially little because the packet lies in the Gaussian tail. Both derivative signs are therefore unbounded relative to $q_C$; for fixed $t\ne0$ even $q_t[v_R]/q_0[v_R]$ grows like $R^2$.

The finite-column adapted homogeneity estimates remain valid and were used in (25) and (31). What fails is their extension to the exact inverse on every fast level. The corrected total generator supplies that missing full-space form control through (9)–(19).
