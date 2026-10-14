# SU(4) cluster cover

Date: 2026-10-14. Batch: 043. Status: a finite invariant exterior cover and quantitative physical cutoff estimate for SU(4). The proof handles the $3+1$, $2+2$, $2+1+1$, and regular commuting strata directly, with fixed fast widths and unrestricted noncommuting children in the prescribed narrow relative cones. The unit [entry](../ENTRY.md) was read in full. The deduction awaits independent review. Compatibility of local deformation maps is a separate input; the cover alone does not construct a global distorted Hamiltonian.

## Result

Let $\mathscr X_4$ be the real Euclidean space of nine traceless Hermitian $4\times4$ matrices, with its trace metric, and put

$$
\rho=|X|,
\qquad
\mathcal C_4=\{X:[X_i,X_j]=0\text{ for every }i,j\},
\qquad
V(X)=\frac12\sum_{i<j}\|[X_i,X_j]\|^2.
\tag{1}
$$

Fix sufficiently narrow relative chart margins, then fixed positive fast widths. Outside a sufficiently large ball there is a finite smooth invariant squared partition consisting of channel pieces of types

$$
3+1,\qquad2+2,\qquad2+1+1,\qquad1+1+1+1
\tag{2}
$$

and a coercive piece. Each channel support lies strictly inside a compatible intrinsic product tube

$$
X=C(c)+B+Y,
\qquad
\min_{\alpha\ne\beta}|c_\alpha-c_\beta|\ge g_{\mathcal P}|C|,
\qquad
|B|<\epsilon_{\mathcal P}|C|,
\qquad
|Y|<K_{\mathcal P}.
\tag{3}
$$

Here $B$ is the complete direct sum of traceless child tuples, with no absolute size cutoff. The constants may depend on the fixed partition type and normalized shape margin. The center radius $|C|$ is comparable to $\rho$. Every noncompact point on the coercive support satisfies

$$
V(X)\ge c\rho^2.
\tag{4}
$$

For each partition function its noncompact differential is a sum

$$
d\chi=a_\chi+b_\chi,
\qquad
|a_\chi|\le C\rho^{-1},
\qquad
|b_\chi|\le C,
\qquad
\operatorname{supp}b_\chi\subset\{V\ge c\rho^2\}.
\tag{5}
$$

The terminology of a slow-ratio derivative refers to the first bound in (5); it need not mean that this differential has zero component along a fast coordinate. Fixed fast-width derivatives belong to the second term. All cutoffs respect gauge invariance, Spin(9), equal-block permutations, and canonical color conjugation.

Let $\mathcal Q_4$ be the actual real physical form domain. For any actual coordinate deformation whose physical forms have this common domain and uniformly bounded inverse kinetic metric $A_\theta$, the resulting cutoff commutator obeys

$$
\boxed{
\|[H_{4,\theta},\chi]\|_{\mathcal Q_4\to\mathcal Q_4^*}
\le C_\theta R^{-1/2}
}
\tag{6}
$$

for the noncompact part supported in $\rho>R$. Its fixed-width/coercive contribution is $O(R^{-1})$. Bounded-interface contributions are compact form maps. Equation (6) is conditional only on the stated actual global-form realization, not on a formal channel Hamiltonian or an operator-domain identification.

## Normalized hierarchy

The normalized commuting set

$$
\mathcal K=\mathcal C_4\cap\{|X|=1\}
\tag{7}
$$

is compact. Simultaneous diagonalization writes a commuting tuple as four joint eigenvalue vectors $x_a\in\mathbb R^9$, counted with multiplicity, satisfying $\sum_a x_a=0$. Their multiplicity patterns on the unit sphere are precisely the four types in (2). The one-center pattern would be the zero tuple and is absent.

The union $\mathcal K_2$ of the two-center strata $3+1$ and $2+2$ is compact. Indeed a collision of their two centers would force the norm to zero. Their two multiplicity types are disjoint compact sets and therefore admit disjoint narrow invariant neighborhoods. Choose nested neighborhoods

