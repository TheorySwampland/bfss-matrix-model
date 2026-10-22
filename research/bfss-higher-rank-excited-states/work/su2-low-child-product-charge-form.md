# SU(2) low-child product charge form

Date: 2026-10-22. Batch: 077. Status: a full product form and dual-source extension of the accepted low-child first-resolvent estimate, including an unbounded spectator form, total-radius weights for a free spectator, and the same selected half-Hölder modulus. The unit [ENTRY](../ENTRY.md) was read in full for this batch.

The inputs are the actual physical density in [SU(2) low-energy spectral density](su2-low-energy-spectral-density.md), equations (4)–(10), and the selected first resolvent in [SU(2) low-child product resolvent](su2-low-child-product-resolvent.md), equations (8)–(11). The latter controls the child form and spectator Hilbert norm. The present extension supplies the spectator form norm as well. No earlier certificate or calculation is rerun.

## Full product form

Let \(H=H_2\geq0\) be the complete physical child Hamiltonian, let \(A\geq0\) be an arbitrary self-adjoint spectator, and let

$$
\begin{aligned}
K&=H\otimes1+1\otimes A,\qquad m\geq1,\\
\mathcal Q_{K,m}&=D((K+m)^{1/2}),\\
\|v\|_{\mathcal Q_{K,m}}^2
&=q_H[v]+q_A[v]+m\|v\|_2^2.
\end{aligned}
\tag{1}
$$

Here the forms of the two tensor factors are added in the usual closed-form sense. Fix \(0<\delta<1/2\), \(b=2-\delta\), and \(\rho=\langle X_2\rangle\). The first pair of weighted spaces is

$$
\begin{aligned}
\mathcal D_{-b}^{K,m;\rho}
&=\{u:\rho^{-b}u\in\mathcal Q_{K,m}\},
&\|u\|_{\mathcal D_{-b}^{K,m;\rho}}
&=\|\rho^{-b}u\|_{\mathcal Q_{K,m}},\\
\mathcal Y_b^{K,m;\rho}
&=(\mathcal D_{-b}^{K,m;\rho})^*.
\end{aligned}
\tag{2}
$$

The dual uses the physical product \(L^2\) pivot. The scalar charge product rule makes multiplication by \(\rho^{-b}\) bounded on \(\mathcal Q_{K,m}\); the spectator form commutes with this multiplier. Hence
\(\mathcal Q_{K,m}\hookrightarrow\mathcal D_{-b}^{K,m;\rho}\) and
\(\mathcal Y_b^{K,m;\rho}\hookrightarrow\mathcal Q_{K,m}^*\).

Use the same real \(\chi\in C_c^\infty([0,1))\), equal to one near zero, and \(0<\varepsilon<\eta<1\) as in the input notes. The band \((0,\eta)\) is below the positive child point-energy gap. Set

$$
Q_\varepsilon=\chi(H/\varepsilon)P\otimes1,
\qquad P=1-\Pi_0\ \text{or}\ P=P_{\mathrm c},
\qquad
\mathcal T_{\varepsilon,A}(z)=(K-z)^{-1}Q_\varepsilon.
\tag{3}
$$

Both choices of \(P\) give the same cutoff. For a general source in (2), \(Q_\varepsilon f\) need not be a product Hilbert vector: the child cutoff does not bound the spectator energy. For nonreal \(z\), (3) instead has its ordinary form interpretation. The spectral multiplier \(Q_\varepsilon\) is bounded on \(\mathcal Q_{K,m}^*\), and the actual resolvent maps \(\mathcal Q_{K,m}^*\) to \(\mathcal Q_{K,m}\), because

$$
\sup_{t\geq0}\frac{t+m}{|t-z|}<\infty.
\tag{4}
$$

This agrees with the usual Hilbert-space resolvent whenever the source is in \(L^2\). The weighted estimate below extends this actual operator to selected real boundaries.

## Main estimate

Fix \(E_*\geq0\). There is a constant \(C_{\delta,\chi,E_*,m}\), independent of \(A\), its spectral type and its multiplicity, such that

$$
\boxed{
\|\mathcal T_{\varepsilon,A}^{\pm}(z)\|
_{\mathcal Y_b^{K,m;\rho}\to\mathcal D_{-b}^{K,m;\rho}}
\leq C_{\delta,\chi,E_*,m}\varepsilon^{1-\delta},
\qquad |\operatorname{Re}z|\leq E_*,\quad
\pm\operatorname{Im}z\geq0.
}
\tag{5}
$$

