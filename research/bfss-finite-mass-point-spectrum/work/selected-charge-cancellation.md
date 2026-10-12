# An exact selected charge cancellation

Seventeenth-batch continuation: [A selected response transfer](selected-response-transfer.md) evaluates the finite Cartan response, including its second 128-branch polarization, and derives two central Clifford Ward identities. A further projected-potential Ward identity removes the mixed Yukawa expectation from a positive weighted sum of the selected trial energies. Its explicit signed scalar/fermion response and cutoff source still need an $N^{-1}$ upper bound.

Status: an actual BFSS polynomial identity removes every derivative of the zero state from the energy of the selected Cartan trial in dimension 450, 1980, or 3900. Each selected multiplier is purely Clifford degree eight. Multiplying it by $r^8$, using the common zero-charge equation, and using the rotation-singlet equation produces explicit polynomial responses of degrees nine and six. Their compactly supported expectation gives an exact energy formula with the original selected Gram norm. The degree-nine response is a signed component of the Yukawa interaction; for the 450-dimensional trial its within-44 matrix element vanishes. Direct coefficient bounds still reach only $N^{1/3}$ at the natural radius. The signed-response cancellation at $N^{-1}$, and Physics Atlas #70, remain unresolved. Written 2026-10-12; this is a new derivation without a separate independent review.

## Selected identity

Use the conventions and actual zero state from [the radial Clifford trial](radial-clifford-trial.md), together with the selected Cartan family from [the selected Clifford trial, equations (42)--(43)](selected-clifford-trial.md). Write

$$
d=N^2-1,\qquad D=9d,\qquad
c_\alpha=\sum_{i,A}X_i^A\theta^A(\gamma^i e_\alpha),\qquad
C_\alpha=\frac{\sqrt2}{r}c_\alpha.
\tag{1}
$$

Thus $\{c_\alpha,c_\beta\}=r^2\delta_{\alpha\beta}$ and $\{C_\alpha,C_\beta\}=2\delta_{\alpha\beta}$. On the physical space, $Q_\alpha\Omega=0$, $H\Omega=0$, and $J_{ij}\Omega=0$. The Hamiltonian is

$$
H=-\frac12\Delta+V+F,\qquad
V=\frac12\sum_{i<j}\|[X_i,X_j]\|^2,\qquad
Q_\alpha=K_\alpha+B_\alpha.
\tag{2}
$$

Here $F$ is the Yukawa multiplier, not the bilinear $F_I$ defined below. All signs and normalizations agree with [the radial spinor energy note, equations (5)--(11)](radial-spinor-energy.md).

Fix a branch $j\in\{44,84,128\}$. Let $z\mapsto A_z$ be a Hilbert--Schmidt isometric embedding of its Cartan component in $\operatorname{End}(S_{256})$, supported in $\operatorname{End}(V_j)$. The Cartan dimensions are

$$
n_{44}=450,\qquad n_{84}=1980,\qquad n_{128}=3900.
\tag{3}
$$

These are constant abstract Clifford matrices, realized as physical degree-zero multipliers $A_z(X)$. A consequence proved below is that

$$
P_z(X):=r^8A_z(X)
\tag{4}
$$

is a homogeneous degree-eight polynomial in the unnormalized $c_\alpha$. There are explicit multiplication polynomials $\mathscr R_9(P_z)$ and $\mathscr R_6(P_z)$ such that, locally and distributionally,

$$
\boxed{
H(P_z\Omega)
=\bigl(\mathscr R_9(P_z)+\mathscr R_6(P_z)\bigr)\Omega.
}
\tag{5}
$$

The subscripts denote homogeneity in $X$. Equations (15)--(16) below define both responses, with no derivative of $\Omega$ on their right sides.

Let $\chi\in C_c^\infty((0,R);\mathbb R)$ be a radial annular cutoff. With $\Phi(r)=r^{(D-1)/2}\Omega(r\,\cdot)$, define $a_j(r)$ by

$$
\langle A_z\Phi(r),A_w\Phi(r)\rangle
=a_j(r)\langle z,w\rangle,\qquad
m_j=\int\chi^2a_j\,dr.
\tag{6}
$$