$$
\mathcal U_2^-\Subset\mathcal U_2^+
\tag{8}
$$

inside their valid relative tubular charts. The widths may be made smaller than the relative constants required by the actual $3+1$ and $2+2$ local form estimates. Compact containment here is on the unit sphere, with a slightly enlarged radial annulus understood for coordinates.

The closure of the $2+1+1$ commuting stratum adds only these two-center strata: merging the double block with a singleton gives $3+1$, and merging the two singletons gives $2+2$. Hence

$$
\mathcal K_3
=\overline{\mathcal S_{211}\cap\{|X|=1\}}
 \setminus\mathcal U_2^-
\tag{9}
$$

is a compact subset of the genuine three-center stratum. Its distinct scalar centers have a positive minimum separation $g_3$. Choose nested invariant relative tubular neighborhoods

$$
\mathcal U_3^-\Subset\mathcal U_3^+
\tag{10}
$$

covering $\mathcal K_3$, with internal and external relative widths sufficiently small compared with $g_3$. These neighborhoods contain full noncommuting SU(2) child tuples; they do not project that child to its commuting locus.

All nonregular points of $\mathcal K$ are now contained in $\mathcal U_2^-\cup\mathcal U_3^-$. Therefore

$$
\mathcal K_4=\mathcal K\setminus
(\mathcal U_2^-\cup\mathcal U_3^-)
\tag{11}
$$

is a compact regular subset. Its six pairwise joint eigenvalue gaps have a positive minimum $g_4$. Choose a regular relative normal neighborhood $\mathcal U_4^+$ of this compact set, again with smaller interior margin.

This constructs a finite cover of $\mathcal K$ by relative chart neighborhoods. If several coordinate pieces are convenient within a type, compactness gives a finite number of them with uniform positive gap and tube margins. Everything can instead be phrased intrinsically on the corresponding unordered flag bundle. The construction uses no induction assertion about higher matrix rank.

## Intrinsic coordinate and external curvature

For a partition $\mathcal P=(n_1,\ldots,n_r)$, its scalar stratum consists of tuples

$$
C_i=\sum_{\alpha=1}^r c_{\alpha i}P_\alpha,
\qquad
\operatorname{rank}P_\alpha=n_\alpha,
\qquad
\sum_\alpha n_\alpha c_\alpha=0,
\tag{12}
$$

