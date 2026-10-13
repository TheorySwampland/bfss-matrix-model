# Conormal-adapted core matching

Date: 2026-10-14. Batch 033. Status: an exact adaptive finite chart places the entire retained interior window in the radiation-free space at every energy in one fixed neighborhood. It improves the actual narrow-window core vector from superalgebraically small radiation to exactly zero radiation, while retaining its complete conservative defect and physical norm. A finite radiation right inverse can also be retained without loss of its norm. A subsequent conditional criterion gives one controlled constrained crossing from the actual core vector, and isolates the extra transverse equation required for a BFSS eigenvalue. No high-energy conservative gap or transverse zero is evaluated. The deduction awaits independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. Inputs are [narrow-window core conormal](narrow-window-core-conormal.md), [threshold conormal response](threshold-conormal-response.md), [matched collar transmission](matched-collar-transmission.md), [stationary core spectral response](stationary-core-spectral-response.md), and the actual radiation rows in [BFSS boundary radiation](bfss-boundary-radiation-rank.md). The construction changes the finite boundary subspace; it makes no assertion that a prescribed boundary spectral cutoff has the property proved here.

Batch 034 continuation: [core conormal obstruction](core-conormal-obstruction.md) gives an exact negative-resolvent formula for $G^*G$, the uniform bound $G^*G\le D$, and a sharper conditional crossing test that removes the full matrix norm and an upper physical Poisson-Gram bound. The actual gap, radiation-kernel motion and exact transverse zero remain unresolved.

## Fixed chart

Work in an admitted finite ordinary SU(3) reducing sum, with a fixed conjugation sign if desired, so that the cited complete exterior and finite matching construction applies.

Fix the scaled physical operator and its actual interior window,

$$
P=P_h,
\qquad Z=\mathbf1_{[1-w,1+w]}(P_D)\mathscr H_{\rm int},
\qquad D=P_D|_Z,
\qquad 0<w\le\tfrac12.
\tag{1}
$$

The interface, $P$, $Z$, and every coordinate norm below remain fixed while the scaled spectral parameter $e$ varies in a sufficiently small compact neighborhood $I$ of $1$. The complete augmented boundary form is

$$
\widehat M(e)=
\begin{pmatrix}
\Lambda_{\rm int}^{\rm reg}(e)+\Lambda_{\rm ext}^+(e)&C_Z^*\\
C_Z&D-e
\end{pmatrix}.
\tag{2}
$$

Here $C_Z^*a$ is the complete conormal of the actual interior vector $a$. It is independent of $e$. In particular, the bottom block is $D-e$, including all distinct interior levels in $Z$.

Use the physical trace norm at the fixed operator $P$,

$$
\beta(b)=\inf_{\substack{\operatorname{tr}_\Sigma v=b\\P_Zv_{\rm int}=0}}
\bigl(q_P[v]+\|v\|^2\bigr)^{1/2},
\qquad \mathscr B=(H^{1/2}(\Sigma),\beta).
\tag{3}
$$

Let $R_\beta$ be its Riesz map and set

$$
G=R_\beta^{-1}C_Z^*:Z\longrightarrow\mathscr B.
\tag{4}
$$

The use of one fixed $R_\beta$ is essential: no energy-dependent Riesz map is differentiated or silently absorbed into the conormal range. In this representation the complete matching operator has the form

$$
\mathbf M(e)=
\begin{pmatrix}\mathbf B(e)&G\\G^*&D-e\end{pmatrix},
\qquad
\mathbf M(e)=
\begin{pmatrix}I_{\mathscr B}&0\\0&0_Z\end{pmatrix}+\mathbf K(e),
\tag{5}
$$

where $\mathbf K(e)$ is compact and norm-continuous on $I$. The fixed-window exterior and collar construction gives this statement also across a retained internal threshold. Its radiation map is $(R(e),0)$, with the flux normalization of the scaled matching form.