Let $A_a$, $a=1,\ldots,n_j$, be a Hilbert--Schmidt orthonormal basis of the Cartan component, and put $P_a=r^8A_a$. Define the self-adjoint multiplication response

$$
\begin{aligned}
\mathscr O_j(X)
&=\frac1{n_j}\operatorname{Herm}
\sum_{a=1}^{n_j}A_a^*r^{-8}
\bigl(\mathscr R_9(P_a)+\mathscr R_6(P_a)\bigr),\\
\operatorname{Herm}T&=\frac12(T+T^*).
\end{aligned}
\tag{7}
$$

Its definition is independent of the orthonormal basis. Set

$$
\begin{aligned}
\mathfrak S_j(\chi)
&=\frac12\int a_j(r)\left(\chi'(r)-\frac{8\chi(r)}r\right)^2dr,\\
\mathfrak R_j(\chi)
&=\int\chi^2\langle\Omega,\mathscr O_j\Omega\rangle\,dX,\\
\mathfrak e_j(\chi)&=\mathfrak S_j(\chi)+\mathfrak R_j(\chi).
\end{aligned}
\tag{8}
$$

The exact norm and energy forms throughout the selected trial space are

$$
\boxed{
\|\chi A_z\Omega\|^2=m_j\|z\|^2,\qquad
q_H[\chi A_z\Omega]=\mathfrak e_j(\chi)\|z\|^2.
}
\tag{9}
$$

Consequently, whenever $m_j>0$,

$$
\boxed{
\lambda_{256}^D(R)
\leq\lambda_{n_j}^D(R)
\leq\frac{\mathfrak S_j(\chi)+\mathfrak R_j(\chi)}{m_j}.
}
\tag{10}
$$

The response may have either sign. Positivity of the actual energy gives only $\mathfrak R_j\geq-\mathfrak S_j$; it does not provide the upper estimate needed in (10). No constant-rank radial interval, division by a Schmidt value, or global moment is used.

## Middle Clifford degree

The Clifford matrix algebra decomposes as a Spin(9) representation into homogeneous degrees,

$$
\operatorname{End}(S_{256})
\cong\bigoplus_{\ell=0}^{16}\Lambda^\ell(\mathbf{16}).
\tag{11}
$$

The three Spin(9) summands of $S_{256}$ have highest weights

$$
\lambda_{44}=(2,0,0,0),\qquad
\lambda_{84}=(1,1,1,0),\qquad
\lambda_{128}=(3/2,1/2,1/2,1/2)
\tag{12}
$$

in orthonormal $B_4$ coordinates. Each Cartan component of highest weight $2\lambda_j$ has multiplicity one in the whole of $\operatorname{End}(S_{256})$, not just in its own diagonal block.

Here is a direct verification of the last assertion. A highest weight in $V_k\otimes V_l$ is dominated by $\lambda_k+\lambda_l$. For $B_4$, dominance requires every prefix sum of the proposed highest weight to be no larger than the corresponding prefix sum of $\lambda_k+\lambda_l$. For $2\lambda_{44}$, its first coordinate is four, larger than the first coordinate of every pair sum other than $\lambda_{44}+\lambda_{44}$. For $2\lambda_{84}$, the first-three-coordinate sum is six, larger than the corresponding sum for every other pair. For $2\lambda_{128}=(3,1,1,1)$, the pairs $44+44$ and $44+84$ fail at the total sum, $84+84$ and $84+128$ fail at the first coordinate, and $44+128$ fails at the first-three-coordinate sum. The Cartan component has multiplicity one in the remaining own pair, since its highest-weight vector is the tensor product of the two one-dimensional highest-weight lines.

Multiplication by the Clifford chirality $\Gamma=C_1\cdots C_{16}$ is Spin(9) equivariant and exchanges homogeneous degrees $\ell$ and $16-\ell$. A globally multiplicity-one irreducible component must be preserved by this multiplication. It therefore cannot occur in a degree other than eight: any nonzero projection to another degree would produce a second equivalent irreducible component in the paired degree. This proves that every selected $A_z$ lies entirely in $\Lambda^8(\mathbf{16})$.

Explicitly, for an increasing eight-element subset $I$,

$$
A_z=\sum_{|I|=8}t_{z,I}C_I,\qquad
P_z=16\sum_{|I|=8}t_{z,I}c_I,\qquad
256\sum_{|I|=8}|t_{z,I}|^2=\|z\|^2.
\tag{13}
$$

This proves the polynomial assertion (4) and fixes its normalization. All words in (13) have distinct charge labels. That fact removes the dilation term when charges are moved through a word.

## Polynomial response

Use the actual mixed anticommutator from [the radial Clifford trial, equation (12)](radial-clifford-trial.md). For distinct $\alpha,\beta$, define

$$
\begin{aligned}
M_{\alpha\beta}&=\{Q_\alpha,c_\beta\},\\
F^0_{\alpha\beta}
&=-\frac{9i}{16}\sum_{i<j}(\gamma^{ij})_{\alpha\beta}F_{ij}
+\frac{3i}{16}\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}F_{ijk},\\
T_{\alpha\beta}
&=3\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}\tau_{ijk}
=\{B_\alpha,c_\beta\},\\
F_I&=\sum_A(\theta^A)^t\gamma^I\theta^A,\qquad
\tau_{ijk}=\langle[X_i,X_j],X_k\rangle.
\end{aligned}
\tag{14}
$$

