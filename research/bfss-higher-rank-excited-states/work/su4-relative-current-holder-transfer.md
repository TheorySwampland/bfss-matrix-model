# SU(4) relative current Hölder transfer

Date: 2026-10-22. Batch: 076. Status: exact quantitative bookkeeping for the full probe Schur return, under one stated remaining relative-current input for an actual fixed original-child conjugate. The previously proved mixed source bounds improve the normalized remainder seminorm to \(O(\delta)\); no restriction \(q<1/6\) is needed. The relative second-current input is not proved in this note, so the resulting Hölder and total-weight conclusions remain conditional on it. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed compatible conjugate

Keep \(H=H_3\), \(P_0=1-\Pi_0(H)\), the original fixed compact filter \(F(H)\), and the actual whole-band reference \(h=H+C_3C_3^*\). Let
\[
K_2=P_2G_2P_2-G_2
\]
be the bounded ground-annihilating child correction proved in [ground-smooth geometric correction](su2-ground-smooth-geometric-correction.md). A concrete candidate for the remaining parent calculation is the original-row lift

$$
\begin{aligned}
\mathcal D_3&=\sum_{a\ \mathrm{proper}}L_a^*(K_2\otimes1_x)L_a,\\
\mathcal A&=\overline{F(H)P_0(G_3+\mathcal D_3)P_0F(H)}.
\end{aligned}
\tag{1}
$$

All original frame rows, cutoffs and complete outer spectators occur in (1). The finite sum \(\mathcal D_3\) is bounded and self-adjoint. Each kernel preserves the outer center, and both physical endpoints have radius comparable to that center; hence it preserves every fixed physical polynomial weight. It also preserves the physical first charge graph: \(K_2\) and its finite column charge images are bounded, the center charge commutes with it, and the original extraction and reconstruction act on the complete product graph.

The fixed geometric sandwich is self-adjoint by its established realization. The bounded lift and the finite parent-ground subtraction are bounded self-adjoint perturbations. Thus (1) specifies a genuine fixed conjugate. It changes no Hamiltonian, source coordinate, penalty, probe or point channel.

The original [geometric bridge](su3-geometric-recursive-generator-bridge.md) implies that \(\mathcal A-A_{\mathrm{hom}}\) is bounded. Therefore the same interval-width argument as its equations (19)–(21) gives a strict order-\(\delta\) first current on sufficiently narrow fixed relative positive shells. The shell width may depend on this one bounded difference, but not on \(\delta\).

The one remaining current input used below is

$$
\boxed{
\operatorname{ad}_{i\mathcal A}^{\,j}H
\in\mathcal B(\dot{\mathcal V}_H,\dot{\mathcal V}_H^*),
\qquad j=1,2,
\qquad
\|u\|_{\dot{\mathcal V}_H}=\|H^{1/2}u\|\quad(u\in P_0\mathcal V).
}
\tag{2}
$$

The extensions in (2) must be the actual first and second orbit derivatives, with the corresponding locally bounded homogeneous group. Their norms must be finite for the one fixed operator (1). This is not inferred from boundedness of \(\mathcal D_3\), from ordinary \(C^3(G_3)\) regularity, or from child moments alone.

In particular the actual lift can have differential commutators. A decaying coefficient multiplying the outer momentum is not a bounded Hilbert-space operator merely because its coefficient is small. The fixed filters in (1), the actual charge-form placement of such terms, and their full common-frame sum belong to the missing proof of (2).

## Source alignment

The source graphs required below do follow for this candidate without (2). The unfiltered geometric charge bound, the weight-preserving bounded lift, and the actual parent-ground image give

$$
\mathcal A:\mathcal H_{t+1}\longrightarrow\mathcal H_t,
\qquad 0\le t<\frac52.
\tag{3}
$$

To obtain (3), expand the parent ground compression before applying weighted estimates, as in [homogeneous generator weighted power](su3-homogeneous-generator-weighted-power.md). The vectors \((G_3+\mathcal D_3)\Pi_0\) have all moments below \(5/2\), so no extra moment of an inner projected input is required.

For the actual endpoints \(T=L_a\) or \(Z\), (2) of [geometric probe endpoint](su4-geometric-probe-endpoint.md) and the unfiltered charge estimate also give \(\rho^q\mathcal A T\in\mathcal B\). Interpolation of \(\mathcal A\rho^{-1}\in\mathcal B\) then proves

$$
\boxed{
\langle\mathcal A\rangle^{1+q}P_0T\in\mathcal B,
\qquad 0<q<a<\frac12.
}
\tag{4}
$$

These are the literal finite right and infinite left zero-inverse columns. Since \(\mathcal A\) commutes with \(P_0\), its presence in (4) causes no domain change.

For the full persistent source \(D\) and the finite original-ground coupling \(B_0\), the actual low-source weight two and (3) give

