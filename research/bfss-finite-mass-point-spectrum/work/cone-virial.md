# Eigenstate virial on an exterior cone

## Result

The exterior-cone Dirichlet operator of [global-dilation.md](global-dilation.md) satisfies the missing eigenstate virial inequality:

$$
H_{\Omega_R}\psi=\varepsilon\psi
\quad\Longrightarrow\quad M[\psi]\le0.
\tag{1}
$$

Here $M$ is the continuous corrected total-dilation form established there. The theorem uses the actual eigenvalue equation, the established cone form estimates, and the exact kinetic metric. It does not require a slow second derivative, a radial moment, a normal trace, or $A_d\psi\in L^2$.

The shortest proof uses a cutoff in the full physical radius, whose missing-momentum derivative vanishes exactly. The positivity of the Hamiltonian form gives a one-sided virial inequality for that cutoff, and its source pairing tends to zero at infinity. An additional slow-cutoff implementation obtains one fast-coordinate-weighted kinetic moment from the eigenvalue equation; this moment is also useful when the cutoff must depend only on the slow variable.

Combining (1) with the positive actual-eigenstate expectation in [global-dilation.md, equation (33)](global-dilation.md) excludes the stated finite-mass window for this exterior-cone Dirichlet operator. A weighted Hardy argument below also removes the lower energy endpoint: for fixed $N$, $\kappa$, and $b>0$, sufficiently large $R$ gives no cone eigenvalue in $(0,b/(2N)]$, and excludes zero as well. This qualitative endpoint extension does not claim the same explicit large-rank cutoff power as the fixed mass window. Physical localization and exhaustion of general BFSS eigenstates by controlled cones remain separate tasks.

## Accepted input

Use the same homogeneous bounded-shape cone $\Gamma$, the same sufficiently large lower gap $R$, and

$$
\Omega_R=\{c\in\Gamma:\rho(c)>R\},\qquad
r_{\max}(c)\le\kappa\rho(c).
$$

All fast variables are retained. Write $s=|z|$, $m=N(N-1)$, $d=N^2-1$, and normalize $\|\psi\|=1$. All constants below may depend on fixed $N$, $\kappa$, and $R$; they are independent of the outer cutoff radius. No new large-rank estimate is required to pass to infinity.

The accepted global form theorem gives

$$
\psi=J_0a+v,\qquad
a\in H^1_0(\Omega_R),\qquad v=Q\psi\in D(q_R),
\qquad p_c\psi\in L^2,
\tag{2}
$$

and, for $G=C\kappa N^2$,

$$
(K+V)[v]\le Gq_R[v].
\tag{3}
$$

The exact kinetic form from [channel-coercivity.md](channel-coercivity.md) is

$$
K[u]=\frac12\left(\|p_cu\|^2+\|p_zu\|^2+
\sum_A\|\mathcal M_Au\|^2\right),\qquad
\mathcal M_A=-iX_A-J_A,
\tag{4}
$$

where

$$
X_A=\sum_{r\perp e}\left(
\left\langle[w_A,c_r],\partial_{z_r}\right\rangle
+\left\langle[w_A,z_r],(\partial_{c_r},\partial_{z_r})\right\rangle\right),
\qquad w_A=-K_e(c)^{-1}n_A.
\tag{5}
$$

The slow and fast components in the second pairing are their corresponding diagonal and off-diagonal projections. Only the coefficient bounds and the exact Leibniz rule are used below. In particular,

$$
\|L_c\|\le\kappa,\qquad
\|L_zy\|\le\frac{2s}{\rho}\|y\|,
\qquad V(c,z)\ge\frac12\rho(c)^2s^2.
\tag{6}
$$

The elementary fermion estimate gives

$$
(K+V)[u]\le2q_R[u]+2\int C_0(c)|u|^2,
\qquad C_0(c)=4m\kappa\rho(c)+576Nd\rho(c)^{-2}.
\tag{7}
$$