Thus $M_{\alpha\beta}=\sum_{i<j}(\gamma^{ij})_{\alpha\beta}J_{ij}+F^0_{\alpha\beta}+T_{\alpha\beta}$ for distinct labels. In particular, $M_{\alpha\beta}\Omega=(F^0_{\alpha\beta}+T_{\alpha\beta})\Omega$. Define $K_{\alpha\beta\gamma}=[M_{\alpha\beta},c_\gamma]$ and $L_{\alpha\beta\gamma\delta}=\{K_{\alpha\beta\gamma},c_\delta\}$. On distinct indices these tensors are fully antisymmetric. The operator $K$ is a degree-one fermion-linear multiplier, and $L$ is a degree-two scalar multiplier. Only distinct-index values enter the formulas below; repeated-index components can be set to zero.

For a homogeneous exterior polynomial $P$ in the $c$ generators, let $P_{\alpha_1\cdots\alpha_k}=\iota_{\alpha_k}\cdots\iota_{\alpha_1}P$ be the usual exterior contraction. The convention is $\iota_\alpha(c_{i_1}\cdots c_{i_\ell})=(-1)^{s-1}c_{i_1}\cdots\widehat{c_{i_s}}\cdots c_{i_\ell}$ when $\alpha=i_s$, and zero otherwise. In particular, for even $P$,

$$
P_\alpha=\frac{[c_\alpha,P]}{r^2},\qquad
P_{\alpha\beta}
=\frac{\{c_\beta,[c_\alpha,P]\}}{r^4}.
$$

For degree eight, the two exact responses are

$$
\boxed{
\mathscr R_9(P)
=-3i\sum_\alpha P_\alpha B_\alpha
+i\sum_{\alpha,\beta}P_{\alpha\beta}T_{\alpha\beta},
}
\tag{15}
$$

and

$$
\boxed{
\begin{aligned}
\mathscr R_6(P)
={}&-\frac i2\sum_{\alpha,\beta}P_{\alpha\beta}F^0_{\alpha\beta}\\
&+\frac i6\sum_{\alpha,\beta,\gamma}
P_{\alpha\beta\gamma}K_{\alpha\beta\gamma}\\
&-\frac i{24}\sum_{\alpha,\beta,\gamma,\delta}
P_{\alpha\beta\gamma\delta}L_{\alpha\beta\gamma\delta}.
\end{aligned}
}
\tag{16}
$$

All sums run over ordered charge labels. The contraction polynomial is on the left of its coefficient; changing this order without commutator terms would change the formulas.

To prove (5), start with the exact identity

$$
[H,c_\alpha]=-iQ_\alpha+3iB_\alpha,\qquad
[F,c_\alpha]=2iB_\alpha.
\tag{17}
$$

