# Gaussian pressure audit

This message owns the independent pressure-accounting audit requested in continuation 18. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [coordination](continuation18.md), [rank task](rank-task18.md), [rank response](rank-response18.md), and [continuation-17 handoff](../work/continuation17-handoff.md) were read. The completed overlap proof is used as an input and is not repeated. The Gaussian instrument and cut-entropy construction have separate reviewers; the accounting below explicitly states the instrument facts it uses. No durable work source, canonical file, or commit is owned here.

**Verdict:** the arbitrary-state pressure identity, the sign of the conditional relative-entropy correction, and the claimed uniform averaged transfer of \(\mathcal K\) are correct. The positive joint transfer also has the claimed sign. The subsequently received [joint audit](gaussian-joint-response18.md), read in full, gives a further actual-Gibbs sharpening that also passes: every forgotten marginal entropy gain is at most \(\beta e_\epsilon\), and both the sector and joint relative entropy lose at most \(\beta(1-\alpha)e_\epsilon\) on average. These signs preserve the existing leading penalty. Every newly favorable transfer term is at most \(O(1+\log n)\), so no new leading negative bound for the complete pressure defect follows solely from them.

## State and parameter

Fix \(N>n\ge2\), positive \(m\), and \(\beta\) in a compact positive interval. Write

\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
\alpha=d_n/d,\qquad
\gamma=\frac{n(n-1)}{N(N-1)},\qquad x=n/N,
\qquad \Pi_r=\frac{\log Z_{r,m}^s(\beta)}{r^2-1}.
\tag{1}
\]

Let \(\rho\) be the actual rank-\(N\) full-singlet Gibbs state. In the arbitrary-state identities, \(\sigma\) is an even density supported on the same full-singlet space, with finite separate kinetic, quartic, mass, absolute Yukawa, and radial fourth moments. These hypotheses imply finite color-cut entropies and finite dilated corner energy. They hold for every occupied pre-dilation Gaussian bin and are integrable over the bins. An arbitrary finite mean physical energy alone is not substituted for the radial fourth moment.

Use the natural corner dilation, and write \(E[\sigma]\) for the full rank-\(N\) energy, \(E_A[\sigma]\) for its dilated rank-\(n\) corner energy, and

\[
\Delta E[\sigma]=(1-x)\langle\mathcal D_{N,x}\rangle_\sigma.
\]

The existing exact Haar energy identity, applicable to these full physical states, is

\[
\frac{E_A[\sigma]}{\alpha}=E[\sigma]+\Delta E[\sigma].
\tag{2}
\]

No Gibbs virial identity is needed for (2). All corner and full energies retain the original mass, inverse temperature, and Hamiltonian normalization.

Let \(S_A,S_N,S_D,h=S_{D_A}\) denote the relevant entropies of \(\sigma\). The corner dilation does not change \(S_A\). For its charge law \(p_\lambda\), write \(H_{\rm ch}=H(p_\lambda)\), \(L_A=\sum_\lambda p_\lambda\log d_\lambda\), and use the original multiplicity Gibbs references in \(R_{\rm sec}\). The exact entropy expression for the two overlap gaps is

\[
J=S_A-h-\gamma S_N+\gamma S_D.
\tag{3}
\]

The pressure accounting uses this entropy identity, rather than a fresh proof of the overlap inequality.

## Arbitrary-state identity

The sector decomposition gives

\[
\begin{aligned}
S_A&=H_{\rm ch}+L_A+\sum_\lambda p_\lambda S(\widehat\sigma_\lambda),\\
R_{\rm sec}
&=\beta E_A-\sum_\lambda p_\lambda S(\widehat\sigma_\lambda)
+\sum_\lambda p_\lambda\log Z_\lambda^{\rm mult},\\
a_\lambda&=\log Z_\lambda^{\rm mult}-\log d_\lambda-\log Z_n^s.
\end{aligned}
\tag{4}
\]

