# Non-Gaussian binary vacuum correction

## Result

The scalar part of the complete order-$d^{-2}$ normal vacuum column can be calculated for every binary split $N=n+m$, $M=nm$. The four-boson part has a particularly simple matrix expression and an exact norm. This gives an explicit first non-Gaussian correction and shows why two natural attempts to turn it into a global band construction fail.

The leading slow velocity column has a separate, favorable result: its fast-resolvent Gram matrix is exactly of order $N/d^3$ in operator norm, without an extra factor $M$. This includes every slow direction and every slow Clifford state. The associated finite-column model admits a form estimate for arbitrary fast occupation and arbitrary slow momentum.

A subsequent extension below identifies the complete order-$d^{-2}$ normal column at a constant slow coefficient jet, including its slow-bivector, two-fast-fermion and four-fast-fermion components. It gives an explicit correction on the entire slow Clifford space. The four-fast-fermion column has norm squared $56M(M+1)/d^4$, and therefore cannot be omitted. The full correction has a uniform bound of order $N\sqrt M/d^3$; this is still extensive at fixed $N/d^3$.

These statements concern specified coefficients of the actual slow differential expansion and an explicitly defined column model. They do not control the full transformed Hamiltonian, and do not improve the actual complement theorem from $d^3\ge CNM$ to $d^3\ge CN$. In particular, neither an exact positive eigenvalue sequence nor massive-window exclusion follows.

Use the scalar axis, normalization, physical principal band and first Spin rotation of [Collective binary dressing](binary-collective-band.md). The exact slow differential operator is differentiated before restriction to that axis. The input manuscripts remain accepted premises as specified by [input authority](../input/README.md); no new literature claim is used here. This derivation is new and has not been independently reviewed.

## Scalar four-boson column

Write the eight transverse off-block matrices as

$$
z_r=\begin{pmatrix}0&Z_r\\Z_r^\dagger&0\end{pmatrix},
\qquad Z_r\in\operatorname{Hom}(\mathbb C^m,\mathbb C^n),
\qquad r=1,\ldots,8.
\tag{1}
$$

The real metric is $|z|^2=2\sum_r\operatorname{Tr}Z_rZ_r^\dagger$. In the normalized scalar Gaussian, the independent complex entries have covariance

$$
\mathbb E(Z_r)_{ia}\overline{(Z_s)_{jb}}
=\frac1{2d}\delta_{rs}\delta_{ij}\delta_{ab}.
\tag{2}
$$

Set $A=\sum_rZ_rZ_r^\dagger$, $B=\sum_rZ_r^\dagger Z_r$. Let $Q_q$ be the longitudinal derivative of the real Gaussian precision in a trace-orthonormal slow color direction $q\in\mathfrak k_0$. The degree-four scalar polynomial produced by the actual slow jet is

$$
\mathcal P_4(z)
=V_4(z)-\frac18\sum_q(zQ_qz)^2.
\tag{3}
$$

The second term comes from the square of the first logarithmic longitudinal Gaussian derivative in $-\frac12\Delta_b\Omega_b$. The other order-$d^{-2}$ contributions, including the second Spin commutator, have bosonic degree at most two.

Both terms in (3) can be evaluated without choosing a slow basis. Since $\operatorname{diag}(A,-B)$ is traceless,

$$
zQ_qz=2\operatorname{Tr}\bigl(q\operatorname{diag}(A,-B)\bigr),
\qquad
\sum_q(zQ_qz)^2=4(\operatorname{Tr}A^2+\operatorname{Tr}B^2).
\tag{4}
$$

Expanding the two block components of $[z_r,z_s]$ gives

$$
V_4
=\frac12(\operatorname{Tr}A^2+\operatorname{Tr}B^2)
 -\sum_{r,s}\operatorname{Re}\operatorname{Tr}
      \bigl[(Z_rZ_s^\dagger)^2\bigr].
\tag{5}
$$

Consequently the complete scalar four-boson polynomial is

