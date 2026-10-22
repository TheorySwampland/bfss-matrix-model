# Triality comparison of the full fermion and transverse oscillator spectra

Batch 78 continuation: [the universal Stieltjes comparison](core-universal-fractional-determinant.md) removes the spatial-rank restriction for logarithm, square root and oscillator log-cosh, with strict quantitative pressure. [Its actual heat substitution](core-universal-pressure-heat-interface.md) keeps every error in (25) and quantifies the source-localization cost. The broader ordinary-concave theorem below retains its original special-family scope.

For every BFSS configuration contained in at most eight spatial directions, the squared full one-particle fermion spectrum, supplemented by zero eigenvalues, majorizes two copies of the transverse affine-oscillator spectrum. For arbitrary nine-direction configurations, a separate trace-curvature argument gives a nonpositive finite-temperature pressure whenever the largest rescaled frequency lies in the explicit interval below. This removes the curvature loss from the actual local quantum heat comparison on that class. It also yields a strictly favorable finite-temperature curvature term under a one-particle norm cap. A further determinant argument extends the all-time pressure sign to any configuration with one commuting spatial direction. The spatial-rank-at-most-eight theorem needs no color-rank restriction, commutation assumption, or positive-frequency gap.

This is a seventieth-batch derivation, pending independent review. The normalization and actual local oscillator interface are those of [the quantum transverse heat calculation](core-quantum-transverse-heat.md). The new finite-dimensional argument is proved here, using the real Spin(8) triality present in the prescribed Spin(9) Clifford module. The majorization extension to a genuinely nine-direction configuration is not proved; the independent nine-direction result below has an explicit frequency-time condition. The local heat comparison still requires the separate physical source and global assembly interfaces.

## Finite-dimensional statement

Let $D_1,\ldots,D_9$ be self-adjoint operators on a complex Hilbert space of finite dimension n. Let $\gamma_i$ be the real symmetric 16-dimensional Clifford matrices of the prescribed model, and put

$$
A=\sum_{i=1}^9\gamma_i\otimes D_i,
\qquad \Lambda=\sum_iD_i^2,
\qquad (Lz)_{ij}=D_i z_j-D_jz_i\quad(i<j).
\tag{1}
$$

The positive operator $M=L^*L$ on $\mathbb C^9\otimes\mathbb C^n$ has blocks

$$
M_{ij}=\delta_{ij}\Lambda-D_jD_i.
\tag{2}
$$

Suppose that the real linear span of the nine operators has dimension at most eight. An orthogonal spatial rotation then makes $D_9=0$. For every continuous concave function $\varphi$ on an interval containing the spectra, with $\varphi(0)=0$, the following holds:

$$
\boxed{\qquad
\frac12\operatorname{Tr}_{16n}\varphi(A^2)
\le\operatorname{Tr}_{9n}\varphi(M).
\qquad}
\tag{3}
$$

Monotonicity of $\varphi$ is not required. Both sides have equal first moments:

$$
\frac12\operatorname{Tr}A^2
=\operatorname{Tr}M=8\operatorname{Tr}\Lambda.
\tag{4}
$$

In particular, the decreasing 18n-entry list consisting of the eigenvalues of $A^2$ and 2n zeros majorizes the decreasing eigenvalue list of $M\oplus M$. To see the equivalence directly, apply (3) to $\varphi_t(s)=\min(s,t)$ for every $t\ge0$, use (4), and then the usual piecewise-linear characterization of partial eigenvalue sums. This characterization also follows by writing the sum of the largest k entries as $\inf_t[kt+\sum_j(\lambda_j-t)_+]$.

## Real spinor compression

Split the real spinor space into the $\gamma_9$ eigenspaces $S_+\oplus S_-$, each of dimension eight. Since $D_9=0$, the operator A is off diagonal:

$$
A=\begin{pmatrix}0&T\\T^*&0\end{pmatrix},
\qquad T:S_-\otimes\mathbb C^n\longrightarrow S_+\otimes\mathbb C^n.
\tag{5}
$$

