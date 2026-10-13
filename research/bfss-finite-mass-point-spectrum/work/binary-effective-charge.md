# Effective selected charge on a singleton background

The thirty-eighth-batch [complete physical square column](binary-square-column.md) retains its reconstructed second-order metric and mixed Yukawa terms. It gives a subtarget leading metric form contraction and one axial Wick symbol, while leaving the complete moving Schur contraction open. These developments do not change the compression theorem below or substitute a first-derivative premise for the square-column domain.

The thirty-seventh-batch [finite Schur algebra](binary-schur-algebra.md) regroups the remaining responses through the complete physical square column $Q\mathcal Q^2P$, with a subtarget finite remainder and the original cutoff/inverse order retained. The actual compression estimate below is used unchanged. Two explicit parity-dependent square-column norms, or a weaker row-contracted estimate, remain sufficient but unproved targets.

## Result

The actual moving compression is closer to the complete slow charge than the extensive vacuum bounds suggest. For the singleton split, a suitable equivariant phase of the selected fast vacuum gives

$$
\boxed{
J^*P\mathcal QPJ=s+V_{\mathrm{comp}},\qquad
\|V_{\mathrm{comp}}(c,U)\|
\le \frac{C\|U\|_{\mathrm{HS}}^2}{d^3}.
}
\tag{1}
$$

Here $J u=\Omega(c,U)u$, $U=(U_1,\ldots,U_9)$ is the traceless child background, $\|U\|_{\mathrm{HS}}^2=\sum_i\operatorname{Tr}U_i^2$, and $c$ denotes the relative center. The background lies in the fixed sufficiently small operator tube of [the moving inverse](binary-joint-background.md). The complete canonical selected slow charge $s$ includes the child curvature, all child Clifford variables, and the relative-center derivative. Equation (1) is a multiplication-operator bound on the entire slow Clifford module. It does not require a child charge equation. The constant is independent of $N$.

On the natural child ball $\|U\|_{\mathrm{HS}}\le Ld$, with fixed $L$, and at $d\asymp N^{5/6}$, the correction in (1) is $O(d^{-1})=O(N^{-5/6})$. Thus the moving compression itself is below the target charge error. The proof uses the actual Gaussian and fermionic covariance, exact orbit-density cancellation, and a radial phase whose Berry curvature has no constant term at scalar children. It is a convergent local matrix-function argument, not a replacement of the children by commuting matrices.

There is also a quantitative reduction of the retained expression from [the preceding batch](binary-retained-charge.md). For compact physical data satisfying the actual natural kinetic bound stated below, the odd source obeys $\|C_1Ju\|=O(N^{-1/12})$. Consequently the first same-parity odd–odd response and every second response containing an odd remainder are $O(N^{-7/12})$. The complete retained charge is reduced, with this error, to

$$
\begin{aligned}
S_2Ju={}&A Ju-G_0\chi_1J_+C_0Ju
 -G_0\chi_1J_-C_1Ju-G_1\chi_1J_-C_0Ju\\
&+G_0\chi_2
 \bigl(J_+V_0\chi_1J_++J_-V_0\chi_1J_-\bigr)C_0Ju
 +O_{L^2}(N^{-7/12}),
\end{aligned}
\tag{2}
$$

where every inverse and cutoff remains in its actual order. The notation is defined below. The first even–even response has an exact factor through the retained slow charge, together with explicit source and moving-coefficient defects. Its right-charge factor is harmless on slow low-energy data; the defects have not been canceled with the two mixed responses and the second even response in (2). In particular, this note does not prove $\|S_2Ju\|=O(N^{-1/2})$.

This is new thirty-sixth-batch work, pending independent review. [ENTRY.md](../ENTRY.md) was reread in full. The single complementary helper derived the inverse right-factor identity and its weighted bounds. The actual compression coefficient, its singleton trace estimate and phase choice, and the parity cost reduction are developed here. Only this research unit and temporary storage were used. The preceding normal-elimination construction is used as input; it is not repeated.

## Actual compression coefficient

Write $M=N-1$. Use a real trace-orthonormal fast color basis $(n_A)$, and let $q$ range over the trace-orthonormal child colors together with the normalized relative-center color. Put

