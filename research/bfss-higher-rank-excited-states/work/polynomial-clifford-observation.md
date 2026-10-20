# Polynomial Clifford observation

Date: 2026-10-20. Batch: 068. Status: a new exact 702-term invariant in the active sixteen-charge Clifford algebra, and a physical polynomial observation family that detects every complete positive supermultiplet once the original Gaussian frame has a certified capture bound. The inserted source increases Gaussian polynomial degree by sixteen. No high mixed BFSS moment or successful absence certificate is evaluated.

The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the [physical supercharge algebra](holomorphic-physical-supercharge.md), the active module in [ordinary superspin relation](ordinary-superspin-threshold-relation.md), the finite bound in [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md), and the ordered-Wick insertion formula in [physical Hermite character trace](physical-hermite-character-trace.md). The new calculation is confined to the active \(\mathrm{Cl}_{16}\), rather than the microscopic SU(3) fermion space.

## Exact active invariant

On the positive spectral subspace, let

$$
c_\alpha=D_\alpha H^{-1/2},\qquad
\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta},\qquad
\mathcal H_{>0}\simeq F\otimes\mathcal K,\qquad
H=1_F\otimes h,
\tag{1}
$$

where the active module has its accepted ordinary Spin(9) decomposition

$$
F=F_{44}\oplus F_{84}\oplus F_{128}.
\tag{2}
$$

The inverse square root in (1) is used only to prove the algebraic identification. Every observation vector below is computed from a polynomial in the actual \(D_\alpha\) and \(H\).

For real symmetric spinor matrices \(\Gamma^i\), define the active rotation generators and a contracted quartic invariant by

$$
L_{ij}=-\frac{i}{8}\sum_{\alpha,\beta}
c_\alpha(\Gamma^{ij})_{\alpha\beta}c_\beta,\qquad
C_4=\sum_{i,j,k,l=1}^9L_{ij}L_{jk}L_{kl}L_{li}.
\tag{3}
$$

The spatial-index contraction is Spin(9) invariant. The auxiliary matrix \((L_{ij})\) is anti-Hermitian, so its fourth power and its auxiliary trace are self-adjoint.

The [new exact calculation](active_clifford_invariant.py) gives

$$
\boxed{
\sum_{i<j}L_{ij}^2=18\,1,\qquad
C_4=\frac{1863}{2}\,1+\frac{45}{2}\,\Omega.}
\tag{4}
$$

Here \(\Omega\) has Clifford degree exactly eight. In the explicitly stored real gamma basis,

$$
\Omega=\frac14\sum_{\substack{A\subset\{1,\ldots,16\}\\|A|=8}}
n_Ac_A,\qquad c_A=c_{\alpha_1}\cdots c_{\alpha_8},
\quad \alpha_1<\cdots<\alpha_8,
\tag{5}
$$

with exactly 702 nonzero integer coefficients. Their distribution in that basis is

| Coefficient \(n_A\) | Number |
| ---: | ---: |
| \(-14\) | \(2\) |
| \(-2\) | \(130\) |
| \(-1\) | \(192\) |
| \(1\) | \(256\) |
| \(2\) | \(122\) |

The [result record](active-clifford-invariant.json) contains every coefficient and all nine gamma matrices. It also retains the exact identities

$$
\boxed{
\Omega\Gamma_*=\Omega,\qquad
\Omega^2=10\Omega+\frac{231}{2}(1+\Gamma_*),\qquad
\Gamma_*=c_1\cdots c_{16}.}
\tag{6}
$$

The chosen orientation makes \(\Gamma_*=+1\) on \(44\oplus84\) and \(-1\) on \(128\). Thus

$$
\boxed{
\Omega|_{44}=21,\qquad
\Omega|_{84}=-11,\qquad
\Omega|_{128}=0.}
\tag{7}
$$

