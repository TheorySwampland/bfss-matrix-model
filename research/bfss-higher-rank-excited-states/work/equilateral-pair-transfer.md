# Equilateral pair transfer

Date: 2026-10-14. Status: an exact selected order-$h^2$ coefficient in the labeled SU(3) oscillator fiber, in the fixed spectral slice and the off-energy-only canonical dressing described below. It is independent of the diagonal slow momentum at the stated equilateral shape. The calculation includes the quartic potential, the orbital Gauss square, the virtual full bosonic cubic, and exclusion of the relevant oscillator-frame derivative terms. It is not a coefficient after a Weyl-equivariant fixed-$\lambda$ projection, an invariant passage amplitude, or a spectral exclusion theorem.

The unit [ENTRY](../ENTRY.md) was reread in full. The adopted source is `fast:gauge-momentum` and `fast:density` in [the exact slice](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), with the Hamiltonian normalization and oriented oscillators of [triangle–pair transition](triangle-pair-transition.md). The dressing convention is the one in [second-order crossing vertex](second-order-crossing-vertex.md#convention). The symbolic extraction is recorded in [the accompanying script](equilateral_pair_transfer.py); its mathematical support and the terms excluded from that extraction are given here.

## Result

Let $e,y$ be orthonormal spatial vectors and let $f$ be a real unit vector orthogonal to their plane. Before subtracting the irrelevant common center, choose equilateral centers

$$
c_1=-\frac{s}{2}e,\qquad
c_2=\frac{\sqrt3s}{2}y,\qquad
c_3=\frac{s}{2}e,\qquad s>0.
\tag{1}
$$

All three root frequencies are $s$. Use the fixed-$e$ spectral slice $t_e=0$, arbitrary fixed diagonal Cartan slow momentum $\xi$, and the normalized rootwise bosonic creators defined below. The calculation is first performed at $\xi=0$; [the slow-momentum argument](#slow-momentum) proves that these selected entries do not change with $\xi$. The fast supersymmetric vacuum is $\Omega$, and the Cartan Clifford coefficient $\sigma$ is arbitrary. Set

$$
\begin{aligned}
a_{ab}(f)&=B_{ab,f}^\dagger B_{ba,y}^\dagger,\\
b_{ab}(f)&=B_{ab,y}^\dagger B_{ba,f}^\dagger,
\qquad a<b.
\end{aligned}
\tag{2}
$$

The symbol $y$ on a creator denotes the unit in-plane transverse oscillator, not the unnormalized fixed-slice coordinate $t_y$. Each vector $a_{ab}(f)\Omega\otimes\sigma$ and $b_{ab}(f)\Omega\otimes\sigma$ is normalized when $\sigma$ is normalized. At fast energy $2s$, the selected canonical effective coefficient is

$$
\boxed{
\left.H_2^{\mathrm{eff}}\right|_{\{a_{ab},b_{ab}\}\to\{a_{13},b_{13}\}}
=\frac1{s^2}
\begin{pmatrix}
-3/2&1/2\\
1/2&-3/2
\end{pmatrix}
\otimes I_{\mathcal F_C},
\qquad ab=12\ \text{or}\ 23.
}
\tag{3}
$$

Rows and columns use the order $(a,b)$. The selected block has eigenvalues $-s^{-2}$ on the orientation-symmetric vector and $-2s^{-2}$ on the orientation-antisymmetric vector. The same formula holds for complex $f$ by complex linearity and sesquilinearity; it is the identity on the seven-dimensional out-of-plane vector polarization.

The two entries in the first column have the following distinct contributions at $s=1$:

| Output | $V_4$ | Orbital Gauss square $K_4$ | Virtual $-C_3RC_3$ | Total |
| --- | ---: | ---: | ---: | ---: |
| $a_{13}(f)$ | $1/2$ | $-5$ | $3$ | $-3/2$ |
| $b_{13}(f)$ | $-1$ | $0$ | $3/2$ | $1/2$ |

Here $C_3=V_3+K_3$ is the complete bosonic cubic. Omitting either its kinetic part or its virtual contribution changes the answer.

## Slice convention

Use Hermitian matrices with scalar product $\operatorname{Tr}(XY)$ and real bracket $(XY-YX)/i$. Write $[\ ,\ ]_{\rm mat}$ for the ordinary matrix commutator. In each unordered root plane the orthonormal real color basis is

$$
X_{ab}=\frac{E_{ab}+E_{ba}}{\sqrt2},\qquad
Y_{ab}=\frac{-i(E_{ab}-E_{ba})}{\sqrt2}.
\tag{4}
$$

Let $d_{ab}=c_e^a-c_e^b$ and $v_{ab}=c_\perp^a-c_\perp^b$. On the fixed slice the fast quadratic bosonic Hamiltonian has matrices

$$
\frac12p^T\left(I+\frac{vv^T}{d^2}\right)p
+\frac12t^T(r^2I-vv^T)t,
\qquad r^2=d^2+|v|^2.
\tag{5}
$$

At (1), the in-plane scalar scaling factors are

$$
\kappa_{12}=\kappa_{23}=2,\qquad \kappa_{13}=1.
\tag{6}
$$

Thus, for either orientation of each root,

$$
\begin{aligned}
t_{ab,y}&=\frac{\kappa_{ab}}{\sqrt{2s}}
\left(B_{ab,y}^\dagger+B_{ba,y}\right),\\
p_{ab,y}&=\frac{i}{\kappa_{ab}}\sqrt{\frac{s}{2}}
\left(B_{ab,y}^\dagger-B_{ba,y}\right),\\
t_{ab,f}&=\frac1{\sqrt{2s}}
\left(B_{ab,f}^\dagger+B_{ba,f}\right),\\
p_{ab,f}&=i\sqrt{\frac{s}{2}}
\left(B_{ab,f}^\dagger-B_{ba,f}\right).
\end{aligned}
\tag{7}
$$

The positive-$y$ unit transverse spatial vectors corresponding to the scalar modes are

$$
s_{12}=-\frac{\sqrt3}{2}e+\frac12y,\qquad
s_{23}=\frac{\sqrt3}{2}e+\frac12y,\qquad
s_{13}=y.
\tag{8}
$$

The gauge transformation from these perpendicular coordinates to the fixed slice gives (6). These phase choices are part of (3).

The leading and orbital pieces of the eliminated longitudinal momentum are

$$
(p_0)_{ab}=-\frac{v_{ab}\cdot p_{ab}}{d_{ab}},\qquad
(p_1)_{ab}=-\frac{\sum_r[t_r,p_r]_{{\rm mat},ab}}{d_{ab}},
\qquad a\ne b.
\tag{9}
$$

Their diagonal entries are zero. In particular,

$$
(p_0)_{12}=-\sqrt3\,p_{12,y},\qquad
(p_0)_{23}=\sqrt3\,p_{23,y},\qquad
(p_0)_{13}=0.
\tag{10}
$$

The Hamiltonian expansion is $H_0+hH_1+h^2H_2+\cdots$. In this notation the bosonic cubic and direct quartic pieces are

$$
\begin{aligned}
V_3&=-\sum_{i<j}\operatorname{Tr}
\left([c_i,t_j]_{\rm mat}+[t_i,c_j]_{\rm mat}\right)
[t_i,t_j]_{\rm mat},\\
K_3&=\operatorname{Tr}(p_0p_1),\qquad C_3=V_3+K_3,\\
V_4&=-\frac12\sum_{i<j}\operatorname{Tr}[t_i,t_j]_{\rm mat}^2,\\
K_4&=\frac12\operatorname{Tr}p_1^2.
\end{aligned}
\tag{11}
$$

In a differential-operator formulation the kinetic expressions are symmetrized. Their ordering corrections have lower bosonic degree and cannot contribute to the four external factors required here. Each selected cubic monomial uses three distinct root planes, so no ordering correction enters its extracted value either.

Let $P$ include every neutral occupation at energy $2s$, including fermionic decorations, and let $Q=1-P$. In the instantaneous oscillator frame, extend $P$ by constant occupation labels and set

$$
R=Q(H_f-2s)^{-1}Q.
\tag{12}
$$

The scalar slow kinetic symbol shifts all fast energies equally and cancels from this denominator.

Use the skew-Hermitian normal-form generator with vanishing $PP$ and $QQ$ blocks, solving $[H_0,S]=-H_{1,\mathrm{off}}$. The selected second coefficient is $PH_2P-PH_1RH_1P$. The additional Weyl term $\bigl(\{H_0,S\}-\{S,H_0\}\bigr)/(2i)$ has zero $PP$ block because $P$ is constant and $H_0$ is block diagonal. No further order-$h$ unitary inside $P$ is applied.

## Direct coefficient

The four external bosons are two annihilations on root $12$ and two creations on root $13$. Their polarizations all lie in the span of $y,f$. Consequently other spatial directions can be omitted when extracting the quartic coefficient. In that two-dimensional calculation,

$$
V_3=-\operatorname{Tr}[c_y,t_f]_{\rm mat}[t_y,t_f]_{\rm mat},\qquad
V_4=-\frac12\operatorname{Tr}[t_y,t_f]_{\rm mat}^2.
\tag{13}
$$

Expanding (13) with (7), the coefficients of

$$
\begin{aligned}
M_k&=B_{13,f}^\dagger B_{31,y}^\dagger B_{12,f}B_{21,y},\\
M_l&=B_{13,y}^\dagger B_{31,f}^\dagger B_{12,f}B_{21,y}
\end{aligned}
\tag{14}
$$

in $V_4$ are $1/2$ and $-1$ at $s=1$.

For the orbital square, put $M=\sum_r[t_r,p_r]_{\rm mat}$. Only the longitudinal $23$ root can provide all four external factors, and

$$
\left.K_4\right|_{\text{four external factors}}
=-4M_{23}M_{32}.
\tag{15}
$$

At unit frequency the $y$ and $f$ parts of $M_{23}$ are

$$
\begin{aligned}
M_{23}^{(y)}
&=i\left[
\frac34B_{21,y}^\dagger B_{13,y}^\dagger
-\frac54B_{21,y}^\dagger B_{31,y}
+\frac54B_{12,y}B_{13,y}^\dagger
-\frac34B_{12,y}B_{31,y}
\right],\\
M_{23}^{(f)}
&=i\left[-B_{21,f}^\dagger B_{31,f}
+B_{12,f}B_{13,f}^\dagger\right],\qquad
M_{32}=-M_{23}^\dagger.
\end{aligned}
\tag{16}
$$

Equations (15)–(16) give coefficient $-5$ for $M_k$ and zero for $M_l$. Terms from reordering (15) have at most two external bosonic factors and do not affect this extraction.

## Virtual coefficient

The source and either target have even occupation parity separately on all three root planes. A bosonic cubic has rootwise parity $(1,1,1)$. To remove the two root-$12$ bosons and create the two root-$13$ bosons in two cubic operations, each operation must annihilate one $12$ boson and create one $13$ boson. The remaining field creates or annihilates the root-$23$ intermediate. Therefore every shared intermediate has one boson on each root and energy $3s$; no energy-$5s$ intermediate can connect both endpoints.

Charge neutrality requires the created $13$ boson to have the same orientation as the removed $12$ boson. The two possible time orderings are exhaustive. For the aligned output $a_{13}(f)$ the intermediate states are

$$
\begin{aligned}
I_{k,+}&=B_{21,y}^\dagger B_{13,f}^\dagger B_{32,y}^\dagger\Omega,\\
I_{k,-}&=B_{12,f}^\dagger B_{31,y}^\dagger B_{23,y}^\dagger\Omega.
\end{aligned}
\tag{17}
$$

For the crossed output $b_{13}(f)$ they are

$$
\begin{aligned}
I_{l,+}&=B_{21,y}^\dagger B_{13,y}^\dagger B_{32,f}^\dagger\Omega,\\
I_{l,-}&=B_{12,f}^\dagger B_{31,f}^\dagger B_{23,f}^\dagger\Omega.
\end{aligned}
\tag{18}
$$

Each is normalized; the Cartan factor is unchanged. Out-of-plane rotation covariance fixes the internal polarization to $y$ in (17) and to $f$ in (18). The following table lists the exact unit-edge entries. “In” means $\langle I,C_3a_{12}(f)\Omega\rangle$ and “out” means $\langle a_{13}(f)\Omega,C_3I\rangle$ or $\langle b_{13}(f)\Omega,C_3I\rangle$, as appropriate.

| Intermediate | $V_3$ in | $K_3$ in | $C_3$ in | $V_3$ out | $K_3$ out | $C_3$ out | Product |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $I_{k,+}$ | $\sqrt6/4$ | $-\sqrt6/2$ | $-\sqrt6/4$ | $0$ | $5\sqrt6/4$ | $5\sqrt6/4$ | $-15/8$ |
| $I_{k,-}$ | $0$ | $-\sqrt6/4$ | $-\sqrt6/4$ | $\sqrt6/4$ | $\sqrt6/2$ | $3\sqrt6/4$ | $-9/8$ |
| $I_{l,+}$ | $-\sqrt6/4$ | $0$ | $-\sqrt6/4$ | $\sqrt6/4$ | $\sqrt6/2$ | $3\sqrt6/4$ | $-9/8$ |
| $I_{l,-}$ | $\sqrt6/4$ | $0$ | $\sqrt6/4$ | $-\sqrt6/4$ | $0$ | $-\sqrt6/4$ | $-3/8$ |

All denominators in $R$ are $+1$ at unit edge. The overall minus sign in $-C_3RC_3$ therefore gives $+3$ for $k$ and $+3/2$ for $l$. Combining these with the direct coefficient proves the first column of (3).

Every fermionic part of $H_1$ has only one bosonic field: the Yukawa term and the longitudinal linear-momentum–Gauss-spin cross term. Two such vertices have insufficient bosonic degree. One such vertex paired with a triangle cubic has odd parity on two root planes, which cannot connect these source and target states. This excludes virtual mixed bosonic–fermionic contributions without choosing a Cartan spinor. Direct orbital–spin terms have degree two and spin-square terms have degree zero, so neither contributes.

## Static derivative term

The preceding polynomial calculation alone does not establish the full static oscillator-frame coefficient. Slow kinetic energy produces connection terms even at $\xi=0$. Their vanishing for this particular mixed-polarization transfer uses the alignment of root $13$ with the fixed slice direction.

For one real color component, the normalized ground Gaussian in fixed-slice coordinates has width

$$
\Gamma(d,v)=rI-\frac{vv^T}{r},\qquad
\Omega_{\rm bos}(t)\ \propto
\exp\left(-\frac12t^T\Gamma t\right).
\tag{19}
$$

This follows directly from (5). At root $13$, $v_{13}=0$, so

$$
\partial\Gamma_{13}=(\partial r_{13})I.
\tag{20}
$$

Hence a first slow derivative of the root-$13$ bosonic vacuum creates only a trace pair with matching spatial polarizations. It cannot create either mixed pair $a_{13}(f)$ or $b_{13}(f)$. A choice of rotating orthonormal frame adds number-preserving generators and does not change this pair-creation statement.

Let $\mathcal A_j=U^*\partial_jU$ be the skew-Hermitian connection of the product instantaneous oscillator frame. It is a sum of rootwise generators. The slow Laplacian contributes terms of the forms $\partial_j\mathcal A_j$ and $\mathcal A_j^2$. A derivative of a rootwise generator still acts on one root and cannot transfer two bosons between different roots. The only possible four-field cross-root term in $\mathcal A_j^2$ must annihilate the mixed pair on root $12$ and create the mixed pair on root $13$. Its root-$13$ factor vanishes by (20). The same argument applies to a root-$23$ source. Fermionic frame terms cannot supply either required bosonic pair.

There is also a mixed slow–fast kinetic term. Restoring the slow symbol in the exact gauge formula gives

$$
(p_{\rm slow})_{ab}
=-\frac{\sum_r[t_r,\xi_r]_{{\rm mat},ab}}{d_{ab}},
\qquad
p_e=p_0+h p_1+h p_{\rm slow}+\text{spin terms}.
\tag{21}
$$

Conjugating into the instantaneous frame replaces $\xi_j$ by $\xi_j-ih\mathcal A_j$. At $\xi=0$, the quartic contribution from (21) has the form $p_0t\mathcal A$, symmetrized. Its $p_0t$ factor is supported on a single root. To produce the selected transfer there are only two possibilities:

* If $p_0t$ creates the root-$13$ pair, its coefficient is zero because $(p_0)_{13}=0$.
* If $p_0t$ annihilates the source pair, $\mathcal A_{13}$ must create the mixed target pair, which is zero by (20).

Derivatives of the coefficients in (21) leave at most two bosonic fields. Density conjugation also has insufficient degree: the exact density depends only on the slow diagonal $c_e$. Ordering terms, density terms, and the direct orbital–spin and slow–spin terms therefore cannot supply the four required external fields. This exhausts the static derivative corrections to the selected entries.

These exclusions are specific to the mixed target polarization and the root-$13$ alignment in (1). They do not justify dropping connection terms for a general pair-transfer tensor.

## Slow momentum

The selected entries (3) are unchanged at nonzero diagonal Cartan $\xi$. At the fixed shape, write the first coefficient by bosonic degree and root support as

$$
H_1(\xi)=C_3+F_1+D_2(\xi).
\tag{22}
$$

Here $F_1$ denotes the one-boson fermionic terms already excluded above. The additional $D_2(\xi)$ contains the oscillator-frame connection contracted with $\xi$ and the longitudinal term $p_0p_{\rm slow}(\xi)$ from (21). Its bosonic part is a sum of quadratic operators supported on individual root planes. Its fermionic frame part contains no bosonic fields.

The product $C_3D_2$ has the odd rootwise parity of a triangle cubic, and $F_1D_2$ has odd total bosonic parity. Neither can connect the selected states. A product of two $D_2$ terms can supply four external fields only by annihilating the source pair on one root and creating the target pair on the other. Let these two rootwise operators be $A$ and $B$, respectively. They commute. Their two intermediate energy shifts relative to the source are $-2s$ and $+2s$, so their virtual contribution cancels exactly:

$$
-\left(\frac{BA}{-2s}+\frac{AB}{2s}\right)=0.
\tag{23}
$$

This cancellation also holds with spectator occupations. At the current geometry the mixed target pair-creation part itself vanishes by (10) and (20), but equation (23) gives the more general two-ordering explanation.

The explicit slow-momentum dependence of the direct second coefficient comes from $p_1p_{\rm slow}(\xi)$, of bosonic degree three, and $p_{\rm slow}(\xi)^2$, of degree two, together with lower-degree spin and ordering terms. None can provide the four external fields. The degree-four terms produced by conjugating the slow derivative into the instantaneous oscillator frame are the $p_0t\mathcal A$ and $\mathcal A^2$ terms already treated above; they are independent of $\xi$. Finally, the normal-form Weyl correction has zero $PP$ block for every $\xi$, by the constant-$P$ argument following (12). These observations exhaust the possible momentum-dependent contributions to the selected second coefficient.

## Orientation and second source

Simultaneously reversing every color arrow preserves the purely bosonic Hamiltonian and the scalar convention (7). It exchanges $a_{ab}$ and $b_{ab}$ and gives the second column of (3). The out-of-plane polarization dependence is the identity by the residual $O(7)$ symmetry.

For the source on root $23$, repeat the same extraction with $B_{23,f}B_{32,y}$ in place of $B_{12,f}B_{21,y}$. The intermediate edge becomes $12$. The direct values, all four rows of the virtual table, and the derivative exclusion are unchanged. This establishes the equality of the two matrices in (3) in the same fixed-$e$, positive-$y$ scalar convention; no unrecorded orientation interchange or phase is used.

Under a common dilation of the centers, $t$ scales as $s^{-1/2}$ and $p$ as $s^{1/2}$. Consequently $V_4$ and $K_4$ scale as $s^{-2}$, while $C_3$ scales as $s^{-1/2}$ and $R$ as $s^{-1}$. This proves the common $s^{-2}$ factor in (3).

## Spectator lift

The calculation at total occupation two determines the same normal-ordered quartic transfer tensor in every equal-frequency occupation sector. This point requires the cancellation of the apparent degree-six virtual terms.

Let $\mathcal N$ be the total bosonic occupation and decompose

$$
C_3=\sum_{d\in\{-3,-1,1,3\}}C_d,
\qquad [\mathcal N,C_d]=dC_d.
\tag{24}
$$

All bosonic cubic terms are off energy at equilateral frequencies. The global cubic generator

$$
S_3=-\sum_d\frac{C_d}{sd}
\tag{25}
$$

solves $[H_f,S_3]=-C_3$. On any total-occupation-$N$ projection $P_N$, its compression satisfies

$$
\frac12P_N[C_3,S_3]P_N
=-P_NC_3Q_N(H_f-Ns)^{-1}Q_NC_3P_N.
\tag{26}
$$

The degree-six normal symbols in a commutator of two bosonic cubics cancel. Thus $[C_3,S_3]$ has bosonic degree at most four. Lower-degree ordering contractions cannot transfer an entire opposite-root pair. Its four-field coefficient is therefore exactly the tensor extracted above, with no spectator-number-dependent multiplier. This also explains how apparent creation-first and annihilation-first contributions with an occupied intermediate root combine.

The direct quartic terms already have this property. The derivative arguments above concern the quartic tensor itself, so they remain valid with spectators. Mixed cubic–fermionic terms retain their forbidden root parity, and two fermionic-linear vertices retain degree at most two. Thus the selected quartic pair-transfer block lifts to higher bosonic occupation with ordinary Bose factors. For example, an aligned existing pair on root $13$ multiplies the aligned transfer amplitude by $2$, because both target modes are raised from occupation one to occupation two.

One consequence concerns only the composition of these selected transfer blocks. Write $a_{ab}=a_{ab}(f)$ and $b_{ab}=b_{ab}(f)$ and define normalized vectors

$$
D^-=
\frac{a_{12}a_{23}-b_{12}b_{23}}{\sqrt2}\Omega,
\qquad
P^-=
\frac{a_{13}^2-b_{13}^2}{2\sqrt2}\Omega.
\tag{27}
$$

Let $T_{12}$ and $T_{23}$ denote the number-preserving quartic blocks transferring the indicated root pair to root $13$. With $k=-3/(2s^2)$ and $l=1/(2s^2)$, one ordered composition gives

$$
\langle P^-,T_{23}T_{12}D^-\rangle
=2(k^2-l^2)=\frac4{s^4}.
\tag{28}
$$

The opposite ordering gives the same value, so the sum of these two specified paths is $8s^{-4}$. Equation (28) is an algebraic composition of selected canonical blocks. It does not compute the complete order-$h^4$ effective Hamiltonian, a fixed-$\lambda$ matrix element, or a dynamical passage coefficient.

## Exact extraction

Run the two source choices with

```sh
uv run research/bfss-higher-rank-excited-states/work/equilateral_pair_transfer.py --source 12
uv run research/bfss-higher-rank-excited-states/work/equilateral_pair_transfer.py --source 23
```

The script constructs the $3\times3$ coordinate and momentum matrices from (7), extracts $V_3,K_3,V_4,K_4$ by (9), (11), and (13), and prints every coefficient in the virtual table as an exact SymPy expression. Both source choices were executed and gave the entries displayed above. The commuting symbolic extraction is valid for these selected terms because every cubic factor uses distinct root planes and every quartic transition requires four external factors; any commutator contraction has insufficient degree.

The calculation establishes a nonzero ordered-fiber transfer mechanism at this equilateral configuration, independent of its instantaneous diagonal slow momentum. The disconnected stabilizer of the equilateral shape and the chosen total rotation type must still be handled before turning it into a nonzero Weyl-equivariant fixed-type value. In particular, equation (27) is an ordered-fiber tensor and does not bypass that stabilizer condition.