Choose a finite $\beta$-orthogonal boundary projection $P_b$ which contains $\operatorname{Ran}G$. It can be enlarged until, for $Q_b=1-P_b$, the high block $Q_b\mathbf B(e)Q_b$ is uniformly invertible on $I$. For example, norm compactness of the family in (5) first gives a finite projection with

$$
\sup_{e\in I}\bigl\{\|Q\mathbf K(e)\|,\|\mathbf K(e)Q\|\bigr\}<\tfrac12.
\tag{6}
$$

Any enlargement preserves these bounds. Thus adding the finitely many vectors in $\operatorname{Ran}G$ does not spoil the high inverse. No dimension bound is asserted.

The high equation for $(b,a)$ now contains no $a$ term, since $Q_bG=0$. Its exact lift and finite reduction are therefore

$$
\begin{aligned}
\mathcal L(e)(b,a)
&=\left(b-[Q_b\mathbf B(e)Q_b]^{-1}Q_b\mathbf B(e)b,a\right),\\
M(e)&=
\begin{pmatrix}M_b(e)&G\\G^*&D-e\end{pmatrix},\\
A(e)&=
\begin{pmatrix}A_b(e)&G\\G^*&D-e\end{pmatrix},
\qquad T(e)=(T_b(e),0).
\end{aligned}
\tag{7}
$$

The range of $G$ is identified with its unchanged retained boundary coordinate. The usual optical identity gives $M_b=A_b-iT_b^*T_b$. Equation (7) is an exact Schur reduction, including every high boundary mode, closed response, and threshold component.

In particular,

$$
\boxed{\begin{aligned}
T(e)(0,a)&=0,\\
\Psi_e(0,a)&=a\text{ extended by zero},\\
\|M(e)(0,a)\|^2=\|A(e)(0,a)\|^2
&=\|C_Z^*a\|_{\beta^*}^2+\|(D-e)a\|^2,
\qquad a\in Z,\ e\in I.
\end{aligned}}
\tag{8}
$$

The extension by zero belongs to the global physical form domain. Its remaining conormal distribution is recorded by $Ga$; it is not asserted to belong to $D(P)$. Thus zero radiation in (8) is compatible with a nonzero full matching residual.

If a pure retained core vector did satisfy both terms of the last line of (8) exactly, it would belong to the interior eigenspace at $e$ and have zero complete conormal. The established Cauchy uniqueness argument would force it to vanish. The adapted chart preserves that pure-pole exclusion.

For the normalized filtered core vector $a_h/\|a_h\|$ of the narrow-window note, (8) gives

$$
\boxed{\begin{aligned}
T_h(e)x_h&=0\quad(e\in I_h),\\
\|A_h(1)x_h\|=\|M_h(1)x_h\|
&\le
\frac{\sqrt{\delta_h^2+\epsilon_{N,h}^2}}
{\sqrt{1-4\delta_h^2/w_h^2}},
\qquad x_h=(0,a_h)/\|a_h\|.
\end{aligned}}
\tag{9}
$$

For $w_h=h$, or the narrower choice already justified there, the conservative defect remains $o(h)$ and the conormal is $O(h^\infty)$. Radiation is exactly zero. The old estimate involving $\|T_hx_h\|/\sigma_{+,h}$ is unnecessary for this vector in the adapted chart. It remains relevant when comparing with a separately prescribed finite chart.

The batch 033 [polynomial-time core quasimode](polynomial-time-core-quasimode.md) supplies the more specific actual rate $\delta_h=O(h^{1+\varepsilon})$ for any fixed $0<\varepsilon<1/8$, in its stated signed ordinary sector. Taking $w_h=h^{1+\varepsilon/2}$ in the existing smooth filter gives

$$
T_h(e)x_h=0,\qquad
\|A_h(1)x_h\|=O(h^{1+\varepsilon}),\qquad
\|C_{Z_h}^*a_h\|_{\beta_h^*}=O(h^\infty),
\qquad \|a_h\|\longrightarrow1.
\tag{9a}
$$

