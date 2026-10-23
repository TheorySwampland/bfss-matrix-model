# Binary child static Clifford coefficient

Date: 2026-10-23. Batch: 094. The [entry](../ENTRY.md) was reread in full and the current status inspected. This note calculates the remaining quadratic-child Clifford-degree-two multiplier at radial order $m^{-4}$ in the matched true-normal reduction. The actual normal oscillator, neutral Yukawa insertion, positive graph normalization, and physical gauge square are retained. The result is zero by a finite exact calculation, rather than by assuming a fermion-frame cancellation.

Together with the independent [child momentum calculation](binary-child-clifford-connection.md), it closes the two-fermion pair left in [the fourth-order ledger](binary-fourth-order-center-coupling.md). All neutral components and all child outputs remain present.

## Actual static sources

Use the trace-normalized neutral and fast color bases of the preceding Clifford calculation. Let $H_i$ be the purely imaginary Hermitian fast-color matrix representing $\operatorname{ad}(b_i)$, let $K_i=-iH_i$ be its real skew counterpart, and write

$$
L=(K_i)_i,\qquad S=L^TL,\qquad
P=I-LS^{-1}L^T,\qquad
T=PU(U^TPU)^{-1/2}.
\tag{1}
$$

Here $U$ includes the scalar transverse normal space, of real dimension thirty-two. Thus $T$ is the actual Kato normal isometry. The normal bosonic Hessian and frequency matrix are

$$
M=T^T\mathcal MT,\qquad
\mathcal M_{ij}=S\delta_{ij}-2[K_i,K_j],
\qquad \Omega=M^{1/2}.
\tag{2}
$$

The magnetic term in (2) is part of the actual potential; it has not been omitted at noncommuting child tuples. The fast and neutral one-particle fermion matrices are

$$
D=\sum_i\Gamma_i\otimes H_i,\qquad
N=\sum_i\Gamma_i\otimes\operatorname{ad}(B_i)|_{\mathrm n},
\qquad C_f=\frac12(I+\operatorname{sgn}D).
\tag{3}
$$

The neutral Hamiltonian is $\frac12\eta^TN\eta$. Set $A_a=F\operatorname{ad}(t_a)N_{\mathrm{color}}$, where the last $N_{\mathrm{color}}$ is the neutral color projector, and put

$$
\mathcal K_\mu=\sum_{i,a}T_{ia,\mu}\Gamma_i\otimes A_a,
\qquad
W_\mu=\frac1{\sqrt2}\sum_\nu(\Omega^{-1/2})_{\mu\nu}\mathcal K_\nu,
\qquad G_a=I_{16}\otimes A_a.
\tag{4}
$$

The factor $\Omega^{-1/2}/\sqrt2$ is the actual one-boson creation amplitude. The matrices $W_\mu$ map the neutral Majorana index to the fast one-particle index.

## Neutral Yukawa Sylvester return

The source $\chi^TW_\mu\eta$ creates one fast fermion and one boson. Its positive normalized inverse coefficient $Z_\mu$ solves

$$
\boxed{
\sum_\nu\Omega_{\mu\nu}Z_\nu+|D|Z_\mu-Z_\mu N=W_\mu.
}
\tag{5}
$$

The right multiplication by $N$ is essential. It follows from $[H_{\mathrm n},\eta]=-N\eta$ and retains every neutral Yukawa insertion in the normalized slow-fast Sylvester equation. On the positive fast covariance selected by $C_f$, the fast fermion excitation energy is $|D|$. Both fast contributions in (5) are of size $m$, while $N$ is bounded at fixed child radius. No inverse child Hamiltonian or child spectral gap is used.

The Hermitian Yukawa return and the direct physical gauge-square expectation are

$$
\begin{aligned}
V_Y^{\mathrm{ret}}&=\eta^T\mathsf Y\eta,
&\mathsf Y&=-\frac12\sum_\mu
\left(W_\mu^*C_fZ_\mu+Z_\mu^*C_fW_\mu\right),\\
V_g^{\mathrm{dir}}&=\eta^T\mathsf G\eta,
&\mathsf G&=\frac12\sum_{a,b}(S^{-1})_{ab}G_a^*C_fG_b.
\end{aligned}
\tag{6}
$$

