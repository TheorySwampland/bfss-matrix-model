# Gaussian conditional variational response

This branch read the complete entry, problem, [continuation instruction](continuation18.md), [rank task](rank-task18.md), [current rank response](rank-response18.md), and continuation-17 handoff. It owns only this message file. The completed proof–review pairs are starting material; no old source, canonical record, or commit is modified here.

The results below concern the actual regulated full-singlet Gibbs state and every countable Gaussian bin. They prove a combined physical inversion and dilation budget, an averaged conditional virial bound, the exact corner derivative relation, and an explicit surviving residual after a coherent corner dilation. They do not prove the sign of the complete retained rank defect.

## Setup

Let \(\rho=\rho_{N,m,\beta}\), \(d=N^2-1\), and use the countable Gaussian instrument of the current rank response. Its normalized branches and probabilities are \(\rho_j,p_j\). Write \(e=e_\epsilon\) for the exact IMS increase and \(H(p)\) for the finite bin entropy. The already established identities are

\[
\sum_jp_jT_j=T+e,\qquad
\sum_jp_j(V_j,M_j,F_j,\langle|F|\rangle_j)
=(V,M,F,\langle|F|\rangle),
\qquad
\sum_jp_jE_j=E+e.
\tag{1}
\]

The forgotten state \(\bar\rho\) is a mixture of physical unitaries, has finite energy and entropy, and satisfies \(S(\bar\rho)\ge S(\rho)\). Countable mixture inequalities therefore give

\[
S(\rho)-H(p)
\le\sum_jp_jS(\rho_j)\le S(\bar\rho)<\infty.
\tag{2}
\]

These inequalities use the Shannon entropy of countably many mixed bins. No differential entropy and no one-Kraus replacement of a mixed bin is used.

The exact Gibbs relative-entropy identity, with nonnegative terms and finite average, is

\[
\sum_jp_jD(\rho_j\Vert\rho)
=\beta e+S(\rho)-\sum_jp_jS(\rho_j)
\le\beta e+H(p).
\tag{3}
\]

In particular every positive-probability branch has finite relative entropy. Define the finite physical work allowance

\[
B_\epsilon=e+\beta^{-1}H(p).
\tag{4}
\]

## Physical unitary work

If \(U_j\) is a physical unitary for which the transformed branch has finite energy, entropy invariance gives

\[
D(\rho_j\Vert\rho)-D(U_j\rho_jU_j^*\Vert\rho)
=\beta\{E_j-\langle H\rangle_{U_j\rho_jU_j^*}\}.
\tag{5}
\]

Thus every nonnegative energy gain obtained from such a unitary is at most \(D(\rho_j\Vert\rho)/\beta\). Applying this branchwise and summing avoids an interchange between a countable variational minimum and entropy. It also permits an arbitrarily accurate minimizing sequence if a minimum has not yet been shown to exist.

Here the particular minimizing unitaries below do exist. Their countable mixture is a normal trace-one physical state. Its energy is at most \(E+e\). The common coercive inequality

\[
H_{N,m}\ge T_N+V_N+\tfrac12M_{N,m}-\frac{32d}{m^2}
\tag{6}
\]

then gives finite averaged separate kinetic, quartic, and mass moments. The standard linear Yukawa estimate gives finite averaged absolute Yukawa moment. Oscillator entropy control consequently gives finite entropy. There is no omitted exterior bin.

## Bosonic inversion

The unitary \(P\psi(X)=\psi(-X)\), acting as the identity on the fermion factor, commutes with the full gauge action. It preserves \(T,V,M\), reverses \(F\), and commutes with every Gaussian multiplier because \(Q(-X)=Q(X)\). It is a legitimate bosonic inversion on the physical space; no fermionic sign transformation is invoked.

Applying \(P\) precisely when \(F_j>0\), equations (3) and (5) give

\[
2\sum_jp_j(F_j)_+\le B_\epsilon.
\tag{7}
\]

This is an averaged conditional statement. It does not assert \(F_j\le0\) separately.

Full bosonic dilation changes the branch energy to

\[
q_j(s)=T_js^{-2}+V_js^4+M_js^2+F_js,\qquad s>0.
\tag{8}
\]

A nonzero normalizable state with finite form energy has \(T_j,M_j>0\). Thus \(q_j''(s)=6T_js^{-4}+12V_js^2+2M_j>0\), and the energy diverges at both endpoints. There is a unique positive minimizing scale.

The stronger coherent choice first inverts branches with positive Yukawa expectation and then dilates. Put