For the label assignment, the charge vacuum with complex structure \(\Gamma^{12}\) is the unique maximum line of \(L_{12}\), with weight \((2,0,0,0)\), hence belongs to \(44\). The calculation evaluates \(\Omega=21\) on that line. Since \(\Omega\) is invariant, (6), its zero trace, and (2) give the other two values. Equivalently, the exact multiplicities follow from
\(\operatorname{Tr}\Omega=0\),
\(\operatorname{Tr}\Omega^2=29568\), and
\(\dim F=256\).

There is also a structural reason for degree eight. The invariant commutant on \(F\) has dimension three. Clifford degree zero and degree sixteen already supply \(1,\Gamma_*\). Invariance preserves Clifford degree, and multiplication by \(\Gamma_*\) pairs degrees \(k\) and \(16-k\). A single remaining independent invariant must therefore have degree eight. The quartic contraction in (3) produces it explicitly.

The program constructs the real gamma matrices by the Cayley–Dickson multiplication table, performs signed Clifford-blade multiplication with integers, and checks the displayed defining identities exactly. Its single new run took under one second:

```text
uv run python research/bfss-higher-rank-excited-states/work/active_clifford_invariant.py
```

No physical spectral moment, prior Wick calculation, or optimization was rerun.

## Actual polynomial insertion

Put

$$
\begin{aligned}
K_{ij}&=-\frac{i}{8}\sum_{\alpha,\beta}
D_\alpha(\Gamma^{ij})_{\alpha\beta}D_\beta,\\
\Omega_D
&=\frac{2\sum_{i,j,k,l}K_{ij}K_{jk}K_{kl}K_{li}-1863H^4}{45}
=\frac14\sum_{|A|=8}n_AD_A.
\end{aligned}
\tag{8}
$$

This is an actual gauge-preserving, rotation-invariant polynomial operator on the physical Gaussian core. On \(H>0\), it equals \(H^4\Omega\). The invariant expression in the first line and the first expression for \(\Omega_D\) can be used in any compatible spinor basis; the saved 702 coefficients use the gamma basis in the record.

For a real number \(t\), define

$$
Q_t=\Omega_D+tH^4.
\tag{9}
$$

The notation \(Q_t\) denotes this polynomial insertion, not a point-spectrum complement. Its canonical self-adjoint realization is \(H^4(\Omega+t)\) on the positive spectral subspace and zero on the zero-energy space. It commutes with \(H\), and the physical Gaussian polynomial core is a core for this realization. Its action at a positive energy is

$$
Q_t|_{P_E\mathcal H}
=E^4(\Omega+t1_F)\otimes1_{\mathcal K_E}.
\tag{10}
$$

Each physical supercharge raises Gaussian polynomial degree by at most two. Both terms in (9) therefore map an observation of degree at most \(L\) into degree at most \(L+16\). This is lower than the \(L+32\) bound for a sixteen-charge vacuum projector numerator. It is a source-degree statement, not a measured runtime improvement for the full observation frame.

## Capture of every positive multiplet

Let \(\mathsf S:\mathbb C^D\to\mathcal H\) be an orthonormal complete physical Gaussian observation, put \(\Pi=\mathsf S\mathsf S^*\), and assume the independently certified capture condition

$$
P_E\Pi P_E\ge\kappa P_E,\qquad
E\in I=[a,b]\Subset(0,\infty),\qquad 0<\kappa\le1.
\tag{11}
$$

As in the Gaussian certificate, (11) must hold on the entire actual eigenspace at each energy. A useful trial vector or a selected ordinary type is not a replacement for this condition.

Write \(r_E=\dim P_E/256\). For the finite polynomial observation \(Q_t\mathsf S\), define its positive spectral measure and full moments by

$$
\begin{aligned}
\nu_t(B)
&=\operatorname{Tr}\bigl[\mathsf S^*Q_t\mathbf1_B(H)Q_t\mathsf S\bigr],\\
\mathfrak m_j(t)
&=\operatorname{Tr}\bigl[\mathsf S^*Q_tH^jQ_t\mathsf S\bigr].
\end{aligned}
\tag{12}
$$

