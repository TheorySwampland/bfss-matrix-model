# A weighted residual and finite stopped-energy observation

## Result and scope

The physical starting hypothesis is at one fixed rank $N$ and one fixed energy $q^2>0$. It is the internally escaping branch of a failed half-position moment for an actual point multiplet:

$$
\begin{gathered}
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Omega_{\rm phys}^{1/2}\Psi\|=\infty,\\
\eta=F\Psi,\qquad
X_L=\|\sqrt{h_L(\Omega)}\eta\|^2\longrightarrow\infty,\qquad
\xi_L=\frac{\sqrt{h_L(\Omega)}\eta}{\sqrt{X_L}},\\
\|\mathbf1_{\{r\le J\}}\xi_L\|\longrightarrow0
\quad\text{for every fixed remaining-internal radius }J.
\end{gathered}
\tag{H}
$$

The [actual weighted Gram comparison](stopped-weighted-charge-control.md), at exponent $1/2$, makes failure of the physical moment equivalent to failure of the corresponding output moment, and hence to the divergence of $X_L$. The last line of (H) is an additional branch condition, possibly imposed along a subsequence. It does not follow from total-radius escape: the old free centers could escape while the stopped coordinates retain compact mass. The preceding batch starts with precisely this internal-escape branch.

The output of the preceding batch has a stronger property than an ordinary canonical Weyl residual: multiplication of that residual by the total remaining-stopped radius still gives a quantity tending to zero. This one-power bound pays for every incoming source in a further new-free dilation current. It therefore permits a finite iteration of complete internal forests while preserving vanishing total free energy.

The iteration has a strict alternative. Either a fixed compact internal observation has positive Gram along a subsequence, or the complete packet escapes every fixed remaining-stopped ball and its asymptotic stopped rank complexity decreases. If no compact observation occurred, finite descent would put all asymptotic mass in the zero-dimensional stopped factor. Its stopped energy is zero, contradicting concentration at the fixed positive energy $q^2$.

Consequently, after finitely many further complete refinements of the actual internally escaping point-origin family admitted in the preceding batch, there is a canonical stopped rank pattern $\tau$ and a compact internal operator $J_\tau$ such that

$$
\boxed{
\liminf_n\|(J_\tau\otimes I_{\rm sp})\rho_{\tau,n}\|^2>0,
\qquad
\mathbf1_{\{q^2\}}(H_{s,\tau})\ne0.
}
\tag{1}
$$

The observation is obtained at some finite refinement stage; it need not exist on the first output of the preceding batch. The spectator identity includes all free variables and all copies with the same canonical rank pattern. No individual terminal row is selected for a current argument.

The tensor-sum spectral argument below then identifies $q^2$ as an exact sum of actual proper-child point energies. At least one of those energies is positive. The conclusion is a point atom of a proper-child tensor product at the original total energy; it does not in general give a single child point eigenvalue equal to $q^2$. Continuous spectrum, singular continuous spectrum, threshold resonances and point energies accumulating at $q^2$ are all retained until the compact observation excludes their contribution to its Gram. Zero energies are included only when the relevant child kernel actually exists.

This is a sixty-ninth-batch forward derivation, pending independent review. The exact entry was reread in full. The accepted inputs are the [total-radius inherited-current closure](stopped-inherited-current.md), [complete stopped forest and new-connection budget](stopped-tail-current-closure.md), and [local compact observation and canonical refinement](stopped-internal-tail-current.md). The new result is the reusable weighted-residual estimate and the finite compatible observation argument. It is conditional on the actual point-origin escape family treated there, not a statement that every positive point eigenvector has that escape. No rank-uniform energy bound or answer to the finite-mass accumulation question is asserted.

## The stronger residual from the actual point source

Use the notation of the preceding batch. The physical point column is $\eta=F\Psi$, with all sixteen equations

$$
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad
B_\alpha=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*.
\tag{2}
$$

Set $W=\sqrt{h_L(\Omega)}$, $X_L=\|W\eta\|^2\to\infty$, and $\xi_L=W\eta/\sqrt{X_L}$. For fixed complete-forest parameters $\varepsilon,\delta$, let $K=G_{\varepsilon,\delta}f$ and $\rho_L=K\xi_L$. The exact normalized canonical residual is