\[
q_j^-(s)=T_js^{-2}+V_js^4+M_js^2-|F_j|s,\qquad
I_j^-=q_j^-(1)-\min_{s>0}q_j^-(s).
\]

Its total gain is \(2(F_j)_++I_j^-\). A single use of the physical work budget proves

\[
\boxed{\sum_jp_j\{2(F_j)_++I_j^-\}\le B_\epsilon.}
\tag{9}
\]

The sign work and dilation work must share this allowance. Adding two independently saturated allowances would lose the stronger statement.

## Averaged conditional virial

For the original branches define

\[
g_j=-2T_j+4V_j+2M_j+F_j,\qquad
L_j=96T_j+27V_j+2M_j,\qquad
D_j=\max\{L_j,2|g_j|\}.
\tag{10}
\]

On \(1/2\le s\le3/2\), \(q_j''(s)\le L_j\). Evaluating at \(s=1-g_j/D_j\) gives \(I_j\ge g_j^2/(2D_j)\). Furthermore,

\[
\sum_jp_jD_j
\le100(T+e)+35V+6M+2\langle|F|\rangle.
\tag{11}
\]

Indeed \(D_j\le L_j+2|g_j|\), and the triangle inequality gives the coefficients on the right. Weighted Cauchy–Schwarz and equations (3)–(5) prove

\[
\sum_jp_j|g_j|
\le
\left[
2B_\epsilon\{100(T+e)+35V+6M+2\langle|F|\rangle\}
\right]^{1/2}.
\tag{12}
\]

For fixed mass and a compact positive inverse-temperature interval, take \(\epsilon=1/n\) and \(N>n\to\infty\). The established actual moment bounds give \(e\le C\), \(B_\epsilon\le C(1+\log n)\), and hence

\[
\sum_jp_j|g_j|\le CN\sqrt{1+\log n},\qquad
\sum_jp_j(F_j)_+\le C(1+\log n).
\tag{13}
\]

The parity-corrected derivative is \(g_j^-=g_j-2(F_j)_+\), so it has the same subplanar averaged bound. Equation (9) also permits a direct certificate using \(g_j^-\).

## Exact corner derivative

Let \(x=n/N\), \(\alpha=(n^2-1)/(N^2-1)\), and \(n\ge2\). Every branch is a full physical state, so the established Haar identities apply to it before any lower-corner operation. With \(V_{x,j}=xV_j+(1-x)W_j\), the naturally rescaled corner and its further dilation satisfy

\[
\alpha^{-1}E_{A,j}(s)
=T_js^{-2}+V_{x,j}s^4+M_js^2+\sqrt{x}\,F_js.
\tag{14}
\]

Consequently

\[
\frac{g_{A,j}}{\alpha}
=g_j+(1-x)
\left[4(W_j-V_j)-\frac{F_j}{1+\sqrt{x}}\right].
\tag{15}
\]

No conditional Gibbs virial identity was inserted. In particular, writing the original corner energy defect per \(\alpha\) as

\[
k_j=(1-x)(W_j-V_j)+(\sqrt{x}-1)F_j,
\]

one has the exact decomposition

\[
k_j
=\frac14\left(\frac{g_{A,j}}{\alpha}-g_j\right)
-\frac34(1-\sqrt{x})F_j.
\tag{16}
\]

Equation (13) controls the averaged \(g_j\), but conditional Yukawa sign control makes the last term predominantly nonnegative. Thus merely replacing the conditional full virial derivative by zero does not remove the interaction.

## Residual after corner work

Let \(q_{x,j}(s)\) denote the right-hand side of (14). If the corner dilation work per \(\alpha\) is \(G_{x,j}=q_{x,j}(1)-\min_sq_{x,j}(s)\), its surviving energy defect is exactly

\[
k_j-G_{x,j}
=\min_{s>0}q_{x,j}(s)-E_j.
\tag{17}
\]

Any retained sector or joint relative-entropy identity must pay for this same work once. It cannot retain the entire old output relative entropy and simultaneously subtract its extracted energy gain a second time.

There is a useful explicit upper bound on (17). Evaluate at the coherent scale \(s=x^{-1/6}\), where the quartic and Yukawa coefficients both equal \(x^{1/3}\). Direct substitution, without a virial identity, gives

\[
\boxed{
k_j-G_{x,j}
\le
(x^{1/3}-1)E_j
+(x^{-1/3}-x^{1/3})M_j
+(1-x)x^{-2/3}W_j.
}
\tag{18}
\]