with distinct centers. On any trimmed compact normalized shape set with center gap at least $g>0$, this is a smooth embedded manifold with a uniform normal tube. Equal-size labels are quotiented. The covariant flag construction and its Hessian are given explicitly in [qualitative channel extraction](su4-qualitative-channel-extraction.md#covariant-scalar-stratum): the off-block flag Hessian is a negative sum of $|c_\alpha-c_\beta|^2|u_{\alpha\beta}|^2$. Thus the intrinsic scalar projection and its normal coordinate are smooth and homogeneous on a sufficiently narrow relative neighborhood.

The physical normal coordinate is

$$
X=C+B+Y,
\qquad
B_i\in\bigoplus_\alpha\mathfrak{su}(n_\alpha),
\qquad
\sum_i(c_{\alpha i}-c_{\beta i})Y_i^{\alpha\beta}=0.
\tag{13}
$$

The three terms in (13) are orthogonal. On the relative tube $|B|+|Y|\le\delta|C|$, one has $\rho\asymp|C|$. Homogeneity and normalized compactness give bounded first coordinate derivatives and $O(\rho^{-1})$ second derivatives, with corresponding higher finite derivative bounds. Smooth cutoffs in normalized coordinates consequently have gradient $O(\rho^{-1})$.

Let $\mathfrak n$ be the off-block color subspace and define

$$
(L_CY)_{ij}=[C_i,Y_j]+[Y_i,C_j],
\qquad
(L_BY)_{ij}=[B_i,Y_j]+[Y_i,B_j].
\tag{14}
$$

The elementary exterior-product identity on each block pair, together with the normal condition in (13), gives

$$
\|L_CY\|^2
=\sum_{\alpha<\beta}|c_\alpha-c_\beta|^2
 \|Y^{\alpha\beta}\|^2
\ge g^2|C|^2|Y|^2,
\tag{15}
$$

where the same real Hilbert--Schmidt convention is used on both sides, so the multiplicity of a complex off-block entry is already included. Also

$$
\|L_BY\|\le C|B||Y|,
\qquad
\|[Y,Y]\|\le C|Y|^2.
\tag{16}
$$

Since $[B,B]$ is block diagonal, the exact off-block curvature is

$$
\boxed{
\Pi_{\mathfrak n}[X,X]
=L_CY+L_BY+\Pi_{\mathfrak n}[Y,Y].
}
\tag{17}
$$

For $3+1$ and $2+2$ the final projection vanishes; for $2+1+1$ and the regular stratum it must be retained. Choose the relative width so that $C\delta\le g/2$. Then (15)--(17) imply, uniformly throughout the relative tube,

$$
\boxed{V(X)\ge c_g\rho^2|Y|^2.}
\tag{18}
$$

This estimate allows arbitrary child noncommutativity. It uses the external gap and does not require a common fast ground state or a child spectral gap.

There is also the useful internal comparison

$$
\Pi_{\mathfrak k}[X,X]=[B,B]+\Pi_{\mathfrak k}[Y,Y],
\qquad
V_B\le C\bigl(V(X)+|Y|^4\bigr)\le C_g V(X).
\tag{19}
$$

For the last step, $|Y|\le\delta|C|$ and (18) bound $|Y|^4$ by a fixed multiple of $V(X)$. The quadratic fast bracket in (19) is not discarded.

## Transition with a noncommuting child

The hierarchy describes the binary collar concretely. A nonzero commuting SU(3) child inside a $3+1$ collar either has a double joint eigenvalue, producing a $2+1+1$ global pattern, or has three distinct joint eigenvalues, producing a regular global pattern. In a $2+2$ collar, splitting one pair produces $2+1+1$ and splitting both pairs produces the regular pattern. Approaching a further collision returns to one of the smaller neighborhoods already included.

The argument also covers noncommuting children. Fix a closed normalized collar outside a smaller two-center neighborhood. The $2+1+1$ and regular relative neighborhoods constructed above contain all commuting points of that collar. Its remaining compact subset is separated from $\mathcal K$, so there is a positive lower bound for $V$ on that subset. After scaling it gives $V(X)\ge c\rho^4$.

Inside a refined relative neighborhood, either its external fast coordinate is below the prescribed fixed width and the point belongs to that channel tube, or (18) gives $V(X)\ge c_K\rho^2$. In the $2+1+1$ neighborhood the SU(2) child is still unrestricted within its narrow relative cone, including a bounded noncommuting child and one that grows with $\rho$. Thus no assumption that the original binary child is already commuting enters the transition argument. Equation (19) is an additional direct check that a large child quartic cannot be concealed by a quadratic fast bracket.

This construction does not assert the false global estimate $V\gtrsim\rho^2\operatorname{dist}(X,\mathcal C_4)^2$ through every nested collision. The estimate (18) controls only the external fast coordinate of the selected cluster chart. The remaining child geometry is retained in a channel region or treated by a finer stratum.

## Fixed-width exterior cover

Choose invariant smooth homogeneous shape functions $\eta_j$, supported strictly inside the finitely many relative charts above, such that

$$
\sum_j\eta_j(X)^2\ge s_0>0
\tag{20}
$$

on a normalized neighborhood $\mathcal N$ of $\mathcal K$. Compactness supplies $s_0$ and a slightly larger chart margin. Such functions can be constructed on the sphere and averaged over the compact symmetry group; the chart neighborhoods are invariant, so support is preserved. Equal-block permutations are already included in the unordered flag description.

For a common fixed small $K>0$, choose invariant fast cutoffs $\beta_j$, equal to one on $|Y_j|\le K$ and zero on $|Y_j|\ge2K$. The actual local channel tubes may be taken with a larger fixed width, so these supports have an interior fast collar. On the support of every shape function, (18) holds with one common minimum constant $c_*>0$.

The normalized complement of $\mathcal N$ is compact and disjoint from $\mathcal K$, so $V(X)\ge v_*\rho^4$ there. Choose $\delta_*>0$ small compared with $c_*K^2$. For sufficiently large $\rho$, the implication

$$
V(X)\le2\delta_*\rho^2
\quad\Longrightarrow\quad
X/\rho\in\mathcal N
\quad\text{and}\quad
|Y_j|<K\text{ whenever }\eta_j(X)\ne0
\tag{21}
$$

follows from this compactness bound and (18). Consequently every sufficiently low-potential point belongs to a fixed-fast-width channel tube.

For an explicit smooth partition put

$$
\psi(X)=h\bigl(V(X)/\rho^2\bigr),
\qquad
D(X)=\left(\sum_j\eta_j(X)^2\beta_j(X)^2+\psi(X)^2\right)^{1/2},
\tag{22}
$$

where $h=0$ on $[0,\delta_*]$ and $h=1$ on $[2\delta_*,\infty)$. Equations (20)--(21) make $D$ uniformly bounded below. Define

$$
\chi_j=D^{-1}\eta_j\beta_j,
\qquad
\chi_\infty=D^{-1}\psi.
\tag{23}
$$

Then $\sum_j\chi_j^2+\chi_\infty^2=1$. The coercive support satisfies $V\ge\delta_*\rho^2$. Slow normalized chart derivatives are $O(\rho^{-1})$. Derivatives of $\beta_j$ are bounded and supported where $|Y_j|\asymp K$, which is coercive by (18).

The potential cutoff also has bounded derivative on its transition. The polynomial bracket identity gives

$$
|\nabla V(X)|\le C\rho\sqrt{V(X)}.
\tag{24}
$$

Where $\delta_*\le V/\rho^2\le2\delta_*$, differentiation of $V/\rho^2$ and (24) give $|d(V/\rho^2)|\le C$. That transition is coercive. Differentiating (22)--(23) now gives exactly the decomposition (5), since $D^{-1}$ is uniformly bounded. A smaller potential threshold supplies a slightly larger coercive collar around every bounded-derivative support.

Add a smooth radial interior/exterior squared partition to obtain a global finite partition. For a fixed exterior radius its radial transition has bounded configuration support. Each channel support has slow-base projection strictly inside a larger compatible local base, so an additional slow cutoff can equal one on that projection and vanish before the local Dirichlet boundary. No sharp total-radius boundary is imposed on a fast fiber projection.

## Universal weighted kinetic bound

The physical real SU(4) form has

$$
q_4=T+V+V_F\ge0,
\qquad
\|V_F(X)\|\le C\rho.
\tag{25}
$$

Let $\mathcal Q_4$ carry a norm $q_4+C\|\cdot\|^2$. Choose

$$
m(X)=\tfrac12\langle X\rangle^{-1/2},
\qquad n(X)=(1-m(X)^2)^{1/2}.
\tag{26}
$$

Both are invariant, their gradients are bounded, and $m^2+n^2=1$. The actual physical IMS identity and $q_4[nu]\ge0$ give $q_4[mu]\le q_4[u]+C\|u\|^2$. Since $V\ge0$ and $\rho m^2$ is bounded, (25) then controls $\nabla(mu)$. Removing the bounded derivative of $m$ yields

$$
\boxed{\|\langle X\rangle^{-1/2}\nabla u\|
\le C\|u\|_{\mathcal Q_4}.}
\tag{27}
$$

This starts on the physical compact core and extends by form completion. It does not estimate the unweighted bosonic kinetic energy by the cancelling Hamiltonian. All angular and gauge sectors remain present.

For later use, let $\zeta$ be an invariant bounded-gradient cutoff supported in a coercive region $V\ge c\rho^2$, and equal to one on the smaller support of interest. Such a cutoff is obtained from $V/\rho^2$ using (24). The averaged charge product rule gives

$$
q_4[\zeta u]\le C\bigl(q_4[u]+\|u\|^2\bigr).
\tag{28}
$$

On this support the linear fermion multiplier is absorbed into $V$ for large $\rho$. Thus (28) controls the separate kinetic and potential forms there, and in particular

$$
\|\nabla u\|_{\{\zeta=1\}}
\le C\|u\|_{\mathcal Q_4},
\qquad
\|u\|_{\{\zeta=1,\,\rho>R\}}
\le CR^{-1}\|u\|_{\mathcal Q_4}.
\tag{29}
$$

The larger coercive collar ensures that the first estimate does not differentiate a sharp support indicator.

## Actual form commutator

Assume an actual global coordinate deformation has been supplied, with its exact Jacobian half-density, a common physical domain $\mathcal Q_4$, and a uniformly bounded complex symmetric inverse metric $A_\theta$. This is precisely the extra analytic realization that must come from compatible local maps; it is not implied by the geometric cover.

For a real invariant scalar multiplier $\chi$, the exact weak commutator is

$$
\begin{aligned}
c_\chi[v,u]
&=q_{i\theta}[v,\chi u]-q_{i\theta}[\chi v,u]\\
&=\frac12\int\left[
(\nabla\bar v)^TA_\theta(d\chi)u
-\bar v(d\chi)^TA_\theta\nabla u
\right]dX.
\end{aligned}
\tag{30}
$$

The scalar potential and the matrix Yukawa potential commute with $\chi$. The two half-density cross terms cancel because $A_\theta^T=A_\theta$. Thus (30) is the actual physical form commutator, with no replacement of a gauge derivative by a bounded angular label.

For the $a_\chi$ part of (5) supported in $\rho>R$, (27) gives

$$
|c_{\chi,a}[v,u]|
\le CR^{-1/2}\|v\|_{\mathcal Q_4}\|u\|_{\mathcal Q_4}.
\tag{31}
$$

For example the first term is bounded by $\|\rho^{-1/2}\nabla v\|\,\|\rho^{1/2}a_\chi u\|$, and the second factor is at most $CR^{-1/2}\|u\|$. The transposed term is identical.

For the $b_\chi$ part, use (29) in the fixed larger coercive collar. Its bounded coefficient gives

$$
|c_{\chi,b}[v,u]|
\le CR^{-1}\|v\|_{\mathcal Q_4}\|u\|_{\mathcal Q_4}.
\tag{32}
$$

On a bounded configuration region, local physical form control implies local $H^1$ control. Rellich compactness then makes the remaining bounded-interface commutator compact from $\mathcal Q_4$ to $\mathcal Q_4^*$. One term factors through the compact local $L^2$ embedding on the input, and the other through its compact adjoint on the output.

Equations (31)--(32) prove (6). Since the partition is finite with fixed geometric margins, their sum remains small as $R\to\infty$. The squared-gradient IMS remainder has the corresponding small relative bound, using $|a_\chi|=O(\rho^{-1})$ and the coercive $L^2$ bound for $b_\chi$.

## Use in an exterior parametrix

The cover supplies the geometry and cutoff estimates needed to assemble actual local inverses. The $3+1$ and $2+2$ local forms are described in [three-plus-one reduction](su4-three-plus-one-reduction.md) and [two-child binary reduction](su4-two-child-binary-reduction.md). A compatible actual $2+1+1$ reduction and the regular reduction must also be available on the selected supports, including every low-potential overlap of the global deformation.

Given those local inputs and the actual global common form, the noncompact localization errors in a form-space parametrix are controlled by (31)--(32); only the bounded interface uses compactness. Slow cutoff extension to a full channel model can be arranged because of the base-support margin following (23). One must still establish the full model inverse, the actual retained and mixed estimates, and the local source algebra. In particular a full tensor-model inverse does not automatically invert its Dirichlet relative cone.

The proof above settles the finite SU(4) cover and its physical commutator estimate. It does not itself verify gauge alignment or first-jet compatibility of the local maps, construct the global deformation, or assert a Fredholm essential-spectrum formula.
