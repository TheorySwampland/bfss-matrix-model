# Singlet rank continuity

This canonical note preserves the mathematics of the [frozen source](../msg/rank-amplification-criterion19.md); promotion changes its title, links, and provenance only.

This note isolates two sufficient scalar rank comparisons for convergence of the fixed-positive-mass pressure. It also records a singlet specialization of the existing growing-rank recovery and the radial Gibbs localization that turns that specialization into explicit one-sided relative-rank continuity. All twenty principal equations, the expanded source-level equations (12a)–(12j), and every proof paragraph pass the complete [independent audit](singlet-rank-continuity-review.md), including the cutoff-independent Gibbs refinement and separately delegated vacuum, radial-entropy, and geometry checks. The complete saved derivation is promoted here without changing its mathematics. No required thermal limit or low-temperature coefficient is established.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. Fix \(m>0\) and \(\beta\) in a compact positive interval, and suppress these parameters in \(p_N=N^{-2}\log Z_{N,m}(\beta)\) and the finite-singlet compressed pressure \(p_N^{(K)}\). The [uniform compression theorem](planar-variational-route.md) gives

\[
0\le p_N-p_N^{(K)}\le d_K,
\qquad d_K=C_{m,I}\frac{1+\log K}{K}\longrightarrow0.
\tag{1}
\]

All scalar sequences below are bounded. The actual fixed-mass pressures have the needed rank-uniform bounds from the existing pressure theorem.

## Cofinal amplification

Suppose the full pressure has the one-sided fixed-additive-rank property

\[
\liminf_{M\to\infty}
\left[p_M-p_{n\lfloor M/n\rfloor}\right]\ge0
\quad\text{for every fixed }n\ge2.
\tag{2}
\]

