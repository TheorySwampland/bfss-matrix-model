# Stationary two-energy contact row

Date: 2026-10-16. Batch: 047. Status: an exact averaged boundary spectral identity and a two-energy Green decomposition for the actual original incoming extractor. They identify a specific obstruction to obtaining its energy-diagonal coupling from a frozen boundary distribution. No nonzero entry of the original incoming scattering matrix is evaluated. The unit [ENTRY](../ENTRY.md) was reread in full. No additional independent review was requested.

## Fixed boundary row

Fix $h$, a nonthreshold reference energy $E_0$, and the original source space $\mathscr B_h$ and extractor

$$
\Gamma_0=\Gamma_{2,h}(E_0)
=G_0^{-1}S_0^*J_- ,
\qquad G_0=S_0^*J_-S_0>0.
\tag{1}
$$

Here $S_0$ is the original order-two physical incoming column, including its endpoint reconstruction, and $\mathcal C_-$ contains both physical Cauchy rows. These are the operators of [incoming coefficient normalization](incoming-coefficient-schur-normalization.md), not a bare oscillator projection.

On a regular nonthreshold energy interval $I$, let $\widetilde\Psi_{\rm sc}(E)$ denote the actual global homogeneous scattering columns of [the global handoff](stationary-global-cauchy-handoff.md), normalized for the unitary energy spectral transform on their actual reducing scattering channel. Denote the orthogonal projector onto that channel by $P_{\rm ch}\le P_{\rm ac}$. No completeness in the full absolutely continuous subspace is assumed. More explicitly, if $\Psi_{\rm sc}(E)$ uses the earlier incoming-flux normalization, write

$$
\widetilde\Psi_{\rm sc}(E)=\Psi_{\rm sc}(E)D_h(E),
\tag{2}
$$

where $D_h(E)$ is the invertible channel normalization supplied by the spectral transform. This convention absorbs its density constant; an incoming-flux column is not silently treated as an energy-delta-normalized column. All statements below are unchanged as nonvanishing statements by the factor $D_h(E)$. They hold almost everywhere and ignore the discrete exceptional set when forming an absolutely continuous integral. Pole coordinates remain in the construction of the actual columns.

Define the frozen-extractor matrix and distributional boundary synthesis by

$$
B_0(E)=\Gamma_0\mathcal C_-\widetilde\Psi_{\rm sc}(E),
\qquad
Q_0=\mathcal C_-^*\Gamma_0^*.
\tag{3}
$$

The adjoints in $Q_0$ are distributional trace adjoints. The finite source and its physical cutoffs make $Q_0a$ a compactly supported distribution of order at most one. Choose $c>0$ with $H_h+c\ge1$ and an integer $k$ large enough that

$$
\widetilde Q_0=(H_h+c)^{-k}Q_0:
\mathscr B_h\longrightarrow\mathcal H_{
\rm phys}
\tag{4}
$$

is bounded. This uses the actual graph norm and local elliptic trace regularity at fixed $h$. No bound uniform in $h$ is asserted.

On this actual reducing channel, the spectral theorem gives the exact positive matrix identity

$$
\boxed{
\widetilde Q_0^*P_{\rm ch}\mathbf1_I(H_h)\widetilde Q_0
=\int_I(E+c)^{-2k}B_0(E)B_0(E)^*\,dE.
}
\tag{5}
$$

The identity measures this channel alone. Its full $P_{\rm ac}$ version requires a complete stationary transform on $I$; the existence of an isometric binary wave operator does not supply that completeness. The same channel restriction applies to (6)--(7) and (17) below. An embedded eigenvector does not contribute to (5); the eigenfield columns in $A_{\rm in}=(A_{\rm sc},A_K)$ require their separate discrete pairing.

There is a concrete sufficient witness. Suppose

$$
d=P_{\rm ch}\mathbf1_I(H_h)d\in\operatorname{Dom}(H_h+c)^k,
\qquad \Gamma_0\mathcal C_-d\ne0.
\tag{6}
$$

For any $a$ with $\langle a,\Gamma_0\mathcal C_-d\rangle\ne0$, Cauchy--Schwarz gives