Its derivation, including the Yukawa sign, is given in [the radial spinor energy note](radial-spinor-energy.md#local-domain-and-response-identity). Apply the product commutator to a word $c_{i_1}\cdots c_{i_8}$. Move each $Q_{i_k}$ to the right by $Q_\alpha c_\beta=M_{\alpha\beta}-c_\beta Q_\alpha$. Its final action vanishes on $\Omega$. Every generated $M_{i_ki_l}$ has distinct labels, so no dilation or radial derivative appears. Move each such $M$ through the remaining suffix using $[M,c]=K$, and move each generated odd $K$ through its suffix using $Kc=L-cK$. Since $L$ is scalar, this process stops. The terminal total rotation annihilates $\Omega$.

The terms with one $M$, one $K$, and one $L$ have signs $-i,+i,-i$ and factors $1/2!,1/3!,1/4!$ when written as ordered antisymmetric sums. This gives (16) and a term $-(i/2)\sum P_{\alpha\beta}T_{\alpha\beta}$. Meanwhile, moving $B$ through its suffix gives

$$
\sum_{\text{positions}}c_{\rm prefix}B_\alpha c_{\rm suffix}
=-\sum_\alpha P_\alpha B_\alpha
+\frac12\sum_{\alpha,\beta}P_{\alpha\beta}T_{\alpha\beta}.
\tag{18}
$$

Combining the cubic terms yields (15). Full antisymmetry of $K$ follows from that of $M$ and the identity $[M_{\alpha\beta},c_\gamma]+[M_{\alpha\gamma},c_\beta]=0$ on distinct labels. Applying a commutator to $\{c_\gamma,c_\delta\}=0$ proves the corresponding antisymmetry of $L$. Its scalar character also follows directly from the CAR, since $K$ is fermion linear. This supplies the asserted finite termination without any estimate of a derivative of $\Omega$.

## Scalar localization and domain

Apply the scalar local IMS formula to $\psi=P_z\Omega$ and $f=\chi r^{-8}$:

$$
q_H[f\psi]
=\operatorname{Re}\langle f^2\psi,H\psi\rangle
+\frac12\int|\nabla f|^2\|\psi\|^2\,dX.
\tag{19}
$$

All terms are supported on the fixed compact annulus. Since $fP_z=\chi A_z$ and $r^8f'=\chi'-8\chi/r$, the last term in (19) is $\mathfrak S_j(\chi)\|z\|^2$. Averaging the first term over a Hilbert--Schmidt orthonormal Cartan basis gives (7)--(8).

The selected trial form is Spin(9) invariant because $H$ and $\chi$ are invariant and $\Omega$ is a singlet. Schur's lemma therefore makes the energy on the entire irreducible coefficient space a scalar times $\|z\|^2$. The basis average equals that scalar, proving the second identity in (9), including all linear combinations. The first identity is (6).

The compact products $\chi A_z\Omega$ are smooth, physical, and in $H^1_c(B_R;\mathcal F_N)$. The established compact-annulus mollification followed by gauge averaging places them in the physical Dirichlet form domain. Equation (19) requires only a local distributional image for $P_z\Omega$; an uncut polynomial times $\Omega$ need not lie in the global operator domain. Thus (5) is sufficient for (19), and (10) follows from Dirichlet min--max. A zero of $a_j(r)$ causes no singularity in any multiplier.

## Yukawa response

The degree-nine part admits a simpler expression. Equation (17) and the same word expansion as (18) give

$$
\boxed{
\mathscr R_9(P)
=\frac32[F,P]
-\frac i2\sum_{\alpha,\beta}P_{\alpha\beta}T_{\alpha\beta}.
}
\tag{20}
$$

Split the fermion coefficient space into the rank-16 radial subspace and its orthogonal complement, using the projection $P_X$ in [the radial spinor energy note, equation (7)](radial-spinor-energy.md). Decompose the quadratic Yukawa multiplier accordingly:

$$
F=F_0+F_2+F_{\rm mix}.
\tag{21}
$$

The operator $F_0$ has both coefficient legs in the perpendicular subspace and commutes with the entire radial Clifford algebra. The operator $F_2$ has both legs in the radial subspace, and $F_{\rm mix}$ has one leg in each. In particular, $F_2$ preserves the radial Clifford chirality and $F_{\rm mix}$ reverses it. The radial part is explicitly

$$
\boxed{
F_2=-\frac i{r^4}\sum_{\alpha,\beta}
T_{\alpha\beta}c_\alpha c_\beta
=-\frac{3i}{2r^2}\sum_{i<j<k}
\tau_{ijk}\,C^t\gamma^{ijk}C.
}
\tag{22}
$$

Indeed, the radial part of $B_\alpha$ is $r^{-2}\sum_\beta T_{\alpha\beta}c_\beta$, and (22) satisfies $[F_2,c_\alpha]=2iB_{\alpha,\parallel}$.

Let $\Pi_j$ denote the radial Clifford projector onto $V_j$. Hilbert--Schmidt normalization and Schur's lemma give

$$
\sum_{a=1}^{n_j}A_a^*A_a=\frac{n_j}{j}\Pi_j.
\tag{23}
$$

Then the degree-nine part of (7) is

$$
\boxed{
\mathscr O_j^{(9)}
=\frac1{n_j}\sum_aA_a^*F_2A_a
-\frac1{2j}\left\{\Pi_j,\,2F_2+\frac32F_{\rm mix}\right\}.
}
\tag{24}
$$

For a direct derivation, put $S=\sum_{\alpha,\beta}T_{\alpha\beta}c_\alpha c_\beta$. The contraction convention gives

$$
\sum_{\alpha,\beta}P_{\alpha\beta}T_{\alpha\beta}
=\frac1{r^4}\left(-SP-PS
+2\sum_{\alpha,\beta}T_{\alpha\beta}c_\alpha Pc_\beta\right).
\tag{25}
$$

Each $P_a$ is supported in a single chirality, so $P_a^*c_\alpha P_a=0$ and $P_a^*F_{\rm mix}P_a=0$. The contraction term in (20), after multiplication by $P_a^*$ and division by $r^{16}$, consequently contributes $-(A_a^*F_2A_a+A_a^*A_aF_2)/2$. The commutator term contributes $3(A_a^*F_2A_a-A_a^*A_a(F_2+F_{\rm mix}))/2$. Summing, applying (23), and taking the Hermitian part gives (24).

There is an extra exact reduction on the 44 branch:

$$
\Pi_{44}F_2\Pi_{44}=0,\qquad
\boxed{
\mathscr O_{44}^{(9)}
=-\frac1{88}\left\{\Pi_{44},\,2F_2+\frac32F_{\rm mix}\right\}.
}
\tag{26}
$$

The operators $C^t\gamma^{ijk}C$ transform as the Spin(9) three-form representation $84$. This representation is absent from $\operatorname{End}(44)$: since $44$ is the symmetric traceless rank-two tensor, an intertwiner would require an SO(9) invariant tensor with $2+3+2=7$ vector indices. No such invariant can be formed from the metric and the nine-index volume tensor. Therefore their compression to $44$ is zero, proving (26). In this branch the degree-nine response couples the 44 component to other Clifford branches; it has no within-44 block. This does not force its expectation in the actual zero state to vanish, since that state need not lie entirely in the 44 branch.

## Quantitative limitation

The exact response allows a direct rank-dependent upper bound without introducing a radial derivative. There is a numerical constant $C$, independent of $N$, $j$, and $X\ne0$, such that

$$
\boxed{
\|\mathscr O_j(X)\|
\leq C\left(\frac{\sqrt{V(X)}}r+\frac{d+1}{r^2}\right).
}
\tag{27}
$$

Here is enough detail to track its rank dependence. The actual charge potential satisfies $\|B_\alpha\|=\sqrt V$. The cubic coefficient obeys $|T_{\alpha\beta}|\leq12r\sqrt V$. Each $F_I$ has norm at most $8d$, and the skew-gamma completeness identity gives $\|F^0_{\alpha\beta}\|\leq\sqrt{7344}\,d<86d$. The actual second-commutator calculation gives $\|K_{\alpha\beta\gamma}\|\leq\sqrt{855}\,r/\sqrt2$, and hence $|L_{\alpha\beta\gamma\delta}|\leq\sqrt{855}\,r^2$. These are multiplication estimates on distinct indices. There are only sixteen charge labels, and degree eight is fixed. Equation (13) gives $\sum_I|t_{z,I}|\leq\sqrt{\binom{16}{8}}\|z\|/16$, uniformly in rank. Substituting these bounds in (15)--(16), dividing by $r^8$, and using $\|A_a\|\leq1$ proves (27). No estimate of $F_I\Omega$ sharper than its coefficient norm is asserted.

For $\operatorname{supp}\chi\subset[r_-,R]$, set

$$
m=\|\chi\Omega\|^2,\qquad
b=\|\chi'\Omega\|,\qquad
c=\|\chi\Omega/r\|,\qquad
V_\chi=\int\chi^2V\|\Omega\|^2\,dX.
$$

Then (27) and Cauchy--Schwarz imply

$$
|\mathfrak R_j(\chi)|
\leq C\left(\frac{\sqrt{mV_\chi}}{r_-}+(d+1)c^2\right).
\tag{28}
$$

The ground-state cutoff identity and the established Yukawa lower bound give

$$
V_\chi\leq\frac{b^2}{2}+\kappa_NR m,\qquad
\kappa_N=4\sqrt{2N(N^2-1)}.
\tag{29}
$$

Since $m=\sum_j j m_j$, at least one branch has $m_j\geq m/256$. For that branch, (28)--(29) give

$$
\frac{|\mathfrak R_j|}{m_j}
\leq256C\left[
\frac1{r_-}\sqrt{\frac{b^2}{2m}+\kappa_NR}
+\frac{d+1}{r_-^2}
\right].
\tag{30}
$$

At $r_-=a\mathfrak s_N$, $R=C_0\mathfrak s_N$, with fixed positive $a,C_0$ and $\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6}$, both terms in (30) are $O(N^{1/3})$ if $b^2/m=O(N^{-1})$. The coefficient estimate therefore does not reach the required scale. This is an upper estimate, not a lower obstruction to cancellation in the actual signed expectation.

