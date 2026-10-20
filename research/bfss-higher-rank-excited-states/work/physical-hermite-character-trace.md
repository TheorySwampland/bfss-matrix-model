# Physical Hermite character trace

Date: 2026-10-20. Batch: 068. Status: exact gauge-singlet Hermite dimensions, full first Hamiltonian trace moments through oscillator degree twelve at rank three, and the full second trace moment of its degree-zero space. A group-character and Wick formula gives every fixed higher trace moment without constructing the full Clifford matrices. The numerical eigenstate capture bound and a successful point-exclusion certificate remain unavailable. The unit [ENTRY](../ENTRY.md) was read in full. The new deductions await independent review.

The input observation is the complete physical Hermite frame in [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md). Its requirement to retain every physical fermion and rotation type is substantial even at oscillator degree zero. This note computes that size, rather than replacing the frame by a selected fermionic seed. The earlier [Gaussian residual moment](gaussian-residual-moment.md) supplies only the already established bosonic quartic square used below.

The normalized compact-group integration convention is the Weyl formula; see [Shou-Wu Zhang, *Representation Theory*, Theorem 4.4.3 and Example 4.4.1](https://web.math.princeton.edu/~shouwu/publications/Note23.pdf). The character reduction, BFSS insertions and finite calculations below are derived here.

## Result

Let \(g=n^2-1\), \(d=9g\), and let \(\mathcal N_\omega\) be the total bosonic oscillator number at width \(\omega>0\). Define

$$
\begin{aligned}
\mathcal E_k^\omega
&=\bigl[\ker(\mathcal N_\omega-k)\otimes F_n\bigr]^{SU(n)},\\
a_{n,k}&=\dim\mathcal E_k^\omega,\qquad
D_{n,L}=\sum_{k=0}^{L}a_{n,k}.
\end{aligned}
\tag{1}
$$

The dimensions are independent of \(\omega\). If \(R=\operatorname{Ad}_u\) is the real orthogonal adjoint representation and Haar measure has total mass one, then

$$
\boxed{
\sum_{k\ge0}a_{n,k}t^k
=\int_{SU(n)}
\frac{\det(1+R)^8}{\det(1-tR)^9}\,du,
\qquad |t|<1.
}
\tag{2}
$$

Every shell has equal even and odd fermion dimensions. At rank three, the new exact calculation gives

$$
\boxed{
D_{3,0}=342\,992\,521\,134\,080,
\qquad
D_{3,12}=3\,904\,932\,061\,203\,130\,881\,063\,649\,280.
}
\tag{3}
$$

In particular, the smallest full Hermite frame already has more than \(3.4\times10^{14}\) columns. Gauge projection alone does not make explicit full-frame matrices practical on the available machine.

Let \(S_0\) be an isometry onto \(\mathcal E_0^\omega\), and put \(D_0=D_{3,0}\). Its actual normalized trace moments are

$$
\boxed{
\begin{aligned}
D_0^{-1}\operatorname{Tr}(S_0^*HS_0)
&=18\omega+\frac{216}{\omega^2},\\
D_0^{-1}\operatorname{Tr}(S_0^*H^2S_0)
&=333\omega^2+\frac{39024}{5\omega}
+\frac{52326}{\omega^4}.
\end{aligned}
}
\tag{4}
$$

The second line uses the full image \(HS_0\). It is not the square of the first compression. Its Yukawa-square contribution is

$$
\boxed{
D_0^{-1}\operatorname{Tr}(S_0^*V_F^2S_0)
=\frac{2304}{5\omega}.
}
\tag{5}
$$

This differs from \(288/\omega\) for the previously used extremal fermion seed. That seed calculation remains valid in its stated space.

The [program](physical_hermite_trace.py) and [exact result](physical-hermite-trace.json) additionally give \(a_{3,k}\), \(D_{3,k}\), and the coefficients of
\(\operatorname{Tr}_{\mathcal E_k^\omega}H\) for every \(0\le k\le12\). They use integer Laurent-polynomial arithmetic and rational arithmetic, not quadrature or an explicit \(2^{64}\)-dimensional Clifford representation.

## Complete fermion character

Choose any complex polarization of the sixteen spinor labels into eight pairs. It commutes with the color action. The full complex Clifford module can therefore be realized, as a gauge representation, as

$$
F_n\cong
\bigwedge\nolimits^\bullet
\bigl(\mathbb C^8\otimes\mathfrak{su}(n)_\mathbb C\bigr).
\tag{6}
$$

The gauge-invariant Fock vacuum has trivial character. Since \(SU(n)\) is connected and simply connected, this is the induced Clifford action in the physical problem; there is no undetermined character twist. The exterior-algebra trace follows by diagonalizing \(R\):

$$
\chi_F(u)=\det(1+R)^8,\qquad
\chi_F^{\rm even}(u)-\chi_F^{\rm odd}(u)=\det(1-R)^8.
\tag{7}
$$

Every adjoint group element has a nonzero fixed Cartan subspace. Thus the second expression vanishes identically for \(n\ge2\). Multiplying it by any bosonic shell character and averaging proves the parity equality asserted above. This equality is a total dimension statement; it does not identify the two ordinary Spin(9) decompositions.

The bosonic degree-\(k\) shell is
\(\operatorname{Sym}^k(\mathbb C^9\otimes\mathfrak{su}(n)_\mathbb C)\).
Its character generating function is \(\det(1-tR)^{-9}\). Gauge averaging is the orthogonal projection onto invariants. Taking its trace proves (2).

The polarization in (6) serves only to compute the gauge character. No ordinary Spin(9) sector, fermion parity, or physical supercharge is removed.

## Exact rank-three constant term

Use simple-root coordinates \(z_1,z_2\) for \(A_2\), with

$$
\Phi=\{\pm(1,0),\ \pm(0,1),\ \pm(1,1)\}.
\tag{8}
$$

The adjoint weights are the six roots and two zero weights. Write \(z^\alpha=z_1^{\alpha_1}z_2^{\alpha_2}\), and set

$$
\begin{aligned}
F(z)&=2^{16}\prod_{\alpha\in\Phi}(1+z^\alpha)^8,\\
\Delta(z)&=\prod_{\alpha\in\Phi}(1-z^\alpha),\\
B(t,z)&=(1-t)^{-18}
\prod_{\alpha\in\Phi}(1-tz^\alpha)^{-9}
=\sum_{k\ge0}B_k(z)t^k.
\end{aligned}
\tag{9}
$$

Weyl integration reduces (2) to

$$
\boxed{
a_{3,k}
=\frac16\operatorname{CT}_{z_1,z_2}
\bigl[\Delta(z)F(z)B_k(z)\bigr].
}
\tag{10}
$$

The root lattice is sufficient because the entire representation in (6) has root-lattice weights. Haar integration on the maximal torus kills every nonzero such weight. No additional factor from the center or root-lattice index is needed.

The program obtains \(B_k\) by the exact Newton recurrence

$$
kB_k(z)
=9\sum_{j=1}^{k}
\left(2+\sum_{\alpha\in\Phi}z^{j\alpha}\right)B_{k-j}(z),
\qquad B_0=1.
\tag{11}
$$

All quantities at a fixed degree are finite Laurent polynomials. The coefficient divisions in (11), the factor-six division in (10), and the parity divisions are checked as exact integer divisions in the saved computation. The normalization is checked by
\(\operatorname{CT}\Delta/6=1\); the ambient boson identity is
\(B_k(1,1)=\binom{71+k}{k}\).

Some resulting shell dimensions are

| \(k\) | \(a_{3,k}\) | \(D_{3,k}\) |
| ---: | ---: | ---: |
| 0 | 342,992,521,134,080 | 342,992,521,134,080 |
| 1 | 19,771,864,639,340,544 | 20,114,857,160,474,624 |
| 2 | 581,350,054,775,095,296 | 601,464,911,935,569,920 |
| 3 | 11,618,878,437,447,303,168 | 12,220,343,349,382,873,088 |
| 4 | 177,486,335,601,447,665,664 | 189,706,678,950,830,538,752 |

The complete degree-twelve table is in the result record. None of these numbers counts physical eigenstates of \(H\).

## First Hamiltonian trace

The actual kinetic term has degree-preserving oscillator compression

$$
\mathbf1_{\{\mathcal N_\omega=k\}}
\left(-\frac12\Delta_X\right)
\mathbf1_{\{\mathcal N_\omega=k\}}
=\frac{\omega}{2}\left(k+\frac d2\right)
\mathbf1_{\{\mathcal N_\omega=k\}}.
\tag{12}
$$

The other kinetic terms change oscillator degree by two. The Yukawa term is linear in \(X\), so it changes oscillator degree by one and has zero trace on each shell. Thus only the quartic trace remains.

For \(|t|<1\), the bosonic twisted trace normalized by \(B(t,u)=\det(1-tR)^{-9}\) has position covariance, independently in each spatial row,

$$
C_\omega(t,R)
=\frac1{2\omega}
\left[(1-tR)^{-1}+(1-tR^T)^{-1}-1\right].
\tag{13}
$$

This follows by summing each bosonic occupation series in the creation and annihilation operators. It is a twisted trace, not a positive probability measure at each group element; its Wick identity is an algebraic trace identity.

Let \([t^a,t^b]=if_{abc}t^c\), so that
\(\sum_{a,b}f_{abc}f_{abd}=2n\delta_{cd}\).
There are thirty-six spatial pairs in the quartic potential. Their normalized twisted expectation is

$$
\langle V_4\rangle_{t,u}
=18\sum_{a,b,a',b',c}
f_{abc}f_{a'b'c}\,
C_{\omega,aa'}C_{\omega,bb'}.
\tag{14}
$$

At rank three, the covariance is scalar on the Cartan plane and on each of the three real root planes. Write these values as \(c_0,c_1,c_2,c_3\). In the normalization of the question, the color contraction in (14) is

$$
8c_0(c_1+c_2+c_3)
+4(c_1^2+c_2^2+c_3^2)
+4(c_1c_2+c_1c_3+c_2c_3).
\tag{15}
$$

Indeed a Cartan/root-plane pair contributes \(8c_0c_j\), the two vectors in one root plane contribute \(4c_j^2\), and two different root planes contribute \(4c_ic_j\). These coefficients also sum to \(48=2\cdot3\cdot8\) when all covariances equal one.

Put \(\widehat c_j=2\omega c_j\). Their exact power series are

$$
\begin{aligned}
\widehat c_0&=1+2\sum_{\ell\ge1}t^\ell,\\
\widehat c_\alpha
&=1+\sum_{\ell\ge1}
t^\ell(z^{\ell\alpha}+z^{-\ell\alpha}),
\qquad \alpha\in\Phi_+.
\end{aligned}
\tag{16}
$$

Let \(W(t,z)\) be the polynomial expression (15) with \(c\) replaced by \(\widehat c\). Define

$$
b_k=\frac16\operatorname{CT}
\left[\Delta F\,[t^k](BW)\right].
\tag{17}
$$

Equations (12)–(17) give the exact shell moment

$$
\boxed{
\operatorname{Tr}_{\mathcal E_k^\omega}H
=\frac{k+36}{2}\,a_{3,k}\omega
+\frac{9b_k}{2\omega^2}.
}
\tag{18}
$$

Both coefficients, and their cumulative sums for every \(L\le12\), are retained as rational numbers in the result record. For \(k=0,1\), the mean quartic coefficients are \(216\) and \(228\), respectively. At \(k=2\), the mean coefficient is instead

$$
\frac{118\,438\,765\,302\,054}{492\,816\,547\,627}
=240.3303336147\ldots .
\tag{19}
$$

The shell is a gauge-correlated full trace, so a scalar ambient radial degeneracy formula need not give its higher-shell mean.

## Full degree-zero second moment

The degree-zero physical space is the single scalar Gaussian tensored with the entire fermionic gauge-singlet space. Let \(P_F\) be its fermion projection, and use its normalized trace \(\langle\cdot\rangle_F\).

Although the BFSS Hamiltonian is only Spin(9) invariant in its spinor label, \(P_F\) commutes with the full Spin(16) action on that label: this action commutes with the gauge action. This extra invariance of the observation is useful for the trace calculation and is not asserted as a symmetry of \(H\).

For one spinor index \(\alpha\), define the Hermitian color generators

$$
T_a^\alpha=\frac{i}{2}f_{abc}\psi_\alpha^b\psi_\alpha^c.
\tag{20}
$$

Changing the common sign in (20) changes none of the following square identities. Direct Clifford multiplication and the Jacobi identity give

$$
\sum_a(T_a^\alpha)^2=\frac{ng}{4}\,1.
\tag{21}
$$

To see the coefficient, the scalar part of the four-fermion product gives
\(\sum_{a,b,c}f_{abc}^2/8=ng/4\). Its quadratic part has a symmetric color contraction against an antisymmetric Clifford product. Its exterior degree-four part vanishes by \(f_{a[bc}f_{de]a}=0\), the Jacobi identity.

Spin(16) invariance makes
\(\sum_a\langle T_a^\alpha T_a^\beta\rangle_F\) the same for every distinct pair \(\alpha,\beta\). The total gauge generator is \(\sum_\alpha T_a^\alpha\), which annihilates \(P_F\). Therefore

$$
\sum_a\langle T_a^\alpha T_a^\beta\rangle_F
=
\begin{cases}
ng/4,&\alpha=\beta,\\
-ng/60,&\alpha\ne\beta.
\end{cases}
\tag{22}
$$

Every \(\Gamma^I\) is real symmetric, has trace zero, and has square one. An orthogonal diagonalization of \(\Gamma^I\) can be chosen in \(SO(16)\). Applying (22) to its sixteen eigenvalues \(+1\) and \(-1\), with equal counts, yields

$$
\sum_a
\left\langle
\left(\frac{i}{2}f_{abc}
\psi_\alpha^b\Gamma^I_{\alpha\beta}\psi_\beta^c
\right)^2
\right\rangle_F
=\frac{64ng}{15}.
\tag{23}
$$

The Gaussian coordinates have covariance \((2\omega)^{-1}\delta_{IJ}\delta_{ab}\). Summing (23) over the nine spatial labels gives, at general rank,

$$
\boxed{
\frac{\operatorname{Tr}(S_0^*V_F^2S_0)}
{\dim\mathcal E_0^\omega}
=\frac{96ng}{5\omega}.
}
\tag{24}
$$

At \(n=3\), this is (5). The saved group-character calculation also evaluates this contraction directly. Its normalized fermion covariance is
\(R(1+R)^{-1}\) in color, with identity in the spinor index. Wick contraction and cancellation of the denominators against \(F(z)\) give the same rational value. This calculation does not use a selected fermion vector.

More explicitly, put \(\gamma_\alpha=z^\alpha/(1+z^\alpha)\) and
\((\tau_1,\tau_2,\tau_3)=(\alpha_1,\alpha_2,-\alpha_1-\alpha_2)\). The polynomial numerator computed by `fermion_yukawa_character` is \(FK\), where

$$
K=
6+4\sum_{\alpha\in\Phi_+}\gamma_\alpha\gamma_{-\alpha}
+2\sum_{i<j}
\left(\gamma_{\tau_i}\gamma_{\tau_j}
+\gamma_{-\tau_i}\gamma_{-\tau_j}\right).
$$

The constant and first sum come from the Cartan/root/root brackets; the last sum comes from the two opposite root triangles. The Gaussian Yukawa-square trace divided by \(D_0\) is
\(36(\operatorname{CT}\Delta FK)/(6D_0\omega)\). Every denominator in \(K\) removes one factor from \(F\), so the computation uses only Laurent polynomials. The resulting normalized integral of \(K\) is \(64/5\), agreeing with (24).

For the remaining terms, the scalar Gaussian has

$$
\left\langle
\left(-\frac12\Delta+V_4\right)^2
\right\rangle
=333\omega^2+\frac{7344}{\omega}
+\frac{52326}{\omega^4}.
\tag{25}
$$

Here the kinetic square is \(333\omega^2\); the kinetic/quartic cross term follows from
\(\langle V_4\rangle=216/\omega^2\) and
\(\langle r^2V_4\rangle=38\langle V_4\rangle/\omega\).
The last term is the bosonic quartic square derived in the earlier Gaussian residual note. The cross term between \(V_F\) and the even bosonic part has odd coordinate parity and vanishes. Combining (24)–(25) proves (4).

In fact \(S_0^*HS_0=(18\omega+216/\omega^2)1\), whereas

$$
\boxed{
\frac1{D_0}\operatorname{Tr}(S_0^*H^2S_0)
-\left(18\omega+\frac{216}{\omega^2}\right)^2
=9\omega^2+\frac{144}{5\omega}
+\frac{5670}{\omega^4}>0.
}
\tag{26}
$$

This is an explicit full-frame leakage term. Replacing full Hamiltonian moments by powers of the finite compression would set it to zero.

## Fixed higher trace moment

For each fixed integer \(j\ge0\), define

$$
Z_j(t)
=\operatorname{Tr}_{\mathcal H_n}
\bigl(t^{\mathcal N_\omega}H^j\bigr),
\qquad 0<t<1.
\tag{27}
$$

This trace exists because \(H^j\) is a finite polynomial differential operator and oscillator damping is trace class with every finite polynomial insertion. Equivalently, expand in oscillator shells; the diagonal matrix elements grow polynomially in the degree, while \(t^k\) decays geometrically. Gauge averaging gives

$$
\boxed{
Z_j(t)
=\int_{SU(n)}
\operatorname{Tr}_{\rm boson\otimes fermion}
\bigl(U_u\,t^{\mathcal N_\omega}H^j\bigr)\,du.
}
\tag{28}
$$

For each \(j\), expand the actual ordered product \(H^j\). Each resulting term has a bosonic word of length at most \(4j\), together with a Clifford word of length at most \(2j\). Keep the order of the differential factors; replacing it by a commuting classical symbol is incorrect.

The bosonic trace is evaluated by ordered Wick contraction in the twisted oscillator trace. Its two-point functions follow from
\(\operatorname{Tr}(U_u t^{\mathcal N_\omega}a_i^\dagger a_j)\) and the canonical commutation relation; (13) is their position-position part. The fermionic trace is a finite signed Wick sum. Where \(1+R\) is invertible, its two-point function in a consistent active gauge convention is

$$
\frac{\operatorname{Tr}_{F_n}
(U_u\psi_\alpha^a\psi_\beta^b)}
{\operatorname{Tr}_{F_n}U_u}
=\delta_{\alpha\beta}
\bigl[R(1+R)^{-1}\bigr]_{ab}.
\tag{29}
$$

It follows directly from cyclicity, the Clifford anticommutator, and the gauge action on \(\psi\). Reversing the active convention transposes \(R\) throughout, leaving the group integral unchanged. The higher formula can be obtained by diagonalizing the real orthogonal rotation into two-plane blocks and expanding their two-dimensional spin traces.

Multiply the normalized contractions by \(\det(1+R)^8\) before evaluating or integrating. Apparent poles at \(\det(1+R)=0\) are removable because the resulting expression is the trace of a finite-dimensional representation with polynomial insertions. At every fixed bosonic power \(t^k\), the full integrand is a finite Laurent polynomial on the torus. Thus coefficient extraction and Weyl integration provide a finite exact algorithm for

$$
m_{j,L}
=\sum_{k=0}^{L}[t^k]Z_j(t)
=\operatorname{Tr}\bigl((\Pi_L^\omega)_{\rm phys}H^j\bigr).
\tag{30}
$$

No intermediate oscillator cutoff is inserted in (28)–(30). Hamiltonian images outside the observation are included automatically. The number of Wick contractions and coefficient sizes can still grow quickly with \(j,L,n\). This is an algebraic reduction of storage and representation cost, not a proved efficient algorithm at arbitrary order.

Only the degree-twelve counts and first moments, and the degree-zero second moment, have been evaluated in this batch. General higher moments in (30) have not been evaluated.

## Relation to the absence certificate

The scalar moment test can use the exact traces (30) directly; it does not require an explicit orthonormal basis of the physical observation. This removes the need to allocate \(D_{n,L}\)-column source matrices when only scalar traces are wanted. Ordinary Spin(9) character insertions could refine the same formula into rows, but their complete calculation is not supplied here.

The capture inequality remains separate. One still needs a certified numerical \(A_n(M)\) for
\(\||X|\psi\|\le A_n(M)\|\psi\|\) on every actual eigenspace below the ceiling, followed by a valid \(L,\omega,\kappa\). The character formula does not determine that constant.

If scalar moments are divided by \(D_{n,L}\), their atomic exclusion threshold becomes \(256\kappa/D_{n,L}\). Already at \(L=0\),

$$
\frac{256}{D_{3,0}}
=7.4637195923\ldots\times10^{-13}.
\tag{31}
$$

This quantifies the precision scale of an unseparated normalized trace certificate. It is not a lower bound on the necessary moment order or a proof that such a certificate cannot succeed. Matrix correlations, ordinary-type separation and the exact Clifford multiplicity remain possible improvements.

The results supply actual full-observation data and expose a concrete computational constraint. They do not prove that the degree-zero or degree-twelve frame captures every candidate eigenstate in a prescribed band. They give no successful absence test, no positive eigenvalue, and no high-energy conclusion. The original all-rank assertion remains unresolved.

## Calculation record

The new calculation was executed once with

```text
uv run research/bfss-higher-rank-excited-states/work/physical_hermite_trace.py --degree 12 --output research/bfss-higher-rank-excited-states/work/physical-hermite-trace.json
```

The calculation checks its own Haar normalization, exact recurrence divisions, ambient shell dimensions, nonnegative invariant counts and equal parity counts. These are local implementation checks of the new calculation. No older numerical certificate was rerun, and no separate independent mathematical audit was commissioned.