When the right side is finite, (7) is understood by positive-form closure. The finite vacuum moment is

$$
\|sJ_0(c)\|^2\le\frac{4m\kappa}{\rho(c)}.
\tag{8}
$$

Finally, the corrected ambient group $U_t=e^{itA_d}$ obeys

$$
U_tD(q_R)=D(q_{e^{-t}R}),\qquad
\left.\frac d{dt}q_{e^{-t}R}[U_tu]\right|_{t=0}=M[u],
\qquad |M[u]|\le C\kappa N^2(q_R[u]+\lambda_R\|u\|^2).
\tag{9}
$$

The derivative is the corrected sum, with its vacuum cancellation retained. Separate global finiteness of the ordinary kinetic and potential terms of $\psi$ is not assumed.

## Actual eigenstate fast moment

Equations (2), (3), (6), and (8) imply

$$
\begin{aligned}
\mathcal A:=\int\rho s^2|\psi|^2
&\le2\int\rho s^2|J_0a|^2+2\int\rho s^2|v|^2\\
&\le8m\kappa\|a\|^2+\frac{4G}{R}q_R[v]<\infty.
\end{aligned}
\tag{10}
$$

Thus $s\psi\in L^2$, even though $\int\rho|\psi|^2$ need not be finite. This distinction is why the multiplier used here is $s$, rather than $\sqrt{1+s^2}$.

Let $f_L(z)=\min(s,L)$, using a smooth radial approximation when desired. It satisfies $0\le f_L\le s$ and $|\nabla_zf_L|\le1$. Radiality gives the exact cancellation

$$
L_z(0,\nabla_zf_L)=0,
\qquad |df_L|_{\rm phys}^2
=|\nabla_zf_L|^2+\|L_c\nabla_zf_L\|^2
\le1+\kappa^2.
\tag{11}
$$

The bounded multiplier and its bounded physical gradient preserve the Dirichlet charge form domain. Testing the eigenvalue equation with $f_L^2\psi$ gives the exact IMS identity

$$
q_R[f_L\psi]
=\varepsilon\|f_L\psi\|^2
+\frac12\int|df_L|_{\rm phys}^2|\psi|^2
\le\frac{\varepsilon\mathcal A}{R}+\frac{1+\kappa^2}{2}.
\tag{12}
$$

Put $B=4m\kappa+576Nd/R^3$, so $C_0(c)\le B\rho(c)$. Equations (7), (10), and (12) yield the uniform positive-form estimate

$$
\boxed{
(K+V)[f_L\psi]
\le\mathcal W_0
:=\frac{2\varepsilon\mathcal A}{R}+1+\kappa^2+2B\mathcal A.
}
\tag{13}
$$

For completeness, extending (7) to $f_L\psi$ involves no prior weighted kinetic assumption. For fixed $L$, slow radial cutoffs converge in the charge norm: their physical derivative is bounded by $C(T^{-1}+sT^{-2})$ on their outer shell, and $sf_L\psi\in L^2$ follows from $f_L\le L$ and (10). Fast radial cutoffs have bounded physical gradient by (11). Apply the core inequality to these approximants, use $\int C_0f_L^2|\psi|^2\le B\mathcal A$, and pass to the closed positive form. This establishes (13) before any use of the moment it will imply.

Since $f_L\psi\to s\psi$ in $L^2$, positive-form weak compactness and (13) give $s\psi\in D(K+V)$. The Leibniz rule, together with (11), then proves

$$
\boxed{
sp_c\psi,\quad sp_z\psi,\quad
(s\mathcal M_A\psi)_A,\quad
V^{1/2}s\psi\ \in L^2.
}
\tag{14}
$$

The total squared weighted kinetic norm is bounded by a constant times $\mathcal W_0+1+\kappa^2$. Also, by (6),

$$
\rho s^2\psi\in L^2,
\qquad s^2\psi\in L^2.
\tag{15}
$$