All sums in (4) are finite. Finite \(S_A\) controls \(H_{\rm ch}\), \(L_A\), and the mean multiplicity entropy. A common lower bound on the ambient sector Hamiltonians and finite corner form energy give integrability of the sector energies. Sector Gibbs variational bounds and \(d_\lambda Z_\lambda^{\rm mult}\le Z_n^a\) then give absolute integrability of the sector partition logarithms, exactly as in the existing countable-charge argument.

Consequently

\[
\sum_\lambda p_\lambda a_\lambda+2L_A-R_{\rm sec}
=S_A-H_{\rm ch}-\beta E_A-\log Z_n^s.
\tag{5}
\]

Define the retained expression on this state by the same formula as for the actual Gibbs input:

\[
\mathcal K[\sigma]
=\frac{\sum_\lambda p_\lambda a_\lambda+2L_A-R_{\rm sec}}{d_n}
+\frac{\beta\Delta E[\sigma]}d-\frac{J}{\gamma d}.
\tag{6}
\]

Substituting (2), (3), and (5) gives the exact identity

\[
\boxed{
\begin{aligned}
\mathcal K[\sigma]+e_{N,n}[\sigma]
&=\frac{S(\sigma)-\beta E[\sigma]}d-\Pi_n,\\
e_{N,n}[\sigma]
&=\frac{H_{\rm ch}}{d_n}
+\left(\frac1{\gamma d}-\frac1{d_n}\right)S_A
-\frac{h}{\gamma d}+\frac{S_D}{d}.
\end{aligned}
}
\tag{7}
\]

In particular the quartic/Yukawa compression term cancels exactly against the corresponding part of \(E_A/\alpha\). The remainder \(e_{N,n}[\sigma]\) is not asserted to be nonnegative.

The reference \(\rho\) is faithful on the physical singlet space. Therefore

\[
D(\sigma\Vert\rho)=\beta E[\sigma]-S(\sigma)+\log Z_N^s,
\]

and (7) is equivalent to

\[
\boxed{
\Pi_N-\Pi_n
=\mathcal K[\sigma]+e_{N,n}[\sigma]
+\frac{D(\sigma\Vert\rho)}d.
}
\tag{8}
\]

The relative entropy in (8) has a positive sign. A conditioned physical state is an admissible variational state; it is not itself an exact Gibbs state at the prescribed parameters.

## Gaussian average

Use the original, pre-dilation binned Gaussian states \(\rho_j\) from the rank response, with bin probabilities \(p_j\), forgotten state \(\bar\rho=\sum_jp_j\rho_j\), and exact IMS increase \(e_\epsilon\). Set

\[
H_J=H(p_j),\qquad
\delta S_L=\sum_jp_jS((\rho_j)_L)-S(\rho_L).
\]

The instrument inputs required below are

\[
\begin{gathered}
\sum_jp_jE[\rho_j]=E[\rho]+e_\epsilon,\qquad
\sum_jp_j\Delta E[\rho_j]=\Delta E[\rho],\\
\sum_jp_jE_A[\rho_j]=E_A[\rho]+\alpha e_\epsilon,\qquad
-H_J\le\delta S_L\le E_\epsilon
\quad\hbox{for every color cut }L.
\end{gathered}
\tag{9}
\]

The second equality concerns a multiplication observable; it includes the signed Yukawa term. The third follows from the first two and (2), not from an unproved independent corner IMS formula. The scalar dilation in the definition of the corner does not change these cut entropies.

The Gaussian multipliers commute with the fixed corner charge projectors. Let \(I_{J\lambda}\) denote the classical mutual information between the bin and the corner charge in their joint law. Charge probabilities, mean carrier entropy, and mean sector partition logarithms are unchanged after averaging, whereas

\[
\delta H_{\rm ch}
=\sum_jp_jH(p_{\lambda|j})-H(p_\lambda)
=-I_{J\lambda},
\qquad 0\le I_{J\lambda}\le H_J.
\tag{10}
\]

The finite sector identity (4) consequently gives

\[
\delta R_{\rm sec}
:=
\sum_jp_jR_{{\rm sec},j}-R_{\rm sec}
=\beta\alpha e_\epsilon-\delta S_A+\delta H_{\rm ch}.
\tag{11}
\]

