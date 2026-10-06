# Joint Yukawa separation check

The complete [transport task](joint-pin-corner-transport-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The frozen [joint comparison](../work/joint-pinned-rank-comparison.md), the prescribed conventions in [interacting rank control](../work/interacting-rank-control.md), and the complete [quadratic Clifford current proof](pinned-yukawa-current18.md) supply the starting point. This note changes only its own message.

The undilated corner coefficient is \(a=\alpha x\). A deletion-sensitive Clifford estimate bounds the actual joint-branch Yukawa separation cost by \(O_k(N)\). More sharply, the joint channel changes this cost by only \(O_k(1)\). Its scalar Clifford part already costs \(O(1)\), leaving an explicit grade-four expectation in the original Gibbs state as the missing moment. No lower bound showing that the linear allowance is necessary is proved.

## Corner coefficient and square

Write \(d=N^2-1\), \(d_n=n^2-1\), \(b=d-d_n=N^2-n^2\), \(k=N-n\), \(x=n/N\), and \(\alpha=d_n/d\), with \(N>n\ge2\). Use the trace-orthonormal generators \(t^a\), with \([t^a,t^b]=if^{abc}t^c\) and \(f^{acd}f^{bcd}=2N\delta_{ab}\). The prescribed Yukawa operator is
\[
F=\frac i2\sum_{I,a,b,c,\eta,\zeta}
x_I^af^{abc}\Gamma^I_{\eta\zeta}\psi_\eta^b\psi_\zeta^c.
\tag{1}
\]
Let \(P_A\) be the orthogonal color projection onto the complete embedded \(\mathfrak{su}(n)\). The undilated \(F_A\) is (1) with every color leg projected by \(P_A\), without an additional factor of \(n/N\). The projected alternating tensor \(f_A=P_A^{\otimes3}f\) has squared norm \(2nd_n\), while \(\|f\|^2=2Nd\). Its simultaneous adjoint twirl is an invariant alternating three-tensor, hence a multiple of \(f\). Orthogonal projection gives \(\langle f_A,f\rangle=\|f_A\|^2\), so
\[
\boxed{
\mathbb E_UF_{A,U}=aF,\qquad
a=\frac{nd_n}{Nd}=\alpha x\in(0,1).
}
\tag{2}
\]
This is the coefficient for the undilated operator. Natural corner dilation multiplies it by \(x^{-1/2}\), yielding \(a/\sqrt x=\alpha\sqrt x\), in agreement with the separate Haar energy identity. It is unrelated to a coefficient for selecting only deleted cross terms.

For a raw Yukawa center \(t\in\mathbb R\), put \(F_R=F-F_A\). Expanding both anticommutators, with no commutativity assumption, gives
\[
\begin{aligned}
\frac{(F_A-at)^2}{a}
+\frac{(F_R-(1-a)t)^2}{1-a}
&=(F-t)^2+\frac{(F_A-aF)^2}{a(1-a)},\\
\mathcal V(X)&:=\mathbb E_U(F_{A,U}-aF)^2
=\mathbb E_UF_{A,U}^2-a^2F^2\\
&=\mathbb E_UF_{R,U}^2-(1-a)^2F^2\ge0.
\end{aligned}
\tag{3}
\]
For the joint bin \(\xi=(j,r)\), the raw center is \(t=Nr=N^2c_r\). The pin coefficient multiplying (3) is \(\kappa_F/N^2\). The operator \(F_R\) includes mixed corner–boundary terms. It is not an operator on the boundary factor alone.

## Deleted one-particle rank

Set \(D_X{}_{bc}=x^af^{abc}\), and on the real \(16d\)-dimensional one-particle space write
\[
M(X)=\sum_I\Gamma^I\otimes D_{X_I},\qquad
\mathcal L(B)=\frac i2\psi^{\mathsf T}B\psi,\qquad
F=\mathcal L(M),\qquad
\widehat P_A=I_{16}\otimes P_A.
\tag{4}
\]
All matrices entering \(\mathcal L\) are real and skew. Closure of the corner Lie algebra gives \(P_AD_XP_A=P_AD_{P_AX}P_A\): pairing \(X_B\) with a bracket of two corner generators gives zero. Consequently
\[
M_A=\widehat P_AM\widehat P_A,\qquad
M_R=M-M_A,\qquad
\operatorname{rank}M_A\le16d_n,\qquad
\operatorname{rank}M_R\le32b.
\tag{5}
\]
For the last inequality, relative to \(\operatorname{Ran}\widehat P_A\oplus\operatorname{Ker}\widehat P_A\), the matrix \(M_R\) has a zero corner–corner block. Its image has a corner component of dimension at most \(16b\) and a boundary component of dimension at most \(16b\). The estimate is valid even if \(32b\) exceeds the full one-particle dimension.

The Clifford trace normalization and the gamma trace give
\[
\begin{aligned}
\|M(X)\|_{\rm HS}^2&=32NR^2,\qquad
\|M_A(X)\|_{\rm HS}^2=32nR_A^2,\\
\mathbb E_U\|M_{A,U}\|_{\rm HS}^2&=32NaR^2,\\
\mathbb E_U\|M_{R,U}\|_{\rm HS}^2
&=32N(1-a)R^2,\\
\mathbb E_U\|M_{A,U}-aM\|_{\rm HS}^2
&=32Na(1-a)R^2.
\end{aligned}
\tag{6}
\]
Here \(\mathbb E_UR_A^2=\alpha R^2\). Compression is an orthogonal projection for the Hilbert–Schmidt inner product, so \(\langle M_A,M\rangle=\|M_A\|_{\rm HS}^2\); this proves both residual identities. These are pointwise statements at a fixed bosonic configuration, with all fermionic modes retained.

For any real skew \(B\), put its nonzero blocks in the form \(\left(\begin{smallmatrix}0&s_j\\-s_j&0\end{smallmatrix}\right)\). The corresponding commuting Clifford summands have eigenvalues \(\pm s_j/2\). Thus
\[
\|\mathcal L(B)\|
=\frac12\sum_j|s_j|,
\qquad
\mathcal L(B)^2
\le\frac{\operatorname{rank}B}{16}\|B\|_{\rm HS}^2 I.
\tag{7}
\]
The factor \(1/16\) follows from \(\operatorname{rank}B=2\#\{j\}\), \(\|B\|_{\rm HS}^2=2\sum_js_j^2\), and Cauchy–Schwarz. Combining (3), (5), and (6) proves the two operator bounds
\[
\boxed{
\begin{aligned}
\mathcal V&\le32Na d_nR^2I-a^2F^2,\\
\mathcal V&\le64Nb(1-a)R^2I-(1-a)^2F^2,\\
0\le\mathcal V
&\le32N\min\{a d_n,\,2b(1-a)\}R^2I.
\end{aligned}}
\tag{8}
\]
The last line drops each favorable square before taking the minimum of two scalar multiples of \(R^2I\). It does not infer an operator minimum before dropping the squares.

## Actual joint mean

Let \(p_\xi,\sigma_\xi\) be the complete actual joint ensemble from the frozen theorem, and let \(\bar\rho=\sum_\xi p_\xi\sigma_\xi\). Each branch has full physical support. Its fixed-corner squared deviation has the same expectation as its gauge twirl. The actual added Yukawa cost is therefore
\[
\begin{aligned}
\mathcal B_F^{\rm joint}
&:=\frac{\kappa_F}{N^2a(1-a)}
\sum_\xi p_\xi\langle(F_A-aF)^2\rangle_{\sigma_\xi}
=\frac{\kappa_F\langle\mathcal V\rangle_{\bar\rho}}
{N^2a(1-a)},\\
0\le\mathcal B_F^{\rm joint}
&\le\frac{32\kappa_F\langle R^2\rangle_\rho}{N}
\min\left\{\frac{d_n}{1-a},\frac{2b}{a}\right\}
\le\frac{64\kappa_F b}{Na}\langle R^2\rangle_\rho.
\end{aligned}
\tag{9}
\]
The final bound uses only the scalar radius domination and the joint channel's preservation of \(R^2\). In particular it does not assert preservation of \(\mathcal V\). For fixed deletion \(k\), one has \(b=k(N+n)\), \(a\to1\), and \(\langle R^2\rangle=O_{m,I}(N)\), giving \(\mathcal B_F^{\rm joint}=O_{m,I,\kappa_F,k}(N)\). Dividing this allowance by \(d_n\) gives only \(O_k(1/N)\), which is not summable. The original-state divergence estimate alone supplies no smaller expectation of this unbounded observable.

The two favorable \(F^2\) terms in (8) may instead be retained in expectations: the joint channel preserves the complete spectral moment \(\langle F^2\rangle\). Their signs are valid, but no estimate establishing a sublinear remainder after this subtraction has been proved.

## Finite-width comparison

The actual channel nevertheless has a stronger continuity property for this cost. At fixed \(X\), conjugation by \(e^{-itF}\) sends a quadratic Clifford lift to
\[
e^{-itF}\mathcal L(B)e^{itF}
=\mathcal L(e^{tM}Be^{-tM}),\qquad
\|M(X)\|\le3\sqrt2R.
\tag{10}
\]
A quadratic lift has frequencies at most \(2\|M\|\). Its square, and hence \(\mathcal V\), has frequencies at most \(4\|M\|\le12\sqrt2R\). The Haar integral introduces no new frequencies, since the conjugating matrix \(M(X)\) is fixed. Define
\[
B_*(X)=64Nb(1-a)R^2.
\tag{11}
\]
Every unitary conjugate of \(\mathcal V\) has norm at most \(B_*\), by (8). Apply the proved dimension-independent finite-frequency Bernstein inequality twice. This gives
\[
\|[F,[F,\mathcal V]]\|
\le(4\|M\|)^2B_*
\le288R^2B_*.
\tag{12}
\]
All operators in this fixed-configuration calculation act on the finite fermion space. Thus there is no unbounded-generator domain issue in (10)–(12).

The forgotten Yukawa dual channel on multiplication operators is \(\Phi_\tau=e^{-\tau\operatorname{ad}_F^2}\), with \(\tau=1/(8N^2)\). Its random-unitary representation is an operator-norm contraction at fixed \(X\). Integration of its generator gives
\[
\begin{aligned}
\|\Phi_\tau(\mathcal V)-\mathcal V\|
&\le\tau\|[F,[F,\mathcal V]]\|
\le\frac{36R^2B_*}{N^2}\\
&=\frac{2304b(1-a)}N R^4.
\end{aligned}
\tag{13}
\]
The scalar Gram channel fixes every matrix-valued multiplication observable, including both \(\mathcal V\) and \(\Phi_\tau(\mathcal V)\). Averaging all actual bins therefore yields the exact expectation \(\langle\mathcal V\rangle_{\bar\rho}=\langle\Phi_\tau(\mathcal V)\rangle_\rho\). With
\(\mathcal B_F^0=\kappa_F\langle\mathcal V\rangle_\rho/[N^2a(1-a)]\), equation (13) proves
\[
\boxed{
|\mathcal B_F^{\rm joint}-\mathcal B_F^0|
\le\frac{2304\kappa_F b}{N^3a}\langle R^4\rangle_\rho
=O_{m,I,\kappa_F,k}(1)
\quad(k\text{ fixed}).
}
\tag{14}
\]
The established fourth-radius moment justifies the integrable operator bound before subtraction. More generally (14) holds for any full physical input with finite fourth-radius moment, using its actual radius moments. The \(O_k(1)\) conclusion uses the stated Gibbs moment scaling. This is a finite-width comparison, not an exact preservation law.

## Exact four-fermion requirement

Let \(\operatorname{tr}_F\) be normalized trace on the entire \(2^{8d}\)-dimensional fermion factor. A quadratic Clifford square has only scalar and grade-four parts, and
\[
\operatorname{tr}_F\mathcal L(B)^2=\frac18\|B\|_{\rm HS}^2.
\tag{15}
\]
Combining (6) and (15) gives the exact decomposition
\[
\boxed{
\mathcal V=4Na(1-a)R^2I+\mathcal C_4,
\qquad
\mathcal B_F^0
=\frac{4\kappa_F}{N}\langle R^2\rangle_\rho
+\frac{\kappa_F}{N^2a(1-a)}\langle\mathcal C_4\rangle_\rho.
}
\tag{16}
\]
For an explicit convention, let \(B_U=M_{A,U}-aM\), and order the real Majorana indices. Then
\[
\mathcal C_4
=-2\sum_{i<j<l<s}\mathbb E_U
\left[(B_U)_{ij}(B_U)_{ls}-(B_U)_{il}(B_U)_{js}
+(B_U)_{is}(B_U)_{jl}\right]\psi_i\psi_j\psi_l\psi_s.
\tag{17}
\]
It is a pure Clifford-grade-four operator, not automatically a connected thermal cumulant. Its expectation is finite by (8), (16), and the radius moment. It need not be nonnegative separately; positivity applies to their sum \(\mathcal V\).

For fixed \(k\), \(N^2a(1-a)\sim3kN\). The scalar term in (16) is already \(O(1)\), and (14) adds only \(O_k(1)\). Therefore a distinct sufficient actual-Gibbs premise is
\[
\langle\mathcal C_4\rangle_\rho
\le C_{m,I,k,\delta}N^{2-\delta}
\quad\text{for some fixed }\delta>0,
\qquad
\Longrightarrow\qquad
\mathcal B_F^{\rm joint}=O_{m,I,\kappa_F,k,\delta}(1+N^{1-\delta}).
\tag{18}
\]
Its normalized upper allowance is summable. Mere \(\langle\mathcal C_4\rangle=o(N^2)\) would only give \(o(N)\) cost, which by itself does not imply summability. Neither premise in this paragraph follows from the bounds proved here. The current Casimir estimate, physical support, and quadratic conjugation yield the stated upper bound and channel comparison; no matching \(O(N)\) lower example or obstruction for the actual Gibbs state is claimed.

## Physical form and scope

Let \(\Pi\) denote the full physical projector. On a common finite core, physical matrix elements may be twirled, so \(\Pi F_A\Pi=aF\Pi\). Nevertheless
\[
\Pi(F_A-aF)^2\Pi
=\Pi F_A(1-\Pi)F_A\Pi.
\tag{19}
\]
This nonnegative form measures excursions out of the singlet space. Squaring the compressed linear pieces would incorrectly remove it. The identities extend to the relevant positive forms by the radius bounds above.

At fixed ranks the physical Yukawa separation addition is bounded by a finite constant times \(R^2\), by (8), (9), and twirling. Since \(H\ge Nm^2R^2/2\) on the physical space, it is a nonnegative \(H\)-form-bounded addition. Its addition to the positive joint Gram–Yukawa pin leaves the common domain \(\mathcal Q(H)\cap\mathcal Q(R^4)\) unchanged. This verifies finite actual mean cost and permits a closed physical separated reference. It does not turn \(F_R\) into a tensor boundary operator or identify a true reference marginal with a canonical corner Gibbs state.

The scalar Gram separation cost also remains in any joint transport. Its frozen estimate in [physical separated pin](../work/physical-separated-pin.md) retains a separate actual single-trace fourth-moment requirement; its currently justified allowance is still \(O_k(N)\). All those scalar multiplication moments are preserved by the joint channel. Neither this note's Yukawa comparison nor a small source-step divergence removes that scalar cost, the source's first-order heat term, or the remaining charged heat and boundary modular comparison.

## Independent check

The coefficient, deleted one-particle rank, Clifford norm, exact scalar part, and finite-width constants \(288,36,2304\) were independently derived by two checkers. The complete nineteen-equation message and all domain, countable-mean, and scope arguments then passed three complete independent reads. The author's full readback also passed.

The complete [corner Yukawa twirl](joint-yukawa-twirl18.md) was independently read here: all twenty-five equations pass, including its explicit sixth-projector contraction and refined remainder rank. Its author completed the reciprocal full check of this message. Forty numerical eight-Majorana Clifford checks verified the scalar and grade-four decomposition and the norm bound; the largest decomposition residual was below \(4.43\times10^{-14}\). Final scoped checks passed for all equation tags, mathematical delimiters, environments, local links, control characters, whitespace, and the file diff. This message is complete. No frozen source, status, journal, or commit was changed.
