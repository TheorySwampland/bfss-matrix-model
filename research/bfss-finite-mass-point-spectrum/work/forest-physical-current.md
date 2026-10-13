# Physical current of the full stopping forest

## Result and scope

The actual bounded chart corrections compose to a physical self-adjoint observable whose charge Euler current contains exactly the quadratic supercharge multiplier of every final stopped physical child. Its remaining current has two parts: the one-step fast error and an explicit pairing with the actual inherited charge source. No derivative of that source is required, and no analyzed coefficient is assigned a child eigenvalue or a canonical spectral projector.

The full error is perturbative on the original physical massive band at the controlled floor

$$
R_0=C_0N^{235/14}.
$$

Here $C_0$ is a sufficiently large fixed constant. The largest source contribution is $O(C_0^{-7/4}N^{-1/2})$ in the charge current; the summed fast contribution is $O(C_0^{-1/2}N^{-39/28})$. The construction uses the original moving floor, common fast band, fast gate, and stopping rule. The stopped quadratic term remains signed and is not estimated away.

This is a twenty-ninth-batch derivation, pending independent review. The inputs are [Gated physical chart current](gated-chart-current.md), [Adaptive physical forest frame](adaptive-forest-frame.md), [Ancestor-adapted child frame](ancestor-adapted-frame.md), [Common frame connection](common-frame-connection.md), and the actual diagonal estimate in [Smooth common fast band](common-fast-band.md). The stronger weighted source convention in [Recursive eigenstate source](recursive-eigenstate-source.md) is retained in the source algebra below. No external spectral result or partner-local claim is used.

## Actual forest and observable

Use the sequential canonical product spaces $\mathcal K_j$ and actual contractions $G_j:\mathcal K_j\to\mathcal K_{j+1}$, with

$$
F_0=I,\qquad F_{j+1}=G_jF_j,\qquad
m\le N-1,\qquad \mathfrak F=F_m.
\tag{1}
$$

Each nonidentity component processes one child of rank $n\le N$. Every other canonical coordinate belongs to its spectator vector $z$, and

$$
R_c(z)=\sqrt{R_0^2+\delta^2|z|^2},\qquad
\delta=(8\sqrt N)^{-1}.
\tag{2}
$$

Let $T_{j,\alpha}$ be the canonical graded product charge and $A_j$ ordinary dilation of all canonical bosonic coordinates. Write $M_{j,\alpha}$ for the entire quadratic multiplication part of $T_{j,\alpha}$, including all active and stopped physical factors. The free relative centers contribute zero to $M_j$. Thus

$$
i[T_{j,\alpha},A_j]-T_{j,\alpha}=-3M_{j,\alpha}.
\tag{3}
$$

On a component processed at stage $j$, let $C_j$ be the bounded even correction of the actual gated physical chart observable:

$$
A_{{\rm K},j}=A_j+C_j,\qquad
C_j=C_j^*,\qquad \|C_j\|\le Cn.
\tag{4}
$$

Identity components have $C_j=0$. All scalar weights, collars, and original gates remain in $C_j$. Define the physical forest observable by

$$
\boxed{
A_{\rm for}=A_0+\sum_{j=0}^{m-1}F_j^*C_jF_j.
}
\tag{5}
$$

The correction in (5) is bounded, self-adjoint, and even, with norm at most $CN^2$. Hence (5) is self-adjoint on $D(A_0)$. This operator definition does not require any charge commutator regularity or virial limit.

## Spectator quadratic contribution

The one-child identity in the preceding batch kept the spectator quadratic current on its input. To telescope the **total** $M_j$ into the next coefficient space, its discarded part must also be included. It is signed: a quadratic supercharge multiplier is not a nonnegative spectator energy.

For one exterior branch use the actual vectors

$$
v=U\zeta au,\qquad
\eta=\sigma J^*v,\qquad
w=\sigma(I-JJ^*)v,\qquad
y=\sqrt{1-\sigma^2}\,v,\qquad
y_f=\sqrt{1-\zeta^2}\,au.
\tag{6}
$$

The spectator multiplier intertwines the child slice and extraction, with their actual graded signs. It commutes with the scalar gates and the even fast projection. Consequently its quadratic form decomposes exactly into the retained core, retained $\eta$, and the three discarded vectors $w,y,y_f$. There is no retained-normal spectator cross term.

The total spectator Yukawa lower bound is

$$
K_{\rm sp}[h]+V_{\rm sp}[h]
\le C\left(q_{\rm sp}[h]+N^{3/2}\int |z|\,|h|^2\right).
\tag{7}
$$

