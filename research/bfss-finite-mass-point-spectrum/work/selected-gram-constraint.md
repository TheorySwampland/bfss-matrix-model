# The selected descendant Gram constraint

Status: the exact descendant Gram in [the ground polarization Ward identity, equation (10)](ground-polarization-ward.md) is algebraically compatible with the pure $K_8$ kernel of the selected leading map. The unique Spin(9)-invariant mixture of the $44$ and $84$ witnesses giving the required common normalization has weights $11:21$. A purification realizes the complete row Gram, including its common diagonal, in one abstract vector space. The actual untwirled charge descendants differ from twice the cutoff commutant rows by an explicitly bounded correction. This result rules out a positive coercivity constant deduced from the transferred Gram data alone; it neither constructs actual BFSS rows nor disproves a coercive estimate using their additional physical constraints. Written 2026-10-12; this is a new derivation without a separate independent review.

## Actual transfer

Use the polar state $\Phi=r^{(D-1)/2}\Omega$ and the definitions in [the selected Clifford trial, equations (36)--(40)](selected-clifford-trial.md):

$$
N_{\alpha\beta}=\{\widetilde Q_\alpha,C_\beta\},
\qquad
D_{\alpha\beta}=\frac12\mathbb E(N_{\alpha\beta}),
\qquad
\|N_{\alpha\beta}-2D_{\alpha\beta}\|\leq\frac{344}{r}.
\tag{1}
$$

The actual descendants and the cutoff leading rows are different vectors:

$$
G_{\alpha\beta}
=\widetilde Q_\alpha(\chi C_\beta\Phi),
\qquad
v_{\alpha\beta}=\chi D_{\alpha\beta}\Phi.
\tag{2}
$$

The zero-charge equation and $[\widetilde Q_\alpha,\chi]=-i\chi'C_\alpha/\sqrt2$ give the exact relation