$$
\begin{aligned}
\gamma'_{\alpha,L}
&:=(T'_\alpha-q\Gamma_\alpha^R)\rho_L\\
&=E_{G,\alpha}f\xi_L+Ke^W_{\alpha,L}
-Kb_{\alpha,L}+Kg^W_{\alpha,L}-U_\alpha\rho_L,\\
e^W_{\alpha,L}&=We_\alpha/\sqrt{X_L},\qquad
b_{\alpha,L}=WB_\alpha W^{-1}\xi_L,\qquad
g^W_{\alpha,L}=[T_\alpha,W]W^{-1}\xi_L.
\end{aligned}
\tag{3}
$$

Let $r_s$ be the output remaining-stopped radius and $r$ the total input internal radius. Each term in (3) has the following left $r_s$ estimate, with limits at fixed parameters:

$$
\begin{aligned}
\|r_sE_{G,\alpha}f\xi_L\|&\longrightarrow0,
&\|r_sKe^W_{\alpha,L}\|&\longrightarrow0,\\
\limsup_L\|r_sKb_L\|_{\rm rms}&\le C\varepsilon,
&\limsup_L\|r_sU\rho_L\|_{\rm rms}&\le C(\varepsilon+\delta).
\end{aligned}
\tag{4}
$$

The first estimate uses $E_Gf\in\mathcal R_{3/2}^{(r)}$, internal escape and $r_s\le r_{\rm out}$. The second uses $\Omega e^W_L\to0$. The third is equation (21) of the preceding batch; it retains the full inherited source. The fourth is the complete actual-source budget of the sixty-seventh batch, including every mixed kernel and coherent copied return.

The weight source has the same useful estimate. Its proved transport is

$$
Kg^W_{\alpha,L}
=-i\,a_L(\Omega')C'_\alpha\rho_L+\epsilon_{\alpha,L},
\qquad
\|\Omega'\epsilon_L\|_{\rm rms}\to0,
\qquad
a_L(t)=\frac{L}{2t^2(L+t)}.
\tag{5}
$$

The raw terminal geometry is $r_s\le C_N\varepsilon r_{\rm out}+C_NR_0$, while $|a_L(\Omega')C'_\alpha|\le C/\Omega'$. Total-radius escape therefore gives

$$
\limsup_L\|r_sKg^W_L\|_{\rm rms}\le C\varepsilon.
\tag{6}
$$

Combining (3)--(6) proves the new estimate

$$
\boxed{
\limsup_{L\to\infty}
\|r_s(T'-q\Gamma^R)\rho_L\|_{\rm rms}
\le C(\varepsilon+\delta).
}
\tag{7}
$$

The constant is independent of $\varepsilon,\delta$. Constants in the terms tending to zero may depend on them. Add (7) to the finite list of conditions used when choosing the preceding batch's parameter diagonal. This gives actual packets with

$$
\boxed{
\|\rho_n\|\to1,\qquad
\mathfrak q_{\rm free}[\rho_n]\to0,\qquad
\|r_s(T_\alpha-q\Gamma_\alpha^R)\rho_n\|_{\rm rms}\to0.
}
\tag{8}
$$

No inherited term has been removed before this estimate. In particular, (8) is not obtained by reinitializing $B_0$ or by treating the conjugated $WBW^{-1}$ as Hermitian.

## The class preserved by further refinement

Work on a fixed finite sum of canonical rank patterns. Copies, scalar labels and existing free coordinates remain spectators. Parameters change scalar profiles of the analysis maps; a common ambient history Hilbert space can be used. On each pattern write

$$
T_\alpha=S_\alpha+D_{z,\alpha},\qquad
T_\alpha^2=H_s+H_z,\qquad
r=(R_0^2+|y|^2)^{1/2}.
\tag{9}
$$

The canonical normalization is $\nu=1/2$, so $\mathfrak q_z[\psi]=\nu\|\nabla_z\psi\|^2$. The subscript ${\rm rms}$ denotes the normalized quadratic average over the sixteen charges, with the finite right multiplet retained.

Call a sequence $\psi_n$ admissible here when

$$
\begin{aligned}
\|\psi_n\|&\to1,\qquad
\mathfrak q_z[\psi_n]\to0,\\
g_{\alpha,n}&=(T_\alpha-q\Gamma_\alpha^R)\psi_n,
\qquad
\|r g_n\|_{\rm rms}\to0.
\end{aligned}
\tag{10}
$$

All charges and products have their original canonical domains. Equation (8) supplies such a sequence. The radius in (10) excludes the already released free coordinates; it is not a claim of a total-radius weighted residual.

Since the radius has a positive floor, (10) implies the ordinary Weyl property and bounded canonical graph. Subtract the vanishing free charge to obtain

$$
\begin{aligned}
\|(S_\alpha-q\Gamma_\alpha^R)\psi_n\|
&\le\|g_{\alpha,n}\|+\|D_{z,\alpha}\psi_n\|\longrightarrow0,\\
s_n:=\|(\sqrt{H_s}-q)\psi_n\|&\longrightarrow0.
\end{aligned}
\tag{11}
$$

The last inequality uses the joint calculus of $S_\alpha$ and the commuting right involution, $||s|-q|\le|s-q\gamma|$. It gives exact stopped-energy concentration at $q^2$, without imposing a second-order residual.

## A compact-observation alternative

Fix a canonical pattern $\tau$. Choose a smooth compact internal energy filter $f_\tau(H_{s,\tau})$, equal to one on a neighborhood of $[0,q^2]$, and a smooth internal ball cutoff $\chi_J$. The accepted local Dirac estimate and Rellich compactness give the compact internal operator and its positive Gram operator

$$
J_{\tau,J}=\chi_J f_\tau(H_{s,\tau}),\qquad
\mathcal O_{\tau,J}=J_{\tau,J}^*J_{\tau,J}
=f_\tau(H_{s,\tau})\chi_J^2f_\tau(H_{s,\tau}).
\tag{12}
$$

These are compact on the stopped internal Hilbert space. Tensoring by the spectator identity is not asserted to be compact on the full product.

The spectral concentration in (11) makes $(1-f_\tau)\psi_{\tau,n}\to0$. Thus there is a complete alternative:

* Some fixed $\tau,J$ has positive $\limsup_n\langle\psi_{\tau,n},(\mathcal O_{\tau,J}\otimes I_{\rm sp})\psi_{\tau,n}\rangle$.
* Every such Gram tends to zero, in which case $\|\mathbf1_{\{r\le J\}}\psi_n\|\to0$ for every fixed $J$ on the entire pattern sum.

For the second assertion, approximate each bounded-ball multiplier on the packet by $\chi_J f_\tau$. There are only finitely many canonical rank patterns, so their local norms sum to zero. Conversely, internal escape makes every compact internal observation vanish: for compact $J_\tau$, the norm of $J_\tau\mathbf1_{\{r>A\}}$ tends to zero as $A\to\infty$. Spectator tensoring preserves that operator norm. The alternative therefore detects actual packet mass, including every copy, rather than an unproved property of a current tail.

## One complete refinement of an escaping admissible sequence

Assume the second alternative. Fix $\varepsilon,\delta>0$, and apply the complete sixty-seventh-batch forest to every current pattern, keeping all old free coordinates as spectators. Choose a common smooth energy window $f=f(H_s)$ and put

$$
\rho_n=G_{\varepsilon,\delta}f\psi_n,
\qquad
E_{G,\alpha}=(T'_\alpha+U_\alpha)G-GT_\alpha,
\qquad D=I-G^*G.
\tag{13}
$$

The new free coordinates are $u$. On the output, $r_{\rm out}$ contains both $u$ and the remaining stopped coordinates, while $r'_s$ contains only the latter. The exact forced equation is

$$
\boxed{
(T'_\alpha+U_\alpha)\rho_n
=q\rho_n\Gamma_\alpha
+Gf g_{\alpha,n}+E_{G,\alpha}f\psi_n.
}
\tag{14}
$$

The full incoming residual $g_n$ is retained. It contains every inherited connection, weight source, prior refinement error and copied-discard feedback already present in the actual packet.

At fixed parameters, internal escape and the original modules give

$$
\begin{gathered}
Df\in\mathcal R_{3/2}^{(r)},\qquad
E_{G,\alpha}f\in\mathcal R_{3/2}^{(r)},\qquad
U_\alpha Gf\in\mathcal R_1^{(r)},\\
\|\rho_n\|\to1,\qquad
\|(T'_\alpha-q\Gamma_\alpha^R)\rho_n\|\to0.
\end{gathered}
\tag{15}
$$

For the norm assertion, the off-band input tends to zero by (11), and
$\|f\psi_n\|^2-\|Gf\psi_n\|^2=\langle f\psi_n,Df\psi_n\rangle\to0$.
The last assertion follows from (14), using (10) and the decaying modules. No spectral projection has been moved through an original angular neck.

The incoming and new error terms have the stronger bounds needed for the new growing current:

$$
\boxed{
\|r_{\rm out}Gf g_n\|_{\rm rms}\longrightarrow0,
\qquad
\|r_{\rm out}E_Gf\psi_n\|_{\rm rms}\longrightarrow0 .
}
\tag{16}
$$

For the first, the actual weighted analysis gives
$\|r_{\rm out}Gv\|\le C_N\|rv\|$, and the fixed smooth filter has bounded first radial conjugation. Apply (10). For the second, multiplication by one radius leaves a half-power gain in the original three-halves module; internal escape supplies the limit. These estimates use the original scalar-column weights level by level, without a count or rescaling of terminal histories.

The new-connection result of the sixty-seventh batch applies to this input family. Its proof needs the fixed bounded energy module, canonical Weyl property and internal escape, all supplied above; it does not require the input to be a new physical eigenvector. Consequently

$$
\begin{aligned}
\limsup_n|j_{U,u,n}|&\le C(\varepsilon+\delta),\\
\limsup_n\|r'_sU\rho_n\|_{\rm rms}&\le C(\varepsilon+\delta),\\
j_{U,u,n}&=-2q\operatorname{av}_\alpha
\operatorname{Im}\langle U_\alpha\rho_n\Gamma_\alpha,A_u\rho_n\rangle .
\end{aligned}
\tag{17}
$$

These are the bounds for the entire new connection on the entire output. No selected fully free component is used.

## Preservation of free energy and weighted residual

The old free energy is directly nonincreasing:

$$
\mathfrak q_z[\rho_n]
=\nu\|Gf\nabla_z\psi_n\|^2
\le\nu\|\nabla_z\psi_n\|^2\longrightarrow0.
\tag{18}
$$

Both factors are contractions and commute with all old free derivatives. This statement needs no comparison of old growing currents.

Use a bounded symmetric outer-cutoff version of $A_u$ in the exact weak charge-current identity for (14). The two source currents tend to zero by (16) and
$\|r_{\rm out}^{-1}A_u\rho_n\|\le C$.
The latter follows from the bounded canonical graph and $|u|\le r_{\rm out}$. Since $i[T'_\alpha,A_u]=D_{u,\alpha}$, the Weyl property and stopped/free anticommutation give

$$
\boxed{
\mathfrak q_u[\rho_n]+j_{U,u,n}=o_{\varepsilon,\delta}(1),
\qquad
\limsup_n\mathfrak q_u[\rho_n]\le C(\varepsilon+\delta).
}
\tag{19}
$$

The outer cutoff is removed at fixed parameters and fixed sequence member using the displayed weighted pairings. No derivative of $g_n$ is required. An ordinary Weyl norm would not suffice for this step; the factor $r g_n$ in (10) is essential.

The next canonical residual is exactly

$$
g'_{\alpha,n}
=(T'_\alpha-q\Gamma_\alpha^R)\rho_n
=Gf g_{\alpha,n}+E_{G,\alpha}f\psi_n-U_\alpha\rho_n.
\tag{20}
$$

Use $r'_s\le r_{\rm out}$ in (16) and then (17):

$$
\boxed{
\limsup_n\|r'_s g'_n\|_{\rm rms}
\le C(\varepsilon+\delta).
}
\tag{21}
$$

The constants in (19), (21) are uniform in the forest parameters. Choose $\varepsilon_j,\delta_j\to0$, then select input indices $n_j\to\infty$ far enough along the preceding sequence to control its fixed-parameter errors. Equations (15), (18), (19), (21) produce another admissible sequence, now with $z$ and $u$ both counted as old free coordinates. Compact observation is tested afresh on that sequence. No assertion is made that all its stopped descendants escape.

## Strict descent with the complete history sum

On a canonical stopped rank pattern define

$$
\kappa=\sum_j(n_j-1),
\tag{22}
$$

summing over its nontrivial stopped factors. A genuine split lowers $\kappa$ by one. No operation increases it.

For a pattern with $\kappa>0$, the complete forest's initial global activity is fully active: its initial remaining radius and initial recorded radius agree, and $\varepsilon<1$. Thus a no-split output can only come from a selected original bounded core. Near-maximum selection then bounds the entire input remaining-stopped radius by $C_NR_0$. On an internally escaping input its total no-split norm tends to zero. The smooth input filter causes no support assumption: fixed-radius quasilocality gives the same vanishing norm after $f$.

This observation gives a statement on the whole history sum. Suppose an admissible sequence is asymptotically supported at $\kappa\le k$:

$$
\|\mathbf1_{\{\kappa>k\}}\psi_n\|\longrightarrow0.
\tag{23}
$$

If it has no positive compact Gram, the complete next refinement and its parameter diagonal satisfy

$$
\boxed{
\|\mathbf1_{\{\kappa>k-1\}}\rho_n\|\longrightarrow0
\qquad(k>0).
}
\tag{24}
$$

The portion inherited from $\kappa>k$ remains small by contraction. A portion with input $\kappa=k$ can stay above $k-1$ only on its no-split output, whose complete norm vanishes as just shown. These estimates are imposed among the finitely many conditions in the parameter diagonal. No actual row is deleted, and no current is asserted for a selected row.

Now suppose that every finite refinement stage had zero compact Gram for every fixed internal observation. Start from the finite maximum $k_0$ of $\kappa$ in the initial ambient sum and repeat (24). After at most $k_0$ repetitions all asymptotic mass is at $\kappa=0$. But on that entire canonical sector $H_s=0$, and (11) gives

$$
q\|\mathbf1_{\{\kappa=0\}}\psi_n\|
\le\|(\sqrt{H_s}-q)\psi_n\|\longrightarrow0.
\tag{25}
$$

Equations (24)--(25) contradict $\|\psi_n\|\to1$. Therefore a positive compact Gram must occur at some finite stage. The contradiction concerns the complete asymptotic mass, not a separately selected fully free row.

For the actual first packet of (8), its internally escaping input has already undergone a genuine split in asymptotic norm. Hence the patterns that can later have a positive Gram contain only proper factors of the original rank $N$. Possible no-split copies remain in the formulas but have vanishing mass and cannot supply that Gram.

## Quantitative identification of the observed energy

At the stage where observation occurs, choose a fixed canonical pattern $\tau$, a compact internal operator $J$, and a subsequence such that

$$
\liminf_n\|(J\otimes I_{\rm sp})\psi_{\tau,n}\|^2\ge\gamma>0.
\tag{26}
$$

The component is left unnormalized. Let

$$
P=\mathbf1_{\{q^2\}}(H_{s,\tau}),\qquad
P_\eta=\mathbf1_{[q-\eta,q+\eta]}(\sqrt{H_{s,\tau}}),\qquad
0<\eta<q/2.
\tag{27}
$$

The quantitative compact spectral estimate is

$$
\boxed{
\|(J(I-P)\otimes I)\psi_{\tau,n}\|
\le\|J(P_\eta-P)\|\,\|\psi_{\tau,n}\|
+\frac{\|J\|}{\eta}\,
\|(\sqrt{H_{s,\tau}}-q)\psi_{\tau,n}\|.
}
\tag{28}
$$

The first operator norm tends to zero as $\eta\downarrow0$: $P_\eta-P\to0$ strongly and $J$ is compact. The second term tends to zero at fixed $\eta$ by (11). Tensoring by the spectator identity changes neither norm. Consequently

$$
\boxed{
\begin{aligned}
\|(J(I-P)\otimes I)\psi_{\tau,n}\|&\longrightarrow0,\\
\liminf_n\|(P\otimes I)\psi_{\tau,n}\|^2
&\ge\frac{\gamma}{\|J\|^2}>0.
\end{aligned}
}
\tag{29}
$$

This proves the actual energy-$q^2$ point projection is nonzero. It does not infer an atom merely from concentration in a continuous band.

There is also a finite-dimensional observation at that same energy. By compactness of $JP$, choose a finite-rank projection $Q\le P$ with
$\|JP(I-Q)\|\le\sqrt\gamma/2$. Equations (26), (28) then imply

$$
\boxed{
\liminf_n\|(Q\otimes I)\psi_{\tau,n}\|^2
\ge\frac{\gamma}{4\|J\|^2},\qquad
\operatorname{Ran}Q\subset\ker(H_{s,\tau}-q^2).
}
\tag{30}
$$

This is an observation, not a new projector inserted into any physical analysis or source. No claim that $Q$ commutes with an inherited kernel is made. Formula (28) includes continuous and singular continuous spectrum, embedded thresholds, and point energies accumulating at $q^2$ on either side.

## From a tensor atom to proper-child atoms

On the observed canonical pattern, the stopped Hamiltonian has the actual product form

$$
H_{s,\tau}=\sum_{j=1}^{m}h_{n_j},\qquad
2\le n_j<N,
\tag{31}
$$

with rank-one zero-dimensional factors and all already free variables placed among the spectators. The canonical normalizations are unchanged. The point projection of this tensor sum is exactly

$$
\boxed{
\mathbf1_{\{q^2\}}(H_{s,\tau})
=\mathop{\sum}_{\substack{\epsilon_j\in\sigma_{\rm p}(h_{n_j})\cap[0,\infty)\\
                         \epsilon_1+\cdots+\epsilon_m=q^2}}^{\rm strong}
\bigotimes_{j=1}^{m}\mathbf1_{\{\epsilon_j\}}(h_{n_j}).
}
\tag{32}
$$

To prove (32), decompose each factor into its pure-point and continuous spectral subspaces. In a sector with at least one continuous factor, resolve all other energies first. The sum-energy condition fixes a singleton for that continuous factor, whose spectral projection is zero. The tensor spectral theorem, or Fubini on product spectral measures and density of finite tensor sums, therefore makes the whole singleton projection zero on that sector. On the all-atomic sector, the countable orthogonal eigenvalue decompositions give precisely the strong sum in (32). This argument allows infinite multiplicity and imposes no condition on threshold resonances.

Since (29) is nonzero, the sum in (32) is nonempty. Thus $q^2$ is an exact sum of actual proper-child point energies. Nonnegativity and $q>0$ imply that at least one child has

$$
\boxed{
\epsilon_j\in\sigma_{\rm p}(h_{n_j})\cap(0,\infty),
\qquad
\frac{q^2}{m}\le\epsilon_j\le q^2,
\qquad n_j<N.
}
\tag{33}
$$

The lower bound holds for a largest energy in the selected tuple. No zero mode is inserted into another factor unless its actual point projection at zero is nonzero.

If a retained tuple is wanted as well as existence, compactness provides it without an assumption on the distribution of mass over infinitely many tuples. Approximate $JP$ in operator norm by its restriction to a finite set $\mathcal F$ of the orthogonal tuple projections in (32), with error at most $\sqrt\gamma/2$. At least one tuple in that finite set, after a further subsequence, has mass with liminf at least
$\gamma/(4|\mathcal F|\|J\|^2)$.
This last projection is again only a spectral observation of the already controlled full packet.

## Point origin and nested parameter order

Every packet in the iteration retains an explicit physical origin. Suppressing subsequence indices, it has the form

$$
\rho^{(j)}
=K_jK_{j-1}\cdots K_1
\frac{W_LF\Psi}{\sqrt{X_L}},\qquad K_i=G_i f_i.
\tag{34}
$$

Each $G_i$ is a complete actual analysis on all current histories. The new-free test at stage $j$ pulls back to the original physical space as the bounded outer-cutoff version of

$$
b_{\rm ph}F^*W_L
(K_j\cdots K_1)^*A_{u_j}(K_j\cdots K_1)
W_LFb_{\rm ph}.
\tag{35}
$$

At fixed $L$ and fixed parameters, the weight is bounded and the smooth internal filters and admitted graph modules make the cutoff test bounded and symmetric. Later packets are not declared to be new physical eigenvectors. Their exact incoming residual and its proved radius weight are what justify the subsequent forced current calculation.

At every stage the source recurrence is exactly (20). In particular its iterated incoming term includes the full original $-WB_\alpha W^{-1}\xi_L$, all original $HB_0H^*$ mixed entries, the weight source, and every prior $E_G$ and $U$. The original unfiltered identity
$e'=E_G\eta+Ge-GB(I-G^*G)\eta$
is unchanged. The copied discard is used with its original three-halves module in (15)--(16) and in the accepted full new-connection budget. A zero initial value for a new auxiliary $U$ never removes the inherited residual $g_n$.

For the first stage, fix $\varepsilon,\delta$, remove outer test cutoffs at fixed $L$, take $L\to\infty$, and only then select the parameter diagonal establishing (8). At a later stage, fix its new parameters and take the limit along the preceding sequence. Then choose its parameter diagonal by a subsequence of that sequence. There are only finitely many stages and finitely many conditions at each step. Earlier convergence statements survive every later subsequence. No uniform polynomial parameter cost or exchange of these limits is required.

The original full-$\chi$ compatibility source and angular orders
$P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$
remain unchanged. Compact and atomic projections in (12), (27), (30), (32) are used for observation only; none is commuted through those operators.

## Consequence for the original fixed-rank point state

For an explicit spectral formulation, put $\mathcal E_1=\{0\}$ for the zero-dimensional rank-one factor and $\mathcal E_n=\sigma_{\rm p}(h_n)\cap[0,\infty)$ for $n\ge2$. Define the exact proper point-threshold set

$$
\mathcal T_N^{\rm pp}
=\bigcup_{\substack{n_1+\cdots+n_m=N,\ m\ge2\\1\le n_j<N}}
\{\epsilon_1+\cdots+\epsilon_m:\epsilon_j\in\mathcal E_{n_j}\}.
\tag{36}
$$

Unused rank-one factors may be added to an observed stopped pattern, so (32) proves the fixed-rank implication

$$
\boxed{\text{The actual point state satisfies (H)}
\quad\Longrightarrow\quad q^2\in\mathcal T_N^{\rm pp}.}
\tag{37}
$$

This set is an exact sum set, not its closure. In particular, for $q^2\notin\mathcal T_N^{\rm pp}$ the internally escaping failure branch (H) is impossible. The note does not remove the other failure branch in which the original normalized packet already retains compact internal mass, and therefore does not by itself prove $\Omega_{\rm phys}^{1/2}\Psi\in L^2$ or stronger spatial decay.

There is a useful quantitative contrapositive. If $q^2\notin\mathcal T_N^{\rm pp}$ but the half-position moment still fails, then some fixed internal radius $J$ and $\gamma>0$ must obey

$$
\liminf_{L\to\infty}
\|\mathbf1_{\{r\le J\}}\xi_L\|^2\ge\gamma.
\tag{38}
$$

Otherwise one could successively choose $L_n\to\infty$ with the mass in the radius-$n$ internal ball tending to zero, producing exactly the forbidden branch (H). Smooth ball cutoffs and the fixed internal energy filter turn (38) into a positive compact Gram of the original packet. This pre-refinement observation has the earlier energy range $[0,q^2]$; the exact energy-$q^2$ conclusion proved above applies to the admissible class (10), whose free energy has already been shown to vanish. These two observations are not identified.

All of (H), (37), (38) concern one fixed $N$ and one fixed point state. They do not compare different ranks, give constants uniform in $N$, or control how $\mathcal T_N^{\rm pp}$ meets a shrinking $1/N$ window. Excluding the proper thresholds, resolving the compact-retention moment-failure branch, or establishing the required uniform large-rank energy bound remains necessary for the original finite-mass question.

No external literature, forum source, numerical research calculation or symbolic research calculation was used. Only this new note was written.

## Seventieth-batch continuation

The seventieth batch removes the internal-escape hypothesis through a growing identity core and complete inherited-current transport. For an actual fixed-rank positive point multiplet, half-position-moment failure now forces the same exact proper-child point threshold, including the original compact-retention branch. This is not a rank-uniform point-spectrum exclusion. See the [compact-retention derivation](stopped-compact-retention.md).