These are consequences of the actual eigenvalue equation. They are not imposed on all vectors in the global Hamiltonian form domain.

## One-sided positivity lemma

Let $q\ge0$ be a closed form with operator $H$. Suppose $V_t$, $t\ge0$, is an isometric semigroup preserving its form domain, and

$$
\left.\frac d{dt}q[V_tw]\right|_{t=0+}=-M[w].
$$

For $w\in D(H)\cap D(A)$ with $V_tw=w-itAw+o(t)$ in $L^2$, write $h_t=V_tw-w$. Positivity gives the exact inequality

$$
q[V_tw]-q[w]-2\operatorname{Re}\langle Hw,h_t\rangle
=q[h_t]\ge0.
\tag{16}
$$

Divide by $t$ and use the Hilbert-space generator derivative. Since $V_t$ is isometric, $\operatorname{Re}\langle w,-iAw\rangle=0$. Therefore, for every real $\varepsilon$,

$$
\boxed{
M[w]\le2\left|\langle(H-\varepsilon)w,Aw\rangle\right|.
}
\tag{17}
$$

The signed version is obtained by keeping $-2\operatorname{Re}\langle(H-\varepsilon)w,-iAw\rangle$ on the right. No claim that $Aw$ is a permissible form test is needed.

For the cone, $V_t=U_{-t}$ is an isometry on $L^2(\Omega_R)$ after zero extension: it moves support into $\Omega_{e^tR}\subset\Omega_R$. Equation (9) gives the required derivative $-M$. Thus (17) applies to any $w\in D(H_{\Omega_R})\cap D(A_d)$.

## Physical radial cutoff

There is a direct implementation of (17) that does not require the additional moment (14). Put

$$
r=(|c|^2+|z|^2)^{1/2},\qquad
\widehat\chi_T(c,z)=\chi(r/T),\qquad
\widehat w_T=\widehat\chi_T\psi,
\qquad \widehat E_T=\{T\le r\le2T\},
\tag{18a}
$$

where $\chi=1$ on $[0,1]$ and $\chi=0$ on $[2,\infty)$. The missing vector fields preserve the full physical radius:

$$
X_Ar^2=0.
\tag{18b}
$$

Indeed $\langle[w_A,c_r],z_r\rangle+\langle[w_A,z_r],c_r\rangle=0$, while $\langle[w_A,z_r],z_r\rangle=0$. These are the scalar gauge-rotation identities, with the diagonal and off-diagonal projections understood. Thus the missing kinetic square commutes with $\widehat\chi_T$, and its physical gradient is just its flat slow-fast gradient. In particular $|d\widehat\chi_T|_{\rm phys}\le C/T$, and

$$
\widehat w_T\longrightarrow\psi\quad\hbox{in }D(q_R).
\tag{18c}
$$

Let $n=n_s+8m$, $E=c\cdot\partial_c+z\cdot\partial_z$, and
$b_T(r)=\chi'(r/T)/(Tr)$. The exact commutator is

$$
\begin{aligned}
\widehat f_T:=[H,\widehat\chi_T]\psi
&=-b_TE\psi-\frac12(Eb_T+nb_T)\psi\\
&=-ib_TA_{\rm tot}\psi-\frac12(Eb_T)\psi.
\end{aligned}
\tag{18d}
$$

Here $|b_T|+|Eb_T|\le C/T^2$ on $\widehat E_T$ and both vanish elsewhere. The last expression is initially a distribution; the following estimate proves that it is $L^2$.

On the vacuum, the exact identity is

$$
A_{\rm tot}J_0a=J_0A_sa+Ba,
\qquad \|B\|=3\sqrt m.
\tag{18e}
$$

On the complement, (3) controls both flat gradients of $v$. Define

$$
e_T=\|\mathbf1_{\widehat E_T}J_0\nabla_ca\|
+\|\mathbf1_{\widehat E_T}\nabla_{c,z}v\|,
\qquad e=\|\nabla_ca\|+\|\nabla_{c,z}v\|<\infty.
$$