For a real unit vector $v\in S_+$ define

$$
R_v z=\sum_{i=1}^9\gamma_i v\otimes z_i,
\qquad P_v=|v\rangle\langle v|\otimes I_n,
\qquad B_v=(I-P_v)A R_v.
\tag{6}
$$

For $i\ne j$, the real matrix $\gamma_i\gamma_j$ is skew symmetric. Hence $\langle\gamma_i v,\gamma_jv\rangle=\delta_{ij}$, so $R_v$ is an isometry. Moreover, $\gamma_9v=v$, and the eight vectors $\gamma_i v$, $1\le i\le8$, form an orthonormal basis of $S_-$. Thus

$$
\operatorname{Ran}R_v
=(\mathbb Cv\oplus S_-)\otimes\mathbb C^n.
\tag{7}
$$

On the two summands in (7), $B_v$ is respectively $T^*|_{\mathbb Cv\otimes\mathbb C^n}$ and $(I-P_v)T$. Their output spaces lie in $S_-$ and $S_+\ominus\mathbb Cv$, so they are orthogonal. Consequently, after ignoring only zero eigenvalues and using $\varphi(0)=0$,

$$
\operatorname{Tr}\varphi(B_v^*B_v)
=\operatorname{Tr}\varphi(T^*P_vT)
+\operatorname{Tr}\varphi(T^*(I-P_v)T).
\tag{8}
$$

For positive S,Q, trace concavity and $\varphi(0)=0$ give

$$
\operatorname{Tr}\varphi(S)+\operatorname{Tr}\varphi(Q)
\ge\operatorname{Tr}\varphi(S+Q).
\tag{9}
$$

One direct proof is to form the positive block matrix with blocks $S,\sqrt S\sqrt Q,\sqrt Q\sqrt S,Q$. Its nonzero spectrum is that of S+Q. Averaging its conjugates by $\operatorname{diag}(I,I)$ and $\operatorname{diag}(I,-I)$ gives $\operatorname{diag}(S,Q)$, so trace concavity proves (9). Applying (9) to (8) yields

$$
\operatorname{Tr}\varphi(B_v^*B_v)
\ge\operatorname{Tr}\varphi(T^*T)
=\frac12\operatorname{Tr}\varphi(A^2).
\tag{10}
$$

This is the step using the equality between the dimension of $S_-$ and the number of active spatial directions. A generic Clifford compression without that equality would not give (7) or (8).

## Averaged covariance

Average v over the real unit sphere of $S_+$, using probability measure. Then $\mathbb E_v|v\rangle\langle v|=P_+/8$. The exact identities

$$
A^2=I_{16}\otimes\Lambda
+\sum_{k<\ell}\gamma_k\gamma_\ell\otimes[D_k,D_\ell],
\qquad R_v^*A(v\otimes w)=(D_iw)_i
\tag{11}
$$

give

$$
\mathbb E_v R_v^*A^2R_v
=\bigl(\delta_{ij}\Lambda+[D_i,D_j]\bigr)_{ij},
\qquad
R_v^*AP_vAR_v=(D_iD_j)_{ij}.
\tag{12}
$$

For the first identity, the needed Clifford contraction is

$$
\frac18\operatorname{Tr}_{S_+}
(\gamma_i\gamma_k\gamma_\ell\gamma_j)
=\delta_{ik}\delta_{\ell j}-\delta_{i\ell}\delta_{kj}
\quad(k<\ell\le8),
\tag{13}
$$

with the term $\delta_{ij}\Lambda$ handled separately. Indeed $P_+=(I+\gamma_9)/2$, the full four-gamma trace has the displayed contraction, and the additional five-gamma trace vanishes. Repeated indices reduce this last trace to a shorter nonconstant Clifford monomial, whose trace also vanishes. These identities hold when i or j equals 9 as well, with the vanishing commutator involving $D_9=0$.

Subtracting the two identities in (12) proves the exact average

$$
\boxed{\qquad \mathbb E_v B_v^*B_v=M.\qquad}
\tag{14}
$$