$$
\boxed{\quad
\mathcal P_4
=-\sum_{r,s}\operatorname{Re}\operatorname{Tr}
      \bigl[(Z_rZ_s^\dagger)^2\bigr].
\quad}
\tag{6}
$$

To describe its sign, put $v_r=\operatorname{vec}Z_r\in\mathbb C^M$ and $K=\sum_rv_r\otimes v_r\in\operatorname{Sym}^2\mathbb C^M$. On this symmetric tensor space let $R$ interchange the two row indices, leaving the column indices in place. It is a self-adjoint involution. Then

$$
\mathcal P_4=-\langle K,RK\rangle
=-\|K_{\operatorname{Sym}^2\mathbb C^n\otimes\operatorname{Sym}^2\mathbb C^m}\|^2
 +\|K_{\Lambda^2\mathbb C^n\otimes\Lambda^2\mathbb C^m}\|^2.
\tag{7}
$$

Thus the polynomial is nonpositive when one child has rank one, and is indefinite when both children have rank at least two. A negative direction at every rank is a single nonzero matrix entry in one $Z_r$. A positive example in an embedded $2\times2$ block is

$$
Z_1=\frac1{\sqrt2}\begin{pmatrix}1&0\\0&1\end{pmatrix},
\quad Z_2=\frac i{\sqrt2}\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\quad Z_3=\frac1{\sqrt2}\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\quad Z_4=\frac i{\sqrt2}\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{8}
$$

With the other $Z_r$ zero, $K$ lies in the alternating-alternating summand, $\mathcal P_4=4$, $V_4=12$, and the longitudinal Gaussian quartic is $-8$.

## Complete scalar column

Wick ordering below is with respect to (2), or equivalently the real covariance $(2d)^{-1}I$. Direct differentiation of (6) gives

$$
\Delta_z\mathcal P_4=-2N|z|^2,
\qquad
{:\mathcal P_4:}
=\mathcal P_4+\frac N{2d}|z|^2-\frac{2NM}{d^2}.
\tag{9}
$$

In particular $\mathbb E\mathcal P_4=-2NM/d^2$. The complete scalar local-jet polynomial at this order is

$$
\mathcal C_{\rm sc}(z)
=\mathcal P_4+\frac{2NM}{d^2}
={:\mathcal P_4:}-\frac N{2d}{:|z|^2:}.
\tag{10}
$$

Here scalar means the identity coefficient in the slow Clifford algebra, followed by the fast-fermion vacuum component. It does not include normal columns ending in excited fast fermions or the nonscalar slow-spin component.

For completeness, the raw scalar polynomial contributions before Wick ordering are as follows. The table lists coefficients in units $N|z|^2/d$ and $NM/d^2$; only the displayed longitudinal row has an additional quartic term besides $V_4$.

| Contribution | Quadratic coefficient | Constant coefficient |
| --- | ---: | ---: |
| Second Spin commutator | $-3$ | $8$ |
| Slow divergence | $-1/2$ | $0$ |
| Longitudinal Gaussian jet, with $-\frac18\sum_q(zQ_qz)^2$ | $2$ | $-6$ |
| Transverse Gaussian jet | $3/2$ | $-12$ |
| Fermionic Born scalar | $0$ | $8$ |
| Orbit scalar | $0$ | $4$ |

The raw quadratic coefficients sum to zero and the constants sum to two, proving (10). The longitudinal row follows from $\sum_qQ_q^2=NI$, $\sum_q\operatorname{Tr}(Q_q)Q_q=16NI$, and $\operatorname{Tr}_{\mathbb R}I=16M$. The transverse row follows from $\sum_{r,q}\partial_{r,q}^2R=(6N/d)I$. These are the same physical precision derivatives used in the preceding calculation; freezing the background first would remove part of this table.

## Exact norm and correction

The four-chaos norm in (10) has no uncomputed rank constant:

$$
\boxed{\quad
\|{:\mathcal P_4:}\Omega\|^2
=\frac{8M(M+1)}{d^4}.
\quad}
\tag{11}
$$

One derivation uses the tensor description (7). Write $L=8$ and $\sigma^2=1/(2d)$. The coefficient tensor of the complex polynomial of bidegree $(2,2)$ has Hilbert–Schmidt square