The kinetic coefficient equals \(x^{1/3}\) at that scale as well, so all \(T,V,F\) terms combine into \(E_j-M_j\). After averaging,

\[
\sum_jp_j(k_j-G_{x,j})
\le
(x^{1/3}-1)(E+e)
+(x^{-1/3}-x^{1/3})M
+(1-x)x^{-2/3}W.
\tag{19}
\]

The same upper bound remains valid if the lower-corner optimization also permits bosonic inversion, because that enlarges its available unitary family. This does not say that inversion gives equality in (18).

For completeness the exact conditional virial rewrite for every positive \(s\) is

\[
\begin{aligned}
q_{x,j}(s)-E_j
={}&(s^{-1}-\sqrt{x}s^2)^2V_j\\
&+\left(s^2+\tfrac13s^{-2}-\tfrac43\sqrt{x}s\right)M_j\\
&+(1-x)s^4W_j\\
&+\left(\tfrac13s^{-2}+\tfrac23\sqrt{x}s-1\right)E_j\\
&+\tfrac13(\sqrt{x}s-s^{-2})g_j.
\end{aligned}
\tag{20}
\]

This follows by solving \(E_j=3V_j+2M_j+\tfrac32F_j-\tfrac12g_j\) for \(F_j\). The coefficient of \(M_j\) is nonnegative: at \(x=1\) it equals \((s-1)^2(3s^2+2s+1)/(3s^2)\), and reducing \(x\) increases it. The \(g_j\) coefficient vanishes at the scale used in (18). Formula (20) displays the remaining positive Gram contribution explicitly; its coefficient is not controlled by the small conditional virial error.

## Actual quartic lower bound

The new sharp lower bound in the current rank response passes this branch's independent algebraic check and the complete [quartic audit](gram-quartic-floor-check18.md), including the quantum inequality, constants, domain, and countable averaging.

For any branch with \(\bar Q_j=\langle Q\rangle_j\), the anisotropic oscillator floor

\[
T_N+\frac{N^2}{2}\operatorname{tr}(AQ)
\ge\frac d2\operatorname{tr}\sqrt A,\qquad A>0,
\]

optimized at \(\sqrt A=d\bar Q_j^{-1}/(2N^2)\), gives

\[
T_j\ge\frac{d^2}{8N^2}\operatorname{tr}(\bar Q_j^{-1}).
\tag{21}
\]

This proof needs neither gauge covariance nor zero first moments. A singular \(\bar Q_j\) is excluded by taking an arbitrarily large oscillator frequency in a null direction.

For \(Z>0\) in nine dimensions, Cauchy–Schwarz on its 36 eigenvalue pairs and the elementary upper bound on the corresponding inverse-pair sum give

\[
w(Z)[\operatorname{tr}(Z^{-1})]^2\ge2916,\qquad
w(\bar Q_j)\ge\frac{729d^4}{16N^4T_j^2}.
\tag{22}
\]

The conditional-mean variance identity, the Gaussian mean-square estimate, and Jensen's inequality then yield

\[
\langle w(Q)\rangle_\rho
\ge\frac{729d^4}{16N^4(T+e)^2}
-\frac{225}{4}\epsilon^2.
\tag{23}
\]

With \(a_N=N^2/(N^2-4)\), \(b_N=2/(N^2-4)\), the exact identity \(W_N=a_NN^2w(Q)-b_NV_N\) gives the stated positive planar lower bound at fixed mass. The isotropic oscillator scaling \(T/N^2\to9\omega/4\), \(w(Q)\to9/\omega^2\) saturates the leading constant and checks its normalization.

This result establishes that the actual \(W\) term in (18)–(20) cannot be dismissed as subplanar merely because conditioning has localized the Gram matrix. A lower bound on that one term does not determine the sign of the full retained rank expression, whose carrier and heat terms and output relative entropies remain present.

## Lower bound for the optimized residual

The same coherent rescaling gives a useful bound in the other direction, uniformly for every rank ratio. Set \(a=x^{1/3}\) and write \(s=x^{-1/6}t\). There is the exact factorization

\[
q_{x,j}(x^{-1/6}t)
=a\,q_j(t)
+(a^{-1}-a)M_jt^2
+(1-x)a^{-2}W_jt^4.
\tag{24}
\]

Here \(W_j\ge0\) because \(N>n\ge2\). Since \(q_j(t)\ge E_j-I_j\), minimization yields

\[
k_j-G_{x,j}\ge-(1-a)E_j-aI_j.
\tag{25}
\]