$$
\langle\mathcal A\rangle^2\psi(H)D\in\mathcal B,
\qquad
\langle\mathcal A\rangle^2\psi(H)B_0\in\mathcal B,
\tag{5}
$$

with one fixed low-energy \(\psi\). Both also have actual full inverse-energy factors:

$$
H^{-1}D\in\mathcal B,\qquad H^{-1}B_0\in\mathcal B.
\tag{6}
$$

The first is the unchanged \(Z_D\) in [penalty zero inverse column](su3-penalty-zero-inverse-column.md), equation (5). The second follows from that note's weight-two original inverse and the actual second moment of \(B_0\). Their ranges are in the original unweighted charge graph. Thus (6) is an established input, not an additional hypothesis of the present transfer.

## Normalized original boundary estimate

Assume (2) for the remainder of this note. Set \(K_\delta=H/\delta\), on \(P_0\mathscr H_3\). The form-current estimates imply uniform first and second commutator bounds for \((K_\delta+i)^{-1}\). For example each occurrence of \(\delta^{-1}\operatorname{ad}_{i\mathcal A}^{\,j}H\) is factored through \(K_\delta^{1/2}\); the operators
\[
K_\delta^{1/2}(K_\delta+i)^{-1},\qquad
K_\delta^{1/2}(K_\delta+i)^{-1}K_\delta^{1/2}
\]
are uniformly bounded. The two product terms in the second resolvent commutator have the same property. This supplies uniform resolvent regularity of every noninteger order below two.

Together with the fixed relative-shell Mourre lower bound, these are uniform data for the sharp first-resolvent theorem whose precise version and Besov embeddings are recorded in [geometric probe endpoint](su4-geometric-probe-endpoint.md). Its regularization proof uses a common spectral interval, a common strictly positive current constant and the stated uniform regularity bounds; its local constants can therefore be chosen uniformly for this family. Fix

$$
s=1+q,\qquad \frac12<\beta<\frac12+q,
\qquad 0<q<a<\frac12.
\tag{7}
$$

Taking a strict inequality for \(\beta\) leaves room inside the proved noninteger regularity class. The normalized original resolvent, between \(\mathcal A\)-graphs of order \(s\), then has a uniform \(C^\beta\) bound on the fixed compact relative interval. The selected signs are kept separate throughout.

The same relative-current calculation gives
\[
\sup_{0<\delta<\delta_*}\|\chi(H/\delta)\|_{C^2(\mathcal A)}<\infty
\]
for each fixed smooth shell cutoff. Using (5)–(6) and interpolation between the ordinary norm and the second graph gives

$$
\boxed{
\|\langle\mathcal A\rangle^s\chi(H/\delta)D\|
+\|\langle\mathcal A\rangle^s\chi(H/\delta)B_0\|
\le C_s\delta^{1-s/2}.
}
\tag{8}
$$

Indeed the ordinary norm is \(O(\delta)\) by (6), and the second graph is uniformly bounded by (5) and the actual shell-cutoff commutators. The corresponding endpoint norm for \(\chi(H/\delta)P_0T\) is uniformly bounded by (4). No commutator with a shrinking spectral factor is discarded in (8).

Write \([\cdot]_{\beta,\delta}\) for the Hölder seminorm with respect to the normalized parameter \(z\) in \(R(\delta z)=P_0(H-\delta z)^{-1}P_0\). The resulting estimates, including the off-shell analytic part, are

$$
\begin{aligned}
[T_1^*R(\delta\cdot)T_2]_{\beta,\delta}&\le C\delta^{-1},\\
[T^*R(\delta\cdot)D]_{\beta,\delta}
+[D^*R(\delta\cdot)T]_{\beta,\delta}&\le C\delta^{-s/2},\\
[D^*R(\delta\cdot)D]_{\beta,\delta}&\le C\delta^{1-s}
=C\delta^{-q}.
\end{aligned}
\tag{9}
$$

The same mixed and last estimates hold with either \(D\) replaced by \(B_0\). Fixed endpoint parameter derivatives have the same graphs, so their actual analytic parameter dependence causes only smaller terms in (9). Nonresonant pieces are bounded by the corresponding inverse-energy spectral factors and the ordinary resolvent identity; their normalized differences obey these bounds as well.

## Use the actual supremum bound

The separate, unconditional [positive zero expansion](su4-positive-probe-zero-expansion.md) gives sharper supremum bounds than those obtained by ignoring inverse-energy source information:

$$
\begin{aligned}
\|T_1^*R(\delta z)T_2\|&\le C\delta^{q-1},\\
\|T^*R(\delta z)D\|+\|D^*R(\delta z)T\|
&\le C\delta^{(q-1)/2},\\
\|D^*R(\delta z)D\|&\le C.
\end{aligned}
\tag{10}
$$

They also hold with \(B_0\) in a source slot. The exponents in (9) and (10) serve different purposes: (9) controls variation, while the other factors in a product use (10).