$$
\boxed{
\int_I(E+c)^{-2k}\|B_0(E)^*a\|^2\,dE
\ge
\frac{|\langle a,\Gamma_0\mathcal C_-d\rangle|^2}
{\|(H_h+c)^kd\|^2}>0.
}
\tag{7}
$$

Thus an actual nonzero trace observation implies a nonzero *frozen-extractor* entry on a positive-measure energy set. The [complete-contact packet theorem](energy-resolved-contact-observation.md) supplies a nonzero pairing of an actual ac detector with a specified volume preparation. It does not evaluate the trace in (6). Replacing that volume pairing by (6) requires a trace comparison of the complete preparation, including the normal profile and its endpoint correction.

## Energy diagonal

The desired scattering block, in the normalization (2), is instead

$$
\widetilde A_{\rm sc}(E)
=\Gamma_{2,h}(E)\mathcal C_-\widetilde\Psi_{\rm sc}(E).
\tag{8}
$$

Even when the source spaces are identified in one common energy chart, the exact difference is

$$
B_0(E)-\widetilde A_{\rm sc}(E)
=\bigl(\Gamma_{2,h}(E_0)-\Gamma_{2,h}(E)\bigr)
\mathcal C_-\widetilde\Psi_{\rm sc}(E).
\tag{9}
$$

There is no positivity comparison between the two sides' squared norms. Nonzero mass in (5) alone does not show that (8) is nonzero anywhere. If one directly defines a spectral synthesis with fibers $\widetilde A_{\rm sc}(E)^*a$, its positive norm is indeed the integral of $\|\widetilde A_{\rm sc}(E)^*a\|^2$. Such a synthesis already contains the desired energy-dependent trace and is not obtained by applying a scalar function of $H_h$ to $Q_0a$.

The following actual Green identity makes the potential failure of energy freezing explicit. It does not rely on an abstract finite matrix example.

## Actual two-energy row

Let $U_0=\widehat{\mathcal P}_{5,h}(E_0)$ be the particular exact local column selected in [the original higher-pair observation](stationary-original-higher-pair-observation.md). On its connected exact neighborhood,

$$
(H_h-E_0)U_0=0,
\qquad
\mathcal C_-U_0=S_0+e_0,
\qquad \Gamma_0e_0=0.
\tag{10}
$$

Choose a compact domain $\Omega$ inside this neighborhood, with closed boundary $\Gamma$ containing the original incoming cap $\Sigma_-$. Retain every other endcap, lateral face, and fast face. Piecewise smooth cuts are allowed, with the Green identity understood by the corresponding trace form. Write $V_0=\mathbf1_\Omega U_0$ as a compactly supported $L^2$ column.

Use an inner product antilinear in its first argument. For the actual outward real Green conormal $N=(h^2/2)\partial_n$ with all physical metric and connection terms restored, put

$$
\begin{aligned}
\mathfrak b_F(u,v)
&=\langle N u,\gamma v\rangle_F
-\langle\gamma u,N v\rangle_F,\\
\mathfrak j_F(u,v)&=\frac{i}{h}\mathfrak b_F(u,v).
\end{aligned}
\tag{11}
$$

In the physical momentum pair this is the Hermitian flux pairing. For the principal pair $(u,-ih\partial_nu)$ its matrix is $\tfrac12\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)$. The exact density and mixed conormal are part of (11), rather than errors. On $\Sigma_-$ the chosen forward normal is opposite to the outward normal, so

$$
\mathfrak j_{\Sigma_-}(u,v)
=-\langle\mathcal C_-u,J_-\mathcal C_-v\rangle.
\tag{12}
$$

For any actual global scattering column $\Psi_E=\widetilde\Psi_{\rm sc}(E)\alpha$, Green's formula on this bounded domain gives

$$
\boxed{
\mathfrak j_\Gamma(U_0a,\Psi_E)
=\frac{i(E-E_0)}h\langle V_0a,\Psi_E\rangle.
}
\tag{13}
$$

No infinity term occurs in this identity. Both fields are actual homogeneous solutions on $\Omega$, at their displayed, possibly different energies.