$$
\boxed{
G_{\alpha\beta}=2v_{\alpha\beta}+e_{\alpha\beta},
\qquad
e_{\alpha\beta}
=\chi(N_{\alpha\beta}-2D_{\alpha\beta})\Phi
-\frac{i\chi'}{\sqrt2}C_\alpha C_\beta\Phi.
}
\tag{3}
$$

With the cutoff norms $b,c$ from the ground polarization note,

$$
\|e_{\alpha\beta}\|\leq\varepsilon,
\qquad
\varepsilon:=\frac b{\sqrt2}+344c,
\qquad
\left(\sum_{\alpha,\beta}\|e_{\alpha\beta}\|^2\right)^{1/2}
\leq16\varepsilon.
\tag{4}
$$

The diagonal correction is exactly $e_{\alpha\alpha}=-i\chi'\Phi/\sqrt2$. Thus the actual common diagonal is

$$
G_{\alpha\alpha}
=-i\sqrt2\left(\chi\Phi'+\frac12\chi'\Phi\right),
\qquad
\|G_{\alpha\alpha}\|^2=s^2.
\tag{5}
$$

For distinct charge labels, the descendant normalization in the ground polarization note is

$$
G_{\alpha\beta}
=\frac1{8\sqrt2}\sum_{|I|=2,3}
(\gamma^I)_{\alpha\beta}\mathcal K_I,
\qquad
\langle\mathcal K_I,\mathcal K_J\rangle
=16s^2\delta_{IJ}.
\tag{6}
$$

Since the increasing-index gamma vectors have squared norm eight, (6) means that the 120 increasing off-diagonal rows of $G$ have Gram $s^2I$. The actual singlet covariance also makes the common diagonal orthogonal to those rows. Equations (3)--(4), rather than an identification of $G$ with $2v$, transfer this information to the selected leading rows. For example, for any two row labels $a,b$, the actual norm identity $\|G_a\|=\|G_b\|=s$ gives

$$
\left|4\langle v_a,v_b\rangle-\langle G_a,G_b\rangle\right|
\leq2s\varepsilon+\varepsilon^2.
\tag{7}
$$

All constants here are independent of rank.

## Algebraic kernel

Let $S=44\oplus84\oplus128$ be the radial Clifford module, let $S_+=44\oplus84$, and put

$$
P_+=\Pi_{44}+\Pi_{84},
\qquad
K=21\Pi_{44}-11\Pi_{84},
\qquad
Z_I=C^t\gamma^IC.
\tag{8}
$$

For an auxiliary multiplicity space $\mathscr M$ and any $u\in S_+\otimes\mathscr M$, consider abstract row vectors

$$
v_{\alpha\beta}=KC_\beta C_\alpha u.
\tag{9}
$$

These have a common diagonal $Ku$ and antisymmetric off-diagonal rows. Every selected matrix $A=A_{j,a}$ and $K$ have pure Clifford degree eight, and $AK=\rho_jA$, with $\rho_j=21,-11,0$. Hence

$$
\begin{aligned}
\sum_\beta[C_\beta,A]v_{\alpha\beta}
&=\rho_j\left(\sum_\beta C_\beta AC_\beta\right)C_\alpha u
-A\left(\sum_\beta C_\beta KC_\beta\right)C_\alpha u\\
&=0.
\end{aligned}
\tag{10}
$$

This is the exact kernel from [the selected core response, equations (30)--(33)](selected-core-bound.md). Direct sums, averages, and purifications preserve (10).

## Invariant mixture

Take a Spin(9)-invariant reduced density on $S_+$,

$$
\rho=\frac{p_{44}}{44}\Pi_{44}
+\frac{p_{84}}{84}\Pi_{84},
\qquad p_{44}+p_{84}=1.
\tag{11}
$$

The common diagonal has squared norm

$$
q=\operatorname{Tr}(\rho K^2)=441p_{44}+121p_{84}.
\tag{12}
$$

The off-diagonal row Gram is scalar on $\Lambda^2(16)=36\oplus84$. Use the orthonormal charge-space basis $e_I=(\gamma^I_{\alpha\beta})_{\alpha<\beta}/\sqrt8$. Since

$$
v_{\alpha\beta}
=\delta_{\alpha\beta}Ku
-\frac1{16}\sum_I(\gamma^I)_{\alpha\beta}KZ_Iu,
\tag{13}
$$

its Gram eigenvalue on a spatial rank-$k$ sector is the mean of $\|KZ_Iu\|^2/32$ over that sector.

The needed contractions are

$$
\sum_{|I|=2}Z_I^*Z_I=1152I,
\qquad
\sum_{|I|=3}Z_I^*Z_I=2688I.
\tag{14}
$$

The first is $64$ times the common Spin(9) Casimir $18$; the second follows by subtracting it from the full radial $\mathfrak{so}(16)$ contraction $3840I$. Two-form matrices commute with $K$. Three-form matrices have no $44$ diagonal block, so their transition constants are

$$
44\longrightarrow84:\ 2688,
\qquad
84\longrightarrow44:\ 1408,
\qquad
84\longrightarrow84:\ 1280.
\tag{15}
$$

Here trace reciprocity gives $1408=2688\cdot44/84$, and subtraction gives $1280$. Consequently the two Gram eigenvalues are

$$
\boxed{
\lambda_{36}=q,
\qquad
\lambda_{84}
=121p_{44}
+\frac{441\cdot1408+121\cdot1280}{2688}p_{84}
=121p_{44}+\frac{6061}{21}p_{84}.
}
\tag{16}
$$

Thus

$$
\lambda_{84}-q
=-320p_{44}+\frac{3520}{21}p_{84}.
\tag{17}
$$

The unique normalized invariant mixture matching the common diagonal on both sectors is

$$
\boxed{
p_{44}=\frac{11}{32},
\qquad p_{84}=\frac{21}{32},
\qquad \rho=\frac{P_+}{128},
\qquad q=231.
}
\tag{18}
$$

The total off-diagonal norm therefore has the required proportions $36:84$, without leaving the selected kernel.

## Complete row Gram

The mixture in (18) also satisfies every diagonal and cross-row condition. Choose $\mathscr M=\overline{S_+}$ and the unit purification

$$
u=\frac1{\sqrt{128}}\sum_{a=1}^{128}e_a\otimes\overline{e_a}.
\tag{19}
$$

It is invariant under the tensor product of the Spin(9) action and its conjugate. The Clifford generators act on the first factor only. On $S_+$,

$$
K^2=10K+231I.
\tag{20}
$$

The normalized trace of $K$ against every Clifford word of degree at most four vanishes. Indeed, $K$ has pure degree eight; inserting $P_+=(I+\Gamma)/2$ does not change that orthogonality. Cyclicity of the even trace therefore gives

$$
\boxed{
\langle v_{\alpha\beta},v_{\gamma\delta}\rangle
=231\left(
\delta_{\alpha\beta}\delta_{\gamma\delta}
+\delta_{\alpha\gamma}\delta_{\beta\delta}
-\delta_{\alpha\delta}\delta_{\beta\gamma}
\right).
}
\tag{21}
$$

In particular, all diagonal rows are the same vector; that vector is orthogonal to every off-diagonal row; and the 120 increasing off-diagonal rows are mutually orthogonal with squared norm $231$. This establishes more than just the two aggregate norm proportions.

For direct comparison with the actual transfer, define an abstract descendant array by

$$
G^{\mathrm{alg}}_{\alpha\beta}=2v_{\alpha\beta},
\qquad s_{\mathrm{alg}}^2=4q=924.
\tag{22}
$$

Its spatial descendant coefficients in exactly the normalization of (6) are

$$
\mathcal K_I^{\mathrm{alg}}=-\sqrt2\,KZ_Iu.
\tag{23}
$$

Equations (13), (18), and (21) give

$$
\boxed{
\langle\mathcal K_I^{\mathrm{alg}},\mathcal K_J^{\mathrm{alg}}\rangle
=64q\,\delta_{IJ}
=16s_{\mathrm{alg}}^2\delta_{IJ},
\qquad
\mathcal L_\alpha(A_{j,a})=0.
}
\tag{24}
$$

Multiplying all the rows by any common scalar preserves these identities with the corresponding squared rescaling of $q$ and $s_{\mathrm{alg}}^2$.

## Physical constraint and limit

Equations (19)--(24) are finite Clifford algebra data. The auxiliary space is used to purify a density matrix; it is not asserted to be the actual perpendicular fermion representation at any configuration, and $G^{\mathrm{alg}}$ is not asserted to equal $\widetilde Q(\chi C\Phi)$ for a BFSS zero state. No actual cutoff with $b=c=0$ is being proposed.

The counterexample proves that the exact ideal Gram constraint, its common-diagonal refinement, and the selected Clifford map have no positive algebraic gap. Allowing only the upper error bounds (4) cannot fix this: the abstract choice of zero error is among the data those bounds permit. In particular, a bound of the form

$$
\sum_jj\,\ell_j(\chi)^2
\geq c_*s^2-C_*(b+c)^2,
\qquad c_*>0,
\tag{25}
$$

does not follow from the transferred Gram and selected matrix algebra alone. This is not a counterexample to (25) for actual zero states.

The missing physical structure is concrete. By [the complete radial form, equation (5)](selected-radial-form.md), the very same actual $\Phi$ must satisfy

$$
\begin{aligned}
D_{\alpha\alpha}\Phi&=-\frac{i}{\sqrt2}\Phi',\\
D_{\alpha\beta}\Phi
&=\frac1{\sqrt2r}\left[
\sum_{|I|=2}\gamma^I_{\alpha\beta}
\left(-\frac{iZ_I}{8}-\frac9{16}H_I\right)
+\sum_{|I|=3}\gamma^I_{\alpha\beta}
\left(3r^3\tau_I+\frac3{16}H_I\right)
\right]\Phi,
\quad\alpha\ne\beta.
\end{aligned}
\tag{26}
$$

Here $H_I=i\mathbb E(F_I)$ are the actual Hermitian perpendicular fermion bilinears in the Clifford commutant, and $\tau_I$ are the actual scalar cubic invariants. They are not independently assignable matrices or vectors. Their algebra, dependence on angle, and compatibility with the radial derivative in (26) are absent from (21)--(24). So are the actual multiplication remainder in (3), the full zero-charge equation, and the Gauss constraint.

Even Hermitian commutant realizability on a specified seed is extra information. For example, after a common phase change making the two-form coefficient proportional to the Hermitian $K(iZ_I)$, its three-form analogue need not be Hermitian, because $[K,iZ_I]\ne0$ on the $44\leftrightarrow84$ block. Thus identifying the purified $u$ itself with an actual seed does not automatically realize (26). Conversely, the Gram data do not fix that seed; this observation alone is not a no-go theorem for all algebraic realizations.

The complete actual radial form already excludes an exact nonzero leading-kernel field on an open region at fixed rank. The new calculation shows why the descendant Gram does not by itself strengthen that exclusion to the rank-independent quantitative estimate (25). Such a strengthening must exploit additional structure in (26) or other actual-state information.