Trace concavity followed by (10) now proves (3). In particular, no comparison with a scalar replacement of the fermion operator was used.

## Quantified strict deficit

Suppose additionally that $\varphi$ is twice differentiable and

$$
-\varphi''(s)\ge k_\varphi\ge0
\qquad(0\le s\le K^2),
\qquad K=\|A\|.
\tag{15}
$$

The function $\varphi(s)+k_\varphi s^2/2$ is concave on this interval. Applying (9) to that function gives the strengthened bound

$$
\operatorname{Tr}\varphi(S)+\operatorname{Tr}\varphi(Q)
-\operatorname{Tr}\varphi(S+Q)
\ge k_\varphi\operatorname{Tr}(SQ)
\tag{16}
$$

for the positive operators in (8). Their sum is $T^*T\le K^2I$, so (15) covers every spectrum used here.

Set $H=TT^*$ on $S_+\otimes\mathbb C^n$. The real-spinor skew-symmetry in (11) gives the exact compression $P_vHP_v=|v\rangle\langle v|\otimes\Lambda$, on the spinor-color space. Therefore

$$
\begin{aligned}
\mathbb E_v\operatorname{Tr}
\bigl(T^*P_vT\,T^*(I-P_v)T\bigr)
&=\frac18\operatorname{Tr}_{S_+\otimes\mathbb C^n}H^2
-\operatorname{Tr}\Lambda^2\\
&=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\end{aligned}
\tag{17}
$$

The last equality uses orthogonality of the Clifford bivectors in $S_+$; the trace of their product has no extra chirality term because its degree is at most four. Combining (14), (16), and (17) yields

$$
\boxed{\qquad
\operatorname{Tr}\varphi(M)-\tfrac12\operatorname{Tr}\varphi(A^2)
\ge k_\varphi\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\qquad}
\tag{18}
$$

For $\varphi_c(s)=\log\cosh(c\sqrt s)$, one may take

$$
k_{\varphi_c}=\frac{c^4}{6}\operatorname{sech}^4(cK).
\tag{19}
$$

To check (19), put $u=c\sqrt s$. Then
$-\varphi_c''(s)=c^4[\tanh u-u\operatorname{sech}^2u]/(4u^3)$.
The bracket equals $\int_0^u2r\operatorname{sech}^2r\tanh r\,dr$ and is at least $2u^3\operatorname{sech}^4u/3$, since $\tanh r\ge r\operatorname{sech}^2r$. The formula extends continuously to zero. The strict deficit is thus positive whenever the tuple is noncommuting and c>0.

## BFSS normalization and actual local heat

Return to the prescribed adjoint operators $D_i=\operatorname{ad}_{y_i}$ on the complexified traceless color space of dimension $d=N^2-1$. Keep the original definitions

$$
h=d^{-1},\qquad \delta=(Nd)^{-1/2},\qquad
\beta=td,\qquad c=\beta\delta,
\qquad U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2.
\tag{20}
$$

For N=2 or N=3, the real vector space of traceless Hermitian color matrices has dimension at most eight, so the spatial-rank hypothesis is automatic for every configuration. At larger rank it is an actual restriction on the tuple.

All real bosonic singular values are those of this complexification with the same multiplicities. The full fermion factor, including every zero pair, is

$$
\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}
=2^{8d}\exp\bigl[\tfrac12\operatorname{Tr}\varphi_c(A_y^2)\bigr].
\tag{21}
$$

By the adjoint Hilbert--Schmidt identity,

$$
\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2
=\frac{4N^2}{d}U(y).
\tag{22}
$$

Thus, for a configuration of spatial rank at most eight, the exact oscillator pressure satisfies

$$
\boxed{\begin{aligned}
\mathcal P_c(y)
&=\tfrac12\operatorname{Tr}\varphi_c(A_y^2)
-\operatorname{Tr}\varphi_c(L_y^*L_y)\\
&\le-\frac{2c^4N^2}{3d}\operatorname{sech}^4(c\|A_y\|)U(y)
\le0.
\end{aligned}}
\tag{23}
$$

