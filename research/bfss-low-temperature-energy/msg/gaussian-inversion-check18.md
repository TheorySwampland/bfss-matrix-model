# Gaussian inversion and dilation check

The proposed all-branch inversion and dilation bound in [the rank response](rank-response18.md) passes, with a stronger exact relative-entropy accounting identity. The two gains share one budget; they must not each spend that budget and then be added. The full-to-corner derivative relation also passes for the actual conditional physical states, without imposing a conditional Gibbs virial identity. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [coordination](continuation18.md), and [rank assignment](rank-task18.md) were read. This is an independently checkable continuation-18 message, not a promoted proof source or a claim about the final rank defect.

## Finite input and branch

Fix \(N\ge2\), \(m,\beta>0\), and let \(\rho=Z^{-1}e^{-\beta H}\) be the prescribed full-singlet Gibbs state. Write \(H=T+V+F+M\), with \(M=Nm^2R^2/2\), \(d=N^2-1\), and \(R^2=\sum_I\operatorname{Tr}X_I^2\). All energy traces below are quadratic-form expectations. Existing bounds give finite \(T_\rho,V_\rho,M_\rho,\langle|F|\rangle_\rho\), finite entropy \(S(\rho)=\beta E+\log Z\), and finite fourth radial moment. The latter is used for the bin entropy and corner \(W\), not for the branch form domain.

Use precisely the binned instrument in the rank response:

\[
K_y=(2\pi\epsilon^2)^{-45/4}
e^{-|y-Q|^2/(4\epsilon^2)},\qquad
\omega_j=\int_{C_j}K_y\rho K_y\,dy,
\qquad p_j=\operatorname{Tr}\omega_j,
\qquad \rho_j=\omega_j/p_j.
\tag{1}
\]

The bin integral is essential; replacing it by a single square root of a bin-probability multiplier would change the channel. Every \(K_y\) is a scalar gauge-invariant bosonic multiplier, so all branches stay on the original full-singlet Hilbert space and retain every fermion mode. The trace-norm instrument and form identity are established explicitly in the [trace and domain subcheck](gaussian-trace-instrument-subcheck18.md). Their constants also follow directly from

\[
\int K_y^2dy=I,\qquad
\sum_{a=1}^{45}|D_XQ_a|^2=\frac{20R^2}{N^2},
\qquad
\int (\partial_ag_\epsilon)(\partial_bg_\epsilon)dy
=\frac{\delta_{ab}}{4\epsilon^2}.
\tag{2}
\]

Consequently, with \(e=e_\epsilon\),

\[
\begin{aligned}
e&=\frac{5\langle R^2\rangle_\rho}{2N^3\epsilon^2},\\
\sum_jp_jT_j&=T_\rho+e,\\
\sum_jp_j(V_j,M_j,F_j)&=(V_\rho,M_\rho,F_\rho),\\
\sum_jp_j\langle|F|\rangle_j&=\langle|F|\rangle_\rho,\\
\sum_jp_jE_j&=E+e.
\end{aligned}
\tag{3}
\]

All separate nonnegative moments have finite averages. Hence every positive-probability branch has finite \(T_j,V_j,M_j,\langle|F|\rangle_j\) and finite regulated form energy. In particular no exterior outcome or rare branch is discarded. In this message \(F_j=\langle F\rangle_j\) is a scalar and \((F_j)_+=\max(F_j,0)\); it is not the expectation of the positive-part operator \(F_+\).

For completeness, the bin-label entropy is finite with the stated logarithmic bound. The pointer law is \(Y=Q+G\), with \(G\sim N(0,\epsilon^2I_{45})\), and its cube label obeys \(|J-Y/\epsilon|\le\sqrt{45}/2\). Thus \(\epsilon^2\mathbb E|J|^2\le C\) for \(0<\epsilon\le1\). Comparing its law with the discrete Gaussian proportional to \(e^{-\epsilon^2|j|^2}\) gives

\[
H(p)\le\epsilon^2\mathbb E|J|^2
+\log\sum_{j\in\mathbb Z^{45}}e^{-\epsilon^2|j|^2}
\le45\log(1/\epsilon)+C.
\tag{4}
\]

The constant is uniform under the actual fixed-mass fourth-moment bound. This is a countable Shannon entropy, not a differential entropy.

## Exact input relative entropy

The following direct argument avoids any continuous-pointer entropy assumption. Define the trace-preserving completely positive map into a direct sum by