Together with (19), its averaged version gives an explicit two-sided interval:

\[
\begin{aligned}
-(1-a)(E+e)-aB_\epsilon
&\le\sum_jp_j(k_j-G_{x,j})\\
&\le-(1-a)(E+e)
+(a^{-1}-a)M+(1-x)a^{-2}W.
\end{aligned}
\tag{26}
\]

If the lower-corner optimization also permits inversion, replace \(q_j\) in (24) by \(q_j^-\). Its full-rank minimum is \(E_j-\{2(F_j)_++I_j^-\}\), and the combined budget (9) proves exactly the same lower bound. Thus the interval remains valid for that larger unitary family. This controls the surviving energy contribution explicitly but does not bound the surviving charged-sector free-entropy combination.

## Independent review

The complete [inversion and dilation audit](gaussian-inversion-check18.md) confirms the common work budget and every residual identity above, including (24)–(26). It also retains the exact output relative-entropy remainder and sharpens the averaged original derivative bound to \(\sum_jp_j|g_j|\le\sqrt{40K B_\epsilon}\), where \(K=T+V+M+e\). The [separate corner algebra check](gaussian-corner-inversion-check18.md) confirms the distinction between full inversion work \(2(F_j)_+\) and corner inversion work per \(\alpha\), \(2\sqrt{x}(F_j)_+\).

The complete [quartic audit](gram-quartic-floor-check18.md) also proves a weaker universal, dilation-invariant bound \((T/N^2)^2(W/N^2)\ge c_N\), with \(c_N\to4\), by a transverse oscillator and Hardy argument. Its equations (21)–(25) use that bound after a preliminary full physical dilation to obtain an explicit sufficient condition for a positive optimized corner-energy residual. This branch independently read and checked the entire proof, including the convex averaging function and its uniform rank-ratio error. That condition is relative to the kinetic mean; its validity in the requested mass-removal and low-temperature limits is not established.

All 26 equation tags, mathematical delimiter pairs, local links, and whitespace in this response were checked. Direct numerical substitutions confirm the exact algebraic identities (20) and (24); the displayed derivations and independent proofs supply their justification.

## Current boundary

Equations (9), (13), (15), and (26) are new quantitative consequences for this actual-state route. The variational allowance is global over all countable branches; the explicit two-sided corner residual still contains the mass and Gram terms. The full prescribed pressure or energy rank limit, regulator removal, and exact low-temperature coefficient are not proved here.

## Conditional source assembly

The parent assigned a separate durable proof, now written as [conditional corner energy floor](../work/conditional-corner-energy-floor.md). Its 26 numbered equations prove the finite-rank transverse-oscillator/Hardy floor, the general finite or countable physical-ensemble estimate, and the uniform Gaussian work-error corollary. The original full energy remains the reference throughout. Its chosen optimization class can be scalar dilation alone or inversion followed by dilation.

The inversion extension received a separate complete check in [inversion audit](gaussian-inversion-check18.md), equations (42)–(52), which this branch read in full. The starred physical minimum has energy \(e_j-b_j\), preserves \(t_j^2w_j\), and leaves the optimized corner minimum unchanged after rescaling its argument. The same bound on the starred kinetic mean applies. The residual correction is exactly \(-x\bar b\); it does not confuse the full inversion factor with the corner factor \(\sqrt{x}\).

The [complete assembled review](../work/conditional-corner-energy-floor-review.md) passes all 26 equations, the finite-\(W\) Haar extension, inversion factors, and countable averaging. This branch read that review in full. The parent independently read and rederived the complete source as well. The Gaussian companion now exists and is crosslinked.

The root accepted the separately reviewed [matrix Gram Hardy theorem](../work/matrix-gram-hardy.md). Its constant \(\widehat c_N=(729/16)[N/(N+2)](1-11/N^2)^4\), valid at \(N\ge4\), is now cited in a narrow unnumbered corollary after equation (8). The conditional proof allows the maximum of the two established constants, retaining the original \(N=3\) value. The resulting large-rank constant tends to \(729/16\). The independent reviewer completed the final citation and substitution check, recorded under “Imported constant.” This branch read that update in full. No new audit of the root-owned determinant proof was duplicated, and the earlier floor message was left unchanged.

The proof–review pair is complete and frozen. The source has 26 numbered equations and the narrow imported corollary; both files passed the final delimiter, control-character, whitespace, and local-link/anchor checks. The source has 378 lines and the review 140 lines. This branch wrote only the new source and its owned message; its reviewer wrote only the new review. No canonical file or commit was changed.