The selected limits exist in this operator norm. For \(z,w\) in the same closed half-plane and the displayed real strip,

$$
\boxed{
\|\mathcal T_{\varepsilon,A}^{\pm}(z)
-\mathcal T_{\varepsilon,A}^{\pm}(w)\|
_{\mathcal Y_b^{K,m;\rho}\to\mathcal D_{-b}^{K,m;\rho}}
\leq C_{\delta,\chi,E_*,m}
\varepsilon^{1/2-\delta}|z-w|^{1/2}.
}
\tag{6}
$$

In particular, the Abel convergence is uniform in the spectator and in \(|E|\leq E_*\), with error at most
\(C_{\delta,\chi,E_*,m}\varepsilon^{1/2-\delta}\tau^{1/2}\) at height \(\tau\). The two boundary signs remain separate. The real-energy ceiling enters because the spectator form contributes at an on-shell spectator energy.

## Spectator decomposition

Take a spectral representation of \(A\) with parameter \(a\geq0\), allowing arbitrary multiplicity. Write the original child spaces as
\(\mathcal D^0=\mathcal D_{-b}\) and
\(\mathcal Y^0=(\mathcal D^0)^*\), with mass one. On a spectator fiber define

$$
\|u\|_{\mathcal D^a}^2
=q_H[\rho^{-b}u]+(a+m)\|\rho^{-b}u\|_2^2,
\qquad \mathcal Y^a=(\mathcal D^a)^*.
\tag{7}
$$

Every fiber can include its multiplicity Hilbert space. The full spaces in (2) are the direct integrals of these fiber spaces and their duals: multiplication by the child weight commutes with the spectral representation of \(A\), and Tonelli's identity applies to the nonnegative forms in (1).

The norm comparisons have both endpoint costs:

$$
\begin{aligned}
\|u\|_{\mathcal D^0}
&\leq\|u\|_{\mathcal D^a}
\leq\sqrt{a+m}\,\|u\|_{\mathcal D^0},\\
(a+m)^{-1/2}\|f\|_{\mathcal Y^0}
&\leq\|f\|_{\mathcal Y^a}
\leq\|f\|_{\mathcal Y^0},\\
\|T\|_{\mathcal Y^a\to\mathcal D^a}
&\leq(a+m)\|T\|_{\mathcal Y^0\to\mathcal D^0}.
\end{aligned}
\tag{8}
$$

In particular the inclusion \(\mathcal Y^a\to\mathcal Y^0\) is not contractive. This is why the unbounded spectator cannot simply be absorbed into the earlier Hilbert amplification.

Put \(L=2(E_*+m+1)\). On the block \(0\leq a\leq L\), the accepted child estimate, with spectral parameter \(z-a\), and (8) give (5)–(6) with a factor at most \(L+m\). That input is uniform in every real child spectral parameter and every allowed imaginary height, so crossing \(a=\operatorname{Re}z\) causes no loss. Hilbert amplification covers each multiplicity space without changing the constant.

## High spectator energy

Let \(A_2(\lambda):\mathcal Y^0\to\mathcal D^0\) be the positive physical child density from the input. Its observed low-band mass satisfies

$$
\begin{aligned}
M_\varepsilon
&=\int_0^\eta |\chi(\lambda/\varepsilon)|A_2(\lambda)\,d\lambda,\\
\mu_\varepsilon:=\|M_\varepsilon\|
_{\mathcal Y^0\to\mathcal D^0}
&\leq C_{\delta,\chi}\varepsilon^{2-\delta}.
\end{aligned}
\tag{9}
$$

For a bounded scalar multiplier \(h\), positivity and Cauchy–Schwarz in the positive density forms yield

$$
\left\|\int_0^\eta
h(\lambda)|\chi(\lambda/\varepsilon)|A_2(\lambda)\,d\lambda
\right\|_{\mathcal Y^0\to\mathcal D^0}
\leq\|h\|_\infty\mu_\varepsilon.
\tag{10}
$$

This follows by applying the pointwise positive-form inequality to two source vectors, integrating, and applying scalar Cauchy–Schwarz. It includes complex \(h\).

For \(a>L\), let \(d_a=a-E_*\). Then
\(d_a\geq(a+m)/2\). The actual child spectral representation gives

$$
\mathcal T_{\varepsilon,a}(z)
=\int_0^\eta
\frac{\chi(\lambda/\varepsilon)}{\lambda+a-z}
A_2(\lambda)\,d\lambda.
\tag{11}
$$