\[
\Phi(A)=\bigoplus_j\int_{C_j}K_yAK_y\,dy.
\quad\text{Then}\quad
\Phi(I)=\bigoplus_j B_j\le I,
\qquad B_j=\int_{C_j}K_y^2dy\le I.
\tag{5}
\]

This is a subunital map even though the input and output Hilbert spaces differ. Its output eigenvalues are majorized by those of the input. To see this without a finite-dimensional assumption, take an output projection \(P\) of finite rank \(r\). The dual satisfies \(0\le\Phi^*(P)\le I\) and

\[
\operatorname{Tr}\Phi^*(P)
=\operatorname{Tr}[P\Phi(I)]\le r.
\tag{6}
\]

The trace equality is obtained first with finite-rank input projections and then by normality and monotone convergence. The Ky Fan variational principle therefore gives \(\operatorname{Tr}[P\Phi(\rho)]\le\sum_{k=1}^r\lambda_k(\rho)\). Both states have trace one. Countable spectral majorization and the concavity of \(-u\log u\), by truncation, imply

\[
S(\Phi(\rho))=H(p)+\sum_jp_jS(\rho_j)\ge S(\rho).
\tag{7}
\]

All these entropies are actually finite. For each branch the original Gibbs variational inequality gives

\[
0\le S(\rho_j)\le\beta E_j+\log Z.
\quad\text{Hence}\quad
\sum_jp_jS(\rho_j)
\le\beta(E+e)+\log Z=S(\rho)+\beta e<\infty.
\tag{8}
\]

Finite \(H(p)\) then gives the finite direct-sum entropy in (7). There is no subtraction of infinite entropies. Writing \(S_j=S(\rho_j)\) and using the strictly positive original Gibbs density, every branch has the finite identity

\[
D(\rho_j\Vert\rho)=\beta E_j-S_j+\log Z.
\tag{9}
\]

The energy and entropy series in (3) and (8) are integrable, so summing gives the exact finite relation

\[
\boxed{
\mathcal C:=\sum_jp_jD(\rho_j\Vert\rho)
=\beta e+S(\rho)-\sum_jp_jS_j,
\qquad
0\le\mathcal C\le\beta e+H(p).
}
\tag{10}
\]

One can alternatively use the pointer entropy proof elsewhere in the rank construction to obtain the lower branch-entropy bound. Equations (5)–(8) prove precisely the full-state bound needed here independently of that stronger all-cut result.

## Inversion followed by dilation

Let \(\mathsf P\) be bosonic inversion on the full wavefunction:

\[
(\mathsf P\psi)(X)=\psi(-X),
\qquad
\mathsf P T\mathsf P=T,\quad
\mathsf P V\mathsf P=V,\quad
\mathsf P M\mathsf P=M,\quad
\mathsf P F\mathsf P=-F.
\tag{11}
\]

The fermions are unchanged. This unitary commutes with the full gauge action and preserves its singlet space. It also preserves the positive-mass form domain, since the separate kinetic and polynomial form expectations are unchanged up to the displayed sign. No spatial spin or fermion-parity symmetry is being assumed.

Choose \(\mathsf P_j=\mathsf P\) if \(F_j>0\) and \(\mathsf P_j=I\) otherwise, and put \(\eta_j=\mathsf P_j\rho_j\mathsf P_j^*\). Its Yukawa expectation is \(-|F_j|\), its entropy remains \(S_j\), and the energy decrease is \(2(F_j)_+\). For the coordinate dilation whose output position is \(sX\),

\[
(U_s\psi)(X)=s^{-9d/2}\psi(X/s),
\qquad
q_j^-(s):=\operatorname{Tr}(H U_s\eta_jU_s^*)
=T_js^{-2}+V_js^4+M_js^2-|F_j|s.
\tag{12}
\]

Each finite \(s>0\) preserves the physical space and the form domain. Normalizability implies \(T_j,M_j>0\): a nonzero \(L^2\) state cannot have zero gradient or be supported only at the origin. Thus

\[
(q_j^-)''(s)=6T_js^{-4}+12V_js^2+2M_j>0,
\qquad
q_j^-(s)\longrightarrow+\infty
\quad(s\downarrow0\text{ or }s\uparrow\infty).
\tag{13}
\]

There is a unique finite minimizing \(s_j>0\). Set

\[
I_j^-=q_j^-(1)-q_j^-(s_j)\ge0,
\qquad
G_j=2(F_j)_++I_j^-,
\qquad
\tau_j=U_{s_j}\eta_jU_{s_j}^*.
\tag{14}
\]