$$
L^2\operatorname{Tr}_{\operatorname{Sym}^2\mathbb C^M}(R^*R)
=L^2\frac{M(M+1)}2.
\tag{12}
$$

The factor $L^2$ arises because the two holomorphic slots have one common spatial label and the two antiholomorphic slots have another. Each pair is already symmetrized. Complex Wick contraction of a bidegree-$(2,2)$ coefficient tensor multiplies its squared norm by $2!2!\sigma^8$. Equations (11) and (12) follow. At $M=1$, this reduces to $\mathcal P_4=-|\sum_rZ_r^2|^2$ and gives $16/d^4$, consistent with the sixteen real modes.

The two-chaos norm is

$$
\left\|-\frac N{2d}{:|z|^2:}\Omega\right\|^2
=\frac{2N^2M}{d^4}.
\tag{13}
$$

These sectors have excitation energies $4d$ and $2d$, respectively. Thus the scalar part of the next formal vacuum correction is explicit:

$$
\chi_{\rm sc}
=-H_0^{-1}\mathcal C_{\rm sc}\Omega
=\left(\frac N{4d^2}{:|z|^2:}
       -\frac1{4d}{:\mathcal P_4:}\right)\Omega,
\tag{14}
$$

and its norm and isolated Schur contribution are

$$
\boxed{
\|\chi_{\rm sc}\|^2
=\frac{M(N^2+M+1)}{2d^6},
\qquad
\langle\mathcal C_{\rm sc}\Omega,
 H_0^{-1}\mathcal C_{\rm sc}\Omega\rangle
=\frac{M[N^2+2(M+1)]}{d^5}.
}
\tag{15}
$$

With $\lambda=N/d^3$ and $M\le N^2/4$, the second expression is at most $2\lambda^2Md$. This is a precise connected-size calculation for the displayed scalar column. Its Schur contribution carries a minus sign in the next effective scalar Hamiltonian. Other terms at that order can cancel it; the expression in (15) alone is not an effective energy shift of the complete operator.

The correction norm can still be extensive. Holding small $\lambda$ fixed at balanced rank makes (15) of order $\lambda^2M$. A small norm difference from the Gaussian is therefore unavailable at the desired per-mode scale.

## Obstruction to two direct extensions

The formal correction (14) cannot be turned into a global positive band section simply by exponentiating its polynomial ratio. Its leading polynomial and full ratio are

$$
\frac{\chi_{\rm sc}}\Omega
=-\frac{\mathcal P_4}{4d}
 +\frac N{8d^2}|z|^2-\frac{3NM}{2d^3}.
\tag{16}
$$

Along a single real matrix-coordinate ray, write $(Z_1)_{11}=x/\sqrt2$ and set the other coordinates to zero. Then $\mathcal P_4=-x^4/4$, so the highest term in (16) is $+x^4/(16d)$. It is positive on an open cone around that ray. Consequently

$$
\exp(\chi_{\rm sc}/\Omega)\,\Omega
\notin L^2
\tag{17}
$$

at every $d>0$. A cutoff, a resummation, or stabilizing higher-degree terms would be necessary. Equation (17) does not rule out such constructions.

Nor does a pure creation-and-annihilation quartic generator enjoy the all-occupation estimate used for the first Spin normal form. On the same real mode, the quartic column has pure-creation coefficient

$$
-\frac1{16d^2}a^{*4},
\qquad
T_{4,\rm mode}=\frac1{64d^3}(a^{*4}-a^4),
\qquad
[H_0,T_{4,\rm mode}]
=\frac1{16d^2}(a^{*4}+a^4).
\tag{18}
$$

The generator cancels this column at first commutator order. But on $\psi_k=(|k\rangle+|k+4\rangle)/\sqrt2$,

$$
\bigl|\langle\psi_k,(a^{*4}+a^4)\psi_k\rangle\bigr|
=\sqrt{(k+1)(k+2)(k+3)(k+4)},
\qquad
\langle\psi_k,H_0\psi_k\rangle=d(k+2).
\tag{19}
$$