At an actual positive point energy, trace (11) after multiplication by \(Q_t\). Equation (7) gives the exact active trace

$$
w(t):=\operatorname{Tr}_F(\Omega+t)^2
=44(21+t)^2+84(t-11)^2+128t^2
=29568+256t^2.
\tag{13}
$$

Consequently

$$
\boxed{
\kappa E^8w(t)r_E
\le\nu_t(\{E\})
\le E^8w(t)r_E.}
\tag{14}
$$

The upper inequality uses \(\Pi\le1\). Since \(w(t)>0\) for every real \(t\), each insertion detects every complete positive multiplet under (11), including when it kills one whole active block. For example, \(Q_0\) kills the active \(128\), but the same parent contains active \(44\) and \(84\), whose contribution in (13) is strictly positive.

This statement does not give a capture bound for every individual vector after insertion. The vanishing active block is retained explicitly. The complete-multiplet trace is what proves (14).

## Finite absence test

Apply the two-Hankel construction of the Gaussian moment certificate to the actual moments \(\mathfrak m_j(t)\). Namely, for a chosen order \(m\) and \(\epsilon_m>0\), put

$$
\begin{aligned}
\mathfrak A_m^{(s)}(t)
&=(\mathfrak m_{i+j+s}(t))_{i,j=0}^{m},
\qquad s=0,1,\\
\mathfrak P_{m,t}(E)
&=v_m(E)^*(\mathfrak A_m^{(0)}(t)+\epsilon_m1)^{-1}v_m(E)\\
&\quad+E\,v_m(E)^*(\mathfrak A_m^{(1)}(t)+\epsilon_m1)^{-1}v_m(E),\\
U_{m,t}(E)&=\frac2{\mathfrak P_{m,t}(E)}.
\end{aligned}
\tag{15}
$$

The regularization handles singular moment matrices. The full Hamiltonian is still the nonnegative physical \(H\); a negative eigenvalue of the insertion \(\Omega_D\) does not invalidate positivity of either Hankel matrix.

The moment theorem and (14) yield

$$
\boxed{
\inf_{E\in I}
\kappa w(t)E^8\mathfrak P_{m,t}(E)>2
\quad\Longrightarrow\quad
\sigma_{\rm p}(H)\cap I=\varnothing.}
\tag{16}
$$

For fixed rational \(t\) and algebraic moment enclosures, this is again a finite polynomial positivity problem in the real energy. It contains no numerical critical-resolvent constant \(C_I\).

The three particularly simple insertions are

| \(t\) | Killed active block | \(w(t)\) |
| ---: | --- | ---: |
| \(0\) | \(128\) | \(29568\) |
| \(11\) | \(84\) | \(60544\) |
| \(-21\) | \(44\) | \(142464\) |

Different insertions and moment orders may cover different subintervals: it suffices that at every \(E\in I\), one of their strict inequalities in (16) holds, with a rigorous bound between sampled energies.

Once (11) is numerically available, each fixed insertion is eventually complete on an atom-free compact positive band. Indeed \(Q_t\mathsf S\) is a finite polynomial-Gaussian family, so its square-root exponential moment and the uniform convergence \(U_{m,t}\to0\) follow from the preceding Gaussian theorem. The threshold \(\kappa w(t)a^8\) is strictly positive. No estimate for the required moment order is supplied here.

The matrix version retains more information. Let \(\mathbf C_{m,t}(E)\) be the valid Loewner upper bound for the observed atom Gram matrix of \(Q_t\mathsf S\), as in the matrix refinement of that theorem. Define

$$
n_t=\operatorname{rank}_F(\Omega+t),\qquad
s_t=\min\{(\lambda+t)^2:\lambda\in\{21,-11,0\},\ \lambda+t\ne0\}.
\tag{17}
$$