Then $e_T\to0$ by integrability. Since $|c|,|z|\le2T$ on the shell, equations (18d)–(18e) prove

$$
\|\widehat f_T\|
\le\frac{C}{T}e_T+\frac{C_N}{T^2}\|\psi\|.
\tag{18f}
$$

The same vacuum identity and complement gradient bound give

$$
\|A_d\widehat w_T\|
\le CTe+C_N\|\psi\|.
\tag{18g}
$$

In deriving (18g), use
$A_{\rm tot}(\widehat\chi_T\psi)=\widehat\chi_TA_{\rm tot}\psi-i(E\widehat\chi_T)\psi$
and the Hilbert-space boundedness of $L$. No commutation of the fast-dependent cutoff with $L$ or $P$ is assumed.

The bounded physical gradient proves $\widehat w_T\in D(q_R)$. Its weak dilation derivative is $L^2$ by (18g), and its slow zero extension has no boundary jump; hence $\widehat w_T\in D(A_d)$. The core multiplier equation and (18f) likewise give $\widehat w_T\in D(H_{\Omega_R})$ and $(H_{\Omega_R}-\varepsilon)\widehat w_T=\widehat f_T$. Therefore

$$
\|\widehat f_T\|\,\|A_d\widehat w_T\|
\le Ce_Te+O(T^{-1})(e_T+e+\|\psi\|)^2
\longrightarrow0.
\tag{18h}
$$

Apply (17), then use (18c) and continuity of $M$. This already proves (1). The remaining slow-cutoff argument gives an alternative proof when preserving the full fast fiber of the cutoff is useful.

## Slow outer cutoff domain

Choose $\chi\in C_c^\infty([0,\infty))$ equal to one on $[0,1]$ and zero on $[2,\infty)$, and set

$$
\chi_T(c)=\chi(|c|/T),\qquad
w_T=\chi_T\psi,\qquad E_T=\{T\le|c|\le2T\}.
\tag{18}
$$

The traceless slow-center identity
$|c|^2=N^{-1}\sum_{a<b}|c_a-c_b|^2$
and bounded shape imply $\rho(c)\ge c_{N,\kappa}|c|$. Consequently $\rho\ge c_{N,\kappa}T$ on $E_T$.

The physical derivative bound

$$
|d\chi_T|_{\rm phys}
\le C(T^{-1}+sT^{-2})\mathbf1_{E_T}
\tag{19}
$$

and (10) show that $w_T\in D(q_R)$ and $w_T\to\psi$ in the charge form norm. In particular,

$$
M[w_T]\longrightarrow M[\psi].
\tag{20}
$$

Next, $p_c\psi\in L^2$ from (2), while $sp_z\psi\in L^2$ from (14). The zero Dirichlet extension and compact slow radial support therefore put $w_T$ in the ordinary total-dilation domain. Since $L$ is bounded on $L^2$, $w_T\in D(A_d)$. On $E_T$,

$$
\|\mathbf1_{E_T}A_dw_T\|
\le C\left(T\|\mathbf1_{E_T}p_c\psi\|
+\|\mathbf1_{E_T}sp_z\psi\|
+\|\mathbf1_{E_T}\psi\|\right).
\tag{21}
$$

The constant includes the fixed dimension term and $\|L\|=3\sqrt m$. Neither an angular boundary trace nor an inner normal derivative enters this generator-domain assertion.

To establish the Hamiltonian domain, put $\phi_A=X_A\chi_T=L_z(\nabla_c\chi_T,0)_A$. The exact differential commutator is

$$
f_T:=[H,\chi_T]\psi
=-i\nabla_c\chi_T\cdot p_c\psi
-i\sum_A\phi_A\mathcal M_A\psi
-\frac12\left(\Delta_c\chi_T+\sum_AX_A\phi_A\right)\psi.
\tag{22}
$$

