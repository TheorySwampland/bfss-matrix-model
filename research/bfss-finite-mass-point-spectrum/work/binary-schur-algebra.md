# Finite Schur algebra with the complete square column

The thirty-eighth-batch [physical square calculation](binary-square-column.md) shows that the sufficient uncontracted targets below do not follow from first kinetic control: gauge reconstruction leaves a genuine second slow derivative, and the axial odd multiplier has a larger rank scale. The thirty-ninth-batch [response-form theorem](binary-response-form.md) closes the complete ordered response graph and controls the full metric contraction below target by form duality. The [axial nonmetric calculation](binary-axial-contraction.md) has a separate frozen scope. The exact finite algebra below remains valid; the substantive target is now the nonmetric moving-row contraction.

## Result

The retained expression from [the normal elimination](binary-retained-charge.md) admits a finite, ordered regrouping through the complete physical square column. Put

$$
\begin{gathered}
\mathcal Q=E+s+R_0+R_1,\qquad P=JJ^*,\quad Q=1-P,\\
A=P\mathcal QP,\quad C=Q\mathcal QP,\quad G=C^*,\qquad
D=Q\mathcal QQ=B+V,\\
B=E+QsQ,\quad V=Q(R_0+R_1)Q,\quad R=B^{-1},\qquad
H=Q\mathcal Q^2P=DC+CA.
\end{gathered}
\tag{1}
$$

The letter $R$ in this note denotes the inverse $B^{-1}$, not the physical remainder $R_0+R_1$. The inverse is the completed moving inverse already constructed. A full inverse of $D$ is neither introduced nor assumed.

For the actual nested cutoffs $\chi_1,\chi_2$, define

$$
\begin{aligned}
W_\chi={}&\chi_1R^2-\chi_2RV\chi_1R^2-\chi_2R^2V\chi_1R,\\
E_\chi={}&(\chi_2-\chi_1)R^2V
 +\chi_2RV\chi_1R^2V
 +\chi_2R^2V\chi_1RV.
\end{aligned}
\tag{2}
$$

On compact smooth physical input $f=Ju$ supported in the initial slow set $S_0$, the exact common-core identity is

$$
\boxed{
S_2f=(I+GW_\chi C)Af-GW_\chi Hf-GE_\chi Cf.
}
\tag{3}
$$

Every product in (2) retains its displayed order. In particular, the derivatives in $V\chi_1$ act on $\chi_1$. The complete square $H$ includes the moving projection, the reconstructed derivative, and every Gauss term. Formula (3) combines the source defect, the moving anticommutator defect, the mixed response, and the second response without estimating those terms separately.

Let $M=N-1$, $d\asymp N^{5/6}$, and retain the established scales

$$
t=\frac{\sqrt{NM}}d=O(N^{1/6}),\qquad
\delta=\frac t{\sqrt d}=O(N^{-1/4}),\qquad
\rho=N^{-1/2}.
\tag{4}
$$

The finite-output consequence of the existing graph estimates proved below gives

$$
\begin{aligned}
\|GW_\chi C f\|&\le C\delta^2\|f\|,\\
\|GE_\chi Cf\|&\le C\delta^3\|Cf\|_{X_k}
 +C\delta^2e^{-c d^{3/2}}\|Cf\|_{X_k}.
\end{aligned}
\tag{5}
$$

Here $k$ is one fixed finite excitation weight; its precise value is immaterial because the initial physical column $C$ has occupation at most four. The first estimate is an operator estimate on retained inputs supported in $S_0$. It therefore applies to $Af$ without requiring a bound on a derivative of $Af$. For the natural compact data of [the effective-charge calculation](binary-effective-charge.md), $\|Cf\|_{X_k}=O(t)$ and the second line is $O(N^{-7/12})$.

Let $H_0$ and $H_1$ be the fast-even and fast-odd parts of the complete column $H$. The resulting estimate is

$$
\boxed{
\begin{aligned}
\|S_2f\|\le{}&(1+C\delta^2)\|Af\|
 +C\frac{t}{d}\|H_0f\|_{X_k}\\
&+C\frac{\delta^2+\rho}{\sqrt d}\|H_1f\|_{X_k}
 +C\delta^3\|Cf\|_{X_k}
 +C\delta^2e^{-c d^{3/2}}\|Cf\|_{X_k}.
\end{aligned}
}
\tag{6}
$$