$$
K_q=\operatorname{ad}(q)|_{\mathfrak n},\qquad
K_e=\operatorname{ad}(b_e)|_{\mathfrak n},\qquad
M_q=K_qK_e^{-1},\qquad A_i=\Gamma^iv,\quad B_{ij}=-\Gamma^{ij}v.
\tag{3}
$$

The bracket and signs are those of the accepted [exact slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). In particular $w_A=-K_e^{-1}n_A$ and $[w_A,q]=M_qn_A$.

Let the normalized selected fast vacuum be

$$
\Omega(b,z)=c(b)e^{-z^{\mathsf T}(R+iI)z/2}\,\omega_F(b),
\qquad
\langle\omega_F,\theta_{f,\nu}^{A}\theta_{f,\mu}^{B}\omega_F\rangle
=\tfrac12\delta_{AB}\delta_{\nu\mu}
 +\tfrac i2(\mathsf J_f)_{A\nu,B\mu}.
\tag{4}
$$

Thus $R$ is real symmetric positive, $I$ is real symmetric, and $\mathsf J_f$ is a real orthogonal complex structure. Set

$$
(Z_{rs})_{AB}=\langle\Omega,z_r^Az_s^B\Omega\rangle,
\qquad \alpha_h=-i\langle\Omega,\partial_h\Omega\rangle.
\tag{5}
$$

There are exactly three additional coefficients in the compression:

$$
\boxed{
\begin{aligned}
V_{\mathrm{comp}}&=\beta+V_2+V_{\mathrm{orb}},
&\beta&=\sum_h a_h^s\alpha_h,\\
V_2&=\sum_{r<s,q}\theta_s^q(B_{rs})
             \operatorname{Tr}_{\mathbb R}(K_qZ_{rs}),\\
V_{\mathrm{orb}}
&=\frac12\sum_{q,A,B,\mu,\nu}
 \theta_{s,\mu}^q(A_e)_\nu
 (\mathsf J_f)_{A\nu,B\mu}(M_q)_{BA}.
\end{aligned}}
\tag{6}
$$

The reconstructed term $R_\partial$ has zero compression: it has one fast odd Clifford variable, while $\Omega$ and all its slow derivatives are fast-even. This remains true when its derivative acts on the vacuum section.

The real scalar part of the orbit contraction cancels the density for every background in the tube, not only at its scalar axis. Indeed the binary bracket has only slow–fast blocks in $\operatorname{ad}(w_A)$. Ordering the fast variables before the slow variable gives the orbit term

$$
-i\sum_{q,A,B,\mu,\nu}
 \theta_{f,\nu}^{A}(A_e)_\nu\theta_{f,\mu}^{B}
 (M_q)_{BA}\theta_{s,\mu}^q.
\tag{7}
$$

Its scalar contraction is $-\frac i2\operatorname{Tr}(K_qK_e^{-1})\theta_s^q(A_e)$. The exact density $j=|\det K_e|$ contributes its opposite, since $\partial_{b_e^q}\log j=\operatorname{Tr}(K_e^{-1}K_q)$. The imaginary covariance in (4) gives precisely $V_{\mathrm{orb}}$ in (6). No slow Clifford trace or chosen slow spin state is used in this cancellation.

All quantities in (6) can be obtained from the actual coefficient matrix $L$ of $E=\sqrt d\,\theta_f\cdot L(p_z/\sqrt d,\sqrt d z)$. If $G=L^{\mathsf T}L$ and $\mathsf J_0$ is the real symplectic matrix in this ordering, then

$$
\begin{aligned}
\Sigma&=\tfrac12G^{-1/2}
 \bigl|G^{1/2}\mathsf J_0G^{1/2}\bigr|G^{-1/2},
&Z_{rs}&=d^{-1}(\Sigma_{zz})_{rs},\\
R/d&=(2\Sigma_{zz})^{-1},
&I/d&=-\Sigma_{zz}^{-1}\Sigma_{zp},\\
\mathsf J_f&=\mathsf K(-\mathsf K^2)^{-1/2},
&\mathsf K&=L\mathsf J_0L^{\mathsf T}.
\end{aligned}
\tag{8}
$$