Thus

\[
\boxed{
\delta\mathcal K
=-\frac{\beta e_\epsilon}{d}
+\frac{\delta S_A-\delta H_{\rm ch}}{d_n}
-\frac{\delta J}{\gamma d}.
}
\tag{12}
\]

The bound in the rank response follows without an extra factor of two. Indeed \(\delta S_A-\delta H_{\rm ch}\in[-H_J,E_\epsilon+H_J]\), and (3) gives

\[
\begin{aligned}
\delta J&=\delta S_A-\delta h-\gamma\delta S_N+\gamma\delta S_D,\\
|\delta J|&\le(1+\gamma)(H_J+E_\epsilon).
\end{aligned}
\tag{13}
\]

Each difference of two quantities in \([-H_J,E_\epsilon]\) has absolute value at most \(H_J+E_\epsilon\). Combining (12)–(13),

\[
|\delta\mathcal K|
\le\frac{\beta e_\epsilon}{d}
+(H_J+E_\epsilon)
\left(\frac1{d_n}+\frac{1+\gamma}{\gamma d}\right).
\tag{14}
\]

This is uniform over all \(N>n\ge2\). In particular,

\[
\frac1{\gamma d}
=\frac{N}{n(n-1)(N+1)}
\le\frac2{n^2},
\qquad
\frac1{d_n}\le\frac4{3n^2}.
\tag{15}
\]

At \(\epsilon=1/n\), the actual Gibbs moment gives \(e_\epsilon\le Cn^2/N^2\le C\), and the two entropy costs are \(O(1+\log n)\). Equations (14)–(15) prove the claimed \(O((1+\log n)/n^2)\) transfer, with no lower bound on \(n/N\).

## Entropy remainder

The coefficient multiplying \(S_A\) in (7) is explicitly

\[
a_{N,n}^{\rm ent}
:=\frac1{\gamma d}-\frac1{d_n}
=\frac{N-n}{n\,d_n(N+1)}\ge0.
\tag{16}
\]

Consequently

\[
\delta e_{N,n}
=\frac{\delta H_{\rm ch}}{d_n}
+a_{N,n}^{\rm ent}\delta S_A
-\frac{\delta h}{\gamma d}+\frac{\delta S_D}{d}.
\tag{17}
\]

The one-sided bounds directly available from (9)–(10) are

\[
-\frac{H_J+E_\epsilon}{\gamma d}-\frac{H_J}{d}
\le\delta e_{N,n}
\le
a_{N,n}^{\rm ent}E_\epsilon
+\frac{H_J}{\gamma d}+\frac{E_\epsilon}{d}.
\tag{18}
\]

In particular \(|\delta e_{N,n}|=O((1+\log n)/n^2)\). The existing \(O(1/n)\) entropy remainder for the actual Gibbs input therefore also controls the averaged branch remainder. It is unnecessary, and would be unjustified, to assign the original rank-uniform occupation constant to every rare branch separately.

The average relative entropy to the actual physical Gibbs reference is

\[
\mathfrak D
:=\sum_jp_jD(\rho_j\Vert\rho)
=\beta e_\epsilon-\delta S_N,
\qquad 0\le\mathfrak D\le\beta e_\epsilon+H_J.
\tag{19}
\]

Averaging (8), or adding (12) and (17), proves both forms of the exact pressure accounting:

\[
\boxed{
\begin{aligned}
\Pi_N-\Pi_n
&=\sum_jp_j\{\mathcal K[\rho_j]+e_{N,n}[\rho_j]\}
+\frac{\mathfrak D}{d},\\
\delta(\mathcal K+e_{N,n})&=-\frac{\mathfrak D}{d}\le0.
\end{aligned}
}
\tag{20}
\]

All sums are finite before these subtractions. Original charge-logarithm integrability is inherited on average from unchanged charge probabilities; average cut entropy is finite by (9); average energy is finite by (9). Equation (19) then supplies finite average Gibbs relative entropy.

