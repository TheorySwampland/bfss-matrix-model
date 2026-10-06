# Gaussian joint countable transfer

The countable sector and full joint transfers in [rank response 18](rank-response18.md) pass the audit below. Each selected branch must use its own charge probabilities and its own actual conditional boundary state in the joint reference. The stronger positive joint identity is valid for the actual full-singlet Gibbs input. The proof establishes finiteness before taking any difference of series.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [coordination](continuation18.md), [rank task](rank-task18.md), [rank response](rank-response18.md), and [continuation 17 handoff](../work/continuation17-handoff.md) were read. Only the needed finiteness statements from [Gibbs corner relative entropy](../work/gibbs-corner-relative-entropy.md#finiteness) and the joint-reference definition in [overlap carrier compensation](../work/overlap-carrier-compensation.md#joint-gibbs-remainder) are used as completed inputs. Their old proofs are not being rerun. This is a message-level derivation, not a promoted proof–review pair.

## Input

Fix \(N>n\ge2\), \(m,\beta>0\), and write \(\rho\) for the actual rank-\(N\) Gibbs density. Let \(U\) be the fixed natural corner dilation, extended by the identity on the boundary. Put

\[
\mu=U\rho U^*,\qquad
\mu_j=U\rho_jU^*,\qquad
\bar\rho=\sum_jp_j\rho_j,\qquad
\bar\mu=U\bar\rho U^*,\qquad
\alpha=\frac{n^2-1}{N^2-1}.
\]

The instrument construction supplies the following inputs, whose continuum-domain and pointer estimates have separate review assignments:

* The countable family consists of positive trace-class states, \(p_j>0\), \(\sum_jp_j=1\), and every \(\rho_j\) has full rank-\(N\) singlet support. The binned output is the integral of continuum Kraus outputs, not an efficient single-Kraus replacement.
* The integrated form identity is \(\operatorname{Tr}\bar\rho H_{N,m}=\operatorname{Tr}\rho H_{N,m}+e_\epsilon\), with finite \(e_\epsilon\ge0\). Multiplication expectations are unchanged on average; the kinetic increase is \(e_\epsilon\).
* For \(L=A,B,N\), the original and forgotten marginal entropies are finite, and
  \[
  0\le\Delta_L:=S(\bar\rho_L)-S(\rho_L)\le E_\epsilon,
  \qquad H_J:=-\sum_jp_j\log p_j<\infty.
  \]
  Cut entropies are unchanged by \(U\), so either the undilated or dilated states can be used in these formulas.

For the Gaussian Gram instrument, \(K_y=g_\epsilon(y-Q)\), the first item follows from full gauge invariance. Its charge commutation is stronger and specific to this observable. At the fixed color cut,

\[
Q=Q_A+Q_B.
\]

Each entry of \(Q_A\) is invariant under the corner adjoint action, and the corner-only action fixes the boundary coordinates. Thus \(K_y\) commutes with every corner charge projection \(P_\lambda^A\). The dilation \(U\) commutes with the same projections. Writing \(q_\lambda\) for the original charge law and \(q_{\lambda|j}\) for the branch law gives

\[
r_{j\lambda}:=p_jq_{\lambda|j}\ge0,
\qquad
\sum_jr_{j\lambda}=q_\lambda,
\qquad
\sum_\lambda r_{j\lambda}=p_j.
\tag{1}
\]

This follows directly from trace preservation and charge commutation; it does not assert that the selected branch law equals the original law. A zero original charge has zero weight in every occupied branch.

Let \(E_A\) and \(E_{A,j}\) be the dilated rank-\(n\) corner energies. The existing linear Haar compression identity applies separately to the physical branches. Its kinetic coefficient is \(\alpha\), and its other terms are multiplication expectations. Therefore

\[
\sum_jp_jE_{A,j}=E_A+\alpha e_\epsilon.
\tag{2}
\]

This uses no conditional Gibbs virial identity. It is enough to apply the compression identity first to the positive shifted forms and the integrable multiplication terms. The actual fourth radial moment, preserved on average by this multiplier instrument, controls the quartic compression term.

## Finite entropy sum

For any one of the three cuts, countable entropy concavity gives

\[
0\le\sum_jp_jS((\rho_j)_L)\le S(\bar\rho_L)<\infty.
\tag{3}
\]

One finite-series justification is to retain the first \(M\) outcomes and combine the rest into one normalized tail state. Finite-mixture concavity bounds the first \(M\) nonnegative entropy summands by \(S(\bar\rho_L)\). Letting \(M\) increase proves (3), and also proves finiteness of every occupied branch entropy.

Define the countable Holevo quantity

\[
\chi_L:=\sum_jp_jD((\rho_j)_L\Vert\bar\rho_L).
\]

Since \(\bar\rho_L\ge p_j(\rho_j)_L\), support inclusion and logarithm monotonicity give \(D((\rho_j)_L\Vert\bar\rho_L)\le-\log p_j\). The same inequality follows by positive regularization on the common support. All cross-entropies are finite: Tonelli applies to the positive operator \(-\log\bar\rho_L\), giving

\[
\sum_jp_j\operatorname{Tr}((\rho_j)_L[-\log\bar\rho_L])
=S(\bar\rho_L)<\infty.
\]

Consequently the usual Holevo identity is an equality of finite series:

\[
0\le\chi_L
=S(\bar\rho_L)-\sum_jp_jS((\rho_j)_L)
\le H_J,
\qquad
\delta S_L:=\sum_jp_jS((\rho_j)_L)-S(\rho_L)
=\Delta_L-\chi_L.
\tag{4}
\]

In particular \(-H_J\le\delta S_L\le E_\epsilon\). The symbols \(\delta S_L\) and \(\Delta_L\) cannot be interchanged: integrated bins are generally inefficient instruments.

## Partition logarithm

Use the original fixed-parameter multiplicity Hamiltonians and Gibbs states,

\[
H_\lambda=H_{n,m,\lambda},\qquad
Z_\lambda=\operatorname{Tr}e^{-\beta H_\lambda},\qquad
\ell_\lambda=\log Z_\lambda,\qquad
\Gamma_\lambda=e^{-\beta H_\lambda}/Z_\lambda.
\]

All nonempty sectors satisfy \(0<Z_\lambda<\infty\). Choose one common lower bound \(b_n\) for the ambient rank-\(n\) Hamiltonian and all its sectors. This is only an integrability device; the physical Hamiltonian and partition functions are not shifted.

Let \(E_\lambda\) and \(E_{j\lambda}\) denote the original and branch corner multiplicity energies. Tonelli applied to \(H_\lambda-b_n\ge0\) gives

\[
\begin{aligned}
\sum_\lambda q_\lambda|E_\lambda|&<\infty,\\
\sum_{j,\lambda}r_{j\lambda}|E_{j\lambda}|
&\le E_A+\alpha e_\epsilon-b_n+|b_n|<\infty.
\end{aligned}
\tag{5}
\]

The original finite corner entropy gives

\[
H(q)+L_A+\sum_\lambda q_\lambda S(\sigma_\lambda)=S_A<\infty,
\qquad L_A=\sum_\lambda q_\lambda\log d_\lambda.
\tag{6}
\]

On every originally occupied charge, the sector Gibbs inequality and ambient trace imply

\[
-\beta E_\lambda\le\ell_\lambda
\le\log Z_n^a-\log d_\lambda\le\log Z_n^a.
\]

In particular,

\[
\sum_\lambda q_\lambda|\ell_\lambda|
\le(\log Z_n^a)_+
+\beta\sum_\lambda q_\lambda(E_\lambda)_+<\infty.
\tag{7}
\]

The negative logarithmic tail is controlled by the actual original sector energy; it is not controlled by the ambient upper trace bound alone. Equation (1) now gives the absolutely convergent identities

\[
\begin{aligned}
\sum_{j,\lambda}r_{j\lambda}|\ell_\lambda|
&=\sum_\lambda q_\lambda|\ell_\lambda|<\infty,\\
\sum_jp_jL_j&=L_A,\qquad
L_j=\sum_\lambda q_{\lambda|j}\log d_\lambda,\\
\sum_{j,\lambda}r_{j\lambda}\ell_\lambda
&=\sum_\lambda q_\lambda\ell_\lambda.
\end{aligned}
\tag{8}
\]

The same argument applies to \(a_\lambda=\ell_\lambda-\log d_\lambda-\log Z_n^s\). No uniform estimate on individual partition logarithms is needed for these exact cancellations.

The classical joint law \(r_{j\lambda}\) has finite entropy, at most \(H_J+H(q)\). For example, first lump both the outcome and charge tails into single atoms, apply the finite classical inequality, and let both finite partitions increase. Nonnegative entropy sums then give

\[
\sum_jp_jH(q_{\cdot|j})<\infty,
\qquad
\sum_jp_jH(q_{\cdot|j})-H(q)
=-I(J:\lambda),
\qquad 0\le I(J:\lambda)\le H_J.
\tag{9}
\]

## Sector transfer

Each corner branch has the invariant decomposition

\[
\sigma_{A,j}
=\bigoplus_\lambda q_{\lambda|j}
\frac{I_{V_\lambda}}{d_\lambda}\otimes\sigma_{j\lambda}.
\]

Its direct-sum entropy identity, (3), and (8)–(9) show that all averaged multiplicity entropies are finite. Also \(-\log\Gamma_\lambda=\beta H_\lambda+\ell_\lambda\ge0\), since \(\Gamma_\lambda\) is a density operator. Equations (5), (7), and (8) bound the average expectation of this positive operator. Thus

\[
\begin{aligned}
R_{{\rm sec},j}
&:=\sum_\lambda q_{\lambda|j}
D(\sigma_{j\lambda}\Vert\Gamma_\lambda)\\
&=\beta E_{A,j}-S_{A,j}
+H(q_{\cdot|j})+L_j
+\sum_\lambda q_{\lambda|j}\ell_\lambda
\end{aligned}
\tag{10}
\]

is finite, and \(\sum_jp_jR_{{\rm sec},j}<\infty\). Every signed term on the right is separately integrable. Applying (2), (8), and (9), and then subtracting the corresponding finite original identity, gives

\[
\boxed{
\sum_jp_jR_{{\rm sec},j}-R_{\rm sec}
=\beta\alpha e_\epsilon-\delta S_A-I(J:\lambda).
}
\tag{11}
\]

There is a useful equivalent finite-information form. The charge label is a classical component of each invariant corner marginal, so its measurement is a channel from \(A\). Data processing gives \(\chi_A\ge I(J:\lambda)\). Inserting (4) into (11),

\[
\sum_jp_jR_{{\rm sec},j}-R_{\rm sec}
=\beta\alpha e_\epsilon-\Delta_A
+\bigl[\chi_A-I(J:\lambda)\bigr],
\qquad
0\le\chi_A-I(J:\lambda)\le H_J.
\tag{12}
\]

Therefore this difference lies between \(\beta\alpha e_\epsilon-E_\epsilon\) and \(\beta\alpha e_\epsilon+H_J\). No single-Kraus entropy inequality for the integrated bins is used.

## Branch joint reference

Full singlet support of each branch, followed by the equivariant corner dilation, gives the embedded-singlet decomposition

\[
\mathcal P_{\rm ch}(\mu_j)
=\bigoplus_\lambda q_{\lambda|j}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\eta_{j\lambda},
\qquad
\operatorname{Tr}_B\eta_{j\lambda}=\sigma_{j\lambda},
\qquad
\operatorname{Tr}_A\eta_{j\lambda}=\tau_{j\lambda}.
\]

Define precisely the branch-owned reference

\[
\mathcal T_j
=\bigoplus_\lambda q_{\lambda|j}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\tau_{j\lambda},
\qquad
R_{{\rm joint},j}=D(\mu_j\Vert\mathcal T_j).
\tag{13}
\]

It is a positive trace-one operator. Neither \(q_{\lambda|j}\) nor \(\tau_{j\lambda}\) is replaced by its original unconditioned value. In general the references differ with \(j\); a fixed-reference convexity argument is therefore unavailable.

Here is an explicit support proof. On an occupied charge, the boundary marginal \(\tau_{j\lambda}\) has zero expectation on its kernel. Positivity implies

\[
\operatorname{supp}\eta_{j\lambda}
\subset\mathcal M_{A,\lambda}
\otimes\operatorname{supp}\tau_{j\lambda}.
\]

Let \(R_j\) be the direct sum of these spaces, with the invariant carrier pair attached and zero on unoccupied charges. The diagonal charge blocks of \(\mu_j\) have zero trace against \(1-R_j\); Tonelli and positivity give \(\operatorname{Tr}\mu_j(1-R_j)=0\), hence \(\operatorname{supp}\mu_j\subset R_j\). Since every \(\Gamma_\lambda\) is faithful on its multiplicity space, \(R_j=\operatorname{supp}\mathcal T_j\). This proves support inclusion even in the presence of charge coherence and nonfaithful branch boundary states.

On this support, all three contributions to \(-\log\mathcal T_j\) are nonnegative: \(-\log q_{\lambda|j}\), \(-\log\Gamma_\lambda\), and \(-\log\tau_{j\lambda}\). Spectral calculus and Tonelli therefore give its cross-entropy as

\[
B_j:=\operatorname{Tr}\mu_j[-\log\mathcal T_j]
=H(q_{\cdot|j})
+\sum_\lambda q_{\lambda|j}
\left[\beta E_{j\lambda}+\ell_\lambda
+S(\tau_{j\lambda})\right].
\tag{14}
\]

The boundary direct-sum formula is

\[
S_{B,j}=H(q_{\cdot|j})+L_j
+\sum_\lambda q_{\lambda|j}S(\tau_{j\lambda}).
\tag{15}
\]

Its summands are nonnegative. Equations (3), (5), and (7)–(9) consequently imply

\[
\sum_jp_jB_j
\le H(q)
+\beta\sum_{j,\lambda}r_{j\lambda}|E_{j\lambda}|
+\sum_\lambda q_\lambda|\ell_\lambda|
+\sum_jp_jS_{B,j}<\infty.
\tag{16}
\]

Thus every occupied \(B_j\) is finite. Because the global branch entropies are summable by (3), the joint relative entropies are finite and summable as well. Expanding them gives the particularly useful identity

\[
\boxed{
R_{{\rm joint},j}
=\beta E_{A,j}+S_{B,j}-S_{N,j}-L_j
+\sum_\lambda q_{\lambda|j}\ell_\lambda.
}
\tag{17}
\]

Charge coherence has not been removed from this formula: it remains in the full entropy \(S_{N,j}=S(\mu_j)\). Combining (10) and (17) also recovers, with finite terms,

\[
R_{{\rm joint},j}
=R_{{\rm sec},j}+I(A:B)_{\mu_j}
-H(q_{\cdot|j})-2L_j.
\tag{18}
\]

This agrees with the completed charge-pinching and multiplicity-chain identity. No full-singlet Gibbs variational principle is applied to \(\mathcal T_j\).

## Joint transfer

All terms of (17) are separately integrable, so (2), (8), and subtraction of the original identity give the exact countable transfer

\[
\boxed{
\sum_jp_jR_{{\rm joint},j}-R_{\rm joint}
=\beta\alpha e_\epsilon+\delta S_B-\delta S_N.
}
\tag{19}
\]

The branch boundary modular operators do not cancel as fixed operators. Their expectations are expressed by the branch boundary entropies in (15), and their surviving change is exactly \(\delta S_B\). Ignoring this change would incorrectly identify a selected boundary state with the original one.

For the stronger actual-state identity, \(\bar\rho\) is a physical finite-energy state on the same full-singlet space as \(\rho\). The Gibbs density is faithful on that space. Its logarithm gives

\[
D(\bar\rho\Vert\rho)=\beta e_\epsilon-\Delta_N<\infty.
\tag{20}
\]

The forgotten phase mixture increases the boundary entropy, so \(\Delta_B\ge0\). Form the countable classical–quantum state \(\Omega_{JAB}=\bigoplus_jp_j\mu_j\). Its relevant entropies are finite by (3) and \(H_J<\infty\). The finite Holevo identities give

\[
I(J:A\mid B)_\Omega=\chi_N-\chi_B\ge0.
\tag{21}
\]

Substituting \(\delta S_L=\Delta_L-\chi_L\) into (19), then using (20)–(21), proves

\[
\boxed{
\sum_jp_jR_{{\rm joint},j}-R_{\rm joint}
+\beta(1-\alpha)e_\epsilon
=D(\bar\rho\Vert\rho)+\Delta_B+I(J:A\mid B)_\Omega
\ge0.
}
\tag{22}
\]

All three terms on the right are finite. Their positivity uses the actual Gibbs density and the product-unitary forgotten channel. It does not follow from the radial moment bound alone.

For completeness, (19) can be written using forgotten entropy gains only as

\[
\sum_jp_jR_{{\rm joint},j}-R_{\rm joint}
=\beta\alpha e_\epsilon+\Delta_B-\Delta_N
+I(J:A\mid B)_\Omega.
\tag{23}
\]

The conditional-information term is necessary. In particular, (19) is not valid with \(\delta S\) silently replaced by \(\Delta\).

## Bound and scope

Since \(0\le\Delta_N\), \(\Delta_B\le E_\epsilon\), and \(0\le I(J:A\mid B)\le H_J\), equations (22)–(23) give

\[
-\beta(1-\alpha)e_\epsilon
\le\sum_jp_jR_{{\rm joint},j}-R_{\rm joint}
\le\beta\alpha e_\epsilon+E_\epsilon+H_J.
\tag{24}
\]

The analogous sector bounds were proved in (12). At \(\epsilon=1/n\), the instrument bounds \(e_\epsilon\le C\) and \(H_J+E_\epsilon\le C(1+\log n)\) therefore give uniformly over all \(N>n\), for either retained relative entropy,

\[
\frac{\left|\sum_jp_jR_{\bullet,j}-R_\bullet\right|}{n^2-1}
\le C_{m,I}\frac{1+\log n}{n^2}.
\tag{25}
\]

Uniformity follows from the instrument and pointer allowances. It does not require uniform bounds on rare-branch entropies, individual sector partition logarithms, or individual branch relative entropies.

The proof uses only finite partial sums of nonnegative quantities until (5), (7), (9), and (16) establish absolute or nonnegative summability. Thereafter signed rearrangements in (10), (17), (19), and (22) are justified by ordinary Fubini convergence. The original full Hamiltonian, complete fermion space, fixed mass and inverse temperature, and natural corner dilation are retained throughout.

These identities justify the relative-entropy portion of the proposed Gaussian-conditioning comparison, including the stronger positive joint direction. They do not bound the remaining conditional average of the complete carrier, charged heat, and interaction defect. No pressure, energy, mass-removal, or low-temperature limit is concluded here.

## Additional response audit

The complete current [Gaussian joint response](gaussian-joint-response18.md) was subsequently read. Its strengthened equations (3), (8), and (13) pass independent audit, with the countable finiteness established above. The following details specify the additional mechanism and its direction.

For the continuous forgotten phase ensemble, put \(\rho_\xi=U_\xi\rho U_\xi^*\). Across any fixed color cut, \((\rho_\xi)_L=U_{\xi,L}\rho_LU_{\xi,L}^*\). Therefore the global and marginal ensemble entropies are constant in \(\xi\). Their original and averaged entropies are finite. Tonelli applied to \(-\log\bar\rho\) and \(-\log\bar\rho_L\), followed by the finite entropy subtraction, gives

\[
\begin{aligned}
\int D(\rho_\xi\Vert\bar\rho)\,d\nu_\epsilon(\xi)&=\Delta_N,\\
\int D((\rho_\xi)_L\Vert\bar\rho_L)\,d\nu_\epsilon(\xi)&=\Delta_L.
\end{aligned}
\tag{26}
\]

These are relative-entropy integrals of a probability ensemble, with no differential entropy of \(\xi\). Data processing holds inside the integrals and proves \(\Delta_L\le\Delta_N\). Equation (20) then gives

\[
0\le\Delta_L\le\Delta_N\le\beta e_\epsilon,
\qquad
\Delta_L\le B_\epsilon:=\min\{E_\epsilon,\beta e_\epsilon\}.
\tag{27}
\]

This verifies response (3), including its application to arbitrary color cuts such as \(D\) and \(D_A\). The bounds in (4), (12), and (24) may consequently use \(B_\epsilon\) in place of \(E_\epsilon\).

Set \(C_A=\chi_A-I(J:\lambda)\). As proved before (12), it is finite and nonnegative by charge-measurement data processing. Combining (12), (20), and (27) yields the additional positive sector identity

\[
\boxed{
\sum_jp_jR_{{\rm sec},j}-R_{\rm sec}
+\beta(1-\alpha)e_\epsilon
=D(\bar\rho\Vert\rho)
+(\Delta_N-\Delta_A)+C_A\ge0.
}
\tag{28}
\]

This verifies response (8). The sharper sector lower loss is therefore \(-\beta(1-\alpha)e_\epsilon\), replacing the weaker lower bound following (12). The two original transfer identities and all their finiteness statements are unchanged.

For a fixed rank-dependent \(\vartheta\in[0,1]\), independent of the outcome, let \(R_\vartheta=(1-\vartheta)R_{\rm sec}+\vartheta R_{\rm joint}\), and use the same weights in every branch. Equations (22) and (28) give

\[
\begin{aligned}
\sum_jp_jR_{\vartheta,j}-R_\vartheta
+\beta(1-\alpha)e_\epsilon
={}&D(\bar\rho\Vert\rho)
+(1-\vartheta)(\Delta_N-\Delta_A+C_A)\\
&+\vartheta\bigl(\Delta_B+I(J:A\mid B)_\Omega\bigr)
\ge0.
\end{aligned}
\tag{29}
\]

This verifies response (13). Every summand is finite and nonnegative, and the weights sum to one, so the energy allowance occurs once. An outcome-dependent choice of weights would require separate accounting and is not asserted here.

The direction should be kept explicit when the remainder has a negative coefficient. The lower-transfer estimate gives \(-\sum_jp_jR_{\vartheta,j}\le-R_\vartheta+\beta(1-\alpha)e_\epsilon\). It bounds the negative averaged remainder from above using the original one. Reversing that comparison requires the upper-transfer bound; the positive identities alone do not provide an upper bound on the original complete pressure defect from a smaller conditional defect. At \(\epsilon=1/n\), both retained relative entropies have uniformly \(O(n^{-2})\) possible normalized decrease, while their reverse transfer can still cost \(O((1+\log n)/n^2)\).

Verdict: the requested countable sector transfer, branch-owned full joint reference, partition-log integrability, and the stronger response identities (3), (8), and (13) pass under the stated instrument and pointer inputs. A separate short-verdict check also found the stated finiteness assumptions sufficient; no other file was written for that check.