Equation (6) is the normalized Hermitian return. It includes the child-Yukawa/Gram effect through the Sylvester denominator, rather than using a stationary denominator that discards the neutral Hamiltonian. The gauge term is the expectation of the complete off-block physical Gauss square $\frac12\eta_{\mathrm{orb}}^TS^{-1}\eta_{\mathrm{orb}}$ in the body frame. Its remaining Majoranas are the full neutral fiber.

For any Hermitian matrix $F$, only $(F-F^T)/2$ contributes to its Clifford-degree-two part in $\eta^TF\eta$; the symmetric part is a scalar. The coefficient to calculate is therefore

$$
\boxed{
\mathsf V_4^{(2)}(B)
=[\varepsilon^2]\,\frac12
\left(\mathsf Y+\mathsf G-(\mathsf Y+\mathsf G)^T\right)
\quad\text{at }m=1,\ B\mapsto\varepsilon B.
}
\tag{7}
$$

Restoring the mass multiplies this quadratic-child matrix by $m^{-4}$.

## Finite Taylor evaluation

All operations in (1)–(7) reduce to finite matrix polynomials through degree two in $\varepsilon$. Write $M=I+\varepsilon M_1+\varepsilon^2M_2+\cdots$ and $D=D_0+\varepsilon D_1$, with $D_0^2=I$. The needed frequency and polarization jets are

$$
\begin{aligned}
\Omega_1&=\tfrac12M_1,&
\Omega_2&=\tfrac12M_2-\tfrac18M_1^2,\\
(\Omega^{-1/2})_1&=-\tfrac14M_1,&
(\Omega^{-1/2})_2&=-\tfrac14M_2+\tfrac5{32}M_1^2.
\end{aligned}
\tag{8}
$$

Put $F_1=D_0D_1+D_1D_0$ and $F_2=D_1^2$. Then

$$
\begin{aligned}
|D|_1&=\tfrac12F_1,&
|D|_2&=\tfrac12F_2-\tfrac18F_1^2,\\
(C_f)_1&=\tfrac12(D_1-\tfrac12D_0F_1),\\
(C_f)_2&=\tfrac12\left[D_0(-\tfrac12F_2+\tfrac38F_1^2)
-\tfrac12D_1F_1\right].
\end{aligned}
\tag{9}
$$

These are matrix-product formulas; no commutativity of the child tuple is imposed. The normal isometry is expanded directly from (1), including its positive inverse square root. Write the operator in (5) as $2I+\varepsilon\mathcal E_1+\varepsilon^2\mathcal E_2$, where

$$
(\mathcal E_1Z)_\mu
=\sum_\nu(\Omega_1)_{\mu\nu}Z_\nu+|D|_1Z_\mu-Z_\mu N_1,
\qquad
(\mathcal E_2Z)_\mu
=\sum_\nu(\Omega_2)_{\mu\nu}Z_\nu+|D|_2Z_\mu.
\tag{10}
$$

The inverse coefficients are exactly

$$
Z_0=\tfrac12W_0,
\qquad
Z_1=\tfrac12W_1-\tfrac14\mathcal E_1W_0,
\qquad
Z_2=\tfrac12W_2-\tfrac14\mathcal E_1W_1
+\tfrac18\mathcal E_1^2W_0-\tfrac14\mathcal E_2W_0.
\tag{11}
$$

Substituting (8)–(11) into (6) computes (7), with the right neutral insertion retained in both occurrences of $\mathcal E_1$. The [new exact script](binary-child-static-clifford.py) performs precisely these sparse matrix operations over rational numbers and square roots. It neither imports an old coefficient calculation nor approximates a derivative by finite differences.

## Complete invariant test