This uses that new quasimode result as an input, without an additional review of its construction. The statement still concerns a matching defect, not a full matching zero.

## Physical metric and radiation conditioning

Write $N_b(e)=\ker T_b(e)$. Equation (7) gives the orthogonal coordinate decomposition

$$
N(e)=\ker T(e)=N_b(e)\oplus Z.
\tag{10}
$$

The regular interior Poisson component is orthogonal to $Z$ in physical $L^2$. Consequently the complete radiation-free physical Gram, including the exterior and complementary fields, is

$$
\boxed{\mathcal G_{N(e)}=
\begin{pmatrix}\mathcal G_b(e)&0\\0&I_Z\end{pmatrix}.}
\tag{11}
$$

This verifies directly that the frozen derivative on the retained core is $-I_Z$. Its mixed derivative with $N_b(e)$ vanishes. The core normalization is independent of the size and conditioning of the exterior Poisson map.

There is also a useful quantitative comparison for the trace norm itself. Let $\beta_0$ omit the $P_Zv_{\rm int}=0$ constraint in (3), and let $E_{-1}b$ be its minimizing global extension. It is orthogonal, in the $q_P+1$ inner product, to every zero-trace form vector. The constrained minimizer is exactly

$$
E_{-1}b-P_Z(E_{-1}b)_{\rm int}.
$$

Indeed the subtracted vector has zero trace, and all other admissible corrections are orthogonal to it in the interior Dirichlet $q_P+1$ form. Thus

$$
\begin{aligned}
\beta(b)^2
&=\beta_0(b)^2+
\|(D+1)^{1/2}P_Z(E_{-1}b)_{\rm int}\|^2,\\
R_\beta&=B_{-1}+C_Z^*(D+1)^{-1}C_Z,\\
\beta_0(b)^2&\le\beta(b)^2\le(3+w)\beta_0(b)^2.
\end{aligned}
\tag{12}
$$

Here $B_{-1}$ is the sum of the complete interior and exterior Dirichlet-to-Neumann maps at scaled energy $-1$. Green's identity gives $P_Z(E_{-1}b)_{\rm int}=-(D+1)^{-1}C_Zb$, proving the second line. For the last line, $D+1\le2+w$ on $Z$ and $\|E_{-1}b\|\le\beta_0(b)$. The comparison is independent of the window dimension and interface radius.

At a fixed energy $e_0$ with $n>0$ open channels, let $q_a$ be the actual flux-normalized conormal radiation rows. The exact raw radiation Gram in the physical trace norm is

$$
\mathcal R_\beta(e_0)
=\bigl(\langle q_a,R_\beta^{-1}q_b\rangle_\Sigma\bigr)_{a,b=1}^n>0.
\tag{13}
$$

Strict positivity follows from the actual row independence already proved. Equation (12) gives

$$
\frac1{3+w}\mathcal R_0(e_0)
\le\mathcal R_\beta(e_0)\le\mathcal R_0(e_0),
\qquad
\mathcal R_0=\bigl(\langle q_a,B_{-1}^{-1}q_b\rangle_\Sigma\bigr).
\tag{14}
$$

Thus retaining a large interior window does not by itself cause an uncontrolled loss in the raw positive radiation singular values in this norm.

Let $\mathcal B=R(e_0)^*\mathcal R_\beta(e_0)^{-1}$ be the minimal $\beta$-norm right inverse of the raw radiation map. Enlarge $P_b$ further to contain

$$
\operatorname{Ran}\mathcal B
\quad\text{and}\quad
\operatorname{Ran}\bigl(\mathbf B(e_0)\mathcal B\bigr).
\tag{15}
$$

These are finite-dimensional spaces. At $e_0$, the high equation vanishes on each column of $\mathcal B$, so its exact high lift is the same column. Consequently