At \(N=n\), treated separately without evaluating the displayed compression observable at a removable singularity, \(J=H_{\rm ch}=e_{n,n}=0\), \(\mathcal K[\sigma]=-D(\sigma\Vert\rho_n)/d_n\), and (8), (20) reduce to zero. The nontrivial formulas above require \(N>n\ge2\), hence \(N\ge3\); they contain no \(N=2\) denominator problem.

## Joint transfer

The selected boundary reference must be the actual conditional boundary multiplicity state in each bin. With that choice, the already established singlet cut identity gives, state by state,

\[
R_{\rm joint}
=R_{\rm sec}+I(A:B)-H_{\rm ch}-2L_A.
\tag{21}
\]

Average preservation of \(L_A\), together with (11), yields

\[
\delta R_{\rm joint}
=\beta\alpha e_\epsilon+\delta S_B-\delta S_N.
\tag{22}
\]

Using the original unconditioned boundary reference for all selected bins would change (21) and add a boundary relative-entropy term. That substitution is not made here.

Write

\[
\Delta_L=S(\bar\rho_L)-S(\rho_L),\qquad
\chi_L=S(\bar\rho_L)-\sum_jp_jS((\rho_j)_L).
\]

Then \(\delta S_L=\Delta_L-\chi_L\), \(0\le\Delta_L\le E_\epsilon\), and \(0\le\chi_L\le H_J\). For the classical-bin state with quantum factors \(A,B\),

\[
\chi_N-\chi_B=I(J:A\mid B)\ge0.
\tag{23}
\]

The forgotten full state is physical and has energy \(E[\rho]+e_\epsilon\). Its exact Gibbs relative entropy is therefore

\[
D(\bar\rho\Vert\rho)=\beta e_\epsilon-\Delta_N\ge0.
\tag{24}
\]

Substitution into (22) proves the proposed positive direction:

\[
\boxed{
\delta R_{\rm joint}+\beta(1-\alpha)e_\epsilon
=D(\bar\rho\Vert\rho)+\Delta_B+I(J:A\mid B)\ge0.
}
\tag{25}
\]

The right side is not only nonnegative: it is at most
\(\beta e_\epsilon+E_\epsilon+H_J\), since \(D(\bar\rho\Vert\rho)\le\beta e_\epsilon\). This upper bound is relevant when assessing its possible leading-order use.

## Actual Gibbs sharpening

Equations (3), (8), (13), (17), and (18) in the [joint audit](gaussian-joint-response18.md) pass the independent check. The new input beyond the original pointer estimate is the same continuous ensemble of product phase unitaries. Its global Holevo information is \(\Delta_N\), while its Holevo information after restriction to \(L\) is \(\Delta_L\): each individual global or local output is unitarily equivalent to the corresponding input. Relative-entropy monotonicity applied to this ensemble gives

\[
0\le\Delta_L\le\Delta_N\le\beta e_\epsilon.
\]

The final inequality is precisely (24). All entropies are already finite from the original oscillator moment and the finite-energy forgotten output; this argument does not identify a continuous outcome's differential entropy with a discrete label entropy.

Thus every preceding estimate using the upper bound \(E_\epsilon\) for a forgotten entropy gain can use
\[
B_\epsilon=\min\{E_\epsilon,\beta e_\epsilon\}
\]
instead. In particular the all-rank absolute transfers (14) and (18) retain their logarithmic label term, but their forgotten-entropy term is bounded at \(\epsilon=1/n\). The exact pressure identities (7), (8), and (20) are unchanged.

## Weighted penalty

Let \(0\le\theta\le\alpha\) be either of the allowed overlap-compensation coefficients. Put

\[
\mathcal R_\theta=(1-\theta)R_{\rm sec}+\theta R_{\rm joint}.
\]

Charge measurement is a channel on the corner, so Holevo data processing gives

\[
\chi_A-I_{J\lambda}\ge0.
\tag{26}
\]

Equivalently this difference is the average multiplicity Holevo information conditional on the charge label. The carrier is maximally mixed in every invariant corner block and adds no independent bin information at fixed charge.