Let $h=B_e$ and $v_\alpha=B_\alpha$ be real child color vectors. The degree-two, gauge-covariant Clifford multiplier has eight invariant tensors. In its child–child color block there are three types: $I_3\sum(h\cdot v_\alpha)\Gamma_{e\alpha}$, $\sum(hv_\alpha^T+v_\alpha h^T)\Gamma_{e\alpha}$, and $\sum E(h\times v_\alpha)\Gamma_\alpha$, where $E(w)$ is the color cross-product matrix. The center–center block has $\sum(h\cdot v_\alpha)\Gamma_{e\alpha}$. The child–center block has four types, with coefficients $(h\times v_\alpha)\Gamma_\alpha$, $(h\times v_\alpha)\Gamma_{e\alpha}$, $(v_\alpha\times v_\beta)\Gamma_{\alpha\beta}$, and $(v_\alpha\times v_\beta)\Gamma_{e\alpha\beta}$. The opposite block is fixed by antisymmetry.

This list follows from the scalar/vector/bivector Spin(8) components and the SU(2) dot and cross products. In particular no terms with two identical longitudinal or identical transverse spatial vectors can create an additional antisymmetric spin tensor. The separate [fermion-frame basis calculation](binary-fermion-frame-basis.md#determining-configuration) gives the same eight-dimensional target space and the determining configurations below.

Three full-matrix tests determine all eight coefficients:

1. $h=v_1$ in one color distinguishes the two symmetric child-color blocks and the center-color block.
2. $h\perp v_1$ distinguishes the remaining child cross-product block and the two longitudinal–transverse child–center spin tensors.
3. $v_1\perp v_2$, with $h=0$, distinguishes the two transverse-bivector child–center tensors.

The exact script uses nonzero unit Pauli matrices in these configurations. Its [recorded output](binary-child-static-clifford.txt) is

$$
\begin{array}{c|ccc}
\text{configuration}&
\#\operatorname{nz}\mathsf Y_2^{(2)}&
\#\operatorname{nz}\mathsf G_2^{(2)}&
\#\operatorname{nz}(\mathsf Y_2^{(2)}+\mathsf G_2^{(2)})\\ \hline
h\parallel v_1&0&0&0\\
h\perp v_1&32&32&0\\
v_1\perp v_2&32&32&0.
\end{array}
\tag{12}
$$

The last column is exact zero entry by entry, not a small floating-point norm. The noncommuting cases have nonzero individual returns that cancel. Completeness of the eight-tensor list and the three tests therefore prove

$$
\boxed{\mathsf V_4^{(2)}(B)=0}
\tag{13}
$$

for every child tuple, including noncommuting tuples.

## Completeness of the static ledger

At this radial order no other source supplies a static neutral bilinear. The quadratic fast vacuum energy, bare Born–Huang term, density potential and fast quartic expectation are neutral scalars. A quartic or density insertion into the two-Yukawa return starts at $m^{-5}$. Four Yukawa vertices also first enter at that order. The $Y$-dependent correction to the gauge inverse metric has an extra normal covariance and begins at $m^{-5}$.

The leading nonlinear graph is $O(m^{-3/2})$. A child derivative of it starts at $m^{-5/2}$, so its Born–Huang quadratic contribution starts at $m^{-5}$. A neutral second graph of size $m^{-3}$ gains a child derivative before pairing with the $O(m^{-1})$ derivative of the quadratic vacuum, again giving $m^{-5}$. The mixed gauge-momentum/Yukawa term at order four is a child-independent spin coefficient times $p_B$, treated in the companion note; differentiation of its next child jet gains another inverse mass.

Finally the normalized child-Yukawa insertion into a momentum graph has a possible scalar remainder proportional to a second child derivative of $V_F$. The actual child Yukawa operator is linear in $B$, so that derivative is zero. Its first-order coefficient was retained and canceled in the independent child momentum calculation. Thus it supplies no missing static term in (13).

Equations (5)–(13) retain the actual static sources that can contribute to the specified coefficient, including the full neutral Hamiltonian in the massive return. Combining (13) with the actual zero child momentum coefficient gives

$$
\boxed{
\mathcal A_B^{(2)}=0,
\qquad \mathcal V_4^{(2)}=0.
}
\tag{14}
$$

The required child-linear fermion-frame correction is therefore the identity at this order. This conclusion comes from the two actual coefficient calculations. It is not inferred from the availability of a frame generator or from the vanishing center coefficient.

The result is a local finite-source coefficient in the matched physical graph, with bounded center carriers and complete child output. It does not evaluate the order-five operator or justify exponential-time propagation. The new deductions and finite exact calculation await independent review.