$$
\boxed{T_b(e_0)\mathcal B=I_n,
\qquad
\sigma_+(T_b(e_0))\ge
\lambda_{\min}(\mathcal R_\beta(e_0))^{1/2}.}
\tag{16}
$$

The right inverse has exactly its original physical norm. This avoids a possible loss in passing through an unrelated high-boundary cutoff. Continuity gives a local bound with a smaller constant while the open-channel set stays fixed. It does not give a bound through a newly opening row, nor a polynomial lower bound as $h\to0$. The actual finite matrix (13), whose inverse uses an elliptic problem at negative energy and actual scattering conormals at $e_0$, is the remaining computable radiation quantity. No free-wave conormal is substituted for those rows.

## Constrained equation

On an interval of constant radiation rank, choose an orthonormal frame $U(e)$ for $N_b(e)$. The self-adjoint constrained matrix and its transverse residual are

$$
\begin{aligned}
\mathcal K(e)&=
\begin{pmatrix}
U^*A_bU&U^*G\\G^*U&D-e
\end{pmatrix},\\
\mathcal L(e)&=
\bigl((1-UU^*)A_bU,\ (1-UU^*)G\bigr).
\end{aligned}
\tag{17}
$$

They give the exact stationary criterion

$$
\boxed{\ker(P-e)\cong\ker\mathcal K(e)\cap\ker\mathcal L(e).}
\tag{18}
$$

The first equation enforces stationarity within the radiation-free space; the second removes its conormal force transverse to that space. Discarding the second equation would change the physical matching problem.

If the frame is differentiable, choose $U^*U'=0$ and write $\Gamma=U'$. The frozen real-axis identity and (11) give

$$
\boxed{
\mathcal K'
=-\begin{pmatrix}\mathcal G_b&0\\0&I_Z\end{pmatrix}
+(\Gamma,0)^*\mathcal L+\mathcal L^*(\Gamma,0).
}
\tag{19}
$$

Only the boundary part of the radiation-free space moves. In particular, motion has no direct contribution on a pure retained core coordinate. Where $T_b$ is differentiable,

$$
\|\Gamma\|\le\frac{\nu(e)}{\sigma_+(T_b(e))},
\qquad
\nu(e)^2=C_{N_b(e)},
\tag{20}
$$

where $C_{N_b}$ is the actual weighted reference-resolvent and reconstruction bound in the threshold response note. Neither $\nu$ nor the positive singular value is presumed uniform at high energy. The core alignment (7)--(11) needs none of these differentiability hypotheses.

## One core crossing

The adapted chart supplies a sharper conditional crossing test for the actual narrow-window vector. Let $a\in Z$ be any normalized vector, and put

$$
\lambda=\langle a,Da\rangle,
\qquad d=\|(D-\lambda)a\|,
\qquad \tau=\|Ga\|,
\qquad \eta=(d^2+\tau^2)^{1/2}.
\tag{21}
$$

All four quantities are actual finite interior-window data in the physical norm. For $a=a_h/\|a_h\|$, $|\lambda-1|\le\delta_h/\|a_h\|$, $d\le\delta_h/\|a_h\|$, and $\tau=O(h^\infty)$ in the windows already treated.

The fixed coordinate $x=(0,a)$ lies in $N(e)$ for every $e$. Split the constrained matrix relative to $\mathbb Cx$ and its orthogonal complement:

$$
\mathcal K(e)=
\begin{pmatrix}\lambda-e&v(e)^*\\v(e)&H_\perp(e)\end{pmatrix}.
\tag{22}
$$

The moving frame is used only on its boundary part. Directly from (7),

$$
\|v(e)\|^2
=\|P_{N_b(e)}Ga\|^2+d^2\le\eta^2.
\tag{23}
$$