For every sufficiently large fixed \(K\), suppose there are nonnegative errors \(e_{K,n}\) and target cutoffs \(K'(K,n,q)\) such that

\[
\liminf_{q\to\infty}
p_{qn}^{(K'(K,n,q))}
\ge p_n^{(K)}-e_{K,n},
\qquad
\limsup_{n\to\infty}e_{K,n}\le\delta_K,
\qquad\delta_K\longrightarrow0.
\tag{3}
\]

Then \(p_N\) converges along the full rank sequence. Indeed, for each fixed source rank \(n\), compression monotonicity and (2)–(3) imply

\[
\liminf_Mp_M\ge p_n^{(K)}-e_{K,n}.
\tag{4}
\]

Take a rank subsequence realizing \(\limsup_n p_n^{(K)}\), then send \(K\to\infty\) using (1). The result is \(\liminf p_N\ge\limsup p_N\).

The target cutoff need not equal the source cutoff, and can even depend on \(n,q\), because the target continuum trace dominates every finite compression. Only one source approximation is paid. A more usual sufficient form of (3) is an inequality for all integer \(q\ge2\), with error uniform in \(q\), tending to zero as \(n\to\infty\). The displayed liminf formulation is weaker and is all the proof uses.

The order of limits is essential. A relation proved only for each fixed \(q\) as \(n\to\infty\) is insufficient. For example,

\[
a_N=\sin\bigl(\log\log(N+e)\bigr)
\tag{5}
\]

has \(a_{qN}-a_N\to0\) for every fixed integer \(q\), has adjacent increments \(O((N\log N)^{-1})\), and does not converge. Thus even considerably better than \(O(N^{-1})\) adjacent continuity does not repair the missing multiplier uniformity.

## Two multiplier alternative

Let \(a,b\ge2\) be multiplicatively independent integers, for example \(2,3\). Suppose a bounded real sequence \(u_N\) obeys

\[
u_{aN}\ge u_N-e_N,
\qquad u_{bN}\ge u_N-e_N,
\qquad
E(n):=\sum_{j\ge0}\sup_{r\ge2^jn}e_r\longrightarrow0,
\tag{6}
\]

with \(e_N\ge0\), and has one-sided relative-rank continuity

\[
\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\sup_{N\le M\le(1+\delta)N}(u_N-u_M)_+=0.
\tag{7}
\]

Then \(u_N\) converges. Every word of multipliers \(a,b\), started at rank \(n\), has its \(j\)-th intermediate rank at least \(2^jn\). Iterating (6) therefore gives

\[
u_{na^sb^t}\ge u_n-E(n),\qquad s,t\ge0.
\tag{8}
\]

The positive semigroup \(\{a^sb^t:s,t\ge0\}\) is eventually multiplicatively dense. To see this without any effective number-theory bound, write \(\alpha=\log a\), \(\gamma=\log b\). Irrationality of \(\alpha/\gamma\) means that, for each \(h>0\), finitely many residues \(s\alpha\bmod\gamma\), \(0\le s\le S_h\), form a one-sided \(h\)-net of the circle. For every sufficiently large \(x\), one can therefore choose \(s\le S_h\) and \(t\ge0\) so that

\[
x-h\le s\alpha+t\gamma\le x.
\tag{9}
\]

Apply this to \(x=\log(M/n)\), then use (7) to compare \(M\) to the preceding rank \(na^sb^t\). Equations (8)–(9) give

\[
\liminf_Mu_M\ge u_n-E(n).
\tag{10}
\]

Taking \(n\to\infty\) along a limsup subsequence proves the claim. Errors \(O(N^{-\eta})\), for any \(\eta>0\), meet (6), as do \(O((\log N)^{-1-\eta})\). Merely \(e_N\to0\) does not suffice: (5) meets both multiplier comparisons with \(e_N=O(1/\log N)\). One multiplier alone is insufficient even with zero error and (7): \(u_N=\sin(2\pi\log_2N)\) obeys \(u_{2N}=u_N\).

### Cutoff accounting

The two-multiplier theorem can be applied directly to \(u_N=p_N^{(K)}\) if both maps preserve \(K\) and (7) holds for that compressed sequence. Prove its limit first, then use (1) once to transfer convergence to \(p_N\). Alternatively it can be applied directly to full pressures.

If the target cutoff drifts as \(K_{j+1}=\Phi(K_j)>K_j\), one needs a summable error along that actual orbit and compatible continuity; pointwise control at each fixed \(K\) is insufficient. For example \(e_{N,K}=K/N\) has summable geometric tails for every fixed \(K\), but along \(N_j=2^jn\), \(K_j=2^jK\), every step costs \(K/n\). Likewise, first converting each compressed one-step comparison to a continuum comparison by (1) adds the fixed loss \(d_K\) at every step, and the resulting infinite iteration is not justified. The cofinal criterion (3) avoids this accumulation.

## Existing amplification boundary

The reviewed [tensor color construction](tensor-color-amplification.md) preserves the normalized hard occupation cutoff exactly and multiplies entropy by the desired \(q^2\). These properties would suit the two-multiplier route. Its target is, however, only ambient, and its quartic connected part and Yukawa expectation do not receive the required extensive factors. Physical source examples give both signs for its order-\(n^2\) energy error even within a fixed cutoff. Thus the existing construction establishes neither (3) nor (6). The scalar criteria sharpen the missing target without assigning a sign to the actual Gibbs error.

## Singlet recovery specialization

The [growing-rank recovery](growing-rank-recovery.md) treats a radially supported, charge-truncated ambient source. Its factor

\[
R=1+q^2/n
\tag{11}
\]

comes from accommodating carrier occupation up to \(L_*=64q^2\). For a physical source singlet, the natural specialized screen uses only the trivial carrier: \(E=\mathbb C\), \(C_E=L_*=L=0\), with a common normal bosonic Gaussian and the physical normal-fermion exterior vacuum. The source fermions remain untouched.

The full source and its four supporting estimate sources were read by the independent checker. The following substitutions are algebraically supported there:

* The full-normal cutoff frequency becomes \(\omega=32(2\log9+4)/a^2\), with no \(q^2/n\) factor. Since the full normal dimension is \(O(nq)\), the vertical kinetic cost is \(O(nq/a^2)\).
* The carrier derivative \(B_j\) vanishes because the carrier Casimir is zero. The exponentially small scalar Gram and cutoff terms remain.
* The normal angular term \(L(L+M-1)/(Mh)\) vanishes. The complete fermionic orbit allowance remains \(O(Mq/c+Mq/g+1/(Mh))=O(n^2/\Lambda^2)\), with \(c\asymp\Lambda^2q/n\) and \(g\asymp\Lambda^2\).
* The geometry, localization, and full multiplication bounds require \(9q\le n\), but no fixed bound on \(q^2/n\).

The specialized vacuum passes the separate frame-equivariance audit, so these substitutions give the same recovery estimate with \(R=1\). Retain the original finite-entropy and Hamiltonian-form assumptions. For every source singlet \(\sigma\) supported on \(R_A^2\le Kn\), with energy at most \(E_0n^2\), the derived specialized output \(\Sigma\) satisfies

\[
\begin{aligned}
S(\Sigma)&\ge S(\sigma)-\log(256n/q),\\
\operatorname{Tr}\Sigma H_{n+q,m}
&\le\operatorname{Tr}\sigma H_{n,m}
+C_{m,K,E_0}n^2(q/n)^{1/7},
\qquad1\le9q\le n.
\end{aligned}
\tag{12}
\]

The parameter choice is the existing optimized choice with \(z=q/n\): \(\kappa=\delta=\eta=z^{1/7}/4\), \(\Lambda^2=z^{-3/7}\). No carrier entropy is lost because its dimension is one. This requires rerunning the common-state proof with degree zero; merely replacing \(R\) in the already stated charged theorem is insufficient. Here \(L=0\) concerns the uncut normal bosonic state. The cutoff derivative and full fermionic orbit allowance must remain, because occupied original corner fermions can rotate into complementary modes.

The independent vacuum audit uses the species-paired exterior realization \(\mathcal F_M=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_M)\). In the decomposition \(\mathfrak{sl}_M=\mathfrak{sl}_n\oplus(\mathfrak{sl}_q\oplus\mathbb C\oplus W\oplus W^*)\), the complementary exterior vacuum is fixed by the residual group. The \(W,W^*\) determinant characters cancel; there is no residual scalar charge or spin phase. Scalar Gram normalization preserves equivariance, and the established orbit map with both half-densities supplies the physical target singlet. Singlet support of the source is essential: an invariant density matrix containing charged sectors cannot use this vacuum specialization.

The source-level, vacuum, and complete-assembly checks pass. The expanded derivation immediately below has also received a complete independent read, including its domain and averaging paragraphs. Its named audit is [Singlet recovery audit](singlet-rank-continuity-review.md).

### Unoptimized source estimate

Here is the full estimate before substituting the optimizing parameters. Denote the input physical singlet density by \(\rho\), and write \(M=n+q\). All original corner fermions remain in the source, and every target bosonic and fermionic mode is present. Fix \(0<\kappa,\delta,\eta<1/2\) and \(\Lambda\ge1\), and set

\[
\begin{aligned}
p&=\frac{1+\delta}{(1-\kappa)^2},\qquad k=p(1+\eta),\\
\mathcal C&=\kappa^{-2}+p(2+\eta^{-1})
+1+\frac{1+\delta^{-1}}{(1-\kappa)^2},\\
c&=c_0\Lambda^2q/n,\qquad
g=g_0\Lambda^2,\qquad h=c,\qquad
a=\kappa\sqrt h/24,
\end{aligned}
\tag{12a}
\]

where fixed \(0<c_0\le g_0\) are conservative positive lower-gap constants. For \(q=1\), the spectator algebra is absent and all its terms below are omitted. The bounded positive-gap spectator tuple is chosen once at each rank, with rank-uniform constants as in the growing-recovery source.

The [translated gap localization, equations (13)–(19)](translated-expander-gap.md#gauge-invariant-localization), gives invariant cutoffs \(\chi_j\), \(\sum_j\chi_j^2=1\), and \(J\le256n/q\). Each branch has the gaps in (12a), remains a physical singlet, and retains the original radial support. Its averaged localization inequalities are

\[
\begin{aligned}
\sum_jp_jS(\rho_j)&\ge S(\rho)-\log J,\\
\sum_jp_j\operatorname{Tr}T_n\rho_j
&\le\operatorname{Tr}T_n\rho+\frac{Cn}{\Lambda^2q^2},\\
\sum_jp_j\operatorname{Tr}B(A)\rho_j
&=\operatorname{Tr}B(A)\rho
\quad\text{for each corner multiplication observable }B.
\end{aligned}
\tag{12b}
\]

These are also recorded in [mesoscopic recovery, equation (8)](mesoscopic-normal-recovery.md#spectator-localization). No separately normalized branch is assumed to have energy bounded by the original \(E_0n^2\).

Use the degree-zero full-normal isometry \(J_A:\mathbb C\to L^2(\mathbb R^D)\otimes\mathcal F_{\rm normal}\), consisting of the isotropic Gaussian and the normal exterior vacuum. The original corner fermion space is an external identity factor. From the [full-normal cutoff source, equations (20)–(24)](mesoscopic-screen-cutoff.md#common-precision),

\[
\begin{aligned}
D&=16nq+8(q^2-1)+9,\qquad
\omega=\frac{32}{a^2}(2\log9+4),\\
\chi_A(\zeta)&=\vartheta\left(\max_I\|(\mathscr V_A\zeta)_I\|_{\rm op}/a\right),\\
G_A&=J_A^*\chi_A^2J_A,\qquad
I_A=\chi_AJ_AG_A^{-1/2},\\
\varepsilon&=e^{-2n},\qquad s_0=1-\varepsilon,\qquad
s_0\le G_A\le1,\qquad I_A^*I_A=1,\\
q_N&\le
\frac{\omega D/2+9\varepsilon/(2Ma^2)}{s_0}
\le\frac{Cnq}{a^2}
\le\frac{Cn^2}{\kappa^2\Lambda^2}.
\end{aligned}
\tag{12c}
\]

Here \(D/2=8nq+4q^2+1/2\le Cnq\) for every \(9q\le n\). The fixed positive Gaussian tail margin supplies the same \(\varepsilon\) for all these ranks. This is the step that removes the original \(L_*/n\) frequency penalty. The cutoff state itself is not asserted to have oscillator degree zero.

For the corner derivative, the [corner source, equations (5), (9)–(15)](mesoscopic-corner-derivative.md#uncut-derivative), gives

\[
\begin{aligned}
B_j&=\nabla_j^NJ_A=0,\qquad C_E=L_*=B_*=0,\\
B_0&=162C_0\,nq/c,\qquad B_h=9\kappa^2/a^2,\\
\mathcal B_0
&=3\left(\frac{B_0\varepsilon^2}{s_0^3}
+\frac{B_h\varepsilon}{s_0}\right),\\
q_A^{\rm cov}
&\le(1+\eta)T_A^{(M)}
+\frac{1+\eta^{-1}}{2M}\mathcal B_0,\\
\frac{\mathcal B_0}{2M}
&\le\frac{C}{\Lambda^2}
\left(ne^{-4n}+q^{-1}e^{-2n}\right)
\le\frac{Cn^2}{\Lambda^2}.
\end{aligned}
\tag{12d}
\]

The equality \(B_j=0\) follows because the uncut polynomial is constant, the common Gaussian is killed by every skew metric-compatible normal-coordinate generator, and the fermion frame is fixed with \(A\). This equality does not remove the cutoff or Gram derivatives in (12d). Since the source carrier is one-dimensional, no flavor average is needed; retaining the redundant average gives the same estimate.

For the orbit derivative, keep the full-space fermion bounds in the [orbit source, equations (13), (18)–(20)](mesoscopic-orbit-kinetic.md#complete-fermion-estimate). Substituting only the uncut bosonic degree \(L=0\), with \(C_\chi=3\), gives

\[
\begin{aligned}
\mathcal E_{\rm orb}
&=\frac{3}{2M}\left[
\frac{576qM^2}{c}+\frac{288qM^2}{g}
+\frac{9\kappa^2}{s_0a^2}
\right]\\
&\le C\left(\frac{Mq}{c}+\frac{Mq}{g}+\frac1{Mh}\right)
\le\frac{Cn^2}{\Lambda^2}.
\end{aligned}
\tag{12e}
\]

Only the term \(2L(L+M-1)/h\) disappears. The fermionic terms are operator bounds on the complete Fock space, so this remains valid for arbitrary occupied or entangled source corner fermions.

The [geometric assembly, equations (22)–(26)](mesoscopic-orbit-kinetic.md#geometric-kinetic-assembly), applies to precisely the same state and its full tube half-density. Its two inertia traces satisfy

\[
R_{AB}\le\frac{nq}{c},\qquad
\mathcal R=2R_{AB}+
\operatorname{Tr}_{\mathfrak{su}(q)}\Gamma_B^{-1}
\le\frac{2nq}{c}+\frac{q^2-1}{g}
\le\frac{Cn^2}{\Lambda^2}.
\tag{12f}
\]

Combining its exact kinetic formula with (12c)–(12f) gives coefficient \(k\) on the original corner kinetic form. The actual conversion \(T_A^{(M)}=(n/M)T_n\) is favorable and may be discarded. Averaging the localization branches with (12b), its error \(kCn/(\Lambda^2q^2)\) is absorbed into the displayed allowance because \(k\le9\). Thus the complete target kinetic energy obeys

\[
\operatorname{Tr}\Sigma T_M
\le k\operatorname{Tr}\rho T_n
+C\mathcal C\,\frac{n^2}{\Lambda^2}.
\tag{12g}
\]

No \(q^2/n\) restriction entered these substitutions. The operator-norm tube support follows from the conservative radius \(a\), not from replacing the actual inertia gap by a larger radius.

For multiplication, let \(b=(B_0^{\rm spec}+T_0)\Lambda+a\), where \(B_0^{\rm spec},T_0\) are the fixed spectator and translation norm bounds. The exact corner multiplication marginal is preserved by the pointwise isometry and by both geometric half-densities. The [potential source, equations (3)–(5), (14), and (16)–(17)](mesoscopic-screen-potential.md#physical-spectator-and-scale), applied pointwise and averaged before using the original input energy, gives

\[
\begin{aligned}
\operatorname{Tr}\Sigma\mathcal U_M
-\operatorname{Tr}\rho\mathcal U_n
\le{}&(E_0+24\sqrt K)nq+144KMna^2+8\sqrt K\,nq\\
&+Mq\left[72b^4+2592a^2b^2+162a^4
+9m^2(a^2+b^2)+144(a+b)\right]\\
\le{}&C_{m,K,E_0}\Lambda^4nq,
\qquad\mathcal U_N=V_N+\mathsf M_{N,m}+F_N .
\end{aligned}
\tag{12h}
\]

Here the original positive-energy bound is

\[
\operatorname{Tr}\rho(T_n+V_n+\mathsf M_{n,m})
\le(E_0+24\sqrt K)n^2.
\tag{12i}
\]

The term \(F_n\) keeps coefficient one. All other Yukawa pieces are included in the original operator norm bound; none is discarded using a vacuum parity argument.

The resulting unoptimized physical recovery is therefore

\[
\boxed{\begin{aligned}
S(\Sigma)&\ge S(\rho)-\log(256n/q),\\
\operatorname{Tr}\Sigma H_{n+q,m}
&\le\operatorname{Tr}\rho H_{n,m}
+(k-1)\operatorname{Tr}\rho T_n
+C\mathcal C\,\frac{n^2}{\Lambda^2}
+C_{m,K,E_0}\Lambda^4nq .
\end{aligned}}
\tag{12j}
\]

The entropy statement follows from the trivial charge dimension, the exact pointwise and geometric isometries, concavity under mixing, and (12b). No Haar averaging of an ambient density is used to infer physical singlet support. Residual equivariance of each branch, checked above, is the hypothesis for the actual orbit isometry.

The maps first act on smooth equivariant sections compactly supported in the positive-gap localization regions. The full-normal cutoff has zero boundary trace inside the injective tube; its Lipschitz derivative and scalar inverse-Gram derivative satisfy (12c)–(12d). The geometric source supplies both half-density form estimates on that identical state. Dirichlet approximation therefore extends the construction to the specified source form domain, with zero extension outside the tube. Finite target form energy and positive mass imply finite target oscillator first moment and entropy. These are the same finite-rank closure steps as the original recovery, with the simpler one-dimensional carrier; no new uniform smoothness or Sobolev assumption is used.

Finally, for \(z=q/n\), set \(\kappa=\delta=\eta=z^{1/7}/4\), \(\Lambda^2=z^{-3/7}\). Then \(k-1=O(z^{1/7})\), \(\mathcal C/\Lambda^2=O(z^{1/7})\), and \(\Lambda^4q/n=z^{1/7}\). Equation (12i) inserted into (12j) proves (12) for every \(1\le9q\le n\).

## Radial Gibbs localization

This step explains exactly how (12) supplies (7) for the full physical pressures. It uses the already established fixed-mass Gibbs bounds \(\langle R^2\rangle\le Cn\), \(\langle Q_n\rangle\le Cn^2\), \(\langle H_{n,m}\rangle\le Bn^2\), and singlet positivity.

Let \(f=\cos\theta(R^2/(Kn))\), \(g=\sin\theta(R^2/(Kn))\), where \(\theta=0\) below one and \(\theta=\pi/2\) above two, with bounded derivative. The exact kinetic IMS error obeys

\[
0\le fHf+gHg-H
=\frac{|\nabla f|^2+|\nabla g|^2}{2n}
\le\frac{C}{Kn^2}.
\tag{13}
\]

For the physical Gibbs state \(\rho\), put \(r=\operatorname{Tr}(g\rho g)\le C/K\), \(\sigma=f\rho f/(1-r)\), and, when \(r>0\), \(\tau=g\rho g/r\). If \(r=0\), omit the tail branch and its entropy terms. Both occupied branches remain physical. The support of \(\sigma\) has \(R^2\le2Kn\), and for sufficiently large fixed \(K\), positivity and (13) give \(\operatorname{Tr}\sigma H\le2Bn^2+o(1)\).

The same exact IMS identity holds with \(Q_n\) in place of \(H\), because its potential and constant terms commute with \(f,g\). Since \(Q_n\ge0\), the nonnegative low branch can be discarded, giving \(r\operatorname{Tr}\tau Q_n\le\operatorname{Tr}\rho Q_n+C/(Kn^2)\le Cn^2\). This also proves finite oscillator first moments for both occupied branches. Comparing \(\tau\) to the unrestricted oscillator Gibbs state at inverse temperature \(r\) yields

\[
rS(\tau)\le Cn^2r[1+\log(1/r)].
\tag{14}
\]

Flag dephasing gives \(S(\rho)\le h_2(r)+(1-r)S(\sigma)+rS(\tau)\). Combining this with (13) and the uniform lower pressure bound, while retaining the factor \(1-r\), proves

\[
n^{-2}[S(\sigma)-\beta\operatorname{Tr}\sigma H]
\ge p_n-\widetilde d_K,
\qquad
\widetilde d_K=C_{m,I}(1+\log K)/K.
\tag{15}
\]

Apply (12) to this branch. The variational principle and the boundedness of \(p_n\) give, uniformly for \(1\le q\le n/9\),

\[
p_n-p_{n+q}
\le\widetilde d_K+C_{m,I,K}(q/n)^{1/7}
+C_{m,I}q/n+C\log(256n)/n^2.
\tag{16}
\]

For each fixed \(K\), take the limsup in \(n\), then send the relative rank allowance \(q/n\le\varepsilon\) to zero, and finally send \(K\to\infty\). This proves (7) for full pressures. It also implies the weaker fixed-additive property (2). The order of limits permits the recovery constant to depend on \(K\); no uniform large-\(K\) estimate is asserted here.

## Actual Gibbs modulus

For the actual Gibbs source the preceding qualitative continuity improves to an explicit modulus. This refinement retains each finite radial cutoff for all form-domain steps, but estimates the multiplication terms using the actual separate Gibbs moments before substituting the hard support bound. The source pressure has a uniform oscillator first moment and mean energy; the pointwise bound \(\|F_n(A)\|\le\sqrt{32n(n^2-1)}R_A\) therefore gives

\[
\begin{gathered}
\langle T_n\rangle_\rho\le C_{m,I}n^2,\qquad
\langle R_A^2\rangle_\rho\le C_{m,I}n,\qquad
\langle|F_n|\rangle_\rho\le C_{m,I}n^2,\\
\langle V_n+\mathsf M_{n,m}\rangle_\rho
\le\langle H_{n,m}\rangle_\rho+\langle|F_n|\rangle_\rho
\le C_{m,I}n^2 .
\end{gathered}
\tag{17}
\]

The first two bounds follow from \(Q_n+9(n^2-1)/2=T_n+nR_A^2/2\); the third follows by Cauchy–Schwarz. Write \(\sigma_K=f\rho f/(1-r)\) for the finite radial branch. For all \(K\ge K_0(m,I)\), one has \(1-r\ge1/2\). The exact IMS formula for \(T_n\) and positivity of both kinetic branches bound \(\langle T_n\rangle_{\sigma_K}\) by \(C_{m,I}n^2\), independently of \(K\). Since \(f^2\le1\) commutes with the positive multiplication operators \(V_n+\mathsf M_{n,m}\) and \(R_A^2\), their expectations in \(\sigma_K\) are at most twice the original ones. Thus all three separate input means required below have bounds independent of \(K\). The spectral energy and entropy assumptions of (12j) still hold by the radial construction.

Apply the original pointwise [multiplication bounds (3)–(5)](mesoscopic-screen-potential.md#block-statement) to this state before the hard-support substitutions made in (12h). Average the translation branches first, using (12b), and put \(z=q/n\). The exact retained allowance is

\[
\begin{aligned}
\langle\mathcal U_M\rangle_{\Sigma_K}
-\langle\mathcal U_n\rangle_{\sigma_K}
\le{}&z\langle V_n+\mathsf M_{n,m}\rangle_{\sigma_K}
+144Ma^2\langle R_A^2\rangle_{\sigma_K}\\
&+8q\sqrt n\,\langle R_A\rangle_{\sigma_K}
+Mq\,\mathsf P_m(a,b),\\
\mathsf P_m(a,b)
={}&72b^4+2592a^2b^2+162a^4
+9m^2(a^2+b^2)+144(a+b).
\end{aligned}
\tag{18}
\]

Equation (17) and its localized version bound the right side by \(C_{m,I}\Lambda^4nq\), uniformly in finite \(K\): the mixed term uses \(a^2\le C\kappa^2\Lambda^2q/n\), the linear-radius term uses \(\langle R_A\rangle\le\sqrt{\langle R_A^2\rangle}\), and \(a,b\le C\Lambda\). The gaps, frame, normal cutoff, Gram derivative, orbit, Jacobian, and localization constants in (12a)–(12g) have no \(K\) dependence. Their only state-dependent coefficient loss is \((k-1)\langle T_n\rangle_{\sigma_K}\), which also has the uniform bound just proved.

The absence of a hidden radial hypothesis in the geometric map is explicit in its sources. The [fixed-spectator reach theorem, equations (1)–(4) and (14)–(15)](fixed-spectator-reach.md#statement), compares every original and competing corner tuple without any bound on either; its global cone width and shape estimate depend only on \(h=\min(c,g)\). The [fixed-spectator tube, equations (18)–(24)](fixed-spectator-tube.md#regular-base-and-normal-image), supplies the global embedded base and exact Hilbert-space isometry on that cone. The [translated-gap theorem, equations (4)–(5)](translated-expander-gap.md#statement), applies to arbitrary Hermitian \(A\) with no operator-norm or radial bound, while its [global localization, equations (14)–(18)](translated-expander-gap.md#gauge-invariant-localization), has derivative and IMS constants depending only on the gap, ranks, and \(\Lambda\). Thus removing the hard radial bound from the numerical multiplication allowance does not change the geometric support or injectivity constants. Finite radial support is still retained for each individual form construction.

Consequently, rerunning the same finite-\(K\) construction and the same parameter optimization gives

\[
\begin{aligned}
S(\Sigma_K)&\ge S(\sigma_K)-\log(256n/q),\\
\langle H_{M,m}\rangle_{\Sigma_K}
&\le\langle H_{n,m}\rangle_{\sigma_K}
+C_{m,I}n^2 z^{1/7},
\qquad 1\le9q\le n,\quad K\ge K_0(m,I),
\end{aligned}
\tag{19}
\]

where the constant is independent of \(K,n,q\). Every \(\sigma_K\) still has finite radial support, and every \(\Sigma_K\) is produced by the established finite-support form construction. No recovery theorem for an unbounded-radius input and no convergence of output states is assumed.

For each fixed \(n,q\), insert (15) and (19) in the physical Gibbs variational principle. The resulting scalar lower bound holds for every \(K\ge K_0\). Let \(K\to\infty\), so only \(\widetilde d_K\) disappears. This proves the direct full-pressure inequality

\[
\boxed{\begin{aligned}
p_{n+q}
&\ge\left(\frac n{n+q}\right)^2
\left[p_n-C_{m,I}(q/n)^{1/7}\right]
-\frac{\log(256n/q)}{(n+q)^2},\\
(p_n-p_{n+q})_+
&\le C_{m,I}(q/n)^{1/7}
+\frac{\log(256n/q)}{(n+q)^2},
\qquad 1\le9q\le n .
\end{aligned}}
\tag{20}
\]

For the second line, the rank-normalization correction is at most \(C_{m,I}q/n\) by the uniform upper pressure bound, and this is absorbed into the displayed power because \(0<q/n\le1/9\). The result is uniform on the fixed inverse-temperature interval. It directly establishes (7), with limiting modulus \(C_{m,I}\delta^{1/7}\), and the fixed-additive property (2). The independent audit checks the cutoff-independent refinement in its final section.

Consequently the full-pressure continuity input is available from the existing physical recovery geometry. A global physical amplification with suitable error is still missing. Pressure differentiability, energy convergence at every requested temperature, mass removal, and the low-temperature coefficient remain separate open tasks.