It first holds on physical Hilbert sources and then on \(\mathcal Y^a\) by density and (8)–(10). The denominator has modulus at least \(d_a\), for every imaginary height of either sign. Consequently, for every integer \(k\geq0\),

$$
\boxed{
\begin{aligned}
\|\partial_z^k\mathcal T_{\varepsilon,a}(z)\|
_{\mathcal Y^a\to\mathcal D^a}
&\leq\frac{k!(a+m)\mu_\varepsilon}{d_a^{k+1}}\\
&\leq\frac{2^{k+1}k!\mu_\varepsilon}{(a+m)^k}.
\end{aligned}}
\tag{12}
$$

Thus the high spectator block has the stronger first-resolvent gain \(O(\varepsilon^{2-\delta})\), with no derivative of the density required. The multiplier resolvent identity also gives

$$
\begin{aligned}
\|\mathcal T_{\varepsilon,a}(z)-\mathcal T_{\varepsilon,a}(w)\|
_{\mathcal Y^a\to\mathcal D^a}
&\leq4\mu_\varepsilon
\min\left\{1,\frac{|z-w|}{a+m}\right\}\\
&\leq4\mu_\varepsilon
\frac{|z-w|^{1/2}}{(a+m)^{1/2}}.
\end{aligned}
\tag{13}
$$

On this block the upper and lower real boundaries agree with the ordinary real inverse; the norm error at height \(\tau\) is at most \(4\mu_\varepsilon\tau/(a+m)\). Taking the direct integral of the bounded and high spectator blocks proves (5)–(6). The smaller powers from (12)–(13) are absorbed using \(\varepsilon<1\). This proof does not claim a product time-\(L^1\) estimate in the full spectator form norm.

## Total radius for a free spectator

For the concrete product \(K=H_2+T_y\), take
\(T_y=c\,p_y^2\) on \(\mathbb R^d\), where \(c>0\) is fixed; the rank-four singleton block has \(d=9\). Define

$$
\varrho=(1+|X_2|^2+|y|^2)^{1/2},\qquad
\mathcal D_{-b}^{K,m;\varrho}
=\{u:\varrho^{-b}u\in\mathcal Q_{K,m}\},\qquad
\mathcal Y_b^{K,m;\varrho}
=(\mathcal D_{-b}^{K,m;\varrho})^*.
\tag{14}
$$

The multiplier \(M=(\rho/\varrho)^b\) obeys
\(0<M\leq1\) and \(|\nabla_{X_2,y}M|\leq C_b\). For an actual physical child charge \(q\) normalized by \(q^2=H_2\), its scalar multiplier commutator satisfies
\(|[q,M]|\leq C|\nabla_{X_2}M|\). Together with the free momentum product rule, this proves boundedness of \(M\) on \(\mathcal Q_{K,m}\). Since
\(\varrho^{-b}u=M\rho^{-b}u\), it follows that

$$
\mathcal D_{-b}^{K,m;\rho}
\hookrightarrow\mathcal D_{-b}^{K,m;\varrho},
\qquad
\mathcal Y_b^{K,m;\varrho}
\hookrightarrow\mathcal Y_b^{K,m;\rho}.
\tag{15}
$$

Composing (5)–(6) with these embeddings proves the same estimates with total radius at both endpoints:

$$
\boxed{
\begin{aligned}
\|\mathcal T_{\varepsilon,T_y}^{\pm}(z)\|
_{\mathcal Y_b^{K,m;\varrho}\to\mathcal D_{-b}^{K,m;\varrho}}
&\leq C_{\delta,\chi,E_*,m,c}\varepsilon^{1-\delta},\\
\|\mathcal T_{\varepsilon,T_y}^{\pm}(z)
-\mathcal T_{\varepsilon,T_y}^{\pm}(w)\|
_{\mathcal Y_b^{K,m;\varrho}\to\mathcal D_{-b}^{K,m;\varrho}}
&\leq C_{\delta,\chi,E_*,m,c}
\varepsilon^{1/2-\delta}|z-w|^{1/2}.
\end{aligned}}
\tag{16}
$$

The constants may also depend on the fixed physical charge normalization and dimension. No decay or dispersive estimate for the free factor is needed in this deduction. The bound crosses the child and spectator thresholds through the bounded spectator block already treated above.

## Explicit source order

In this free-spectator case let \(W=\varrho^{-b}\), and put