Here $|\mathsf K|=(-\mathsf K^2)^{1/2}$. These formulas follow from the positive quadratic oscillator and its fermionic ground polarization, with the covariance convention in (4). They remain smooth at repeated frequencies. They include the reconstructed fast momentum and the noncommuting child matrices in $L$.

## Singleton trace estimate

The essential rank gain is specific to a singleton. Identify its complex cross-color space with the defining space $\mathbb C^M$ of the child. Internal color matrices act there by the defining representation, up to the fixed sign or conjugate convention. The normalized relative-center color acts by a scalar of magnitude $\sqrt{N/M}\le\sqrt2$. There is consequently no tensor-product color multiplicity in a compressed trace.

Here is the matrix-function fact used in the proof. Suppose a coefficient is a finite sum of single traces containing a color insertion $q$ and an analytic matrix function of $U_i/d$. Fixed spin and spatial matrices may occur between the color factors. Assume its constant and linear terms vanish on traceless child tuples. If the operator tube is sufficiently small, its resulting full slow-color coefficient has bound

$$
\|\text{coefficient}\|_{\ell^2(q)}
\le C\|U\|_{\mathrm{HS}}^2/d^3
\tag{9}
$$

when its overall physical dimension is $d^{-1}$. The same statement holds for a fixed finite collection of slow spin components.

To prove it, expand the matrix functions about the scalar child background, keeping the center $c$ as a parameter. The scalar reference matrices act on a fixed spin/spatial space tensored with the color identity. The inverse of $K_e$, and the inverses and positive square roots in (8), have convergent noncommuting power series on a smaller absolute tube. Their coefficient sums of degree $\ell$ are bounded by $C_0C_1^\ell$, uniformly in $M$ and in the center parameter in the chart. One concrete construction uses the Neumann expansion of each resolvent in the analytic functional calculus; the reference resolvents act only on the fixed spin/spatial space. Multiplication, taking blocks, and finitely many parameter derivatives preserve a convergent scalar majorant after reducing the tube radius. The realification of the defining representation causes only fixed factors of two and real or imaginary parts of complex traces.

After cycling the single color insertion, every term of degree $\ell\ge2$ therefore has the form $d^{-\ell-1}\operatorname{Tr}(qW_\ell(U))$, with bounded fixed spin coefficients, where $W_\ell$ is a word of length $\ell$. Schatten Hölder gives

$$
\|W_\ell(U)\|_1
\le \|U\|_{\mathrm{HS}}^2(ad)^{\ell-2}
\quad\text{if}\quad
\left(\sum_i\|U_i\|_{\mathrm{op}}^2\right)^{1/2}\le ad.
\tag{10}
$$

For an orthonormal traceless child basis, the Euclidean norm of $q\mapsto\operatorname{Tr}(qW)$ is at most $\|W\|_2\le\|W\|_1$. For the relative center it is at most $\sqrt2|\operatorname{Tr}W|\le\sqrt2\|W\|_1$. Summing the majorant with $C_1a<1$ proves (9). This is the step that would fail if a trace were instead bounded by $M$ times an operator norm. It also explains why a separate trace of a product of traces would not suffice; the coefficients here are single traces.

Both $V_2$ and $V_{\mathrm{orb}}$ meet this hypothesis directly. Their formulas (6) and (8) are single traces, and each carries one factor $d^{-1}$. They vanish whenever the children commute. To verify the latter statement, diagonalize the commuting children. Each singleton-to-child eigenline then has a real Gaussian with a spatially symmetric covariance times the real color-plane identity. Its contraction with the skew $K_q$ in $V_2$ vanishes. In the orbit term only diagonal color entries contribute; on each real color plane $K_qK_e^{-1}$ is scalar, whereas the covariance's color factor is the trace-zero complex structure. Off-diagonal entries of $q$ have zero trace against this direct sum. Thus the imaginary orbit contraction vanishes as well.

In particular both coefficients vanish at $U=0$ and along every line $U_i=tq$, with all other $U_j=0$. Their full linear derivatives at zero vanish. Applying (9) proves

$$
\boxed{\quad
\|V_2\|+\|V_{\mathrm{orb}}\|
\le C\|U\|_{\mathrm{HS}}^2/d^3.
\quad}
\tag{11}
$$