The exact observed atom has rank \(n_tr_E\), and every nonzero eigenvalue is at least \(\kappa E^8s_t\). Therefore

$$
\boxed{
r_E\le
\left\lfloor
\frac{\#\{\lambda_j(\mathbf C_{m,t}(E))\ge\kappa E^8s_t\}}{n_t}
\right\rfloor.}
\tag{18}
$$

For \(t=0,11,-21\), the pairs \((n_t,s_t)\) are
\((128,121)\), \((172,121)\), and \((212,441)\), respectively. In particular one must not apply a 256-column rank test to \(Q_0\)'s observed atom: its active rank is 128.

## Exact moment reduction

Only two new mixed trace sequences are needed for the whole real family (9). Let \(m_j=\operatorname{Tr}(\mathsf S^*H^j\mathsf S)\), and define

$$
\begin{aligned}
A_j&=\operatorname{Tr}(\mathsf S^*H^j\Omega_D^2\mathsf S),\\
B_j&=\operatorname{Tr}(\mathsf S^*H^{j+4}\Omega_D\mathsf S).
\end{aligned}
\tag{19}
$$

Then

$$
\boxed{\mathfrak m_j(t)=A_j+2tB_j+t^2m_{j+8}.}
\tag{20}
$$

These are full physical moments, not powers of a finite Galerkin matrix. Equation (20) allows several insertions to reuse the same newly evaluated contractions.

The minimal polynomial also gives

$$
\boxed{
\Omega_D^2
=10H^4\Omega_D+\frac{231}{2}(H^8+\Gamma_D),
\qquad
\Gamma_D=D_1\cdots D_{16}=H^8\Gamma_*.
}
\tag{21}
$$

Thus, with \(g_j=\operatorname{Tr}(\mathsf S^*H^j\Gamma_D\mathsf S)\),

$$
\mathfrak m_j(t)
=\left(t^2+\frac{231}{2}\right)m_{j+8}
+(2t+10)B_j+\frac{231}{2}g_j.
\tag{22}
$$

For example \(t=-5\) removes \(B_j\) from this expression. Equation (21) does not reduce the complete square to eight charges: the sixteen-charge chirality numerator remains. Positivity is secured by the actual square in (19), not by separately bounding the signed terms of (22).

The active chirality \(\Gamma_*\) is not the physical fermion-parity operator. Physical parity can include a commuting parity on the superspin factor. Therefore equality of physical even and odd observation dimensions does not, by itself, imply \(g_j=0\).

The ordered-Wick formula in the Hermite character note applies directly to (19) or (22): each is a fixed finite insertion of physical charges and Hamiltonians. The 702-term formula avoids constructing a \(2^{64}\)-dimensional fermion matrix. It does not imply that the required mixed contractions are small on the available machine. In particular the lowest inserted moments have the scale of eighth Hamiltonian moments; the saved seed moments through order four do not determine them.

## Three active spectral component

The complete Gaussian observation is Spin(9) invariant. On \(H>0\), for a Borel set \(B\), take the partial trace over the commuting superspin factor of \(P_B\Pi P_B\). This is additive in \(B\), since the partial trace kills cross terms between disjoint spectral subspaces of \(h\). The resulting positive matrix measure commutes with the active Spin(9) action. Schur's lemma and (2) therefore give three positive scalar measures:

$$
\mathcal L(dE)
=a(dE)1_{44}\oplus b(dE)1_{84}\oplus c(dE)1_{128}.
\tag{23}
$$

The uninserted scalar observation measure, restricted to positive energies, is
\(\nu=44a+84b+128c\). Its possible zero-energy atom is separate. The inserted measures are exactly

$$
\boxed{
\nu_t(dE)
=E^8\bigl[
44(21+t)^2a(dE)+84(t-11)^2b(dE)+128t^2c(dE)
\bigr].}
\tag{24}
$$

At an actual parent, (11) implies

$$
a(\{E\}),\ b(\{E\}),\ c(\{E\})\ge\kappa r_E.
\tag{25}
$$

This makes the mechanism explicit: every parent must be visible in all three active components, and different choices of \(t\) change their continuum weights. If the original observation already commuted with the entire active Clifford algebra, then \(a=b=c\), and every normalized insertion would merely reweight the same scalar measure by \(E^8\). No extra information is claimed in that case. Ordinary Spin(9) invariance alone does not force those three measures to coincide.

The labels \(44,84,128\) here are components of the active charge factor. They are not projectors onto the corresponding ordinary representations of the complete physical Hilbert space.

## Relation to a complete polynomial seed block

The earlier [polynomial multiplet](point-penalty-polynomial-multiplet.md) began with one selected annihilator component of one seed. Its parent component can vanish even when another active component of that seed is present. This is repaired algebraically by all annihilator polarizations.

Let \(A_j=(D_{2j-1}+iD_{2j})/2\). For \(J\subset\{1,\ldots,8\}\), order the annihilators so that \(A_J\) sends the corresponding occupation basis vector to the vacuum, and put

$$
R_J=A_J\prod_{j\notin J}A_jA_j^*,\qquad
S_J=H^{\lfloor |J|/2\rfloor}R_J.
\tag{26}
$$

Every \(S_J\psi\) is an actual polynomial Gaussian when \(\psi\) is one, and \(A_jS_J\psi=0\) for every \(j\). At energy \(E>0\),

$$
S_J=
\begin{cases}
E^8|0\rangle\langle J|\otimes1,&|J|\ \text{even},\\
E^{15/2}|0\rangle\langle J|\otimes1,&|J|\ \text{odd}.
\end{cases}
\tag{27}
$$

In particular the exact polynomial identity is

$$
\boxed{
\sum_{|J|\ {\rm even}}S_J^*S_J
+\sum_{|J|\ {\rm odd}}S_J^*HS_J
=H^{16}.}
\tag{28}
$$

For any chosen \(q\) occupation branches and a complete input observation satisfying (11), concatenate \(S_J\mathsf S\), multiplying its odd columns by \(\sqrt E\) when evaluating the point Gram matrix. That point Gram matrix has rank \(r_E\); its nonzero eigenvalues lie in
\([q\kappa E^{16},qE^{16}]\).
Indeed its frame operator on the common vacuum equals \(E^{16}\) times the sum of the corresponding diagonal active blocks of \(P_E\Pi P_E\). One branch already captures the commuting multiplicity, but the source degree is at most \(L+32\), compared with \(L+16\) in (9).

Summing all branches in (28) gives only
\(m_{k+16}\) after taking the full observation trace. Thus complete scalar averaging does not create spectral information beyond a reweighted original measure. Correlation data or separate active components must be retained for a possible finite-order improvement.

Nor can Clifford generation make an arbitrary seed exhaustive. If \(p\) seed vectors have parent components in \(F\otimes\mathcal K_E\), their active Clifford orbit occupies at most \(256p\) commuting multiplicity directions, and at most \(256^2p\) parent dimensions. A one-seed component \(|0\rangle\otimes u\) leaves every spectator direction orthogonal to \(u\) invisible. Condition (11) remains essential for the full absence claims.

## Scope

The new evaluated object is the exact active invariant (4)--(7). The new physical certificate is (16), with the explicit multiplicity weights (13), the correct reduced active ranks (17)--(18), and a source of degree at most \(L+16\). It is compatible with the full Gaussian observation and the ordered-Wick group trace, and it avoids the numerical reduced-resolvent constant required by the unsuccessful residual trial.

Two physical inputs remain unevaluated: a numerical bound fixing the complete-frame capture fraction \(\kappa\), and the new mixed moments in (19) or (22) for that full frame. The very large physical observation dimension found in the character trace is not removed by the active Clifford reduction. No numerical improvement in the required moment order, no full-band absence, and no positive parent are claimed.