For every branch \(\tau_j\) has finite separate form moments, entropy \(S_j\), and finite relative entropy to \(\rho\). Its energy is \(E_j-G_j\). Subtracting two finite Gibbs identities gives

\[
\boxed{
D(\rho_j\Vert\rho)
=\beta G_j+D(\tau_j\Vert\rho).
}
\tag{15}
\]

All terms on the right are nonnegative. Summing (15), using the finite left side from (10), is therefore justified by monotone convergence and gives the requested combined budget with its retained output remainder:

\[
\boxed{
\beta\sum_jp_j\bigl[2(F_j)_++I_j^-\bigr]
+\sum_jp_jD(\tau_j\Vert\rho)
=\mathcal C
\le\beta e+H(p).
}
\tag{16}
\]

In particular, with \(B=e+H(p)/\beta\),

\[
\sum_jp_j\bigl[2(F_j)_++I_j^-\bigr]\le B,
\qquad
\sum_jp_j(F_j)_+\le B/2,
\qquad
\sum_jp_jI_j^-\le B-2\sum_jp_j(F_j)_+.
\tag{17}
\]

The all-branch statement follows directly from (15); it does not need to assume beforehand that a state-dependent dilation channel has an integrable generator, or to differentiate a countable series.

## Remixed output

The optimized output can also be realized as the trace-norm convergent density matrix \(\tau=\sum_jp_j\tau_j\), supported on the same full-singlet space. The physical Hamiltonian is nonnegative, so \(0\le E_j-G_j\le E_j\). Thus \(\operatorname{Tr}(H\tau)=E+e-\sum_jp_jG_j<\infty\). For explicit control of its separate terms, the already established pointwise estimate yields

\[
|F|\le\frac M2+\frac{32d}{m^2},
\qquad
H\ge T+V+\frac M2-\frac{32d}{m^2}.
\tag{18}
\]

This common coercive bound makes the output averages of \(T,V,M,|F|\) finite even if some minimizing scales are very large or small. Gibbs entropy control makes \(S(\tau)\) finite, and countable mixture concavity gives \(S(\tau)\ge\sum_jp_jS_j\). In fact, the finite mixture identity refines (16) to

\[
\boxed{
\beta\sum_jp_jG_j
+D(\tau\Vert\rho)
+\underbrace{\left[S(\tau)-\sum_jp_jS_j\right]}_{\chi_{\rm out}=\sum_jp_jD(\tau_j\Vert\tau)\ \in[0,H(p)]}
=\mathcal C.
}
\tag{19}
\]

This retains both the output free-energy cost and the correlation with the branch label. All sums and differences in (19) are finite. It is not an assertion that the optimized output is Gibbs, that its branches are independent across a color cut, or that its conditional boundary marginal is unchanged.

## Quantitative conditional virial control

There is a convenient strengthening of the scalar certificate. Positivity of the massless Hamiltonian on the full physical space, applied to \(\eta_j\), gives

\[
|F_j|\le T_j+V_j.
\tag{20}
\]

Set \(P_j=T_j+V_j+M_j>0\) and

\[
g_j^-=(q_j^-)'(1)=-2T_j+4V_j+2M_j-|F_j|.
\tag{21}
\]

Equation (20) implies \(-3P_j\le g_j^-\le4P_j\). On \(3/4\le s\le5/4\), equation (13) gives \((q_j^-)''(s)\le19P_j\). The trial scale \(1-g_j^-/(19P_j)\) belongs to that interval, so Taylor's upper bound gives

\[
I_j^-\ge\frac{(g_j^-)^2}{38P_j}.
\tag{22}
\]

This is the elementary scalar estimate used in the completed corner source, applied here only after the physical branch inversion. Combining it with the single budget (16), for every real family \(h_j\) with \(\sum_jp_jh_j^2P_j<\infty\), gives

\[
\begin{aligned}
\sum_jp_j\frac{(g_j^-)^2}{P_j}
&\le38\left[B-2\sum_jp_j(F_j)_+\right],\\
\left|\sum_jp_jh_jg_j^-\right|^2
&\le38\left[B-2\sum_jp_j(F_j)_+\right]
\sum_jp_jh_j^2P_j.
\end{aligned}
\tag{23}
\]

Writing \(g_j=-2T_j+4V_j+2M_j+F_j=g_j^-+2(F_j)_+\), equations (3), (17), and Cauchy–Schwarz imply

\[
\begin{aligned}
\sum_jp_j|g_j^-|
&\le\sqrt{38B\,[T_\rho+V_\rho+M_\rho+e]},\\
\sum_jp_j|g_j|
&\le\sqrt{38B\,[T_\rho+V_\rho+M_\rho+e]}+B.
\end{aligned}
\tag{24}
\]