There are no potential commutators. The spin term is included in $\mathcal M_A$. On $E_T$, (5), (6), and one coefficient derivative give

$$
\left(\sum_A|\phi_A|^2\right)^{1/2}\le CsT^{-2},
\qquad
\left|\sum_AX_A\phi_A\right|
\le C(T^{-2}+sT^{-3}+s^2T^{-4}).
\tag{23}
$$

One way to see the last estimate is to separate the slow coefficient of $X_A$, of size $Cs/\rho$, from its fast coefficient, of size $C(\kappa+s/\rho)$. The slow derivative of $\phi_A$ costs a cutoff Hessian or an inverse-gap derivative; the fast derivative removes its single factor $s$. The three resulting types are bounded by $C[\kappa/(\rho T)+s/(\rho^2T)+s^2/(\rho^2T^2)+s^2/(\rho^3T)]$. Since $\rho\gtrsim T$ on this shell, (23) follows. The finite gauge-direction sum is absorbed in $C$.

Equations (14), (15), and (22) now give $f_T\in L^2$, supported in $E_T$, with

$$
\begin{aligned}
\|f_T\|\le C\bigl(&T^{-1}\|\mathbf1_{E_T}p_c\psi\|
+T^{-2}\|\mathbf1_{E_T}s\mathcal M\psi\|\\
&+T^{-2}\|\mathbf1_{E_T}\psi\|
+T^{-3}\|\mathbf1_{E_T}s\psi\|
+T^{-4}\|\mathbf1_{E_T}s^2\psi\|\bigr).
\end{aligned}
\tag{24}
$$

Testing first against the compact core and then using form closure proves

$$
w_T\in D(H_{\Omega_R}),\qquad
(H_{\Omega_R}-\varepsilon)w_T=f_T.
\tag{25}
$$

Thus both domain assertions needed in (17) have been established from the actual eigenvalue equation.

## Vanishing source pairing

Let $a_T=\|\mathbf1_{E_T}p_c\psi\|$ and let $b_T$ be the sum of the five shell norms of $sp_z\psi$, $s\mathcal M\psi$, $\psi$, $s\psi$, and $s^2\psi$. All of these functions belong to $L^2$, so $a_T,b_T\to0$. For $T\ge1$, equations (21) and (24) imply

$$
\begin{aligned}
|\langle f_T,A_dw_T\rangle|
&\le C(T^{-1}a_T+T^{-2}b_T)(Ta_T+b_T)\\
&\le C\bigl(a_T^2+T^{-1}a_Tb_T+T^{-2}b_T^2\bigr)
\longrightarrow0.
\end{aligned}
\tag{26}
$$

Apply (17) to $w_T$, use (20), and pass to infinity. This proves (1). The outer limit uses only integrable tails of quantities already proved finite; it assumes no decay rate and no radial moment.

## Cone exclusion and scope

The accepted Schur theorem gives, for an actual normalized exterior-cone eigenstate in the mass window,

$$
M[\psi]=2\varepsilon+o(N^{-1}),\qquad
\varepsilon\in[b_-/(2N),b_+/(2N)],\qquad b_->0.
\tag{27}
$$

For the sufficient scaling already established there,
$\kappa=O(N^k)$ and $R=N^p$ with
$p>\max\{k+13/3,(6k+19)/5\}$,
equation (27) is strictly positive for sufficiently large $N$. It contradicts (1). Hence the corresponding exterior-cone Dirichlet operator has no eigenvalue in that window. For $\kappa=O(N)$, the inherited sufficient condition is $p>16/3$.

This establishes the conic exclusion step previously left open. It does not turn a localized full BFSS eigenvector into an unforced cone eigenvector, control its localization source, or cover collision and proper-cluster directions.

## Endpoint without a mass lower bound

