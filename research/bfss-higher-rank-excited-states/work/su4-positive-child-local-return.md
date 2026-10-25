# SU(4) positive child local return

Date: 2026-10-25. Batch: 108. Status: a fixed positive continuous child band has a uniform complete-product resolvent between physical child weights, with an unrestricted nonnegative spectator. This gives a return observed in a sublinear physical child region from the entire positive-weight upper-cone plateau source. It also gives a local residence bound with every strict exponent above one. The unobserved child output and the child-zero branch remain separate. The unit [entry](../ENTRY.md) was read fully, together with the current status and next step 5. The deduction awaits independent review.

The input is the actual physical SU(2) [continuous-channel estimate](su2-continuous-channel.md), equation (1), and its physical charge spectral calculus, equations (16)–(22). Its finite point projection consists of the complete allowed eigenspaces; their Schwartz regularity is established in [positive eigenfunction decay](su2-positive-eigenfunction-decay.md). No child position is identified with free scattering position.

## Physical band and complete graph

Let \(h=D^2=H_2\) be one actual physical child, let \(A\ge0\) be an independent self-adjoint spectator, and put
\[
K=h+A,\qquad r=\langle X\rangle,\qquad
\mathcal V=D((1+K)^{1/2}).
\]
For the actual \(22\) application, \(A=h_{\rm other}+T_Y\), \(T_Y=-\Delta_Y/2\), and \(m=\langle Y\rangle\). Thus the graph observation contains the selected child charge, the other physical child charge, and all outer derivatives. No spectator energy restriction is imposed in the final estimate.

Use the physical pivot to define
\[
\mathcal V_q^r=\{v:r^qv\in\mathcal V\},\qquad
\mathcal Y_q^r=(\mathcal V_{-q}^r)^*.
\tag{1}
\]
Choose one fixed real \(\eta\in C_c^\infty((0,\infty))\), with
\(\operatorname{supp}\eta\subset[d_0,d_1]\), \(d_0>0\), and let \(P_{\rm c}\) remove the entire child point spectrum. Equivalently,
\[
\eta(h)P_{\rm c}=\eta(h)(1-P_J),\qquad
P_J=\mathbf1_J(h)P_{\rm pp},
\tag{2}
\]
where \(J\Subset(0,\infty)\) contains the support of \(\eta\) with a positive margin. The projection \(P_J\) is finite rank with Schwartz range. This equivalence is used only in a fixed smooth band; it asserts no weighted boundedness of the infinite point projection.

For a fixed compact total-energy interval \(I\), the result is
\[
\boxed{
R_K(z)\eta(h)P_{\rm c}:
\mathcal Y_b^r\longrightarrow\mathcal V_{-a}^r
\quad\hbox{uniformly},\qquad
a,b>\tfrac12,\quad
\operatorname{Re}z\in I,\quad 0<|\operatorname{Im}z|\le1 .
}
\tag{3}
\]
The constant is independent of the spectator operator and its spectral multiplicity. The selected limits exist strongly at each fixed real energy, as do their reflected adjoints. The incoming and outgoing limits at a positive child energy can differ. No norm-continuity assertion for the full spectator direct integral is needed below.

## Weighted Hilbert estimate

First take \(1/2<s<1\) and set \(W_s=r^{-s}\). Resolve the complete spectator spectrum, writing its spectral parameter as \(\tau\ge0\). The fiber is
\[
W_s(h-(z-\tau))^{-1}\eta(h)P_{\rm c}W_s.
\tag{4}
\]
If \(\operatorname{Re}(z-\tau)\ge d_0/2\), the shifted real energy lies in a fixed compact positive interval. The admitted physical child LAP bounds (4). Inserting \(\eta(h)\) in its displayed slot is justified by the weighted boundedness of the smooth charge functional calculus. For example \(r^s\eta(h)r^{-s}\) is bounded for \(0\le s\le1\), by the charge commutator argument in the cited continuous-channel note.

If \(\operatorname{Re}(z-\tau)<d_0/2\), the support of \(\eta\) is separated from that energy by \(d_0/2\). The ordinary spectral bound controls the unweighted middle operator; multiplying on the two sides by \(W_s\) preserves its norm. Thus the direct integral proves
\[
\sup_z\|W_sR_K(z)\eta(h)P_{\rm c}W_s\|\le C_s.
\tag{5}
\]
In particular the spectator can have arbitrary spectrum at the parent energy. Its zero free-momentum fiber is included; the positive child band is the source of the estimate.

## Full form endpoint

Here is the graph lift, including the large spectator spectrum. Choose a fixed \(B>\sup I+2\) and split the spectator by its exact spectral projections \(\mathbf1_{[0,B]}(A)\) and \(\mathbf1_{(B,\infty)}(A)\). These commute with the child radius.