Indeed, if the spectator physical ranks are $n_\ell$ and their radii are $r_\ell$, then $\sum_\ell n_\ell^{3/2}r_\ell\le(\sum_\ell n_\ell^3)^{1/2}|z|\le N^{3/2}|z|$. The quadratic multiplier satisfies $\|M_{{\rm sp},\alpha}h\|\le C V_{\rm sp}[h]^{1/2}$; the fixed sixteen-charge average only changes the numerical constant.

On the analyzed exterior support, $B\ge cR_c(z)$, so $|z|\le C\delta^{-1}B\le C\sqrt N B$. The spectator charge commutes with $\sigma$, $J$, the child slice, and the fast gate. Its derivative of $a$ is already part of the actual scalar IMS budget. Thus, after summing the current branch labels,

$$
q_{\rm sp}[w]+q_{\rm sp}[y]\le q_{\rm sp}[v],\qquad
W_h:=\int B|h|^2\le Cn^{9/2}\mathcal F,
\qquad h=w,y,
\tag{8}
$$

where $q_{\rm sp}[v]\le C\mathcal F$ in the summed estimate. Equations (7)--(8) give

$$
\begin{aligned}
|\langle h,M_{{\rm sp},\alpha}h\rangle|
&\le CR_0^{-1/2}\sqrt{W_h}\,
\sqrt{q_{\rm sp}[h]+N^2W_h}\\
&\le C(n^{9/4}+Nn^{9/2})R_0^{-1/2}\mathcal F
\le CN^{11/2}R_0^{-1/2}\mathcal F.
\end{aligned}
\tag{9}
$$

The band complement in (8) has the same support in $b,z$ even though its fast variable is unrestricted after projection. For the original fast tail, the selected-child coercivity gives

$$
\|y_f\|\le Cn^{3/2}R_0^{-1}q_{\rm prod}[y_f]^{1/2},\qquad
\int r|y_f|^2\le Cn^3R_0^{-1}q_{\rm prod}[y_f].
\tag{10}
$$

Here $|z|\le C\sqrt N r$ follows from the actual exterior scalar support. Hence

$$
|\langle y_f,M_{{\rm sp},\alpha}y_f\rangle|
\le Cn^{3/2}R_0^{-1}
\sqrt{1+N^2n^3/R_0}\ q_{\rm prod}[y_f].
\tag{11}
$$

All floors used below make the square root bounded. Equations (9)--(11) are below the existing selected-child fast-current powers after replacing $n$ by $N$. They permit the exact total-product one-step identity

$$
\boxed{
i[T_{j,\alpha},A_j+C_j]-T_{j,\alpha}
=-3G_j^*M_{j+1,\alpha}G_j+\mathcal E_{j,\alpha}.
}
\tag{12}
$$

The error in (12) includes these actual discarded spectator quadratic forms as well as all errors in the preceding batch. Without this addition, replacing the input spectator current by $G_j^*M_{{\rm sp},j+1}G_j$ would omit $M_{{\rm sp},j}(I-G_j^*G_j)$.

## Exact source composition

Define the canonical prefix source as an operator from the original physical form domain to the stage Hilbert space:

$$
\mathcal S_{j,\alpha}=T_{j,\alpha}F_j-F_jQ_{N,\alpha},
\qquad \mathcal S_{0,\alpha}=0.
\tag{13}
$$

For the bounded $C_j$, exact charge-form algebra gives

$$
\begin{aligned}
i[Q_{N,\alpha},F_j^*C_jF_j]
={}&F_j^*i[T_{j,\alpha},C_j]F_j\\
&+i\left(F_j^*C_j\mathcal S_{j,\alpha}
-\mathcal S_{j,\alpha}^*C_jF_j\right).
\end{aligned}
\tag{14}
$$

The adjoints in the second line denote the corresponding sesquilinear forms. In particular, (14) never differentiates $\mathcal S_j u$ and does not require $C_jF_ju$ to belong to a charge operator domain. On a compact physical core, insert (3) and (12) into (14). The quadratic multipliers telescope exactly:

$$
\boxed{
\begin{aligned}
i[Q_{N,\alpha},A_{\rm for}]-Q_{N,\alpha}
={}&-3\mathfrak F^*M_{\rm stop,\alpha}\mathfrak F
+\mathcal E_{{\rm for},\alpha},\\
\mathcal E_{{\rm for},\alpha}
={}&\sum_{j<m}F_j^*\mathcal E_{j,\alpha}F_j\\
&+i\sum_{j<m}\left(F_j^*C_j\mathcal S_{j,\alpha}
-\mathcal S_{j,\alpha}^*C_jF_j\right).
\end{aligned}
}
\tag{15}
$$