Thus the sufficient square-column criteria at the target scale are

$$
\|H_0Ju\|_{X_k}=O(N^{1/6}),\qquad
\|H_1Ju\|_{X_k}=O(N^{5/12}).
\tag{7}
$$

These estimates are not established here. They are conditions on the complete physical square column, not on separate pieces of the slow square or on a child singlet substituted for an inverse response. The direct source bound and natural first kinetic bound do not imply (7).

This is a focused thirty-seventh-batch derivation, pending independent review. [ENTRY.md](../ENTRY.md) was read in full. The preceding normal-elimination and effective-charge estimates are inputs and were not reaudited. No spectral conclusion is drawn.

## Exact ordered identity

Write

$$
L_\chi=\chi_1R-\chi_2RV\chi_1R,
\qquad S_2f=Af-GL_\chi Cf.
\tag{8}
$$

Since $D=B+V$, right multiplication gives

$$
RD=I+RV,\qquad R^2D=R+R^2V.
\tag{9}
$$

For any column input $g$ supported in $S_0$, $\chi_1g=g$ with equality on a neighborhood of its support. Consequently,

$$
\begin{aligned}
W_\chi Dg
={}&\chi_1Rg+\chi_1R^2Vg
 -\chi_2RV\chi_1Rg-\chi_2RV\chi_1R^2Vg\\
&-\chi_2R^2Vg-\chi_2R^2V\chi_1RVg\\
={}&L_\chi g-E_\chi g.
\end{aligned}
\tag{10}
$$

There is no commutation of a cutoff through $R$ in this calculation. Apply (10) to $g=Cf$ and use $DCf=Hf-CAf$. This proves (3). The same support statement applies to $CAf$ because $A$ and $C$ are local differential operators.

Without cutoffs, the algebra becomes

$$
\begin{gathered}
W=R^2-R^2VR-RVR^2,\\
R-RVR=WD+R^2VRV+RVR^2V.
\end{gathered}
\tag{11}
$$

The additional term in (2) is exactly the error caused by the different left cutoffs. It has distant slow support and is controlled by inverse localization, rather than set equal to zero.

## Finite-output graph consequence

The estimates needed for (5) are consequences of the accepted moving inverse graph, finite excitation bandwidth, and local Gauss-preserving kinetic estimate. This section supplies the extra adjoint argument; simply taking the adjoint of an estimate that loses a positive excitation weight would not suffice.

Let $\Pi_{\le m}$ denote the moving total-occupation projection and let $\chi$ be a compact physical slow cutoff. For each fixed $m$, the useful bounds are

$$
\begin{aligned}
\|\Pi_{\le m}V\chi Rr\|&\le C_m\delta\|r\|,\\
\|G_0\chi Rr\|&\le C\delta\|r\|,\qquad
\|G_1\chi Rr\|\le C\rho\|r\|.
\end{aligned}
\tag{12}
$$

To derive the first line, use the exact bandwidth of $V$:

$$
\Pi_{\le m}V\chi R
=\Pi_{\le m}V\Pi_{\le m+4}\chi R.
\tag{13}
$$

This identity is for the moving differential operator, so it includes derivatives of the occupation projections. For $\eta=Rr$, the already proved inverse graph bounds give $\|\eta\|\le Cd^{-1/2}\|r\|$ and $\|E\eta\|+\|s\eta\|\le C\|r\|$. The finite-band estimate for $[s,\mathscr N]$ gives $\|[s,\Pi_{\le m+4}]\|\le C_m t$. Hence $\psi=\Pi_{\le m+4}\chi\eta$ satisfies

$$
\begin{aligned}
\|\psi\|+\|a\psi\|_{\ell^2}&\le C_md^{-1/2}\|r\|,\\
\|E\psi\|+\|s\psi\|
 +\|Ea\psi\|_{\ell^2}+\|sa\psi\|_{\ell^2}
 &\le C_m\|r\|.
\end{aligned}
\tag{14}
$$

For the annihilator terms, the finite occupation cutoff bounds $a$, while its moving commutator with $s$ is the same coefficient commutator used in the preceding local graph argument. Its cost $t/\sqrt d$ is absorbed. All projections and cutoffs remain residual-gauge-equivariant. The complete local slow-square estimate therefore applies with its intermediate Gauss identity unchanged and yields the same $N^{3/4}\|r\|$ weighted kinetic allowance as before. Inserting this allowance in the reconstructed derivative estimate gives the $\rho$ bound; the multiplier estimate gives the $\delta$ bound. This proves the first line of (12).