Equations (11), (22), and (24) give a useful exact decomposition:

\[
\boxed{
\begin{aligned}
\delta\mathcal R_\theta
={}&
\beta(\alpha-\theta)e_\epsilon-(1-\theta)\Delta_A\\
&+(1-\theta)(\chi_A-I_{J\lambda})\\
&+\theta\bigl[D(\bar\rho\Vert\rho)+\Delta_B+I(J:A\mid B)\bigr].
\end{aligned}
}
\tag{27}
\]

Every displayed term except the forgotten corner entropy term has a nonnegative sign. In particular,

\[
\delta\mathcal R_\theta
\ge\beta(\alpha-\theta)e_\epsilon-(1-\theta)E_\epsilon
\ge-(1-\theta)E_\epsilon.
\tag{28}
\]

The condition \(\theta\le\alpha\), available from the completed overlap theorem, is used in the final inequality. Before the actual-Gibbs sharpening, this already shows an \(O(1+\log n)\) lower-transfer loss. With \(\Delta_A\le\Delta_N\), a stronger exact regrouping is

\[
\boxed{
\begin{aligned}
\delta\mathcal R_\theta+\beta(1-\alpha)e_\epsilon
={}&D(\bar\rho\Vert\rho)\\
&+(1-\theta)\bigl(\Delta_N-\Delta_A+\chi_A-I_{J\lambda}\bigr)\\
&+\theta\bigl(\Delta_B+I(J:A\mid B)\bigr)\ge0.
\end{aligned}
}
\]

This identity is valid for every \(0\le\theta\le1\); the restriction \(\theta\le\alpha\) is not needed for this particular regrouping. At \(\theta=0\) it proves the new sector direction in the joint audit, and at \(\theta=1\) it is (25). Therefore the weighted penalty loses at most \(\beta(1-\alpha)e_\epsilon\), uniformly \(O(1)\) at \(\epsilon=1/n\), even though selected boundary states change. After division by \(d_n\), the sharper moment estimate \(e_\epsilon\le Cn^2/N^2\) makes the possible loss \(O(N^{-2})\), hence uniformly \(O(n^{-2})\).

The full improved numerator also contains \(-\theta H_{\rm ch}\). If
\(\mathcal P_\theta=\mathcal R_\theta+\theta H_{\rm ch}\), then (10) and (27) give

\[
\delta\mathcal P_\theta
\ge
-(1-\theta)E_\epsilon-\theta H_J.
\tag{29}
\]

The actual-Gibbs sharpening improves (29) further to
\[
\delta\mathcal P_\theta\ge-\beta(1-\alpha)e_\epsilon-\theta H_J.
\]
The favorable sign for \(R_{\rm joint}\) alone must not be applied to the entire numerator while omitting this charge-information change.

## Sign and remaining estimate

For clarity, define the exact nonnegative transfer contribution

\[
\mathcal G_\theta
=
\beta(\alpha-\theta)e_\epsilon
+(1-\theta)(\chi_A-I_{J\lambda})
+\theta\bigl[D(\bar\rho\Vert\rho)+\Delta_B+I(J:A\mid B)\bigr].
\]

It satisfies

\[
0\le\mathcal G_\theta
\le \beta\alpha e_\epsilon+H_J+\theta E_\epsilon
=O(1+\log n).
\tag{30}
\]

Thus these positive transfer terms produce at most an \(O((1+\log n)/n^2)\) normalized gain. They cannot, from the present inequalities alone, compensate a surviving term of order \(n^2\) in the original charge/interaction numerator. This is a scale statement about the proved transfer bounds, not an obstruction to a subsequent conditional dynamical estimate.

More explicitly, let \(\eta\) be the overlap coefficient called \(\phi\) or \(\psi\), so \(\theta=\alpha\eta/\gamma\), and use the exact branch Cartan entropy in the established upper bound