For example, if $\tau(y)=\|\sum_i y_i^2\|^{1/2}\le M_0/\sqrt N$, the row/column Cauchy--Schwarz bound gives $\|A_y\|\le6\tau(y)$ and therefore

$$
\frac{\mathcal P_c(y)}d
\le-\frac23t^4\operatorname{sech}^4(6tM_0)U(y).
\tag{24}
$$

Here $\sqrt d/N\le1$ was used only to simplify the constant. The sign improvement is uniform in N and does not rely on a lower frequency gap.

In the actual translated Dirichlet tube of the earlier quantum interface, let $\eta$ be its Hilbert--Schmidt displacement radius, $M_{\rm tube}\eta/\sqrt N$ its displacement color cap, and $0<\epsilon<1$ the stiffness weakening. The same affine identity, Yukawa error, min--max comparison and Gaussian-weighted Mehler calculation give

$$
\boxed{\begin{aligned}
\log\operatorname{Tr}e^{-\beta\mathscr H_{\Omega}}
\le d\left(\frac{\eta^2}{t}-\log2\right)
+\mathcal P_c(y)
+td\left[12\epsilon|y|
+\frac{2M_{\rm tube}^2\eta^4}{\epsilon}
+8\sqrt2\eta\right].
\end{aligned}}
\tag{25}
$$

Equation (23) may now be inserted in (25), or the pressure may simply be bounded by zero. The former positive term $td C_*U(y)^{1/4}$ is absent on the stated class. This is a bound for the original local Hamiltonian, with its full quartic and full Clifford terms, not a replacement by the Taylor Hessian at y. The affine quadratic map $L_y$ and the full Hessian are distinct at a noncommuting center.

Taking $\varphi(s)=\sqrt s$ in (3) also proves the exact nonnegative zero-point excess

$$
\operatorname{Tr}|L_y|-\tfrac12\operatorname{Tr}|A_y|\ge0
\tag{26}
$$

on the same class. The finite-temperature result is stronger than this zero-point consequence.

## Distance to the eight-direction class

Define the real spatial Gram matrix $G_{ij}=\operatorname{Tr}(y_i y_j)$ and $\zeta^2=\lambda_{\min}(G)$. Choose a unit eigenvector n, set $z_i=n_i\sum_jn_jy_j$, and put b=y−z. Then b has spatial rank at most eight and $|z|=\zeta$.

The finite trace function $X\mapsto\operatorname{Tr}\log\cosh(cX)$ is $c$-Lipschitz in trace norm on Hermitian matrices. One can prove this by differentiating along the affine segment and using $\|\tanh(cX)\|\le1$. Applying the same argument to the self-adjoint rectangular dilation of L gives

$$
|\mathcal P_c(y)-\mathcal P_c(b)|
\le\frac c2\|A_z\|_1+c\|L_z\|_1.
\tag{27}
$$

After rotating n to the ninth direction, $A_z=\gamma_9\otimes\operatorname{ad}_Z$ and $L_z$ has eight copies of the singular spectrum of $\operatorname{ad}_Z$, with $Z=\sum_i n_i y_i$. Hence

$$
\frac12\|A_z\|_1+\|L_z\|_1
=16\|\operatorname{ad}_Z\|_1
\le16\sqrt{2Nd}\,\zeta.
\tag{28}
$$

Combining (23), (27), and $c=\beta\delta$ gives the full-nine-direction estimate

$$
\mathcal P_c(y)\le\mathcal P_c(b)+16\sqrt2\,\beta\zeta
\le16\sqrt2\,\beta\zeta.
\tag{29}
$$

This is a genuine additional comparison controlled by the smallest spatial Gram eigenvalue. It does not show that this eigenvalue is small on an actual low-energy packet. The original curvature bound remains available independently, so the better of the two error bounds can be used at a given center.

## General nine-direction comparison at bounded frequency-time