As a consistency identity, the source Gibbs virial relation and (3) give \(\sum_jp_jg_j=-2e\) and \(\sum_jp_jg_j^-=-2e-2\sum_jp_j(F_j)_+\). Neither identity states that any individual conditional derivative vanishes.

At \(\epsilon=1/n\), uniformly for \(N>n\ge2\) and \(\beta\) in a fixed compact positive interval, \(e\le Cn^2/N^2\le C\), \(B\le C(1+\log n)\), and \(T_\rho+V_\rho+M_\rho\le CN^2\). Thus

\[
\sum_jp_j(F_j)_+\le C(1+\log n),
\qquad
\sum_jp_j|g_j^-|+\sum_jp_j|g_j|
\le CN\sqrt{1+\log n}.
\tag{25}
\]

The \(B\) term in (24) is absorbed since \(N>n\ge2\). These are uniform fixed-mass bounds, not mass-removal estimates.

## Exact conditional corner derivative

Now assume \(N>n\ge2\), put \(x=n/N\), \(\alpha=(n^2-1)/(N^2-1)\), and let \(W_j=\langle W_N\rangle_j\). The established fourth radial moment and multiplication preservation imply \(\sum_jp_jW_j=W_\rho<\infty\), so every occupied branch has finite \(W_j\). The exact Haar coefficient identity applies to every full gauge-invariant state of these moments; its derivation does not assume that the state is Gibbs. Therefore it applies separately to each actual \(\rho_j\).

Take its complete corner marginal and the natural corner dilation \(A\mapsto x^{-1/2}A\), giving \(\widehat\rho_{A,j}\). For a further corner scale \(s\), the source identity is

\[
\operatorname{Tr}(H_{n,m}U_s\widehat\rho_{A,j}U_s^*)
=\alpha q_{x,j}(s),
\qquad
q_{x,j}(s)=T_js^{-2}+[xV_j+(1-x)W_j]s^4+M_js^2+\sqrt{x}F_js.
\tag{26}
\]