The row $G_0$ has fast input occupation at most two and is a multiplier. The row $G_1$ has fast input occupation at most four, as follows by adjunction from the physical source column. Applying the same argument to these rows proves the second line. This improves the source space of these fixed-output rows; it does not assert that the full map $V\chi R$ is bounded on unweighted $L^2$.

Moving a scalar cutoff from the right to the left of $V$ or $G_1$ introduces only its actual first-order commutator. The coefficient of this commutator is covered by the reconstructed estimate with $p_*$ replaced by the weighted cutoff gradient. It is no larger than the corresponding allowance in (12). Thus the analogous bounds hold for $\Pi_{\le m}\chi VR$ and $\chi GR$.

Adjunction now gives, for $g$ with fixed finite occupation and compact support inside the physical region,

$$
\|RVg\|\le C_m\delta\|g\|,
\qquad
\|RCf\|\le C\delta\|f\|.
\tag{15}
$$

For example, choose $\chi=1$ near the support of $g$. Then $Vg=V\chi g$, and the first estimate is the adjoint of the finite-output row $\Pi_{\le m}\chi VR$. The second is the adjoint retained-row estimate. The compact cutoff versions, including $R\chi C$, follow by the same commutator argument. The assertions are first proved on the smooth core and extend by closure. In particular, (15) can define $RVg$ for finite-occupation $L^2$ data even when $Vg$ is only a distribution.

Both bounds in (15) hold with any fixed positive output weight $X_k$:

$$
\boxed{
\|RVg\|_{X_k}\le C_{k,m}\delta\|g\|_{X_{k+O(1)}},
\qquad
\|RCf\|_{X_k}+\|R\chi Cf\|_{X_k}
 \le C_k\delta\|f\|.
}
\tag{16}
$$

Here the initial occupation remains fixed. One direct proof applies the preceding adjoint argument to $RW_kVg$ or $RW_kCf$. The source has a fixed finite occupation bound, so in the adjoint row $W_k$ is restricted to finitely many occupation blocks. The argument proving (12) then changes only its constant. Commuting the output weight through the inverse adds

$$
R[B,W_k]R(Vg)
\quad\text{or}\quad
R[B,W_k]R(Cf).
\tag{17}
$$

The established bound $\|[s,W_k]W_k^{-1}\|\le C_kt$ and $\|R\|\le Cd^{-1/2}$ allow absorption for sufficiently large $N$. Bounded weight truncations justify this argument on the closure. The same proof works after the already permitted exponential slow conjugation. It provides exponential localization for $RVg$ even though $Vg$ need not have an independently bounded $L^2$ norm.

This is the reason no uniform second-derivative estimate on $u$ is needed for the error in (3). Such an estimate would have been needed for the cruder assertion $\|VCJu\|\lesssim t^2$, which is not used.

## Remainder and right factor

The two nondistant terms of $GE_\chi Cf$ are

$$
\begin{aligned}
G\chi_2RV\chi_1R^2VCf
 &=(G\chi_2R)(V\chi_1R)(RVCf),\\
G\chi_2R^2V\chi_1RVCf
 &=(G\chi_2R^2V\chi_1)(RVCf).
\end{aligned}
\tag{18}
$$

The first has bound $C\delta^3\|Cf\|_{X_k}$ by the known forward weighted map and (16). For the second, the adjoint row is

$$
(G\chi_2R^2V\chi_1)^*
=\chi_1VR^2\chi_2C.
\tag{19}
$$

The rightmost $R\chi_2C$ has every fixed output weight with norm $O(\delta)$ by (16). Applying $\chi_1VR$ gives another factor $\delta$. Thus the row in (19) has norm $O(\delta^2)$ and (18) again costs $C\delta^3\|Cf\|_{X_k}$.

For the remaining term $G(\chi_2-\chi_1)R^2VCf$, the source $Cf$ is in $S_0$, while the support of $\chi_2-\chi_1$ has distance at least $cd$ from it. The exponentially conjugated version of (16), followed by one further inverse and the retained row estimate, gives the second term on the right of (5). In this use, cutoff derivatives are included in the row estimate. Exponential localization is not inferred by assuming that an inverse output is compact.