Fix $N\ge2$, $\kappa$, and an upper energy $\varepsilon_*>0$, eventually taking $\varepsilon_*=b/(2N)$. Increase $R$ so that the accepted cone hypotheses hold and $\Delta=R/2>2\varepsilon_*$. The zeroth-order Schur coefficient can be estimated relative to the slow kinetic form, rather than to the amplitude norm.

Indeed $a\in H^1_0(\Omega_R)$ extends by zero to $H^1(\mathbb R^{n_s})$, where $n_s=9(N-1)$. The Euclidean Hardy inequality and the exact bounded-shape relation give

$$
\begin{aligned}
\|\rho^{-1}a\|
&\le\kappa\sqrt{\frac{N-1}{2}}\,\||c|^{-1}a\|\\
&\le H_N\|D_sa\|,
\qquad H_N=\frac{2\kappa\sqrt{N-1}}{9(N-1)-2}
\le\frac{C\kappa}{\sqrt N}.
\end{aligned}
\tag{28}
$$

The inequality holds componentwise for the finite-dimensional slow spinor. It needs no angular boundary regularity beyond the definition of $H^1_0$.

Use the local finite-column bounds underlying [form-schur.md](form-schur.md):

$$
\|\mathsf b(c)\|\le C\kappa^{5/2}N^8\rho(c)^{-5/2},
\qquad
\|W(c)\|\le C\kappa N^4\rho(c)^{-3/2}.
\tag{29}
$$

With $s_a=\|D_sa\|$, equation (28) yields

$$
\|\mathsf b a\|\le h_Bs_a,\qquad
\|Wa\|\le h_Ws_a,
\tag{30}
$$

where one may take

$$
h_B=C\kappa^{7/2}N^{15/2}R^{-3/2},
\qquad
h_W=C\kappa^2N^{7/2}R^{-1/2}.
\tag{31}
$$

Retain the uniform $A_0,w,\Lambda_1$ of the form-Schur note, evaluated with lower radius $R$. In particular $\Lambda_1$ already contains the adjoint coefficient $B_0/\sqrt\Delta$ multiplying $s_a$; it does not need a Hardy replacement. Put $\gamma_* =\Delta-\varepsilon_*$ and

$$
\begin{aligned}
k_H&=C(A_0+h_B),\\
f_H&=\Lambda_1+C h_B+C\varepsilon_*h_W/\sqrt\Delta,\\
e_g&=w^2+\varepsilon_*h_W^2+2\sqrt{1+w^2}\,k_H+k_H^2.
\end{aligned}
\tag{32}
$$

The original integrated-by-parts residual formula then gives, uniformly for $0\le\varepsilon\le\varepsilon_*$,

$$
\|Ka\|\le k_Hs_a,
\qquad
\|C^{-1/2}r_\varepsilon a\|\le f_Hs_a.
\tag{33}
$$

Here the only new first residual estimate is
$|\langle Dv,\mathsf b a\rangle|\le h_B\|C^{1/2}v\|s_a$.
The existing adjoint-row and $\nabla W$ terms already multiply $D_sa$. For the energy term,

$$
\varepsilon|\langle v,Wa\rangle|
\le\frac{\varepsilon_*}{\sqrt\Delta}
\|C^{1/2}v\|\,\|Wa\|
\le\frac{\varepsilon_*h_W}{\sqrt\Delta}
\|C^{1/2}v\|s_a.
\tag{34}
$$

Thus Hardy is used only after the original integration by parts. No derivative of $\rho^{-1}$, second derivative of $a$, or new residual pairing is introduced.

The graph comparison is equally direct. In the exact expression
$q[Ja]-\varepsilon\|Ja\|^2-(s_a^2-\varepsilon\|a\|^2)$,
replace the term $\varepsilon w^2\|a\|^2$ by its original quantity $\varepsilon\|Wa\|^2$, then use (30). It follows that $E_g(a)\le e_gs_a^2$. The dilation estimates use the same pointwise coefficient envelopes: $\delta\mathsf b$ and $\delta W$ cost at most the established $CN$ factor, while the complement charge commutator costs $C\sqrt\kappa N$. The weighted versions of the residual derivative and graph derivative therefore follow from the same pairings as (33)–(34).