A different argument applies without a spatial null direction. Keep arbitrary self-adjoint $D_1,\ldots,D_9$, let $D w=(D_iw)_i$, and define

$$
H=M+DD^*=I_9\otimes\Lambda+C_B,
\qquad (C_B)_{ij}=[D_i,D_j],
\qquad C_A=A^2-I_{16}\otimes\Lambda.
\tag{30}
$$

Both H and $A^2$ are positive. With $\mathcal C=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2$, Clifford orthogonality and the off-diagonal block structure give

$$
\|C_A\|_{\rm HS}^2=16\mathcal C,
\qquad \|C_B\|_{\rm HS}^2=2\mathcal C,
\tag{31}
$$

$$
\operatorname{Tr}\bigl[\varphi'(I_{16}\otimes\Lambda)C_A\bigr]
=\operatorname{Tr}\bigl[\varphi'(I_9\otimes\Lambda)C_B\bigr]=0.
\tag{32}
$$

The first equality in (32) is a spinor partial trace; the second follows because every diagonal block of $C_B$ is zero.

Let K satisfy $A^2,H,I\otimes\Lambda\le K^2I$. A valid choice is

$$
K=3\|\Lambda\|^{1/2};
\qquad K=6\tau(y)\text{ is valid in the BFSS adjoint case.}
\tag{33}
$$

Indeed $\|A\|\le3\|\Lambda\|^{1/2}$ by the row/column operator bound, $M\le2\|\Lambda\|I$ directly from (1), and $DD^*\le\|\Lambda\|I$. In the adjoint case $\Lambda\le4\tau(y)^2I$, by applying $\|[y_i,w]\|_{\rm HS}^2\le2\|y_iw\|_{\rm HS}^2+2\|wy_i\|_{\rm HS}^2$ and summing.

For any twice differentiable trace function with $0\le\kappa\le-\varphi''\le\ell$ on $[0,K^2]$, the finite-dimensional trace Taylor formula yields

$$
\begin{aligned}
\tfrac12\operatorname{Tr}\varphi(A^2)
&\le8\operatorname{Tr}\varphi(\Lambda)-4\kappa\mathcal C,\\
\operatorname{Tr}\varphi(H)
&\ge9\operatorname{Tr}\varphi(\Lambda)-\ell\mathcal C.
\end{aligned}
\tag{34}
$$

For completeness, the Hessian of $X\mapsto\operatorname{Tr}\varphi(X)$ in the self-adjoint direction E, in an eigenbasis of X, is
$\sum_{ij}(\varphi'(\lambda_i)-\varphi'(\lambda_j))/(\lambda_i-\lambda_j)\,|E_{ij}|^2$, with the continuous value at coincident eigenvalues. The scalar derivative bounds place it between $-\ell\operatorname{Tr}E^2$ and $-\kappa\operatorname{Tr}E^2$. Integrating along the positive affine segments proves (34), using (31)–(32). Thus no operator Jensen inequality of an inapplicable kind is being invoked.

Because $D^*D=\Lambda$, the nonzero spectrum of $DD^*$ is that of $\Lambda$. Applying (9) to $H=M+DD^*$, then (34), gives

$$
\boxed{\qquad
\operatorname{Tr}\varphi(M)-\tfrac12\operatorname{Tr}\varphi(A^2)
\ge(4\kappa-\ell)\mathcal C.
\qquad}
\tag{35}
$$

For $\varphi=\varphi_c$, the proof of (19) and its elementary upper counterpart give

$$
\kappa=\frac{c^4}{6}\operatorname{sech}^4(cK),
\qquad \ell=\frac{c^4}{6}.
\tag{36}
$$

The upper bound follows by replacing the integrand $2r\operatorname{sech}^2r\tanh r$ by $2r^2$. Therefore every nine-direction tuple obeys

$$
\boxed{\qquad
\mathcal P_c(y)
\le-\frac{c^4}{6}
\bigl[4\operatorname{sech}^4(cK)-1\bigr]\mathcal C.
\qquad}
\tag{37}
$$

In particular,

$$
cK\le\operatorname{arcosh}\sqrt2
\quad\Longrightarrow\quad \mathcal P_c(y)\le0.
\tag{38}
$$

This conclusion includes every small and zero mode. Under the BFSS color cap $\tau(y)\le M_0/\sqrt N$, a sufficient condition and a quantitative version are

$$
6tM_0\le\operatorname{arcosh}\sqrt2,
\qquad
\frac{\mathcal P_c(y)}d
\le-\frac23t^4
\bigl[4\operatorname{sech}^4(6tM_0)-1\bigr]U(y).
\tag{39}
$$

Consequently (25) has no positive curvature loss for these arbitrary nine-direction centers as well. The time condition is part of this theorem; it cannot be dropped when increasing the heat time.

An exact improvement of the explicit frequency interval is available without changing the argument. The positive function

$$
f(z)=\frac{\tanh z-z\operatorname{sech}^2z}{z^3}
=2\int_0^1v^2\operatorname{sech}^2(zv)
\frac{\tanh(zv)}{zv}\,dv
\tag{40}
$$

is decreasing for $z\ge0$, with $f(0)=2/3$. Thus one may instead take $\kappa=c^4f(cK)/4$, and (35) is favorable whenever $f(cK)\ge1/6$. Formula (38) is a simpler closed sufficient condition. Neither statement is an assertion of all-time majorization in nine directions.

## Commuting spatial direction at every time

There is also an all-time extension beyond a spatial null direction. Suppose some real unit vector n satisfies $[D_n,D_i]=0$ for every i, where $D_n=\sum_i n_iD_i$. Then

$$
\boxed{\qquad
\log\det(I+uM)\ge\tfrac12\log\det(I+uA^2)
\quad(u\ge0),\qquad
\mathcal P_c\le0\quad(c\ge0).
\qquad}
\tag{41}
$$

This statement does not claim the full concave-function comparison or majorization in the presence of a nonzero ninth direction.

Rotate n to the ninth coordinate and decompose the color space into the eigenspaces of $D_9$. Every $D_i$ preserves them. On one such eigenspace of dimension n, write $D_9=mI$. Logarithmic determinants add over these spaces, so it suffices to prove the assertion there. The same real-spinor construction (6) gives the exact average (14) also when $D_9\ne0$: the four-gamma trace and its vanishing five-gamma correction are unchanged. In the chirality splitting,

$$
A=\begin{pmatrix}mI&T\\T^*&-mI\end{pmatrix},
\qquad
B_v=\begin{pmatrix}0&(I-P)T\\T^*P&-mI\end{pmatrix},
\tag{42}
$$

where $P=P_v|_{S_+\otimes\mathbb C^n}$. The domain of $B_v$ is $P(S_+\otimes\mathbb C^n)\oplus(S_-\otimes\mathbb C^n)$, and its range is in $(I-P)(S_+\otimes\mathbb C^n)\oplus(S_-\otimes\mathbb C^n)$.

Choose the polar decomposition $T=US$ with $S\ge0$ and U unitary between the two 8n-dimensional spaces. If T is singular, its polar partial isometry extends to a unitary because the kernel and cokernel dimensions agree. Change coordinates on the positive chirality space by $U^*$ and replace P by $U^*PU$. This introduces no inverse of T. With the two square spaces identified as V, the problem becomes

$$
\widetilde A=\begin{pmatrix}mI&S\\S&-mI\end{pmatrix},
\qquad B=\begin{pmatrix}0&(I-P)S\\SP&-mI\end{pmatrix},
\qquad
\widetilde A^2=(S^2+m^2I)\oplus(S^2+m^2I).
\tag{43}
$$

For $u>0$, define the positive operators

$$
\begin{aligned}
a&=1+um^2,& R&=aI+uS^2&&\text{on }V,\\
F&=PR^{-1}P,& R_P&=PRP&&\text{on }PV,\\
K_P&=PSR^{-1}SP,& X&=I+uPS^2P&&\text{on }PV,\\
Z&=R-uSPS=aI+uS(I-P)S&&&\text{on }V.
\end{aligned}
\tag{44}
$$

Every compression in (44) is restricted to its indicated space. Since S commutes with R, $I-uK_P=aF>0$. The determinant lemma and the Woodbury inverse give

$$
\begin{gathered}
\det Z=\det R\,\det_{PV}(I-uK_P),\\
Z^{-1}=R^{-1}+uR^{-1}SP(I-uK_P)^{-1}PSR^{-1},\\
PSZ^{-1}SP=K_P(I-uK_P)^{-1}.
\end{gathered}
\tag{45}
$$

Taking the Schur complement of the lower block of
$ I+uB^*B=\left(\begin{smallmatrix}X&-umPS\\-umSP&Z\end{smallmatrix}\right)$
and multiplying the compressed Schur factor on the left by $I-uK_P$ inside its determinant gives

$$
\begin{aligned}
\det(I+uB^*B)
&=\det R\,
\det_{PV}\bigl[(I-uK_P)X-u^2m^2K_P\bigr]\\
&=\det R\,
\det_{PV}\bigl[aFR_P-(a-1)I\bigr].
\end{aligned}
\tag{46}
$$

The order of $FR_P$ is retained. The last equality uses $R_P=X+(a-1)I$ and $u^2m^2K_P=(a-1)(I-aF)$. Compression of the inverse gives $F\ge R_P^{-1}$, directly by the positive Schur complement of R. Therefore the second matrix inside the determinant in (46) is similar to

$$
aR_P^{1/2}FR_P^{1/2}-(a-1)I\ge I.
\tag{47}
$$

Its determinant is real and at least one. Consequently
$\det(I+uB_v^*B_v)\ge\det R=\det(I+uA^2)^{1/2}$.
Trace-log concavity and the exact average (14) prove the determinant inequality (41). The case $u=0$ is equality, and all singular T and zero eigenvalues have been retained.

The hyperbolic-cosine consequence uses the convergent positive product

$$
\cosh x=\prod_{j=0}^{\infty}
\left(1+\frac{4x^2}{\pi^2(2j+1)^2}\right),
\qquad
u_j=\frac{4c^2}{\pi^2(2j+1)^2}.
\tag{48}
$$

This standard product is [NIST DLMF equation 4.36.2](https://dlmf.nist.gov/4.36.E2), read in its full section for this use. In finite dimension $\operatorname{Tr}\log\cosh(c\sqrt M)=\sum_j\log\det(I+u_jM)$; the nonnegative series converges because $\sum_j u_j<\infty$. Applying (41) term by term proves $\mathcal P_c\le0$ for all c. Positive integral combinations also give the zero-point comparison: integration by parts shows $\int_0^\infty\log(1+ux)u^{-3/2}du=2\pi\sqrt x$, including x=0 by continuity.

For the full BFSS adjoint representation, the condition has an exact matrix interpretation:

$$
[D_n,D_i]=0\ \text{for every }i
\quad\Longleftrightarrow\quad
[y_n,y_i]=0\ \text{for every }i,
\qquad y_n=\sum_j n_jy_j.
\tag{49}
$$

Indeed $[D_n,D_i]=\operatorname{ad}_{[y_n,y_i]}$; a matrix commuting with every traceless matrix is scalar, and $[y_n,y_i]$ is traceless. The remaining eight directions can be arbitrarily noncommuting. This includes a commuting block-center direction, but no such direction is asserted to exist at a general configuration. As an abstract corollary, every self-adjoint tuple on a color Hilbert space of dimension at most three satisfies (41), since its nine traceless parts have a real linear dependence. This auxiliary Hilbert-space dimension is distinct from the original BFSS matrix rank.

## A failed intermediary

The simpler proposed inequality $\operatorname{Tr}\varphi_c(M)\ge8\operatorname{Tr}\varphi_c(\Lambda)$ is false for general self-adjoint tuples. The reused helper supplied the following exact counterexample, which prevents that shortcut from replacing the proofs above:

$$
D_1=\begin{pmatrix}-2&2&0\\2&-2&-4\\0&-4&2\end{pmatrix},\quad
D_2=\begin{pmatrix}0&-3&1\\-3&4&-4\\1&-4&4\end{pmatrix},\quad
D_3=\begin{pmatrix}2&0&-2\\0&4&3\\-2&3&-4\end{pmatrix},
\qquad D_4=\cdots=D_9=0.
\tag{50}
$$

Let $M_{\rm act}$ denote its active three-by-three block matrix, whose blocks have size three. Exact integer multiplication gives

$$
M=M_{\rm act}\oplus\Lambda^{\oplus6},\qquad
\begin{array}{c|rrr}
k&1&2&3\\\hline
\operatorname{Tr}\Lambda^k&198&20038&2365500\\
\operatorname{Tr}M_{\rm act}^k&396&40076&4707864
\end{array}.
\tag{51}
$$

The analytic expansion of log cosh therefore yields

$$
\operatorname{Tr}\varphi_c(M)-8\operatorname{Tr}\varphi_c(\Lambda)
=-\frac{23136}{45}c^6+O(c^8)<0
\tag{52}
$$

for all sufficiently small positive c. This is not a counterexample to the full comparison (3), which applies to this tuple. These particular matrices have not been identified as an adjoint tuple; failure of the intermediary specifically for adjoint tuples is not claimed.

## Remaining interface and provenance

The complete majorization proof uses a spatial null direction. A general all-time nine-direction analogue is presently a conjecture; (37)–(40) prove only the stated bounded-frequency-time comparison. Exploratory finite-matrix calculations motivated it but are not used as premises of any statement above. The triality proof and the trace-curvature inequalities are internal derivations. A reused helper derived the commuting-direction determinant identity and the exact intermediary counterexample. Exploratory computations through uv and NumPy motivated the spectral comparison; the retained claims have the displayed analytic proofs and do not use numerical eigenvalue signs. The only new external mathematical input is the standard hyperbolic-cosine product (48) from the linked NIST DLMF equation. Initial exploratory searches of primary matrix-quantum-mechanics and Nicolai-map abstracts supplied no premise of these results.

The result removes a local quantum loss on a broad noncommuting class. It does not manufacture a physical observation of that class, establish a global source-weighted heat bound, or turn the translated tube into an invariant domain. The original equivariant assembly and mass-scale localization budgets remain explicit obligations. Consequently this comparison alone does not determine the increasing-rank exact positive point spectrum.

## Seventy-first-batch continuation

The seventy-first batch proves a quantitative full-nine pressure theorem near any commuting tuple, with an actual adjoint normal-slice application at each prescribed time. Its radius depends on gap and time. A separate exact general self-adjoint example refutes a stronger pointwise-spinor concave-function extension, without refuting the original pressure comparison. See [local pressure](core-nine-direction-local-pressure.md) and [the compression obstruction](core-nine-direction-compression-obstruction.md).

## Seventy-second-batch continuation

The [quadratic stability estimate](core-quadratic-pressure-stability.md) improves the omitted-spatial-direction error from linear to quadratic, retains the triality deficit and supplies a color-pinching bound. The separate [SU(5) obstruction](core-skew-pressure-comparison.md) rules out full pointwise concave majorization even for actual adjoints. It does not contradict the successful comparisons above or the still-open averaged pressure target.

## Seventy-fourth-batch continuation

The [uniform-time stability derivation](core-uniform-time-pressure-stability.md) strengthens (18) to $4k_\varphi\mathcal C$ by applying the complete concave comparison to $\varphi+k_\varphi s^2/2$ and retaining the exact second-moment difference. The earlier bound remains valid. Exact log-cosh curvature then gives neighborhoods whose radius is independent of time, without a color gap. The [orthogonal-coset theorem](core-orthogonal-coset-pressure.md) supplies a different full-nine majorization class at unbounded rank; unrestricted tuples remain outside the proved scope.
