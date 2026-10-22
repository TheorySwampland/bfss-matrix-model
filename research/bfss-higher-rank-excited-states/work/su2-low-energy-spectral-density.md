# SU(2) low-energy spectral density

Date: 2026-10-22. Batch: 076. Status: an actual physical low-energy density, complete spectral-factor estimate, and time-integrable local charge response derived from the near-zero resolvent square. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The input is [SU(2) zero-energy core resolvent square](su2-zero-core-resolvent-square.md), including its complete physical form placements, common zero limit, selected positive boundary derivative and positive point-energy gap. No earlier calculation is rerun. The evolution estimates below are obtained directly from the actual spectral measure and Hilbert-valued Fourier identities, with their source and target domains specified.

## Actual density

Let \(H=H_2\ge0\) be the full physical SU(2) Hamiltonian and \(\rho=\langle X\rangle\). Use

$$
\begin{aligned}
&0<\delta<\frac12,\qquad b=2-\delta,\qquad \alpha=1-\delta,\\
&\Pi_0=\mathbf1_{\{0\}}(H),\quad P_0=1-\Pi_0,\quad
P_{\mathrm c}=1-P_{\mathrm{pp}},\\
&\mathcal Q=D(H^{1/2}),\qquad
\mathcal D_s=\{u:\rho^su\in\mathcal Q\},\qquad
\mathcal Y_s=(\mathcal D_{-s})^*.
\end{aligned}
\tag{1}
$$

The norm of \(\mathcal D_s\) is
\(\|\rho^su\|_{\mathcal Q}\), with
\(\|v\|_{\mathcal Q}^2=q_H[v]+\|v\|_2^2\); the dual uses the physical \(L^2\) pivot. Both \(\mathcal Y_b\) and \(\mathcal D_{-b}\) are Hilbert spaces. The latter controls the actual cancelling charge form, not the separate bosonic kinetic and potential forms.

The continuous embeddings \(L^2_b\subset\mathcal Y_b\) and
\(\mathcal D_{-b}\subset L^2_{-b}\) follow from the form norm. The first embedding has dense range: a vector in its dual annihilator would vanish against every smooth compact physical test vector, hence would be the zero distribution. These are the source and target identifications used below.

Choose \(0<\eta<1\) inside the disk of the accepted square estimate and below its positive point-energy gap. Write \(E_H\) for the spectral measure. On the open band \((0,\eta)\),

$$
E_H(\,\cdot\,)P_0=E_H(\,\cdot\,)P_{\mathrm c}.
\tag{2}
$$

Thus either choice \(P=P_0\) or \(P=P_{\mathrm c}\) gives the same low-energy measure. No assertion about positive point spectrum above this band is needed.

Let \(R_P(z)=(H-z)^{-1}P\). Its actual density in this band is

$$
A(\lambda)=\frac1{2\pi i}
\bigl(R_P(\lambda+i0)-R_P(\lambda-i0)\bigr)
:\mathcal Y_b\longrightarrow\mathcal D_{-b}.
\tag{3}
$$

The common zero limit is self-adjoint in this dual pairing: this follows from \(R_P(z)^*=R_P(\bar z)\) and equality of the two zero limits. Its imaginary part therefore vanishes. The accepted zero modulus and derivative bound give

$$
\boxed{
\begin{aligned}
&A(0)=0,\qquad
\|A(\lambda)\|_{\mathcal Y_b\to\mathcal D_{-b}}
\le C_\delta\lambda^{1-\delta},\\
&A\in C^1((0,\eta);\mathcal B(\mathcal Y_b,\mathcal D_{-b})),
\qquad
\|A'(\lambda)\|_{\mathcal Y_b\to\mathcal D_{-b}}
\le C_\delta\lambda^{-\delta}.
\end{aligned}}
\tag{4}
$$