Consequently the exact Schur comparison and defect satisfy

$$
\left|s_\varepsilon[a]-(s_a^2-\varepsilon\|a\|^2)\right|
\le e_Rs_a^2,
\qquad
|\mathfrak d_\varepsilon[a]|\le d_Rs_a^2,
\tag{35}
$$

where sufficient choices are

$$
\begin{aligned}
e_R&=e_g+\frac\Delta{\gamma_*}f_H^2,\\
d_R&=CN e_g+C\kappa N^2f_H^2
+2\varepsilon_*\left(h_W+\frac{\sqrt\Delta}{\gamma_*}f_H\right)^2.
\end{aligned}
\tag{36}
$$

For fixed $N$, $\kappa$, and $\varepsilon_*$, all displayed coefficient bounds imply $e_R,d_R\to0$ as $R\to\infty$. Choose $R$ sufficiently large that

$$
e_R<1,\qquad d_R<2(1-e_R).
\tag{37}
$$

Suppose now that $H_{\Omega_R}\psi=\varepsilon\psi$ with $0<\varepsilon\le\varepsilon_*$. Its actual slow amplitude satisfies the homogeneous Schur equation, so (35) gives

$$
\varepsilon\|a\|^2\ge(1-e_R)s_a^2.
\tag{38}
$$

The amplitude is nonzero: otherwise $\psi\in QD(q_R)$ would be an eigenvector of $C$ below its gap. Therefore $s_a>0$. The exact differentiated Schur identity and $\|\psi\|^2\ge\|a\|^2$ now yield

$$
\begin{aligned}
M[\psi]
&=2\varepsilon\|\psi\|^2+\mathfrak d_\varepsilon[a]\\
&\ge\bigl[2(1-e_R)-d_R\bigr]s_a^2>0.
\end{aligned}
\tag{39}
$$

This contradicts (1), independently of how close $\varepsilon$ is to zero. At $\varepsilon=0$, equation (35) and $e_R<1$ already force $s_a=0$, and then $a=\psi=0$. Thus the stronger conclusion is

$$
\boxed{
\sigma_{\mathrm p}(H_{\Omega_R})\cap[0,\varepsilon_*]=\varnothing
\quad\text{for sufficiently large }R=R(N,\kappa,\varepsilon_*).
}
\tag{40}
$$

Taking $\varepsilon_*=b/(2N)$ removes the positive lower endpoint of the mass window. Equations (31)–(37) supply a finite sufficient radius criterion, but no optimized uniform large-rank power is asserted for this extension.

## Why a generic semigroup theorem was insufficient

The positivity lemma uses the cutoff's actual Hamiltonian and generator domains. One-sided isometry, form preservation, and differentiability of $V_t^*HV_t$ alone would not suffice. On $L^2(0,\infty)$, let $V_t$ be the right shift, $\varphi(x)=\sqrt2e^{-x}$, and $H=|\varphi\rangle\langle\varphi|$. Then

$$
H\varphi=\varphi,\qquad
V_t^*HV_t=e^{-2t}H,
$$

so the outward energy derivative on that eigenvector is negative despite analytic form transport. Its form domain has no Dirichlet regularity.

The standard abstract result in [Georgescu, Gérard, and Møller, *Commutators, $C_0$-semigroups and Resolvent Estimates*, Proposition 4.2](https://www.imo.universite-paris-saclay.fr/~christian.gerard/publis/mourre-abstract.pdf) assumes stability of its form space under both the semigroup and its adjoint. Inward restriction does not generally preserve the exterior Dirichlet condition. Their Proposition 4.1 concerns a resolvent-defined commutator, which must not simply be identified with the transported bulk form in the presence of a boundary. The proof above resolves the actual cone problem directly and does not invoke either unsupported identification.