\[
\begin{aligned}
\mathcal U[\sigma]
={}&\frac{
\sum_\lambda p_\lambda a_\lambda+2(1-\theta)L_A
-\mathcal R_\theta-\theta H_{\rm ch}+2\theta h
}{d_n}\\
&+\frac{\beta\Delta E[\sigma]}d
-\frac{1-\eta}{\gamma d}J_C,
\qquad \mathcal K[\sigma]\le\mathcal U[\sigma].
\end{aligned}
\tag{31}
\]

All charge-linear and interaction expectations in (31) are preserved on average. Consequently (27) gives the exact change

\[
\delta\mathcal U
=-\frac{\mathcal G_\theta}{d_n}
+\frac{(1-\theta)\Delta_A+\theta I_{J\lambda}+2\theta\delta h}{d_n}
-\frac{1-\eta}{\gamma d}\delta J_C.
\tag{32}
\]

There is no sign for the last two groups as a whole. Their magnitude is \(O((1+\log n)/n^2)\): the four-entropy expression for \(J_C\) gives \(|\delta J_C|\le2(H_J+E_\epsilon)\), and \(-H_J\le\delta h\le E_\epsilon\). Equation (32) identifies the favorable information term and the terms that prevent assigning its sign to the complete bound. It does not establish \(\mathcal U[\rho]\le o(1)\), or an upper bound of that form for its conditional average.

The bounded individual and weighted lower-transfer losses are genuine improvements: negative relative-entropy penalties in (31) can be retained without a logarithmic loss from the forgotten entropy gain. They still do not give a sign for \(\delta J_C\), the complete expression (32), or its original value. The favorable information terms are themselves subplanar, rather than a proved extensive compensation.

The exact result at the pressure level remains (20): the averaged complete variational expression lies below the original one by a nonnegative, controlled conditioning cost. To prove the requested rank theorem, one still needs an independent upper bound on that conditional average, using the actual conditional interaction and charged corner structure. Conditional full-Gibbs virial control and conditional extracted corner work may enter such a bound; the transfer identities alone do not provide it.

The accounting in this audit applies directly to the original Gaussian bins. The optimized full-rank branch outputs used to prove a work bound have finite physical energy and entropy, which suffices for Gibbs optimality. Applying the fourth-moment-dependent rank transfer to their countable remixture would additionally require an integrable post-dilation radial fourth moment; it is not inferred merely from a finite mean physical energy.

## Review record

An additional independent algebra check of (7), (8), (12), and (14) passed using the stated definitions only, without repeating the completed overlap proof. The parent joint audit was subsequently read in full; its actual-Gibbs sharpening and its arbitrary-state identities (17)–(18) also pass, with the finite-moment and physical-support hypotheses retained. No file besides this owned message was written by this audit branch.

## Assembled conditional comparison audit