If the constant in the input square estimate is \(C\), the first bound can use \(C/[\pi(1-\delta)]\), and the second can use \(C/\pi\). Here \(A'\) only differentiates the first boundary resolvent once; no third resolvent or second energy derivative of \(R_P\) is being assumed.

For physical \(f,g\in L^2_b\), Stone's formula on a compact positive interval gives

$$
\langle f,E_H(\Omega)Pg\rangle
=\int_\Omega\langle f,A(\lambda)g\rangle\,d\lambda.
\tag{5}
$$

The boundary limits are norm continuous on compact subintervals, so the integrals there follow directly from the actual resolvent. Uniqueness of the resulting complex measures extends the identity to Borel sets. The integrable bound (4), together with removal of the zero atom by \(P\), extends it to every Borel \(\Omega\subset(0,\eta)\). It also excludes an unrepresented singular part in this band: the physical \(L^2_b\) test space is dense in the full physical Hilbert space.

In particular \(A(\lambda)\) is a positive self-adjoint form on \(\mathcal Y_b\). Positivity initially holds almost everywhere on \(L^2_b\) by the spectral measure; continuity makes it pointwise for \(\lambda>0\), and density then extends it to \(\mathcal Y_b\). All these statements retain every physical angular component.

## Complete spectral factor

For a Borel set \(\Omega\subset(0,\eta)\), put
\(J_\Omega=\int_\Omega\lambda^{1-\delta}\,d\lambda\). On \(L^2_b\),

$$
\|E_H(\Omega)Pf\|_2^2
=\langle f,E_H(\Omega)Pf\rangle
\le C_\delta J_\Omega\|f\|_{\mathcal Y_b}^2.
\tag{6}
$$

Consequently the actual projected vector extends uniquely to a bounded map
\(\mathcal S_\Omega:\mathcal Y_b\to\mathcal H_{\mathrm{phys}}\), with

$$
\boxed{
\begin{aligned}
\|\mathcal S_\Omega\|
&\le (C_\delta J_\Omega)^{1/2},\\
\mathcal S_\Omega^*\mathcal S_\Omega
&=\int_\Omega A(\lambda)\,d\lambda
:\mathcal Y_b\to\mathcal D_{-b}.
\end{aligned}}
\tag{7}
$$

The adjoint in (7) takes the physical Hilbert space into
\(\mathcal Y_b^*=\mathcal D_{-b}\). The range closure of
\(\mathcal S_\Omega\) is exactly \(E_H(\Omega)P\mathcal H_{\mathrm{phys}}\), since compact physical sources are dense before projection. This is a factor of the complete low-energy spectral subspace, rather than a selected probe or a finite set of angular states.

For arbitrary bounded source maps \(F:\mathcal K\to\mathcal Y_b\) and
\(G:\mathcal L\to\mathcal Y_b\), (7) yields the complete bilinear estimate

$$
\|F^*E_H(\Omega)PG\|
\le C_\delta J_\Omega\|F\|\|G\|.
\tag{8}
$$

Here \(E_H(\Omega)P\) between the form endpoints means the extension in (7). No weighted boundedness of the global positive point projection is used. In particular,

$$
\boxed{
\begin{aligned}
\|E_H((0,\varepsilon))P\|_{\mathcal Y_b\to\mathcal H_{\mathrm{phys}}}
&\le
\left(\frac{C_\delta}{2-\delta}\right)^{1/2}
\varepsilon^{1-\delta/2},\\
\|E_H((0,\varepsilon))P\|_{\mathcal Y_b\to\mathcal D_{-b}}
&\le
\frac{C_\delta}{2-\delta}\varepsilon^{2-\delta}.
\end{aligned}}
\tag{9}
$$

These are weighted source and observation estimates. They do not assert that the unweighted norm of a nonzero spectral projection tends to zero.

More generally, the actual spectral calculus on the dense \(L^2_b\) source space gives

$$
\|m(H)Pf\|_2^2
\le C_\delta
\left(\int_0^\eta |m(\lambda)|^2\lambda^{1-\delta}\,d\lambda\right)
\|f\|_{\mathcal Y_b}^2.
\tag{10}
$$

Thus every multiplier with a finite displayed integral has a unique extension from \(\mathcal Y_b\) to the physical Hilbert space. For \(0\le\gamma<1-\delta/2\), one concrete consequence is

$$
\|H^{-\gamma}E_H((0,\varepsilon))P\|_{\mathcal Y_b\to\mathcal H_{\mathrm{phys}}}
\le
\left(\frac{C_\delta}{2-\delta-2\gamma}\right)^{1/2}
\varepsilon^{1-\delta/2-\gamma}.
\tag{11}
$$

The zero mode is removed before the negative power is applied. For a source that is also in \(L^2\), (10) proves membership in the ordinary spectral domain of this singular multiplier; for a general form source, it defines the continuous extension of those actual projected vectors.

## Physical low-energy evolution

Fix a real \(\chi\in C_c^\infty([0,1))\), equal to one near zero, and let \(0<\varepsilon<\eta\). Define

$$
\begin{aligned}
K_\varepsilon(t)
&=e^{-itH}\chi(H/\varepsilon)P
:\mathcal Y_b\to\mathcal D_{-b},\\
F_\varepsilon(\lambda)
&=\mathbf1_{\{\lambda\ge0\}}\chi(\lambda/\varepsilon)A(\lambda).
\end{aligned}
\tag{12}
$$

Equation (10) first makes \(\chi(H/\varepsilon)Pf\) an actual physical Hilbert vector for every \(f\in\mathcal Y_b\). Its spectral support lies below \(\varepsilon\), so it belongs to \(\mathcal Q\), and so does its entire unitary orbit. Multiplication by \(\rho^{-b}\) is bounded on the charge form by the scalar charge product rule. Thus (12) is an actual weighted physical charge vector, rather than merely a formal distributional evolution.

The spectral identity (5), extended by density, gives the Bochner integral

$$
K_\varepsilon(t)f
=\int_{\mathbb R}e^{-it\lambda}F_\varepsilon(\lambda)f\,d\lambda.
\tag{13}
$$

Both endpoints of \(F_\varepsilon\) vanish. At zero this uses \(A(0)=0\); at the other endpoint it uses the compact support of \(\chi\). Its weak derivative has no endpoint delta term and is, for \(\lambda>0\),

$$
F_\varepsilon'(\lambda)
=\chi(\lambda/\varepsilon)A'(\lambda)
+\varepsilon^{-1}\chi'(\lambda/\varepsilon)A(\lambda).
\tag{14}
$$

For every fixed \(f\in\mathcal Y_b\), the functions in (13)–(14) take values in the Hilbert space \(\mathcal D_{-b}\). Equation (4) gives

$$
\begin{aligned}
\int_{\mathbb R}\|F_\varepsilon(\lambda)f\|_{\mathcal D_{-b}}^2\,d\lambda
&\le C_{\delta,\chi}\varepsilon^{3-2\delta}
\|f\|_{\mathcal Y_b}^2,\\
\int_{\mathbb R}\|F_\varepsilon'(\lambda)f\|_{\mathcal D_{-b}}^2\,d\lambda
&\le C_{\delta,\chi}\varepsilon^{1-2\delta}
\|f\|_{\mathcal Y_b}^2.
\end{aligned}
\tag{15}
$$

The second integral is finite precisely in the strict range used here, because its threshold term is bounded by \(\int_0^\varepsilon\lambda^{-2\delta}\,d\lambda\). This is where \(\delta<1/2\) provides a useful additional consequence.

Hilbert-valued Plancherel applied to each fixed source, with the Fourier normalization in (13), proves

$$
\boxed{
\int_{\mathbb R}(1+\varepsilon^2t^2)
\|K_\varepsilon(t)f\|_{\mathcal D_{-b}}^2\,dt
\le C_{\delta,\chi}\varepsilon^{3-2\delta}
\|f\|_{\mathcal Y_b}^2.
}
\tag{16}
$$

Since \(\int_{\mathbb R}(1+\varepsilon^2t^2)^{-1}dt=\pi/\varepsilon\), Cauchy–Schwarz now yields the time-integrable actual local charge estimate

$$
\boxed{
\|K_\varepsilon(\,\cdot\,)f\|_{L^1(\mathbb R;\mathcal D_{-b})}
\le C_{\delta,\chi}\varepsilon^{1-\delta}
\|f\|_{\mathcal Y_b}.
}
\tag{17}
$$

Plancherel is used in the Hilbert output space for a fixed vector. It is not applied to the operator-norm Banach space
\(\mathcal B(\mathcal Y_b,\mathcal D_{-b})\).

There is also a pointwise operator estimate, obtained from the \(L^1\) versions of (14) and one integration by parts:

$$
\|K_\varepsilon(t)\|_{\mathcal Y_b\to\mathcal D_{-b}}
\le C_{\delta,\chi}\varepsilon^{2-\delta}
\min\{1,(|t|\varepsilon)^{-1}\}.
\tag{18}
$$

At \(t=0\), the first entry of the minimum is understood. The stronger fixed-source estimate (17) does not imply
\(\int\|K_\varepsilon(t)\|_{\mathcal Y_b\to\mathcal D_{-b}}dt<\infty\). Nor do the available first-derivative bounds supply a pointwise \(t^{-(2-\delta)}\) Schrödinger estimate. Such a power would require additional energy regularity. For example, positive scalar interior densities
\(\psi(\lambda)[1+N^{-1}\cos(N\lambda)]\) obey uniform analogues of (4), but their Fourier transforms at \(t=N\) have an order \(N^{-1}\) contribution. This demonstrates the limitation of the input bounds, not a lower decay bound for BFSS.

## Actual forced response

Let \(g\in L^1(\mathbb R;\mathcal Y_b)\), and define

$$
u(t)=-i\int_{s<t}
e^{-i(t-s)H}\chi(H/\varepsilon)P g(s)\,ds.
\tag{19}
$$

The source map in (10) makes the integrand an actual Hilbert-valued vector. The integral defines the retarded physical solution
\((i\partial_t-H)u=\chi(H/\varepsilon)Pg\), with zero past data. All its spectral values lie below \(\varepsilon\), where \(H\) is bounded; the equation therefore holds as the ordinary Hilbert-space evolution equation, almost everywhere for an \(L^1\) source.

Apply (17) to the fixed vector \(g(s)\), then use Minkowski and integrate over \(s\). This gives

$$
\boxed{
\|u\|_{L^1(\mathbb R;\mathcal D_{-b})}
\le C_{\delta,\chi}\varepsilon^{1-\delta}
\|g\|_{L^1(\mathbb R;\mathcal Y_b)}.
}
\tag{20}
$$

Only the positive-time portion of the kernel is needed. In addition, (10) and unitarity give
\(\sup_t\|u(t)\|_2\le C_{\delta,\chi}\varepsilon^{1-\delta/2}
\|g\|_{L^1(\mathbb R;\mathcal Y_b)}\).
Thus the small low-energy factor in (20) is available for an actual causal child response. Its proof does not require an integrable operator-norm kernel.

## Ground and scope

Because \(\chi(0)=1\), the unremoved physical cutoff satisfies the exact identity

$$
e^{-itH}\chi(H/\varepsilon)
=\Pi_0+K_\varepsilon(t).
\tag{21}
$$

The ground term is finite rank with its complete physical tails. It is stationary and cannot be included in (17) when it is nonzero. No ground-state existence or uniqueness assumption has been added.

The positive point-energy gap is used only to choose the low band and identify the two projections in (2). The result does not require a globally weighted \(P_{\mathrm c}\), and it leaves positive point levels at higher energy untouched. Every source factor and evolution above is for the full physical rank-two operator, uniformly in angular support.

Equations (9), (11) and (20) are new complete low-energy child inputs. The companion [product resolvent](su2-low-child-product-resolvent.md) extends their Hilbert-valued time estimate to an arbitrary nonnegative spectator and proves a uniform first resolvent with the child cutoff and weights on the child. Neither note asserts a corresponding squared-resolvent bound under arbitrary spectator shifts, a critical \(\delta=0\) result, or the global interacting SU(3) channel assembly. The original all-rank point-spectrum assertion remains unresolved.