$$
D_0=\sqrt m,\qquad D_1=q,\qquad
D_{j+1}=\sqrt c\,p_{y_j}\quad(1\leq j\leq d),
\qquad
\mathcal A_Wu=(WD_iu)_{i=0}^{d+1}.
\tag{17}
$$

The commutators obey \(|[D_i,W]|\leq CW\). The product rule therefore makes
\(\|\mathcal A_Wu\|\) equivalent to the norm of
\(\mathcal D_{-b}^{K,m;\varrho}\). In particular every coefficient vector \(f=(f_i)\) in the direct sum of physical product Hilbert spaces defines the actual form source

$$
F=\mathcal A_W^*f
=\sqrt m\,Wf_0+qWf_1
+\sum_{j=1}^d\sqrt c\,p_{y_j}Wf_{j+1}
\in\mathcal Y_b^{K,m;\varrho},
\qquad
\|F\|_{\mathcal Y_b^{K,m;\varrho}}\leq C\|f\|.
\tag{18}
$$

The derivative on a source acts on \(Wf_i\). It is not moved to the other side of \(W\). Equations (16)–(18) give, simultaneously for the child charge and every independent spectator momentum,

$$
\boxed{
\begin{aligned}
\|\mathcal A_W\mathcal T_{\varepsilon,T_y}^{\pm}(z)
\mathcal A_W^*\|
&\leq C\varepsilon^{1-\delta},\\
\|WD_i(K-z)^{-1}Q_\varepsilon D_jW\|
&\leq C\varepsilon^{1-\delta}
\qquad(0\leq i,j\leq d+1).
\end{aligned}}
\tag{19}
$$

At a real parameter the second line means the corresponding selected extension. The block in the first line has the half-Hölder modulus from (16). Thus two represented sources \(F=\mathcal A_W^*f\), \(G=\mathcal A_W^*g\) satisfy
\(|\langle F,\mathcal T_{\varepsilon,T_y}^{\pm}(z)G\rangle|\leq C\varepsilon^{1-\delta}\|f\|\|g\|\).
The cutoff stays adjacent to the actual resolvent; no spectral projection or cutoff is commuted through a spatial weight, a source coefficient, or a channel metric.

More generally, if actual source maps \(B:\mathcal X\to\mathcal Y_b^{K,m;\varrho}\) and \(C:\mathcal Z\to\mathcal Y_b^{K,m;\varrho}\) are bounded, then

$$
\|B^*\mathcal T_{\varepsilon,T_y}^{\pm}(z)C\|
\leq C_{\delta,\chi,E_*,m,c}
\varepsilon^{1-\delta}\|B\|\|C\|.
\tag{20}
$$

This is an interface statement with specified source and observation spaces, including the original massive graph normalization \(H_2+T_y+m\).

## Singleton placement and ground branch

The rank-four \((2,2)\) singleton block in [inherited threshold return](su4-inherited-threshold-return.md), equations (9) and (21), has one retained finite positive child energy \(e\) and the remaining complete product \(H_2+T_y\). Its coordinate normalization is exactly \(H_2+T_y+m\), up to the bounded finite-leaf energy absorbed in the fixed mass. Apply (16) or (20) with parameter \(z-e\). A finite leaf-energy ceiling gives a common real-energy strip and therefore a common constant. This retains the complete spectator child, rather than replacing it by a selected scalar channel.

The estimate applies to an actual singleton return once its source, such as the ordered map \(C_{22}^*Q_d\), has been placed in \(\mathcal Y_b^{K,m;\varrho}\). Equation (18) provides a concrete sufficient source representation. The present deduction does not establish that separate channel-source placement or commute a neck metric through the child cutoff.

The low-child decomposition keeps the physical ground branch exactly. For nonreal \(z\), in the ordinary form-resolvent interpretation,

$$
(K-z)^{-1}\bigl(\chi(H/\varepsilon)\otimes1\bigr)
=\Pi_0\otimes(A-z)^{-1}
+\mathcal T_{\varepsilon,A}(z).
\tag{21}
$$

The ground term remains principal, with its full physical tails. It need not obey (5), even for a free spectator at its threshold. No ground-state existence or uniqueness assertion is added. The result is a low-child first-resolvent gain with the full product form, strict subcritical weight \(3/2<b<2\), and selected boundary continuity. It does not supply a global squared-resolvent estimate, a critical weight-two conclusion, or the interacting higher-rank channel inverse.