The relative ratio in (18) grows like $k/d^3$. No bound by $C\lambda H_0+C'd$ with occupation-independent constants is possible for this isolated quartic term. This is an explicit obstruction to copying the first annihilator-row proof for the non-Gaussian correction. It does not imply failure of a gap theorem retaining the complete positive interaction and slow differential operator.

The same distinction explains why the negative direction of (6) is harmless to the known positivity of the actual Hamiltonian: $-\frac12\Delta_b\Omega_b$ at a constant slow coefficient jet is a normal column of a differential operator. It is not a potential that may be frozen and promoted to a standalone fiber Hamiltonian. A polynomial truncation with the negative quartic ray is unbounded below, while the original slow kinetic quadratic form is nonnegative.

## Slow velocity Gram

Let $J_b\eta=\Omega_b\eta$ be the physical quadratic principal-band isometry, with scalar Berry connection chosen to vanish at the point under calculation. Index all slow directions by $h=(i,q)$, where $i$ runs over all nine spatial directions and $q$ runs through the orthonormal slow color basis. Put

$$
C_h=(1-P_0)\partial_hJ_b\big|_{\rm axis}.
\tag{20}
$$

For a longitudinal direction $i=e$, $C_h$ has exactly two fast bosons. For a transverse direction, it has a fast fermionic particle-hole pair. In either case the fast excitation energy is $2d$. The two types of column are orthogonal. Slater contraction, the gamma trace, and Gaussian contraction give the complete Gram identity