## Exact remaining premise

For a selected branch with $m_j\geq m/256$, the scalar term obeys

$$
0\leq\frac{\mathfrak S_j}{m_j}
\leq256\left(\frac{b^2}{m}+64\frac{c^2}{m}\right).
\tag{31}
$$

At a fixed natural annulus, $c^2/m=O(N^{-5/3})$. Under $b^2/m=O(N^{-1})$, the exact identity (9) therefore gives

$$
\boxed{
\frac{\mathfrak e_j}{m_j}=O(N^{-1})
\quad\Longleftrightarrow\quad
\frac{\mathfrak R_j}{m_j}\leq O(N^{-1})
\quad\Longleftrightarrow\quad
\frac{|\mathfrak R_j|}{m_j}=O(N^{-1}).
}
\tag{32}
$$

The one-sided notation means an upper bound by $C_1/N$ for a constant independent of rank. The second equivalence uses $\mathfrak R_j\geq-\mathfrak S_j$, rather than positivity of the response multiplier.

This also identifies the precise relation to the commutant cancellation norm $\ell_j(\chi)$ in [the selected Clifford trial, equation (44)](selected-clifford-trial.md). The same charge decomposition and reverse triangle inequality give

$$
\left|\sqrt{\mathfrak e_j(\chi)}-\ell_j(\chi)\right|
\leq\frac b{\sqrt2}+5504c.
\tag{33}
$$

Thus, under the same cutoff and selected-mass conditions, $\ell_j^2/m=O(N^{-1})$ is equivalent to the signed-response condition in (32). Equations (15)--(16) and (24) replace the derivative-containing leading cancellation map by explicit multiplication expectations on the actual zero state. They do not establish the sign suppression needed at natural radius.

The result supplies an exact selected Dirichlet trial reduction, with dimension at least 450 and a scalar Gram denominator. It constructs neither a positive full-space eigenvector nor a nonzero eigenprojection. Even the still-unproved $O(N^{-1})$ upper Dirichlet count would require a separate exact-atom mechanism to answer the specified finite positive mass accumulation question.