Let $\mathfrak j_{\rm rest}$ be the sum over $\Gamma\setminus\Sigma_-$. Substituting (1), (10), and (12) into (13) gives the desired exact original-cap decomposition:

$$
\boxed{
\begin{aligned}
\langle a,G_0 B_0(E)\alpha\rangle
={}&\mathfrak j_{\rm rest}(U_0a,\Psi_E)\\
&-\langle e_0a,J_-\mathcal C_-\Psi_E\rangle\\
&-\frac{i(E-E_0)}h\langle V_0a,\Psi_E\rangle.
\end{aligned}}
\tag{14}
$$

At $E=E_0$, this is an identity for the actual desired entry $\widetilde A_{\rm sc}(E_0)$, with the last line absent. It retains the entire physical Cauchy defect and every complementary boundary row. The known nonzero local $004$ coefficient supplies only one component of the first line. Prescribing incoming or outgoing *open amplitudes at infinity* does not prescribe the remaining finite-cut components in that line.

The available defect splitting is $e_0=e_{\rm src}+e_{\rm rem}$ with source-phase size $O(h^3)$ and unrestricted size $O(h^{9/2})$. The source-phase exclusion used against the particular local backward detector does not apply automatically to $\mathcal C_-\Psi_E$. In particular the norm estimates for $e_0$ alone do not turn its pairing in (14) into an error below the local $h^{13/3}$ signal. A corresponding actual global trace estimate and phase comparison are still required.

The energy term in (14) also has its explicit factor $h^{-1}$. Treating a normal packet's energy spread as a harmless small correction is therefore not justified by its width alone. The full row, not only a scalar normal-envelope normalization, enters that comparison.

## Exact diagonal cancellation

For the full closed cut, define the frozen distribution $Q_{\Gamma,0}a$ by

$$
\langle Q_{\Gamma,0}a,f\rangle
=\mathfrak j_\Gamma(U_0a,f).
\tag{15}
$$

Integration by parts against a smooth global test field yields the actual distributional identity

$$
\boxed{
Q_{\Gamma,0}=-\frac{i}{h}(H_h-E_0)V_0.
}
\tag{16}
$$

Consequently its regularized Gram on the same reducing ac channel is

$$
\begin{aligned}
&\bigl[(H_h+c)^{-k}Q_{\Gamma,0}\bigr]^*
P_{\rm ch}\mathbf1_I(H_h)
\bigl[(H_h+c)^{-k}Q_{\Gamma,0}\bigr]\\
&\qquad=\frac1{h^2}V_0^*P_{\rm ch}\mathbf1_I(H_h)
(H_h-E_0)^2(H_h+c)^{-2k}V_0.
\end{aligned}
\tag{17}
$$

For a particular $a$, this Gram is nonzero exactly when $P_{\rm ch}\mathbf1_I(H_h)V_0a$ is nonzero: the scalar multiplier only vanishes at the single energy $E_0$, which has zero ac measure. No positivity of that particular truncated column's channel projection is asserted here. The full $P_{\rm ac}$ form is available when the stationary transform is complete on $I$.

In contrast, whenever $U(E)$ is the corresponding exact local column at energy $E$, its *energy-diagonal* full-cut row satisfies

$$
\boxed{
\mathfrak j_\Gamma\bigl(U(E)a,
\widetilde\Psi_{\rm sc}(E)\alpha\bigr)=0
}
\tag{18}
$$

for every admissible $a,\alpha$. Thus even a successful proof of positive frozen full-cut mass in (17) would coexist with the identically zero diagonal row (18). Equations (16)--(18) use the actual BFSS Hamiltonian and actual local homogeneous columns. They show precisely why an ac spectral norm of a frozen boundary distribution is insufficient to control an energy-dependent boundary row.

This exact cancellation concerns the complete closed-cut row. It does **not** assert that the original single-cap matrix (8) vanishes. For that matrix the missing complementary-cap and defect contributions are exactly (14). Establishing a nonzero trace witness for (7), then controlling (9) and those contributions, remains a genuine route; none of those estimates follows from the existing volume packet observation. The original $A_{\rm in}$ therefore remains unevaluated by this argument.