On the first part the spectator form factor \(A^{1/2}\) is bounded. The physical child form has the observation \((1,D)\), and the charge product rule shows that the norm in (1) is equivalent to the sum of its weighted Hilbert, weighted child-charge and weighted spectator-form components. In particular a source admits a bounded graph representation
\[
F=f_0+D f_1+A^{1/2}f_2,\qquad
\sum_{j=0}^2\|r^sf_j\|\le C_s\|F\|_{\mathcal Y_s^r}.
\tag{6}
\]
The represented order in (6) is retained. The bounded logarithmic derivative of \(r^s\) makes this equivalent to the representation obtained from the graph Riesz map.

Choose a second smooth child cutoff equal to one on \(\operatorname{supp}\eta\). Distribute these two cutoffs to the two sides of the inverse. Every endpoint child charge then occurs in a bounded smooth function \(D^j\eta_*(h)\), with \(j\le2\), before taking the weighted Hilbert estimate. Its weighted conjugation is bounded for \(|s|\le1\): apply the same charge functional calculus to \(q^j\eta_*(q^2)\). Subtracting the finite Schwartz projection in (2) preserves these bounds. The bounded factors \(A^{1/2}\mathbf1_{[0,B]}(A)\) commute with all child weights. Applying (5) to each of the finitely many represented graph blocks proves the complete \(\mathcal Y_s^r\to\mathcal V_{-s}^r\) estimate on this part.

On the second part, \(K-\operatorname{Re}z\) is uniformly coercive relative to \(1+K\). Use the softened child weight
\[
w=(R_0^2+|X|^2)^{s/2}.
\]
It is equivalent to \(r^s\), commutes with \(A\), and satisfies \(\|w^{-1}[D,w]\|\le C_s/R_0\). Conjugating the closed form gives an arbitrarily small form perturbation after choosing \(R_0\) once. The same Lax–Milgram argument as the weighted-gap proof in [complementary high and point current](su4-complement-high-point-current.md), equations (4)–(5), therefore yields
\[
R_K(z)\mathbf1_{(B,\infty)}(A):
\mathcal Y_s^r\longrightarrow\mathcal V_s^r .
\tag{7}
\]
The smooth finite-band operator (2) preserves the weighted form and its dual, uniformly in \(A\), since it commutes with \(A^{1/2}\). Its insertion in (7) is consequently allowed. Embedding \(\mathcal V_s^r\) into \(\mathcal V_{-s}^r\) completes the symmetric version of (3). This step keeps the full spectator form at both endpoints; a Hilbert bound alone would not justify discarding its high-energy graph.

For general \(a,b>1/2\), choose \(1/2<s<\min\{a,b,1\}\). Bounded scalar multipliers and their charge product rule give
\(\mathcal Y_b^r\hookrightarrow\mathcal Y_s^r\) and
\(\mathcal V_{-s}^r\hookrightarrow\mathcal V_{-a}^r\).
This proves (3).

## Selected limit

The weak physical child boundary values in the admitted LAP suffice for a strong selected product realization here. Fix \(1/2<s_0<s<1\) and smooth child cutoffs on the two sides of the positive band. The weighted endpoint factors
\[
r^{-s}\eta_1(h)r^{s_0},\qquad
r^{s_0}\eta_2(h)r^{-s}
\tag{8}
\]
are compact on the physical child Hilbert space. Their exterior tails are small because \(s-s_0>0\) and the smooth spectral calculus preserves weight \(s_0\). On a fixed physical ball, spectral smoothing and ordinary local ellipticity give the compactness by Rellich. The same assertion holds with the finitely many child-charge factors used in (6), and with the finite Schwartz point corrections.

Sandwich the uniformly bounded, weakly convergent child resolvent at weight \(s_0\) between these compact factors. Finite-rank approximation gives operator-norm convergence for each fixed child fiber at weight \(s\). The gapped fiber portion has its ordinary continuous limit. Spectral integration in \(\tau\), dominated by the uniform complete-form bound, then gives strong convergence for each product source. The same proof with the reflected parameter gives strong convergence of the reflected adjoints. Density of the graph source representation and the bounded high-spectator inverse remove its temporary spectral restriction.

Thus all estimates below hold for either selected limit and for strongly convergent inputs in their stated source space. They do not convert a varying weak source into a strong response.

## Physical cut and local residence

Let \(\chi_{L,\rm in}\) and \(\chi_{L,\rm out}\) be smooth physical child cutoffs supported in \(r\le CL\), with their ordinary \(L^{-1}\) derivative bounds and \(L\ge1\). The source and observation multiplier bounds in the complete graph give
\[
\boxed{
\|\chi_{L,\rm out}R_K(z)\eta(h)P_{\rm c}\chi_{L,\rm in}\|
_{\mathcal Y_0\to\mathcal V_0}
\le C_{a,b}L^{a+b},\qquad a,b>\tfrac12 .
}
\tag{9}
\]
In particular the exponent can be any \(1+\varepsilon\), \(\varepsilon>0\). This is the available residence estimate at \(L=R^\alpha\). It does not claim the sharp endpoint \(CL\). Both local cuts act on the actual physical radius; the nonlocal child spectral cap remains between them in exactly the displayed order.