Keep the full original source matrix
\[
M=1+D^*RD,\qquad R_D=R-RDM^{-1}D^*R.
\]
The actual \(M^{-1}\) is uniformly bounded near zero. Its exact difference formula gives \([M^{-1}]_{\beta,\delta}\le C\delta^{-q}\). In a \(T_1,T_2\) pairing, the three variation terms of the Woodbury product have powers

$$
\delta^{-s/2}\delta^{(q-1)/2}=\delta^{-1},
\qquad
\delta^{(q-1)/2}\delta^{-q}\delta^{(q-1)/2}=\delta^{-1},
\qquad
\delta^{(q-1)/2}\delta^{-s/2}=\delta^{-1}.
\tag{11}
$$

Both mixed endpoint variations and the full inverse-matrix variation have been kept. Consequently

$$
\begin{aligned}
[T_1^*R_DT_2]_{\beta,\delta}&\le C\delta^{-1},\\
[B_0^*R_DT]_{\beta,\delta}
+[T^*R_DB_0]_{\beta,\delta}&\le C\delta^{-s/2},\\
[B_0^*R_DB_0]_{\beta,\delta}&\le C\delta^{-q}.
\end{aligned}
\tag{12}
$$

Their supremum bounds remain the unconditional ones in the corresponding Schur form of (10). This is why no smallness restriction such as \(q<1/6\) occurs.

## Original finite ground block

The full reduced modified resolvent still has its exact finite-ground reconstruction
\[
R_h=(A_0-\lambda)^{-1}|_{\mathcal E_0}
+\mathcal L\bigl[R_D+\lambda R_DB_0\mathcal K_0B_0^*R_D\bigr]\mathcal L^\#.
\]
All symbols are the original ones in the zero-Schur construction. The finite source changes from \(T\) to \(P_0T-B_0(A_0-\lambda)^{-1}\Pi_{\mathcal E_0}T\), which has the same actual source graphs and supremum qualification.

The coefficient \(\mathcal K_0\) is formed using \(\lambda B_0^*R_DB_0\). Its normalized Hölder seminorm is therefore \(O(\delta^{1-q})+O(\delta)\), and its inverse is the already bounded finite inverse. Thus \(\mathcal K_0\) has a uniform normalized \(C^\beta\) norm. The two varied mixed factors in the final reconstruction have power
\[
\delta\,\delta^{-s/2}\delta^{(q-1)/2}=1,
\]
while varying its remaining coefficient is smaller. It follows from (12) that

$$
\boxed{
[T_1^*R_h(\delta\cdot)T_2]_{\beta,\delta}
\le C\delta^{-1},\qquad
\|T_1^*R_h(\delta z)T_2\|\le C\delta^{q-1}.
}
\tag{13}
$$

No ground projection or finite coupling has been replaced by a scalar coefficient. The matrix \(M\) remains on its complete persistent source space.

## Squared energy factor and total weight

The actual remainder is
\[
\mathcal R_a(\lambda)
=F_a(\lambda)-P_a(\lambda)
=\lambda^2L_a^\#(\lambda)R_h(\lambda)Z(\lambda).
\]
Equations (13) and the analytic endpoint dependence now give

$$
\boxed{
\|\mathcal R_a(\delta\cdot)\|_{C^\beta}
\le C\delta.
}
\tag{14}
$$

For the seminorm this is \(\delta^2\delta^{-1}\). Varying \(\lambda^2\) or an analytic endpoint contributes at most \(C\delta^{1+q}\). Returning to the physical energy, the within-shell seminorm is bounded by \(C\delta^{1-\beta}\), uniformly as \(\delta\downarrow0\), because \(\beta<1\).

Two comparable positive energies lie in a fixed finite chain of these relative shells. If they are not comparable, their distance is comparable to the larger energy and the actual bound \(\mathcal R_a(\lambda)=O(\lambda^{1+q})\) pays their difference through zero. Thus (14), together with the analytic \(P_a\) and the already controlled negative-side background, would yield

$$
\boxed{
r_x^{-a}F^\pm\in C^\beta\ \text{through zero},
\qquad \frac12<\beta<\frac12+q,
\qquad 0<q<a<\frac12.
}
\tag{15}
$$

The actual unweighted symbol bound is already known. Hence the [fractional total-weight lemma](mixed-weight-fractional-symbol-bound.md) would apply with any
\[
\frac12<s_0<\beta,
\]
since its required inner loss \(a\le s_0\) is automatic here. It would give the corresponding actual low-continuous-probe map \(L^2_{-s_0}(y)\to X_{-s_0}\), on the original compact outer momentum cap. The free ground coordinate and every retained positive point coordinate stay principal.

Equations (14)–(15) and that total-weight consequence are conditional on the one actual relative-current statement (2). All source inverse factors, graphs, Schur supremum bounds and finite-ground placements used in the transfer have been specified above. The current calculation, including its original-row differential terms and fixed physical filters, remains the part not supplied by this note.