Suppose on $[\lambda-r,\lambda+r]\subset I$ that $N_b(e)$ is continuous with constant rank and the actual complementary conservative gap obeys

$$
\operatorname{dist}(0,\sigma(H_\perp(e)))\ge g>0,
\qquad r>\eta^2/g.
\tag{24}
$$

The scalar exact constrained Schur function is

$$
f(e)=\lambda-e-v(e)^*H_\perp(e)^{-1}v(e),
\qquad |f(e)-(\lambda-e)|\le\eta^2/g.
\tag{25}
$$

It has opposite strict signs at the endpoints. Therefore at least one constrained zero occurs, and every such zero has distance at most $\eta^2/g$ from $\lambda$. Its normalized core-coordinate lift is

$$
w(e)=x-H_\perp(e)^{-1}v(e),
\qquad \|w(e)-x\|\le\eta/g.
\tag{26}
$$

The inverse and vector on the right of (26) are placed in the complementary coordinate space. The complete physical norm of its reconstruction is at least one: its interior component along $a$ remains exactly one, the other retained interior components are orthogonal to $a$, and the regular interior field is orthogonal to all of $Z$.

For a unique controlled crossing, suppose additionally that the differentiability hypotheses of (19) hold and, throughout the interval,

$$
\boxed{
2\frac{\nu(e)}{\sigma_+(T_b(e))}
\frac{\eta}{g}
\left(\tau+\|A(e)\|\frac{\eta}{g}\right)<1.
}
\tag{27}
$$

At a zero, the boundary coordinate of $w$ has norm at most $\eta/g$, and its transverse residual satisfies

$$
\|\mathcal L(e)w(e)\|
\le\tau+\|A(e)\|\eta/g.
\tag{28}
$$

Equations (19), (20), and the physical norm lower bound imply $f'(e)<0$ at every zero. Thus (25) has exactly one zero in this interval, with a one-dimensional constrained kernel. The same interval contains at most one full matching zero, and it contains one precisely when

$$
\boxed{\mathcal L(e_c)w(e_c)=0}
\tag{29}
$$

at that uniquely determined constrained energy $e_c$. This is a quantitative count for the constrained problem and an exact remaining test for the physical problem. A small value in (28) does not replace the equality in (29).

The gap in (24) is the spacing of the actual constrained conservative complement, including all the other retained core levels and boundary modes. It is not the residual $d$, a presumed mean interior level spacing, or the positive radiation singular value. None of the existing core quasimode estimates supplies this gap. If it collapses, (25) does not justify a controlled crossing; if it holds but (29) fails, that crossing is not an eigenvalue.

For the concrete rate (9a), the relation of the missing high-energy quantities can be stated in powers of $h$. If actual uniform bounds on the required interval were to give

$$
g_h\ge c h^\gamma,\qquad
\|A_h(e)\|\le C h^{-a},\qquad
\frac{\nu_h(e)}{\sigma_+(T_{b,h}(e))}\le C h^{-b},
\tag{30}
$$

with fixed nonnegative exponents, then (27) holds for small $h$ whenever

$$
2+2\varepsilon>2\gamma+a+b.
\tag{31}
$$

The constrained crossing lies within $O(h^{2+2\varepsilon-\gamma})$ of the actual Rayleigh value $\lambda_h$, provided an interval larger than that width stays within the chart and satisfies (30). This is a conditional scaling test for quantities defined above; no one of the three high-energy bounds in (30) is established here. Even if all hold, (29) remains the exact BFSS requirement.

## Consequence

For the constructed BFSS core vector, an adaptive exact chart removes the radiation projection obstruction completely. The unresolved issue is the conservative conormal equation, including its boundary component transverse to the moving radiation-free space. Equations (24) and (27) show exactly which conservative gap, positive radiation singular value, weighted physical response, and actual matrix norm would certify a controlled crossing. Equation (29) is still required to turn it into a positive BFSS eigenstate. No such equality or unbounded sequence is established here.