The new [assembled conditional corner comparison](rank-response18.md#assembled-conditional-corner-comparison) passes the coefficient, sign, countable-reference, and conditioning-allowance checks. This section audits only that integration; the completed overlap and Gaussian transfer proofs are inputs. One wording correction is needed in the assembled statement: embedded \(SU(n)\)-singlet support belongs to the jointly transformed state on \(A\otimes B\). Its corner marginal is generally charged and is only \(SU(n)\)-invariant. Replace “the corner output has embedded corner-singlet support” by “the joint output after the corner operation has embedded \(SU(n)\)-singlet support.”

For an original physical Gaussian branch, set \(k_j=\Delta E[\rho_j]\) and apply (31) with \(\theta=\vartheta\), \(\eta=\phi\). The additional scalar corner dilation, optionally composed with bosonic inversion, is a unitary commuting with the corner gauge action. It therefore acts on each corner charge sector as \(I_{V_\lambda}\otimes U_{j,\lambda}\). It preserves the branch charge law, carrier, sector entropies, joint entropy, boundary marginal, and each conditional boundary multiplicity state. The reference \(\mathcal T_j\) used for the joint relative entropy is the branch's own reference and remains fixed in this local step; references belonging to different bins need not coincide.

Write \(E_{A,j}^{\rm out}=E_{A,j}-\alpha G_j\). The identity transformation is among the choices, so \(G_j\ge0\). Both retained relative entropies lose the same quantity, and their weights sum to one:

\[
\begin{aligned}
R_{{\rm sec},j}-R_{{\rm sec},j}^{\rm out}
&=R_{{\rm joint},j}-R_{{\rm joint},j}^{\rm out}
=\beta\alpha G_j,\\
-\frac{R_{\vartheta,j}}{d_n}+\frac{\beta k_j}{d}
&=-\frac{R_{\vartheta,j}^{\rm out}}{d_n}
+\frac{\beta(k_j-G_j)}d,
\qquad \frac{\alpha}{d_n}=\frac1d.
\end{aligned}
\tag{33}
\]

There is no extra factor \(\vartheta\), \(\alpha\), or bin entropy multiplying the extracted work. The work is counted once through (33). In particular, the full input penalty cannot also be retained beside the new output penalty.

Countable finiteness holds before using (33) as a difference of finite quantities. If \(\underline e_n\) is the common lower bound of the ambient rank-\(n\) Hamiltonian, then

\[
0\le\alpha G_j
=E_{A,j}-E_{A,j}^{\rm out}
\le E_{A,j}-\underline e_n.
\tag{34}
\]

The last quantity has finite mean over the original bins. Each occupied output has finite corner form energy, and the common lower bound makes the output corner energies absolutely integrable. The unchanged charge law preserves the already absolutely integrable sector partition logarithms. The corner and multiplicity entropies are unchanged, so the sector Gibbs identity gives finite \(R_{{\rm sec},j}^{\rm out}\) without a subtraction of infinities. Charge coherence and conditional multiplicity mutual information are likewise unchanged by this equivariant local unitary. Their decomposition with \(R_{\rm sec}^{\rm out}\) therefore gives finite \(R_{{\rm joint},j}^{\rm out}\). The nonfaithful boundary reference presents no new support issue: the operation is the identity on its boundary factor, and the corner Gibbs factor remains faithful. With finiteness established, (33) and nonnegativity give

\[
0\le\sum_jp_jR_{\vartheta,j}^{\rm out}
\le\sum_jp_jR_{\vartheta,j}<\infty,
\qquad
\beta\alpha\sum_jp_jG_j
\le\sum_jp_jR_{\vartheta,j}<\infty.
\tag{35}
\]

These conclusions use no fourth-radius moment for a remixture of the optimized outputs. The overlap and Haar identities are applied only to the original physical branches; the outputs enter only the finite fixed-reference identities above.

The original branch values of \(h_j\), \(H_j\), \(J_{C,j}\), and \(k_j\) must be retained in the assembled right-hand side. The charge-linear quantities satisfy \(\sum_jp_j\langle a_\lambda\rangle_j=\langle a_\lambda\rangle_\rho\) and \(\sum_jp_jL_{A,j}=L_A\). The conditional label term is exactly \(-\vartheta\sum_jp_jH_j\); it cannot be replaced by \(-\vartheta H_{\rm ch}[\rho]\) without its bin–charge information correction. Thus averaging (31) after (33) gives precisely the proposed right-hand side before the conditioning allowance.

For the final transfer, put \(B_\epsilon=\min(E_\epsilon,\beta e_\epsilon)\) and define the explicit allowance

\[
\begin{aligned}
C_{\rm cond}
&=\frac{\beta e_\epsilon}{d}
+(H_J+B_\epsilon)
\left[\frac1{d_n}+\frac{1+\gamma}{\gamma d}\right],\\
\mathcal K[\rho]
&\le\sum_jp_j\mathcal K[\rho_j]+C_{\rm cond}
\le\sum_jp_j\mathcal U_j^{\rm out}+C_{\rm cond}.
\end{aligned}
\tag{36}
\]

Here \(\mathcal U_j^{\rm out}\) denotes (31) after the exact substitution (33), with all other quantities kept at the original branch. Equation (14), with the actual-Gibbs entropy sharpening, proves (36). At \(\epsilon=1/n\), \(C_{\rm cond}=O_{m,I}((1+\log n)/n^2)\) uniformly over \(N>n\ge2\). One may define \(\epsilon_{\rm cond}=C_{\rm cond}\); alternatively, the sufficient exact choice is \((-\delta\mathcal K)_+\le C_{\rm cond}\). The statement is not valid by choosing an arbitrary smaller number merely because it lies in \([0,C_{\rm cond}]\), and \(\epsilon_{\rm cond}\) is not the signed exact difference \(-\delta\mathcal K\). The parent's explicit convention that the allowance may equal the displayed positive bound is adequate.

Finally, \(\sum_jp_jh_j\le h[\rho]+B_\epsilon\le\Lambda(n-1)+B_\epsilon\), so the claimed averaged Cartan estimate has the correct constant. The residual interval is applied to the same \(k_j-G_j\) as in (33), including the optional inversion convention already established in the variational response. This is a valid all-rank upper comparison for the original \(\mathcal K[\rho]\); it does not assign a vanishing upper bound to its remaining charge, heat, output-relative-entropy, mass, and Gram combination.

An additional independent integration check agrees with (33)–(35) and identifies the same joint-support wording correction.

## Conditional virial constant check

The constants \(19\), \(38\), and \(40\) in equation (32) of [Gaussian Gram conditioning](../work/gaussian-gram-conditioning.md#physical-conditional-work) pass an independent check. This check uses the established physical positivity and shared work budget only.

For every occupied original bin, write \(P_j=T_j+V_j+M_j>0\). Physical massless positivity for the branch and its bosonic inversion gives \(|F_j|\le T_j+V_j\). Hence \(g_j^-=-2T_j+4V_j+2M_j-|F_j|\) lies in \([-3P_j,4P_j]\). On \(3/4\le s\le5/4\),

\[
(q_j^-)''(s)
\le\frac{512}{27}T_j+\frac{75}{4}V_j+2M_j
\le19P_j,
\qquad
1-\frac{g_j^-}{19P_j}
\in\left[\frac{15}{19},\frac{22}{19}\right]
\subset\left[\frac34,\frac54\right].
\tag{37}
\]

Thus the entire segment from \(1\) to the trial point remains in the interval on which the second derivative is bounded. Taylor's inequality gives

\[
q_j^-\!\left(1-\frac{g_j^-}{19P_j}\right)
\le q_j^-(1)-\frac{(g_j^-)^2}{38P_j},
\qquad
I_j^-\ge\frac{(g_j^-)^2}{38P_j}.
\tag{38}
\]

For the constant \(40\), put \(S=\sum_jp_jP_j=T+V+M+e_\epsilon\), \(U=\sum_jp_jI_j^-\), and \(A=2\sum_jp_j(F_j)_+\). These are finite and nonnegative: \(S\) is the established mean form moment, and the shared budget gives \(U+A\le B_\epsilon\). Also \(A\le2S\). Since \(g_j=g_j^-+2(F_j)_+\), Cauchy–Schwarz, (38), and \(A^2\le2SA\) imply

\[
\begin{aligned}
\sum_jp_j|g_j|
&\le\sqrt{38SU}+A\\
&\le\sqrt S\bigl(\sqrt{38}\sqrt U+\sqrt2\sqrt A\bigr)\\
&\le\sqrt{40S(U+A)}
\le\sqrt{40B_\epsilon\,[T+V+M+e_\epsilon]}.
\end{aligned}
\tag{39}
\]

This uses the single shared budget for \(U+A\); assigning \(B_\epsilon\) separately to each term would lose the stated constant. All denominators in (38) are positive, and each branch has finite form moments. The countable Cauchy–Schwarz step follows first on finite sets of occupied bins and then by monotone convergence of the nonnegative sums. It needs no uniform branch bound, exact branch virial identity, or post-dilation fourth radial moment. At \(\epsilon=1/n\), \(S=O_{m,I}(N^2)\) and \(B_\epsilon=O_{m,I}(1+\log n)\), giving the source's stated \(O_{m,I}(N\sqrt{1+\log n})\) estimate.