$$
\boxed{\quad
C_{i,q}^*C_{j,q'}
=\delta_{ij}\frac2{d^2}
 \operatorname{Tr}_{\mathbb C^M}(\Delta_q\Delta_{q'})
 I_{\mathcal F_s}.
\quad}
\tag{21}
$$

For the transverse Slater column one can use
$\operatorname{Tr}(P_-\partial P_-\partial P_-)$, with
$P_-=(1-\gamma^e)/2$ and
$\partial_{r,q}P_-=-(2d)^{-1}\gamma^r\otimes\Delta_q$.
The trace containing three distinct gamma matrices vanishes; the remaining trace gives $2d^{-2}\delta_{rs}\operatorname{Tr}\Delta_q\Delta_{q'}$. Thus (21) is the full complex Gram matrix, not only its real part.

For a slow momentum tuple $p=(p_n,p_m,p_c)$, define $C(p)=\sum_hp_hC_h$ and

$$
\mathcal G(p)
=m\sum_i\|p_{n,i}\|^2
 +n\sum_i\|p_{m,i}\|^2
 +N\sum_i p_{c,i}^2.
\tag{22}
$$

The identity $\operatorname{Tr}\Delta_q\Delta_{q'}$ has eigenvalues $m,n,N$ on the two child and relative-center sectors. Therefore

$$
C(p)^*C(p)=\frac2{d^2}\mathcal G(p)I,
\qquad
\boxed{\quad
C(p)^*H_0^{-1}C(p)
=\frac1{d^3}\mathcal G(p)I
\le\frac N{d^3}|p|^2I.
\quad}
\tag{23}
$$

The vacuum Born scalar is the trace of (21) and is extensive. The slow velocity column instead uses its largest eigenvalue. Confusing these two norms would insert a spurious factor $M$ into its leading kinetic estimate.

## All-momentum column model

To state exactly what (23) proves, freeze the coefficients at the scalar axis and consider the specified self-adjoint block form

$$
\mathcal H_{\rm col}(p)
=\tfrac12|p|^2I+H_0+\mathcal V(p),
\qquad
Q\mathcal V(p)P_0=-iC(p),
\quad P_0\mathcal V(p)P_0=Q\mathcal V(p)Q=0.
\tag{24}
$$

Here $Q=1-P_0$ and the adjoint block is included. It is the leading normal velocity column of the slow Laplacian, isolated as an explicit operator model. It is not the whole physical frozen principal symbol.

For every $\psi=P_0\psi+Q\psi$, every momentum $p$, and every $0<\epsilon<1$, weighted Cauchy–Schwarz and (23) give

$$
\begin{aligned}
\langle\psi,\mathcal H_{\rm col}(p)\psi\rangle
&\ge\tfrac12|p|^2\|\psi\|^2
 +(1-\epsilon)\langle Q\psi,H_0Q\psi\rangle
 -\frac{N}{\epsilon d^3}|p|^2\|P_0\psi\|^2\\
&\ge\left(1-\frac{2\lambda}{\epsilon}\right)
 \tfrac12|p|^2\|\psi\|^2
 +(1-\epsilon)\langle Q\psi,H_0Q\psi\rangle.
\end{aligned}
\tag{25}
$$

This is an all-occupation, all-momentum form estimate for (24), with no small-overlap hypothesis. Fourier transformation gives the corresponding constant-coefficient differential form estimate. It demonstrates that the leading velocity column alone does not force the collective condition $d^3\gg NM$.

Promoting (25) to the actual operator still requires the variable-coefficient derivative terms, the full orbit square, the remaining normal columns, and the interacting dressed projection. The direct projected transverse metric has the coefficients already calculated in the preceding note; it must be assembled with (23), rather than being treated as the whole effective metric. The first Spin rotation also changes derivative coefficients at subsequent orders. No cancellation of those further terms is assumed here.

## Complete static column

The following calculation goes beyond the scalar projection in (10). It retains the entire slow Clifford operator and every fast fermionic sector at the same fixed-rank order in $d^{-1}$. A constant slow coefficient jet is understood: the slow derivatives act on the physical band section, while the coefficient $\eta$ has zero derivative at the point under calculation. The velocity column (20) remains separate.

Write $X_j=L_{j,+}$, $Y_j=X_j^*$, and let $P_F$ be the scalar-axis fast fermionic vacuum projection. Identify

$$
Q_{jk}=P_FY_jX_kP_F,
\qquad Q(z)=\sum_{j,k}z_jz_kQ_{jk}
\tag{26}
$$

as operators on the slow Clifford space. The mixed coupling is $i\theta_f^{\mathsf T}\mathcal A(z)\theta_s$, and the real fast vacuum covariance is $\frac12(I+iJ_f)$. Direct contraction gives

$$
Q(z)=4N|z|^2I+Q_{\rm bv}(z),
\qquad
Q_{\rm bv}(z)=\frac i2\theta_s^{\mathsf T}
 \mathcal A(z)^*J_f\mathcal A(z)\theta_s.
\tag{27}
$$

The matrix in the bivector term is real skew. Its Gaussian mean vanishes by the same restricted-color skew trace that enters the mixed-Yukawa vacuum contraction. Thus $Q_{\rm bv}(z)\Omega_B$ is purely two-boson, without a bosonic vacuum component.

The second Spin commutator has a simpler action on the vacuum than its unrestricted differential expression suggests. In the momentum term of equation (38) of the preceding note, $p_j\Omega_B=id z_j\Omega_B$; the symmetric product $z_jz_k$ annihilates the antisymmetric commutator $[B_j,B_k]$. Likewise, $\sum_{j,k}z_jz_k[X_j,X_k]=0$. The exact vacuum action at this order is consequently

$$
R_2\Omega
=\left(-\frac3{4d}Q(z)+\frac1{8d^2}\sum_jQ_{jj}\right)\Omega
 -\frac1{8d^2}\sum_jX_j^2\Omega.
\tag{28}
$$

Here $\sum_jQ_{jj}=64NM I$. In particular there is no two-boson/two-fast-fermion component in (28). The nonzero nonscalar two-boson component is $-3Q_{\rm bv}(z)\Omega/(4d)$.

This slow bivector is already present at rank two. Choose $J_{\rm col}$ as the oriented complex structure on its real two-dimensional cross-color space. Then $\mathcal A(z)=\sqrt2\sum_r\Gamma^r\otimes J_{\rm col}z_r$, up to the common consistent orientation convention, and

$$
\mathcal A(z)^*J_f\mathcal A(z)
=4\sum_{r<s}\Gamma^r\Gamma^e\Gamma^s
 (z_r^{\mathsf T}J_{\rm col}z_s).
\tag{29}
$$

Taking two nonparallel transverse color vectors makes this expression nonzero. The same-mode scalar matrix element in the preceding note did not see this sector: it has mixed two-boson occupation and a slow Clifford bivector.

Let $G_A$ be the physical off-block spin Gauss generator, indexed by a real orthonormal cross-color basis. Write $G_{A,+}$ for its component creating one fast excitation. The orthogonal factor in $K_e^{-1}=d^{-1}J_{\rm col}^{-1}$ disappears after summing squares. The orbit term therefore adds $(2d^2)^{-1}\sum_AG_{A,+}^2\Omega$ to the two-fast-fermion column. Combining it with (28) gives exactly

$$
\mathcal C_{2F}\Omega
=\frac1{8d^2}\left(4\sum_AG_{A,+}^2-\sum_jX_j^2\right)\Omega.
\tag{30}
$$

Every coefficient here is a slow bivector. Indeed, if $X_j=\sum_kc_k^*\ell_{kj}$ with odd slow linear coefficients, graded multiplication gives

$$
X_j^2=-\frac12\sum_{k,l}c_k^*c_l^*
 [\ell_{kj},\ell_{lj}].
\tag{31}
$$

The scalar anticommutator drops out under fast antisymmetrization. The same observation applies to $G_{A,+}^2$.

The combination in (30) does not vanish as a general gamma identity. In the rank-two color representation, after the common nonzero color coefficient is removed, its two-creation coefficient sends a slow skew spin matrix $B$ to
$4B-\sum_{r=1}^8\Gamma^rB\Gamma^r$.
The matrices $B=\Gamma^{ei}$ and $B=\Gamma^{ijk}$, with $i,j,k$ transverse and distinct, anticommute with $\Gamma^e$, so their pair-creation components are nonzero. The gamma conjugation sum has eigenvalues $6$ and $-2$ on these two types, respectively; the combined coefficients are therefore $-2$ and $6$. Equation (30) is a surviving normal sector, not a presumed cancellation.

More quantitatively, choose $\Gamma^e=\operatorname{diag}(I_8,-I_8)$ at rank two and write $M_{a\dot b}=\theta_a\theta_{\dot b}$. Direct color contraction gives $\mathcal C_{2F}=(2d^2)^{-1}\sum_{a,\dot b}c_a^*c_{\dot b}^*[(4I-\mathcal T)M]_{a\dot b}$, where $\mathcal T$ is the preceding gamma-conjugation map. Its singular values are $2$ and $6$, and $\sum_{a,\dot b}M_{a\dot b}^*M_{a\dot b}=16I$. Every normalized slow vector therefore obeys $16/d^4\le\|\mathcal C_{2F}\Omega\eta\|^2\le144/d^4$. The sector is nonzero on every slow Clifford state in this case.

## Slater acceleration

There is also an independent four-fast-fermion column. Split the scalar one-body space into the positive and negative eigenspaces of $\Gamma^e$. Let $p^*$ create a positive-energy particle and $h^*$ create a hole in the filled negative subspace. Put $\gamma_r=P_+\Gamma^rP_-$, understood as an $8\times8$ map. For each transverse slow direction define

$$
E_{r,q}=p^*(\gamma_r\otimes\Delta_q)h^*.
\tag{32}
$$

The first derivative of the Slater section is $-(2d)^{-1}E_{r,q}\Omega_F$. Along this one-parameter direction the underlying one-body rotation is generated to first order by $(2d)^{-1}\Gamma^r\Gamma^e\otimes\Delta_q$ and has zero second generator derivative at the axis. Its second derivative therefore has a scalar and a four-excitation component, with no two-excitation component. The four-fast-fermion part of the slow kinetic operator is exactly

$$
\boxed{\quad
\mathcal C_{4F}\Omega
=-\frac1{8d^2}\sum_{r,q}E_{r,q}^2\Omega.
\quad}
\tag{33}
$$

Its norm is explicit at every binary rank:

$$
\boxed{\quad
\|\mathcal C_{4F}\Omega\eta\|^2
=\frac{56M(M+1)}{d^4}\|\eta\|^2.
\quad}
\tag{34}
$$

To prove this, for a particle-hole creator $F(A)=p^*Ah^*$, fermionic contraction gives

$$
\langle F(A)^2\Omega,F(B)^2\Omega\rangle
=2\left[(\operatorname{Tr}A^*B)^2
 -\operatorname{Tr}\bigl((A^*B)^2\bigr)\right].
\tag{35}
$$

The triality matrices satisfy $\operatorname{Tr}(\gamma_r^*\gamma_s)=8\delta_{rs}$ and $(\gamma_r^*\gamma_s)^2=-I$ for $r\ne s$. Summing (35) for $A=\gamma_r\otimes\Delta_q$ and $B=\gamma_s\otimes\Delta_{q'}$ gives

$$
\left\|\sum_{r,q}E_{r,q}^2\Omega\right\|^2
=1024S_1+768S_2,
\quad
S_1=\sum_{q,q'}(\operatorname{Tr}\Delta_q\Delta_{q'})^2,
\quad
S_2=\sum_{q,q'}\operatorname{Tr}(\Delta_q\Delta_{q'}\Delta_q\Delta_{q'}).
\tag{36}
$$

The color Gram eigenvalues give

$$
S_1=m^2(n^2-1)+n^2(m^2-1)+N^2=2M(M+1).
\tag{37}
$$

For $S_2$, define $\mathscr L(X)=\sum_q\Delta_qX\Delta_q$. Fundamental-generator completeness gives $\mathscr L(\Delta_q)=m\Delta_q$, $n\Delta_q$ and $N\Delta_q$ on the two child and center subspaces, respectively. For example, on the first child, the contributions are $-1/n$, $m-1/m$ and $N/M$, which sum to $m$. Hence $S_2=S_1$, proving (34). The value is seven times the scalar four-boson norm in (11); no slow Clifford average is involved.

## Full correction and its size

At the indicated order the complete static normal column is

$$
\boxed{
\mathcal C_{\rm stat}\Omega
=\left(\mathcal C_{\rm sc}-\frac3{4d}Q_{\rm bv}(z)
       +\mathcal C_{2F}+\mathcal C_{4F}\right)\Omega.
}
\tag{38}
$$

Its sectors are scalar two-boson, scalar four-boson, slow-bivector two-boson, slow-bivector two-fast-fermion, and scalar four-fast-fermion. These exhaust the constant-coefficient-jet order-$d^{-2}$ sources: the Gaussian slow derivatives are scalar; the second Spin commutator is (28); the orbit square supplies (30); and the Slater acceleration is (33). Cross terms between a first longitudinal Gaussian derivative and a first Slater derivative vanish, since one or the other derivative is zero in each slow direction. Terms differentiating the first Spin rotation occur at later fixed-rank orders. This last order statement does not assert a uniform bound on them at growing rank.

All five components have fast excitation energy either $2d$ or $4d$. The full slow-Clifford-valued correction is therefore

$$
\begin{aligned}
\chi_{\rm full}={}&-H_0^{-1}\mathcal C_{\rm stat}\Omega\\
={}&\left[\frac N{4d^2}{:|z|^2:}
 -\frac1{4d}{:\mathcal P_4:}
 +\frac3{8d^2}Q_{\rm bv}(z)
 -\frac1{16d^3}\left(4\sum_AG_{A,+}^2-\sum_jX_j^2\right)
 +\frac1{32d^3}\sum_{r,q}E_{r,q}^2\right]\Omega.
\end{aligned}
\tag{39}
$$

This is an explicit solution of the normal-column homological equation on the entire slow Clifford space, not just a scalar overlap calculation. Its rank dependence can be bounded without summing the norms of the individual slow generators:

$$
\boxed{
\|\mathcal C_{\rm stat}P_0\|
\le\frac{CN\sqrt M}{d^2},
\qquad
\|H_0^{-1}\mathcal C_{\rm stat}P_0\|
\le\frac{CN\sqrt M}{d^3},
\qquad
\|P_0\mathcal C_{\rm stat}^*H_0^{-1}
       \mathcal C_{\rm stat}P_0\|
\le\frac{CN^2M}{d^5}.
}
\tag{40}
$$

Here are the operator estimates for the two nonscalar sectors. The coefficient matrix $\mathscr L=(\ell_{kj})$ has norm at most $C\sqrt N$ by the color-Dirac argument in the preceding note. Its Gram matrix $Q=\mathscr L^*\mathscr L$ is positive, $\|Q\|\le CN$, and $\operatorname{Tr}_{\rm coord}Q=64NM I$. Taking the coordinate partial trace in $Q^2\le CNQ$ gives

$$
\sum_{j,k}Q_{jk}^*Q_{jk}\le CN^2M I.
\tag{41}
$$

Real Gaussian Wick contraction of the centered quadratic polynomial then bounds its vacuum column by $CN\sqrt M/d$. Subtracting its scalar Clifford component changes only the absolute constant. Multiplication by $3/(4d)$ gives the required two-boson bivector bound.

For the two-fast-fermion column, the fermion creation row from one to two excitations has norm $\sqrt2$. Apply it after $\mathscr L$ to the vector $(X_j\Omega\eta)_j$. Its squared norm is $\langle\eta,\sum_jQ_{jj}\eta\rangle=64NM\|\eta\|^2$, so

$$
\left\|\sum_jX_j^2\Omega\eta\right\|
\le CN\sqrt M\|\eta\|.
\tag{42}
$$

The orbit creator has the same color-Dirac coefficient bound and $\sum_AG_{A,-}G_{A,+}$ compresses to $8NM I$, yielding the identical estimate. Equations (11), (13), (34), (41) and (42) prove (40). These are operator-norm bounds over arbitrary slow Clifford states; their input is a fast vacuum column, not an occupation truncation of the actual Hamiltonian.

There is a mathematically well-defined bounded rotation implementing this entire first column correction at a fixed axis. Put $K=-H_0^{-1}\mathcal C_{\rm stat}P_0$ and $T=K-K^*$. Both $T$ and $[H_0,T]$ are bounded, since they connect only the vacuum to excitation levels two and four. Thus $e^T$ is unitary and preserves $D(H_0)$, and

$$
[H_0,T]P_0=-\mathcal C_{\rm stat}P_0.
\tag{43}
$$

This bounded column rotation avoids the domain problem of an unrestricted quartic polynomial generator. It has a different limitation: (40) gives $\|T\|\le C\lambda\sqrt M$, and consequently does not control its higher commutators using $\lambda$ alone. Nor does this fixed-axis construction establish the derivatives of a physical band over the background tube. The full all-occupation per-mode gap remains beyond (39)--(43).

The extensive norm is not only a weakness of the upper bound. The orthogonal four-fast-fermion component and (34) imply

$$
\|\chi_{\rm full}\eta\|^2
\ge\frac{7M(M+1)}{2d^6}\|\eta\|^2.
\tag{44}
$$

For balanced blocks this has size $\lambda^2M$. Thus this first finite-column correction itself is not uniformly small at fixed per-mode parameter. A construction using it as a small graph would restore an extensive separation condition, even though the leading velocity Gram is governed by $\lambda$ alone.

## Remaining route

The completed new information is the arbitrary-rank scalar polynomial (6), its full scalar column (10), the exact correction and rank dependence (15), the velocity Gram and column-model estimate (23)--(25), and the complete static normal column and correction (38)--(43). The explicit negative ray and high-occupation test exclude two tempting extensions of the polynomial construction; the bounded column rotation has instead an extensive norm.

A viable next construction must retain the positive physical slow differential structure while controlling a non-Gaussian band and its normal derivative. A quartic correction based only on its vacuum action supplies neither a global band section nor a perturbation bound on the fast form domain. The available actual complement theorem, its width, and its $d^3\ge CNM$ separation condition remain as recorded in [Binary background band](binary-background-band.md#absolute-width-complement).