Define the actual corner derivative \(g_{A,j}=\alpha q_{x,j}'(1)\). Direct subtraction, using \(\sqrt{x}-1=-(1-x)/(1+\sqrt{x})\), gives

\[
\boxed{
\frac{g_{A,j}}\alpha
=g_j+(1-x)\left[4(W_j-V_j)-\frac{F_j}{1+\sqrt{x}}\right].
}
\tag{27}
\]

The displayed \(g_j\) is indispensable. Dropping it branchwise would impose a false conditional Gibbs virial identity. Its averaged absolute size is controlled by (24), not by exact cancellation within each branch.

Bosonic inversion factors across the complete color cut and commutes with the natural corner dilation. The corner of \(\eta_j\) is therefore the bosonically inverted original corner precisely when \(F_j>0\). It has the energy polynomial

\[
q_{x,j}^-(s)=T_js^{-2}+[xV_j+(1-x)W_j]s^4+M_js^2-\sqrt{x}|F_j|s.
\tag{28}
\]

For \(g_{A,j}^-=\alpha(q_{x,j}^-)'(1)\), the parity-selected relation is

\[
\boxed{
\frac{g_{A,j}^-}\alpha
=g_j^-+(1-x)\left[4(W_j-V_j)+\frac{|F_j|}{1+\sqrt{x}}\right],
\qquad
g_{A,j}^-=g_{A,j}-2\alpha\sqrt{x}(F_j)_+.
}
\tag{29}
\]

For any \(h_j\) as in (23), that same weighted estimate controls the difference between \(g_{A,j}^-/\alpha\) and the interaction bracket on the right of (29). Replacing the original signed bracket by the parity-selected bracket costs exactly

\[
\begin{aligned}
&\sum_jp_j\left\{
\left[4(W_j-V_j)+\frac{|F_j|}{1+\sqrt{x}}\right]
-\left[4(W_j-V_j)-\frac{F_j}{1+\sqrt{x}}\right]\right\}\\
&\hspace{25mm}=
\frac{2\sum_jp_j(F_j)_+}{1+\sqrt{x}}
\le\frac B{1+\sqrt{x}}.
\end{aligned}
\tag{30}
\]

The full inversion and dilation are physical full-rank unitaries, which is why (15)–(19) use the original full Gibbs reference. A further dilation of only the corner is a different operation: its extracted energy is accounted for by the charged-sector relative entropy of that corner. It cannot be charged again to the full-state budget (16) without a separate physical full-state construction. Likewise, the parity-selected boundary marginal is its actual conjugated boundary marginal; one must not silently retain an unconditioned boundary reference.

The [independent corner algebra check](gaussian-corner-inversion-check18.md) gives a slightly sharper consequence of the same common budget. Put \(K=\sum_jp_jP_j\), \(B_F=2\sum_jp_j(F_j)_+\), and \(B_I=\sum_jp_jI_j^-\). Then \(B_F+B_I\le B\), while (20) gives \(B_F\le2K\). Hence

\[
\sum_jp_j|g_j|
\le\sqrt{38KB_I}+B_F
\le\sqrt{38KB_I}+\sqrt{2KB_F}
\le\sqrt{40KB}.
\tag{31}
\]

This removes the separate additive \(B\) in (24), and the same argument with \(\sqrt{x}B_F\) gives a constant \(38+2x\) for the original corner derivative against the parity-selected interaction bracket.

## Coherent residual audit

The [conditional variational response](gaussian-variational-response18.md), equations (9), (18)–(20), and (24)–(26), was checked in addition to the original assignment. Its common budget (9) is precisely (16) after dropping the nonnegative output remainder. Its residual algebra passes. Two missing addition signs in each of its displayed equations (18) and (19) were corrected during this audit; the final displays contain the correct sums.

To give the corrected identity explicitly, set

\[
k_j=q_{x,j}(1)-E_j,\qquad
G_{x,j}=q_{x,j}(1)-\min_{s>0}q_{x,j}(s).
\tag{32}
\]

At \(s_0=x^{-1/6}\), the kinetic, full quartic, and signed Yukawa coefficients in \(q_{x,j}(s_0)\) are all \(x^{1/3}\). Therefore, with no conditional virial assumption,

\[
\begin{aligned}
k_j-G_{x,j}
&=\min_{s>0}q_{x,j}(s)-E_j\\
&\le
(x^{1/3}-1)E_j
+(x^{-1/3}-x^{1/3})M_j
+(1-x)x^{-2/3}W_j.
\end{aligned}
\tag{33}
\]

The corrected averaged bound is

\[
\sum_jp_j(k_j-G_{x,j})
\le
(x^{1/3}-1)(E+e)
+(x^{-1/3}-x^{1/3})M_\rho
+(1-x)x^{-2/3}W_\rho.
\tag{34}
\]

These averages are finite. The original corner energy has finite averaged separate moments by (26) and (3). The charged corner Hamiltonian has the common ambient lower bound \(H_{n,m}\ge-32(n^2-1)/m^2\), which gives \(q_{x,j}(s)\ge-32d/m^2\) for every branch and every \(s\). Thus the optimizing corner gains have finite average; one does not need positivity on a charged corner. The same lower bound and coercivity control all separately averaged moments after corner optimization if that output is used.

Allowing inversion in the corner optimization can only improve (33). More precisely, let

\[
G_{x,j}^{\mathrm{both}}
=q_{x,j}(1)-\min_{s>0}q_{x,j}^-(s).
\tag{35}
\]

Its extracted work per \(\alpha\) is \(2\sqrt{x}(F_j)_++[q_{x,j}^-(1)-\min q_{x,j}^-]\), rather than \(2(F_j)_+\) plus that corner dilation gain. Evaluating its residual at the same \(s_0\) yields the sharper bound

\[
k_j-G_{x,j}^{\mathrm{both}}
\le
(x^{1/3}-1)E_j
+(x^{-1/3}-x^{1/3})M_j
+(1-x)x^{-2/3}W_j
-2x^{1/3}(F_j)_+.
\tag{36}
\]

The averaged magnitude of this additional inversion correction is at most \(x^{1/3}B\) by (17). This retains the distinction between full physical inversion work and naturally rescaled corner inversion work.

The conditional virial rewrite in the response's equation (20) is exact as stated. Solving the two linear identities \(E_j=T_j+V_j+M_j+F_j\) and \(g_j=-2T_j+4V_j+2M_j+F_j\) gives

\[
F_j=\frac23E_j-2V_j-\frac43M_j+\frac13g_j,
\qquad
T_j=\frac13E_j+V_j+\frac13M_j-\frac13g_j.
\tag{37}
\]

Substitution in (26) gives

\[
\begin{aligned}
q_{x,j}(s)-E_j
={}&(s^{-1}-\sqrt{x}s^2)^2V_j\\
&+\left(s^2+\frac13s^{-2}-\frac43\sqrt{x}s\right)M_j\\
&+(1-x)s^4W_j\\
&+\left(\frac13s^{-2}+\frac23\sqrt{x}s-1\right)E_j\\
&+\frac13(\sqrt{x}s-s^{-2})g_j.
\end{aligned}
\tag{38}
\]

The \(M_j\) coefficient is nonnegative because at \(x=1\) its numerator after multiplication by \(3s^2\) is \((s-1)^2(3s^2+2s+1)\), and decreasing \(x\) increases that coefficient. At \(s_0=x^{-1/6}\), both the \(V_j\) and \(g_j\) coefficients vanish, recovering (33) exactly. Equations (33)–(38) do not bound the surviving mass and Gram terms from above by a subplanar quantity, so this successful algebra check does not close the rank comparison.

## Two-sided residual audit

The response's additional factorization (24) and lower bounds (25)–(26) also pass for every \(0<x<1\). Put \(a=x^{1/3}\), and use a symbol \(u>0\) for the additional full scale. Direct substitution in (26) gives

\[
\boxed{
q_{x,j}(x^{-1/6}u)
=a\,q_j(u)
+(a^{-1}-a)M_ju^2
+(1-x)a^{-2}W_ju^4.
}
\tag{39}
\]

The two extra terms are nonnegative because \(M_j,W_j\ge0\) and \(a\le1\). Here \(q_j(u)=T_ju^{-2}+V_ju^4+M_ju^2+F_ju\) is the signed full-state dilation polynomial. If \(I_j=E_j-\min q_j\), equation (39) implies

\[
k_j-G_{x,j}
=\min q_{x,j}-E_j
\ge-(1-a)E_j-aI_j.
\tag{40}
\]

Since \(q_j^-(u)\le q_j(u)\) for every \(u\), one has \(I_j\le G_j=2(F_j)_++I_j^-\). Thus the already proved common budget gives \(\sum_jp_jI_j\le B\), without needing to spend a second budget. The factorization (39) holds with both polynomials replaced by their parity-selected versions. Its full-state minimum is \(E_j-G_j\), so the same lower bound holds after allowing both corner operations, with \(I_j\) replaced by \(G_j\).

For either the dilation-only residual \(\mathcal R_j=k_j-G_{x,j}\) or the inversion-and-dilation residual \(\mathcal R_j=k_j-G_{x,j}^{\mathrm{both}}\), this proves

\[
\boxed{
\begin{aligned}
-(1-a)(E+e)-aB
&\le\sum_jp_j\mathcal R_j\\
&\le-(1-a)(E+e)
+(a^{-1}-a)M_\rho
+(1-x)a^{-2}W_\rho.
\end{aligned}
}
\tag{41}
\]

For the second residual, (36) retains the further nonpositive correction \(-2a\sum_jp_j(F_j)_+\) in this upper bound if desired. The interval (41) is an exact finite-rank consequence with the stated allowance for all ratios. Its coefficients need not stay bounded as \(x\downarrow0\), and it does not supply a vanishing bound on the complete normalized rank defect. It also confirms that the particular inherited corner polynomial is nonnegative: the full physical polynomial in (39) is nonnegative, as are the additional terms. No general positivity assertion for arbitrary charged corner states is needed.

## Scope

The new checked conclusions are the exact common work budget (16), its remixed form (19), the quantitative sign and conditional-virial estimates (23)–(25), the original and parity-selected corner relations (27) and (29), and the residual bounds (33)–(41). They preserve every countable branch and have finite energy, entropy, and relative-entropy accounting throughout. They do not bound the remaining interaction bracket or the combined charged heat, carrier, overlap, and output-relative-entropy defect. In particular, controlling the small \(g_j^-\) term in (29) gives no smallness or sign of the surviving bracket by itself.

The independently delegated algebra check is recorded in [Gaussian corner inversion check](gaussian-corner-inversion-check18.md). All 52 displayed equation tags, mathematical delimiter pairs, local links, and whitespace were checked. Exact rational substitutions independently confirmed the conditional virial rewrite and coherent residual identity; these checks supplement the algebraic proofs above and do not replace them.

## Inversion in the conditional energy floor

The requested extension of the [conditional energy floor](gram-quartic-floor-check18.md#optimized-conditional-energy) passes. Bosonic inversion may be included both before the full physical minimization and in the corner optimization. The proposed mean kinetic bound is unchanged, and the residual relative to the original branch energy has the correction \(-x\overline{\jmath}\). This coefficient does not identify full inversion work with corner inversion work: the direct corner Yukawa change still carries \(\sqrt{x}\), as in (29) and (35).

In this section only, use normalized lowercase expectations \(t_j=T_j/N^2\), \(v_j=V_j/N^2\), \(\mu_j=M_j/N^2\), \(f_j=F_j/N^2\), \(e_j=E_j/N^2\), and \(w_j=W_j/N^2\). The original Gaussian IMS allowance continues to be denoted \(e_\epsilon\), so it is distinct from each normalized branch energy \(e_j\). Write

\[
\begin{aligned}
Q_j^-(s)
&=t_js^{-2}+v_js^4+\mu_js^2-|f_j|s,\\
e_j^{\rm inv}
&=Q_j^-(1)=e_j-2(f_j)_+,\\
i_j^-&=e_j^{\rm inv}-\min_{s>0}Q_j^-(s),\\
\jmath_j&=2(f_j)_++i_j^-=\frac{G_j}{N^2},\\
e_j^*&=\min_{s>0}Q_j^-(s)=e_j-\jmath_j.
\end{aligned}
\tag{42}
\]

The unique minimizing scale \(s_j>0\) exists by (12)–(14). The starred physical state is obtained by the full inversion already selected in (11)–(14), followed by its full scale \(s_j\). Its normalized moments are exactly

\[
\begin{aligned}
t_j^*&=t_js_j^{-2},&
v_j^*&=v_js_j^4,&
\mu_j^*&=\mu_js_j^2,\\
f_j^*&=-|f_j|s_j,&
w_j^*&=w_js_j^4,&
(t_j^*)^2w_j^*&=t_j^2w_j,\\
0&=-2t_j^*+4v_j^*+2\mu_j^*+f_j^*.
\end{aligned}
\tag{43}
\]

All of these are actual full physical states. Positivity of the massless full Hamiltonian gives \(0\le\mu_j^*\le e_j^*\le e_j^{\rm inv}\le e_j\). Thus \(0\le\jmath_j\le e_j\), and no negative starred energy is being used. The original physical dilation family also gives \(f_j\ge-2\sqrt{t_jv_j}\): divide its nonnegative massless energy by the positive scale and minimize \(t_js^{-3}+v_js^3\). Consequently,

\[
e_j\ge(\sqrt{t_j}-\sqrt{v_j})^2+\mu_j,
\qquad
v_j\le(\sqrt{t_j}+\sqrt{e_j})^2.
\tag{44}
\]

This uses the original energy \(e_j\), so a positive original Yukawa expectation causes no failure of the estimate. Applying the same physical argument after inversion would also prove the stronger two-sided bound \(|f_j|\le2\sqrt{t_jv_j}\), but the weaker form in (44) suffices.

If \(s_j\ge1\), then \(t_j^*\le t_j\). If \(s_j<1\), the exact starred virial identity implies \(t_j^*=v_j^*+(e_j^*+\mu_j^*)/3\), and therefore

\[
\begin{aligned}
t_j^*
&\le v_j+\frac23 e_j\\
&\le t_j+2\sqrt{t_je_j}+\frac53e_j.
\end{aligned}
\quad\Longrightarrow\quad
\overline{t^*}\le
C_*:=\bar t+2\sqrt{\bar t\,\bar e}+\frac53\bar e.
\tag{45}
\]

The same upper expression also bounds the \(s_j\ge1\) case. Cauchy–Schwarz justifies the averaged square-root term. In particular, the original proposed \(C_*\) is valid without replacing \(\bar e\) by an inverted or starred energy. Finiteness requires only the already available finite means \(\bar t,\bar e\).

To verify the corner comparison directly, for \(\zeta\in\{-1,1\}\) define the energy per \(\alpha N^2\) obtained from the original full branch after optional inversion and a further corner scale \(r\):

\[
Q_{x,j}^{(\zeta)}(r)
=t_jr^{-2}+[xv_j+(1-x)w_j]r^4
+\mu_jr^2+\zeta\sqrt{x}f_jr.
\tag{46}
\]

At every positive \(r\), the minimizing sign is the same as the full minimizing sign: it makes \(\zeta f_j=-|f_j|\). Denote this polynomial by \(Q_{x,j}^-(r)\), and let \(Q_{x,j}^*(r)\) be the signed polynomial formed from the starred moments in (43). The corner coefficients and scale laws give the exact identity

\[
\boxed{
Q_{x,j}^*(r)=Q_{x,j}^-(s_jr),
\qquad
\inf_{\zeta=\pm1,\ r>0}Q_{x,j}^{(\zeta)}(r)
=\inf_{r>0}Q_{x,j}^-(r)
=\inf_{r>0}Q_{x,j}^*(r).
}
\tag{47}
\]

The change of variable \(r\mapsto s_jr\) is a bijection of the positive half-line for every branch; no uniform bound on \(s_j\) is needed. Since \(f_j^*\le0\), allowing another inversion in the starred corner cannot lower this infimum further. Both the full inversion and the natural corner scaling commute with taking the appropriate complete marginal, so (47) is an identity for the actual conditional corner energies, not merely a formal match of unrelated polynomials.

Use the universal branchwise floor \(t_j^2w_j\ge c>0\) from the cited source, rather than applying its stronger Gaussian averaged Gram bound to each rare starred branch. The invariant product in (43) gives the same \(c\) in every starred branch. Set \(u=(c/4)^{1/3}\) and recall the positive decreasing convex function

\[
\Phi_c(t)=
\begin{cases}
3u/4-t/2,&0\le t\le u,\\
c/(16t^2),&t\ge u.
\end{cases}
\tag{48}
\]

The checked virial-state floor applies to each starred branch:
\(\inf_r Q_{x,j}^*(r)-e_j^*\ge(1-x)[\Phi_c(t_j^*)-e_j^*]\).
By (42) and (47), the original branch residual consequently obeys

\[
\begin{aligned}
\inf_{\zeta,r}Q_{x,j}^{(\zeta)}(r)-e_j
&=\bigl[\inf_rQ_{x,j}^*(r)-e_j^*\bigr]-\jmath_j\\
&\ge(1-x)[\Phi_c(t_j^*)-e_j^*]-\jmath_j\\
&=(1-x)[\Phi_c(t_j^*)-e_j]-x\jmath_j.
\end{aligned}
\tag{49}
\]

Jensen's inequality, the monotonicity of \(\Phi_c\), and (45) now give the proposed extension exactly:

\[
\boxed{
\sum_jp_j\left[
\inf_{\zeta=\pm1,\ r>0}Q_{x,j}^{(\zeta)}(r)-e_j
\right]
\ge
(1-x)[\Phi_c(C_*)-\bar e]-x\overline{\jmath}.
}
\tag{50}
\]

The factor \(x\) in (49)–(50) comes from the arithmetic
\(-(1-x)e_j^*-\jmath_j=-(1-x)e_j-x\jmath_j\).
It is not a claim that corner inversion extracts \(x\) times the full inversion energy. Before any minimization, direct inversion changes the full normalized energy by \(2(f_j)_+\), while it changes the naturally scaled corner energy per \(\alpha N^2\) by \(2\sqrt{x}(f_j)_+\). Both facts are retained in (42) and (46), so there is no parity-factor mismatch.

Countable averaging introduces no additional hypothesis on the starred Gram moment. Each starred \(w_j^*\) is finite, but \(\sum_jp_jw_j^*\) need not be assumed finite: by (47), the corner infimum can be tested at scale \(1\) in the original inverted branch, where the original \(t_j,v_j,\mu_j,w_j\) have finite means. Its minimum is nonnegative by the factorization (39), applied after inversion. Hence these corner minima and the residuals in (50) have finite averages. Also \(v_j^*\le t_j^*\), \(\mu_j^*\le e_j\), and \(|f_j^*|\le t_j^*+v_j^*\), so (45) and the physical positivity bounds give finite averages of the other starred moments. Every individual operation preserves the full physical form domain.

For the actual Gaussian ensemble, the previously proved single budget (16), with \(B_\epsilon=e_\epsilon+\beta^{-1}H(p)\), supplies

\[
0\le\overline{\jmath}
\le\frac{B_\epsilon}{N^2},
\qquad
\bar t=\frac{T_\rho+e_\epsilon}{N^2},
\qquad
\bar e=\frac{E+e_\epsilon}{N^2}.
\tag{51}
\]

Thus (50) remains valid with \(-xB_\epsilon/N^2\) on its right-hand side. At \(\epsilon=1/n\), the fixed-mass uniform bounds give

\[
\frac{x\overline{\jmath}}{1-x}
\le\frac{B_\epsilon}{N(N-n)}
\le C\frac{1+\log n}{n}
\longrightarrow0
\quad\text{uniformly for }N>n.
\tag{52}
\]

The same conditional positive-energy-floor criterion therefore survives the larger inversion-and-dilation family. Its threshold still depends on the normalized kinetic mean and the fixed-mass bounds through \(C_*\); it supplies no established mass-uniform or low-temperature threshold, and it still concerns only the energy part of the retained rank comparison.