Finally,

$$
\begin{aligned}
G\chi_1R^2Cf&=(G\chi_1R)(RCf),\\
G\chi_2RV\chi_1R^2Cf&=(G\chi_2R)(V\chi_1R)(RCf),\\
G\chi_2R^2V\chi_1RCf&=(G\chi_2R^2V\chi_1)(RCf).
\end{aligned}
\tag{20}
$$

Their operator bounds on compact retained input are $O(\delta^2)$, $O(\delta^3)$, and $O(\delta^3)$ respectively. This proves the right-factor assertion in (5), including its application to $Af$.

## Parity of the complete column

Let $\Gamma_f$ be the constant fast parity, normalized to act as $+1$ on $P$. Set

$$
q_0=s+R_0,\qquad q_1=E+R_1,\qquad
C_j=Qq_jP,\quad V_j=QR_jQ,\quad S=QsQ.
\tag{21}
$$

The two exact physical columns are

$$
\begin{aligned}
H_0&=Q(q_0^2+q_1^2)P
 =(S+V_0)C_0+(E+V_1)C_1+C_0A,\\
H_1&=Q\{q_0,q_1\}P
 =(E+V_1)C_0+(S+V_0)C_1+C_1A.
\end{aligned}
\tag{22}
$$

These formulas exhibit the terms that were separate defects in the preceding batch. For example $SC_0+C_0A=Qq_0^2P-V_0C_0$, while the additional $q_1^2$ column supplies $EC_1+V_1C_1$. The odd square contains both mixed columns. No piece is replaced by a classical equation of motion or by a singlet Hamiltonian.

To quantify the parity gain, put

$$
B'=\Gamma_fB\Gamma_f=-E+S,\qquad
R'=B'^{-1},\qquad K=\{E,S\},\qquad
M_\pm=\tfrac12(R^2\pm R'^2).
\tag{23}
$$

The exact moving inverse identity is

$$
\boxed{M_-=-R^2KR'^2.}
\tag{24}
$$

Indeed $B'^2-B^2=-2K$ and the ordinary resolvent identity gives (24). The established bound $K:X_{k+1}\to X_k$ has size $t\sqrt d$; $K$ is retained, not set to zero. Therefore

$$
\|G_0\chi_1M_-r\|
\le C\frac{\delta^2}{\sqrt d}\|r\|_{X_k},
\qquad
\|G_1\chi_1M_+r\|
\le C\frac{\rho}{\sqrt d}\|r\|_{X_k}.
\tag{25}
$$

Every correction to $\chi_1R^2$ in $W_\chi$ has retained-row norm at most $C\delta^2/\sqrt d$ between suitable fixed excitation weights, directly from the existing forward weighted maps. Since the cutoffs commute with parity, (25) yields

$$
\begin{aligned}
\|GW_\chi H_0f\|
 &\le C\frac{\delta}{\sqrt d}\|H_0f\|_{X_k},\\
\|GW_\chi H_1f\|
 &\le C\frac{\delta^2+\rho}{\sqrt d}\|H_1f\|_{X_k}.
\end{aligned}
\tag{26}
$$

The coefficients are $O(N^{-2/3})$ and $O(N^{-11/12})$. Combining (3), (5), and (26) proves (6).

## Remaining condition

The natural compact data used here are precisely the source assumptions already stated for the retained construction, together with $\|u\|=O(1)$ and the actual weighted first kinetic estimate $\|p_*u\|^2\le CN^{7/3}$. They give $\|C_0Ju\|_{X_k}=O(t)$ and $\|C_1Ju\|_{X_k}=O(N^{-1/12})$. The additional low-charge condition $\|su\|=O(N^{-1/2})$, if available, combines with the proved moving compression to give $\|AJu\|=O(N^{-1/2})$.

On those data, the only term in (3) still requiring a new estimate at the target scale is the complete column $GW_\chi HJu$. Conditions (7) are one sufficient way to estimate it; direct cancellation in this row-contracted column could give a weaker sufficient hypothesis. The first kinetic bound does not control the uncontracted square column automatically, and no such implication is asserted.

The note proves the finite algebra and its remainder reduction. It does not prove (7), construct the missing compact child probability bound, produce a common correction for sixteen charges, or infer an exact positive spectral atom.