Here $M_{\rm stop}=M_m$ is the canonical graded sum of the physical quadratic multipliers of every stopped nontrivial leaf on each final label. Rank-one leaves and free centers contribute zero. The core coefficient is retained with its original stopping multiplier; it is not replaced by a child spectral projection.

For completeness, every previously retained charge correction and its source are still present in (13). Use the convention of the recursive eigenstate source note:

$$
D_{j,\alpha}=T_{j,\alpha}+B_{j,\alpha},\qquad
B_{j+1,\alpha}=U_{j,\alpha}+G_jB_{j,\alpha}G_j^*,
\tag{16}
$$

where $U_j$ includes the exact local common diagonal and geometric connection. Let $\Delta_j=I-G_j^*G_j$ and $r_{j,\alpha}=(T_{j+1,\alpha}+U_{j,\alpha})G_j-G_jT_{j,\alpha}$. For an actual eigenmultiplet $\Psi$, set $\eta_j=F_j\Psi$ and write

$$
D_{j,\alpha}\eta_j=\sqrt\varepsilon\,\eta_j\Gamma_\alpha+s_{j,\alpha}.
$$

The complete recurrence and the source in (15) are precisely

$$
\boxed{
\begin{aligned}
s_{j+1,\alpha}
&=G_js_{j,\alpha}+r_{j,\alpha}\eta_j
-G_jB_{j,\alpha}\Delta_j\eta_j,\\
\mathcal S_{j,\alpha}\Psi
&=s_{j,\alpha}-B_{j,\alpha}\eta_j.
\end{aligned}
}
\tag{17}
$$

Thus the inherited correction, inherited source, and discarded-vector feedback all enter the source pairing. Changing the retained correction convention changes the two terms on the second line of (17) by opposite amounts. The physical current (15) is unchanged. The estimates below bound the complete canonical combination; they do not assign the stronger weighted source bound of $s_j$ to $s_j-B_j\eta_j$.

## All-form source without a repeated unit cost

Set $R=R_0$ and assume initially $R\ge C_0N^{27/2}$. Before the coarse simplification in the common-frame analysis theorem, its intrinsic row has coefficient

$$
\kappa_n=Cn^{77/4}R^{-3/2}
\tag{18}
$$

on the input charge graph norm and mass terms

$$
C\left(n^{125/4}R^{-5/2}+n^{23}R^{-2}
+n^{65/4}R^{-3/2}\right)\|u\|.
\tag{19}
$$

The usual diagonal bound would add $Cn^{14}R^{-1}\|u\|$. Keeping this unsimplified bound already gives $a_n=Cn^{14}/R$ at the stated floor, instead of the published conservative $Cn^{17}/R$. It is enough for a full-current floor $R=C_0N^{35/2}$.

A better bound uses the actual diagonal rather than its uniform operator norm. The existing weighted diagonal and curvature estimates give, after summing the actual branches,

$$
\begin{aligned}
\|W\eta\|_{\rm rms}
&\le Cn^{51/2}R^{-7/4}\mathfrak V_0(u)^{1/4}\|u\|^{1/2},\\
\mathfrak V_0(u)
&\le C\left[R^{-1}q_{\rm prod}[u]+n^{3/2}\|u\|^2\right].
\end{aligned}
\tag{20}
$$

The smaller $R^{-1}$ and $n^4R^{-3}$ mass terms in the original curvature budget are absorbed at this floor. If $A=q_{\rm prod}[u]^{1/2}$ and $M=\|u\|$, (20) implies

$$
\|W\eta\|_{\rm rms}
\le C\left[n^{51/2}R^{-2}\sqrt{AM}
+n^{207/8}R^{-7/4}M\right].
\tag{21}
$$

Use $\sqrt{AM}\le(A+M)/2$. Since $R\ge Cn^{27/2}$, its coefficient on $A$ is bounded by (18), and its mass coefficient is bounded by the second term of (21). The first two terms in (19) are bounded by $Cn^{207/8}R^{-7/4}M$. The original Gaussian gate row costs $Cn^{13/2}R^{-1}M$, and the scalar connection costs at most $Cn^2R^{-1}M$.

Consequently the **canonical** actual one-step source obeys