More generally separate input and output radii give \(C L_{\rm out}^aL_{\rm in}^b\). The observation cut in (9) is essential to this unweighted local conclusion. Before that cut the output of (3) still has the negative child weight \(-a\).

## Entire plateau source

Return to \(A=h_{\rm other}+T_Y\) and the complete outer-weighted spaces \(\mathcal V_q^{\rm out}\), \(\mathcal Y_q^{\rm out}\). Let \(\beta\) be an actual smooth upper-cone plateau multiplier supported where
\[
r\le Cm,
\]
with its physical charge derivatives bounded at the corresponding cone scales. Let \(\psi_\alpha\) be an actual physical observation cut supported where
\[
r\le Cm^\alpha,\qquad 0<\alpha<1,
\]
with child derivative \(O(m^{-\alpha})\) and outer derivative \(O(m^{-1})\). Additional physical cuts in the other child may be retained when their bounded charge derivative estimates hold. These conditions are satisfied by the proper radial cuts used in [ground mixed current](su4-ground-mixed-current.md).

For any positive \(\sigma,t\), the multiplier bounds are
\[
\begin{aligned}
\beta &: \mathcal Y_\sigma^{\rm out}\longrightarrow\mathcal Y_b^r,
&& b\le\sigma,\\
\psi_\alpha &: \mathcal V_{-a}^r\longrightarrow\mathcal V_{-t}^{\rm out},
&& \alpha a\le t.
\end{aligned}
\tag{10}
\]
For the first bound, reflect the complete test map and use the bounded multiplier \(m^{-\sigma}\beta r^b\). For the second use \(m^{-t}\psi_\alpha r^a\). Their child, other-child and outer derivatives are bounded under the stated conditions, so (10) is a complete form and dual-form assertion, rather than a comparison only of Hilbert weights.

Combining (3) and (10) proves the concrete positive-source return
\[
\boxed{
\psi_\alpha R_K^\pm(E)\eta(h)P_{\rm c}\beta:
\mathcal Y_\sigma^{\rm out}
\longrightarrow\mathcal V_{-t}^{\rm out},
\qquad
\tfrac12<b\le\sigma,\quad
\tfrac12<a,\quad \alpha a\le t .
}
\tag{11}
\]
In particular \(\sigma,t>1/2\) and \(0<\alpha<1\) always permit strict choices. The source need only lie in the whole upper cone \(r\le Cm\); it need not have the sublinear output support. For example \(\sigma=t=19/20\), \(\alpha=9/10\) permit \(a=b=3/4\).

All outer scales are handled at once by (10). No outer dyadic partition is commuted through the inverse, and no off-diagonal outer decay is presumed. On one common outer annulus \(m\asymp R\), the source/test factor furnished by the two cutoff estimates is \(R^{b+\alpha a-\sigma-t}\), which is decaying for strict choices in (11).

## Actual source order and remaining branch

For the extracted actual field \(a_c\), retain the full source
\[
S=(K-z)a_c.
\]
The [upper-cone current admission](su4-upper-cone-current-admission.md), equation (14), supplies
\(\beta S\in\mathcal Y_\sigma^{\rm out}\), with its norm bounded by the original coupled datum. Therefore (11) applies directly to
\(\psi_\alpha R_K(z)\eta(h)P_{\rm c}(\beta S)\).
It does not replace \(\beta S\) by \((K-z)(\beta a_c)\): their difference is the actual padding current \([K,\beta]a_c\). That current and both opposite collision-current signs remain in any use of the field equation.

The fixed positive band can be placed strictly below a ceiling \(M>\sup I+1\). Then any original sharp bounded-continuous cap \(\mathbf1_{[0,M]}(h)P_{\rm c}\) is exactly \(P_{\rm c}\) on this smooth band. Its spectral edge is absent from (3)–(11). Spectral portions with child energy above the parent ceiling retain their separate genuine high-energy gap estimate. On sufficiently distant source annuli, a moving low-child cutoff whose energy width tends to zero vanishes on this fixed band; its complementary cutoff equals the identity there. These statements are spectral identities in the source slot, not commutations through the physical cuts.

For two continuous children, (11) can be used for either fixed positive child band with the other entire physical child in the spectator. It does not by itself cover both children near zero when the outer kinetic energy is also unresolved, nor does it provide the whole-child unobserved return. The exact positive-energy partition and the correlated use of both current equations are separate assembly steps. Every original source metric, Gram term, finite point coordinate, opposite current and independent old residual remains in that assembly.