The use of a power series here proves a bound for the full moving coefficient on the fixed tube. No finite Taylor truncation has been substituted into the physical charge.

## Vacuum phase

The Berry coefficient requires an actual phase choice. At scalar children choose the equivariant fast section with zero Berry form from the accepted [fast-line construction](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). For each center $c$, extend it along $t\mapsto(c,tU)$ by Kato parallel transport. The operator tube is star-shaped in $U$, so this defines a smooth section throughout a smaller tube. Both the projection and the transport are residual-gauge-equivariant. Its Berry form $\alpha$ vanishes on the radial child vector field, and its pullback to $U=0$ is zero.

The curvature of this line is explicitly the sum of a bosonic and a fermionic single trace:

$$
\begin{aligned}
\mathcal F^B_{hk}
 &=-\frac14\operatorname{Tr}\bigl(
 (\partial_hR^{-1})(\partial_k I)
 -(\partial_kR^{-1})(\partial_h I)\bigr),\\
\mathcal F^F_{hk}
 &=\frac1{16}\operatorname{Tr}\bigl(
 \mathsf J_f[\partial_h\mathsf J_f,\partial_k\mathsf J_f]\bigr),
\qquad \mathcal F=d\alpha.
\end{aligned}
\tag{12}
$$

For the first formula, the normalized Gaussian has Berry form $-\frac14\operatorname{Tr}(R^{-1}dI)$. For the second, the horizontal one-body generator is $W_h=-\frac12(\partial_h\mathsf J_f)\mathsf J_f$. Its Clifford lift is $\frac12\theta_f^{\mathsf T}W_h\theta_f$; taking the commutator of two such lifts and using (4) gives the second line of (12). Thus neither formula contains a product of extensive traces.

Crucially,

$$
\mathcal F_{hk}(c,0)=0
\quad\text{for every slow pair }h,k.
\tag{13}
$$

For the bosonic part, every single-direction perturbation of a scalar child is a commuting background, whose fast Gaussian is real in the fixed slice. Hence $I=0$ and every first derivative of $I$ is zero at $U=0$. For the fermionic part, the scalar-center polarization is the color complex structure times $\Gamma\cdot\widehat c$. Its first derivatives insert one color matrix and a spin factor tangent to $\widehat c$. Each spin trace in (12) is therefore the trace of one or three gamma matrices, and is zero in the sixteen-dimensional $\operatorname{Spin}(9)$ spin module. This argument includes noncommuting choices of the two differentiated child colors: the spin trace vanishes before their color product is evaluated. It also includes relative-center directions.

The radial homotopy formula now fixes the connection itself. For an internal coordinate direction $h$, and a center direction $k$, respectively,

$$
\alpha_h(c,U)=\int_0^1 t\,\mathcal F_{(c,tU)}(U,h)\,dt,
\qquad
\alpha_k(c,U)=\int_0^1 \mathcal F_{(c,tU)}(U,k)\,dt.
\tag{14}
$$

By (13), the curvature's analytic trace expansion contains at least one internal $U$ factor. Radial contraction inserts another one. Cycling the remaining differentiated color to the trace insertion gives exactly the words of degree at least two used in (9). Center differentiation changes only bounded fixed reference coefficients and contributes its factor $d^{-1}$; its color insertion is the bounded scalar already treated after (10). The coefficient majorant can be integrated term by term in (14). Thus

$$
\boxed{\quad
\|\beta\|\le C\|U\|_{\mathrm{HS}}^2/d^3.
\quad}
\tag{15}
$$

The same argument bounds the Euclidean norm of the Berry one-form's child and normalized-center components, before contraction with the fixed kinetic spinors. Equations (6), (11), and (15) prove (1). They also prove

$$
a=PsP,\qquad
J^*aJ=s+\beta,\qquad
\|\beta\|\le C_L/d
\quad\text{on }\|U\|_{\mathrm{HS}}\le Ld.
\tag{16}
$$

This phase statement is selected-charge specific. It is not a simultaneous construction for sixteen moving fast lines.

## Parity and source size

Retain the notation of the preceding normal-elimination theorem:

$$
\begin{gathered}
\mathcal Q=E+s+R_0+R_1,
\qquad R_0=\mathcal B_2+\mathcal C_3,
\quad R_1=R_\partial,
\quad P=JJ^*,\quad Q=1-P,\\
T=QsP,\quad C_0=T+QR_0P,\quad C_1=QR_1P,
\quad G_j=C_j^*,\quad V_0=QR_0Q,\\
S=QsQ,\quad B=E+S,\quad B'=-E+S,
\qquad J_\pm=\tfrac12(B^{-1}\pm B'^{-1}).
\end{gathered}
\tag{17}
$$

The inverses are the completed moving inverses. Their complete slow charge acts on intermediate non-singlets, with its Gauss terms retained. All cutoffs are the nested physical slow cutoffs of the preceding note. Put

$$
t=\sqrt{NM}/d=O(N^{1/6}),\qquad
\delta=t/\sqrt d=O(N^{-1/4}),\qquad
\rho=N^{-1/2}.
\tag{18}
$$

The extra data premise used for the cost reduction is the actual kinetic estimate

$$
\|u\|=O(1),\qquad
\|p_*u\|^2\le C N^{7/3},
\tag{19}
$$

where $p_*$ has weight one on child coordinates and weight $N$ on normalized center coordinates. For compact low child data this is supplied by the natural-radius kinetic-plus-potential estimate, subject to the previously stated cutoff probability and energy requirements; see [the singleton source calculation](binary-singleton-charge.md#reconstructed-derivative-correction). It is explicitly a premise here. It is not inferred by replacing the complete selected square with a singlet Hamiltonian on an inverse response.

On the actual source, finite occupation and the coefficient estimates give, for every fixed excitation weight $X_k$,

$$
\|C_0Ju\|_{X_k}\le C_k t\|u\|,
\qquad
\|C_1Ju\|_{X_k}\le C_kN^{-1/12}.
\tag{20}
$$

For the second assertion, the normal derivatives of the moving vacuum have squared row bound $CNM/d^2$, including the weighted center directions. This follows by differentiating its covariance and polarization, as in the preceding excitation graph. Equation (15) controls its tangential phase derivatives. Since a first vacuum derivative has bounded occupation,

$$
\|(\mathcal N_B+1)^{1/2}p_*Ju\|
\le C\bigl(\|p_*u\|+t\|u\|\bigr).
\tag{21}
$$

Insert (21) into the actual reconstructed estimate, including its moving-coefficient term:

$$
\|R_1Ju\|
\le Cd^{-3/2}\|(\mathcal N_B+1)^{1/2}p_*Ju\|
 +CN\sqrt M\,d^{-5/2}\|u\|.
\tag{22}
$$

Equations (19) and (22) prove (20); its leading power is $N^{7/6}d^{-3/2}=N^{-1/12}$. The first source has total occupation at most two, and the second at most four, so the same estimates hold with any fixed $X_k$ weight.

The established weighted local response estimates, also valid for $B'^{-1}$ by fast parity, are

$$
\begin{aligned}
\|G_0\chi J_\pm r\|+\|QR_0\chi J_\pm r\|_{X_k}
 &\le C_k\delta\|r\|_{X_{k+1}},\\
\|G_1\chi J_\pm r\|+\|QR_1\chi J_\pm r\|_{X_k}
 &\le C_k\rho\|r\|_{X_{k+1}}.
\end{aligned}
\tag{23}
$$

The four allowed first responses must all be retained before estimating them:

$$
\begin{aligned}
G\chi_1B^{-1}(C_0+C_1)
={}&G_0\chi_1J_+C_0+G_1\chi_1J_+C_1\\
 &+G_0\chi_1J_-C_1+G_1\chi_1J_-C_0.
\end{aligned}
\tag{24}
$$

Their direct costs on (19), in the displayed order, are $O(N^{-1/12})$, $O(N^{-7/12})$, $O(N^{-1/3})$, and $O(N^{-1/3})$. In a second response, using $G_1$ or $R_1$ replaces one factor $\delta$ by $\rho$; using $C_1$ replaces $t$ by $N^{-1/12}$. Each replacement gives at most $O(N^{-7/12})$. The only second responses left above that scale have $G_0$, $R_0$, and $C_0$ throughout. Fast parity allows their two inverse factors to be both even or both odd, giving exactly (2). These estimates consume only the finite number of excitation weights supplied by the actual sources. No inverse output is assumed polynomial.

## Right slow charge and moving defect

There is an exact factorization of part of the leading even response. Define

$$
K=\{E,S\}=Q\{E,s\}Q,
\qquad F_C=SC+Ca.
\tag{25}
$$

Since $SB'=BS-K$,

$$
\boxed{
J_+C=-B^{-2}Ca+B^{-2}F_C+B^{-2}KB'^{-1}C.
}
\tag{26}
$$

This uses the actual moving coefficient: $\{E,s\}=-i\sum_h a_h^s\partial_hE$. In particular $K$ is not zero. For the two physical source blocks,

$$
\begin{aligned}
F_{C_0}
 &=Qs^2P+Q\{s,R_0\}P
   -T(PR_0P)-(QR_0Q)T,\\
F_{C_1}
 &=Q\{s,R_1\}P-(QR_1Q)T.
\end{aligned}
\tag{27}
$$

These are graded anticommutator defects. In particular $F_T=Qs^2P$, not zero. They include the full child curvature, the differentiated moving projection, and all Gauss contributions.

The contracted coefficient calculation for the excitation hierarchy also gives

$$
\|K\psi\|_{X_k}\le C_k t\sqrt d\,\|\psi\|_{X_{k+1}}.
\tag{28}
$$

Indeed $K$ is linear in fast position and momentum, with a contracted color-Dirac coefficient of size $O(\sqrt N)$; its creation and annihilation rows have the additional $\sqrt M$ vacuum allowance. Its total excitation bandwidth is at most two. Applying the two weighted inverses and then the localized retained row proves

$$
\begin{aligned}
\|G_0\chi_1B^{-2}C_0aJu\|
 &\le C\delta^2\|aJu\|,\\
\|G_0\chi_1B^{-2}F_{C_0}Ju\|
 &\le C(t/d)\|F_{C_0}Ju\|_{X_1},\\
\|G_0\chi_1B^{-2}KB'^{-1}C_0Ju\|
 &\le C\delta^2t\|u\|.
\end{aligned}
\tag{29}
$$

The three coefficients are respectively $O(N^{-1/2})$, $O(N^{-2/3})$, and $O(N^{-1/3})$. By (16), the first term factors through the canonical slow charge up to an $O(\delta^2/d)$ multiplication error. If $\|su\|=O(N^{-1/2})$, its charge norm is $O(N^{-1})+O(N^{-4/3})$. The moving defect in the last line remains at the scale of the mixed responses and the second response in (2).

All identities (25)–(27) are first common-core identities. In (29), the source-defect line extends when $F_{C_0}Ju\in X_1$. This requires a first slow derivative of $u$ and the corresponding coefficient domain; compact regular child data have it at each fixed rank. Bounded fast occupation alone supplies no uniform bound for that slow derivative. The cutoff remains on the left of $B^{-2}$ exactly as written. No cutoff has been commuted through a nonlocal inverse.

Using the actual even charge $q_0=s+R_0$, rather than $s$, makes the remaining operator coefficient particularly explicit:

$$
\boxed{
SC_0+C_0A=Qq_0^2P-V_0C_0.
}
\tag{30}
$$

Thus the source defect contains the complete even square column and the same $V_0C_0$ that appears in the second response. An analogous identity for $q_1=E+R_1$ is

$$
SC_1+C_1A
=Q\{q_0,q_1\}P-(E+QR_1Q)C_0-V_0C_1.
\tag{31}
$$

Equations (30)–(31) locate the operator cancellation that is still needed. Replacing their squares by classical equations of motion, or replacing an intermediate child vector by a separate singlet, would change these identities.

## Remaining estimate

Equation (1) removes an actual static compression uncertainty: on natural compact child support, $A$ is the complete slow selected charge plus a rank-uniform error smaller than the target. Equations (2), (24), and (26) then isolate the remaining inverse-response problem. The right slow-charge factor is controlled on low child data, but no bound at $N^{-1/2}$ is proved for the combined source defect, moving defect, mixed responses, and second even response.

The availability and normalization of compact child low-energy data remain separate conditions. This note supplies neither their missing probability estimate nor a common-sixteen correction. It does not complete the physical singleton lift and does not imply an exact positive spectral atom.