$$
\boxed{
\begin{aligned}
\|(T_{j+1,\alpha}G_j-G_jT_{j,\alpha})u\|_{\rm rms}
&\le\kappa\,q_{T_j}[u]^{1/2}+a\|u\|,\\
\kappa&=CN^{77/4}R^{-3/2},\\
a&=C\left(N^{65/4}R^{-3/2}
+N^{207/8}R^{-7/4}+N^{13/2}R^{-1}\right).
\end{aligned}
}
\tag{22}
$$

This is an all-form analysis statement on the actual canonical product. The spectator derivative of the moving cutoff is in the scalar connection bound. No spectator moment or coefficient spectral assumption is used. Nor is (22) a new synthesis estimate for arbitrary coefficient vectors.

For $\eta_j=F_ju$, put $A_j=q_{T_j}[\eta_j]^{1/2}$ and $M=\|u\|$. Contractivity and (22) give

$$
A_{j+1}\le(1+\kappa)A_j+aM.
\tag{23}
$$

The common floor makes $N\kappa$ bounded, with a small bound after increasing $C_0$. Hence

$$
\boxed{
A_j\le C(A_0+NaM),\qquad
\|\mathcal S_{j,\alpha}u\|_{\rm rms}
\le Cj(\kappa A_0+aM).
}
\tag{24}
$$

For the second estimate, telescope the actual source through the later contractions and use $N\kappa\le C$. The right side includes the induced $j\kappa NaM$ term in $CjaM$. This recurrence retains only decaying mass coefficients. Iterating the rough local bound $q_s[\eta]^{1/2}\le C(\sqrt{\mathcal F}+\|u\|)$ instead would add a fixed unit cost at each step and would not yield (24).

## Summed current budget

Let

$$
\mathcal F_j=C\left[A_j^2+
\left(N^{24}R^{-2}+N^{15/2}R^{-1}\right)M^2\right].
\tag{25}
$$

Label-summed Cauchy--Schwarz in the actual one-step current, including (9)--(11), gives

$$
\begin{aligned}
|\mathcal E_{j,\alpha}[\eta_j]|_{\rm rms}
\le C\bigl[&N^{39/2}R^{-2}\sqrt{\mathcal F_j}\,A_{j+1}
+N^{81/4}R^{-3/2}\sqrt{\mathcal F_j}\,M\\
&+(N^7R^{-1/2}+N^{51/4}R^{-2})\mathcal F_j\\
&+(N^{9/4}R^{-1/2}+N^{31/4}R^{-2})\sqrt{\mathcal F_j}\,M\\
&+N^{3/2}R^{-1}(A_j^2+N^{15/2}R^{-1}M^2)
+N^{29/4}R^{-1}M^2\bigr].
\end{aligned}
\tag{26}
$$

The first term uses the **actual next canonical product energy** $A_{j+1}$, which dominates the summed selected-child slow forms. It does not reintroduce the additive unit norm from a separate projection estimate. The last line contains the original removed fast tail, the physical cutoff current, and the scalar patch. Identity components contribute zero. No root or forest-label count occurs within a stage.

The complete source-current term in (15) has the bound

$$
\boxed{
\left|i\sum_{j<m}\left(F_j^*C_j\mathcal S_{j,\alpha}
-\mathcal S_{j,\alpha}^*C_jF_j\right)[u]\right|_{\rm rms}
\le CN^3(\kappa A_0+aM)M.
}
\tag{27}
$$

This follows from $\|C_j\|\le CN$, $\|F_ju\|\le M$, (24), and $\sum_{j<m}j\le N^2/2$. Its $N^3$ is a conservative depth-and-correction cost. No cancellation of inherited sources has been assumed.

Every term of $\mathcal E_{\rm for}$ therefore extends as a continuous Hermitian form on the original physical energy domain. The retained stopped multiplier in (15) is initially interpreted on the compact core. The companion [Physical weak curvature and virial domain](physical-virial-domain.md) supplies its unique weak form extension at each fixed rank and proves the physical virial theorem for the bounded completion (5). Its rank-dependent form constant is not used in any quantitative estimate here.

## Original physical massive band

Let

$$
P_N=\mathbf1_{[a_*/(2N),b_*/(2N)]}(H_N),\qquad
0<a_*<b_*<\infty,
\qquad R=C_0N^{235/14}.
\tag{28}
$$

For $u\in\operatorname{Ran}P_N$, $A_0\le C_{b_*}N^{-1/2}M$. Equations (22)--(24) give $Na\le CN^{-5/2}$ at the selected floor, and therefore

$$
\sup_{j\le m}A_j\le C_{b_*}N^{-1/2}M,\qquad
\sup_{j<m}\mathcal F_j\le C_{b_*}N^{-1}M^2.
\tag{29}
$$

Insert (29) into (26) and sum at most $N$ stages. The largest term is $N^7R^{-1/2}M^2$, so

$$
\sum_{j<m}|\mathcal E_{j,\alpha}[F_ju]|_{\rm rms}
\le C_{b_*}C_0^{-1/2}N^{-39/28}M^2.
\tag{30}
$$

The source-current bound (27) becomes

$$
C_{b_*}\left[
N^{87/4}R^{-3/2}+N^{77/4}R^{-3/2}
+N^{231/8}R^{-7/4}+N^{19/2}R^{-1}
\right]M^2.
\tag{31}
$$

The third term is $C_0^{-7/4}N^{-1/2}M^2$ and sets the chosen floor. The first is $C_0^{-3/2}N^{-24/7}M^2$; the other terms are smaller. Polarization on the original physical band now gives, for each of the sixteen charge directions,

$$
\boxed{
\|P_N\mathcal E_{{\rm for},\alpha}P_N\|
\le C_{b_*}\left[
C_0^{-7/4}+C_0^{-1/2}N^{-25/28}
+C_0^{-1}N^{-41/14}\right]N^{-1/2}.
}
\tag{32}
$$

Only the fixed conversion between an individual charge and the sixteen-charge average is absorbed in the constant. No projector onto a canonical coefficient band appears. The physical Hamiltonian charge product identity bounds its error relative to the physical energy by a constant times the bracket in (32). One first chooses $C_0$ large, then $N$ large.

## Actual eigenstate current

Using the companion fixed-rank weak form and virial theorem, (15) extends to the physical charge form domain. If $H_N\psi=\varepsilon\psi$ with $\varepsilon\in[a_*/(2N),b_*/(2N)]$, its Hamiltonian virial identity is therefore

$$
\boxed{
0=2\varepsilon\|\psi\|^2
-6\operatorname{Re}M_{\rm stop,\alpha}
[\mathfrak FQ_{N,\alpha}\psi,\mathfrak F\psi]
+2\operatorname{Re}\mathcal E_{{\rm for},\alpha}
[Q_{N,\alpha}\psi,\psi].
}
\tag{33}
$$

Both arguments of the stopped form are actual analyzed physical vectors. Equation (33) does not replace $\mathfrak FQ_{N,\alpha}\psi$ by a canonical child charge applied to $\mathfrak F\psi$. That replacement would introduce precisely the source in (13).

Let $\epsilon_N$ denote the bracket in (32), including its constant. Since the physical charge preserves the original spectral band and $\|Q_{N,\alpha}\psi\|=\sqrt\varepsilon\|\psi\|$, (32)--(33) imply the necessary condition

$$
\left|3\operatorname{Re}M_{\rm stop,\alpha}
[\mathfrak FQ_{N,\alpha}\psi,\mathfrak F\psi]
-\varepsilon\|\psi\|^2\right|
\le C_{a_*}\epsilon_N\,\varepsilon\|\psi\|^2.
\tag{34}
$$

Thus an actual massive eigenstate would have to carry essentially its entire virial energy in the signed stopped-child current. The fast and source contributions cannot supply it at this floor. This is a necessary condition; no estimate here prohibits the stopped factors from satisfying it.

## Remaining stopped current

The result in (32) controls the full fast and source error, at a larger floor than the one-refinement result. It does not establish the same statement at $R=C_0N^{27/2}$.

The exact unresolved term is

$$
-3M_{\rm stop,\alpha}[\mathfrak Fu,\mathfrak Fu].
\tag{35}
$$

Its stopped physical factors need not be ground states, eigenvectors, or canonical spectral vectors. Their actual equations are forced equations (17). The adaptive stopping support relates their radii to all free centers, but does not give a sign or a perturbative massive-band bound for (35).

The quantitative transfer in (27) still uses a strong analysis intertwiner bound multiplied by bounded observable corrections. Thus the smaller floor obtained by retaining the actual diagonal estimate is a concrete current estimate, not a replacement for spectral propagation or a removal of the internal child Hamiltonians. The previously published two-sided strong comparison uses a coarser synthesis estimate; (22) alone does not improve that theorem. What is added here is the exact stopped-current reduction, a controlled spectator transport, and a complete source estimate for its actual physical observable. Positive point-spectrum exclusion or construction, and finite-mass accumulation, remain unresolved.
