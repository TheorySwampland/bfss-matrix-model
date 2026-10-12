# A ground polarization Ward identity

Twenty-second-batch continuation: [Selected ground energy equivalence](selected-ground-equivalence.md) combines this positive identity with actual shifted-fermion uncertainty. The complete selected energy and the signed response are now bounded above and below by radial spinor energy, modulo cutoff errors; global exhaustion gives an unconditional $O(N^{-5/3})$ inverse-radius error. The cross term left open below is relatively absorbable. The remaining radial $O(N^{-1})$ upper bound is not proved.

Status: an exact positive norm identity for the actual BFSS zero state controls its total two-form fermion polarization and its shifted three-form polarization. It yields an angular positive form and a conditional $O(N^{-2/3})$ bound for the two-form part of the selected degree-six response. The full degree-six response equals one half of an explicit radial Yukawa combination, up to a controlled scalar cutoff term and an error of the same conditional order. This is not an $O(N^{-2/3})$ bound for the complete selected energy. The necessary cutoff premise and the remaining signed Yukawa estimate have not been established. Written 2026-10-12; this is a new derivation without a separate independent review.

## Convention and premise

Use the actual physical zero state $\Omega$, which obeys $Q_\alpha\Omega=0$ and is a Spin(9) singlet. Retain the normalizations in [the radial Clifford trial](radial-clifford-trial.md) and the selected channel in [the selected core response](selected-core-bound.md):

$$
\begin{gathered}
H=-\tfrac12\Delta+V+F,\qquad
C_\alpha=\sqrt2c_\alpha/r,\qquad
\{C_\alpha,C_\beta\}=2\delta_{\alpha\beta},\\
F_I=\sum_A(\theta^A)^t\gamma^I\theta^A,\qquad
Z_I=C^t\gamma^IC,\qquad
\mathcal P=\sum_{j=44,84,128}j\,\mathcal T_j.
\end{gathered}
\tag{1}
$$

The map $\mathcal P$ is unital and completely positive. Indices $I$ below are increasing spatial pairs or triples. Introduce Hermitian multipliers

$$
H_I=iF_I,\qquad R_I=iZ_I,\qquad
\mathcal A_I=R_I+\mathcal P(R_I).
\tag{2}
$$

The subscripted $H_I$ is a fermion multiplier, distinct from the Hamiltonian $H$. Let $\chi\in C_c^\infty((0,\infty);\mathbb R)$, and set

$$
\begin{gathered}
m=\|\chi\Omega\|^2>0,\qquad
b=\|\chi'\Omega\|,\qquad
c=\|\chi\Omega/r\|,\\
s=\sqrt2\left\|\chi\mathscr T\Omega+\tfrac12\chi'\Omega\right\|,
\qquad
\mathscr T=\partial_r+\frac{9(N^2-1)-1}{2r},\\
t=\chi-r\chi',\qquad
a=\int\frac{\chi\chi'}r\|\Omega(X)\|^2\,dX.
\end{gathered}
\tag{3}
$$

In particular, $|a|\leq bc$. All identities below use this actual state and compact annular products. No uncut polynomial is placed in a global operator domain.

The conditional rank statements will use

$$
\operatorname{supp}\chi_N
\subset[a_0\mathfrak s_N,C_0\mathfrak s_N],\qquad
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},\qquad
\frac{b_N^2}{m_N}=O(N^{-1}),
\tag{4}
$$

where $0<a_0<C_0$ are fixed. This note does not establish the existence of such a sequence of cutoffs. It does not assume a rank-independent lower bound on $m_N$. If (4) holds, then $c_N^2/m_N=O(N^{-5/3})$ automatically.

## Positive charge identity

Define actual vectors

$$
\begin{aligned}
\mathcal K_I^{(2)}
&=\frac1r\left(-9\chi H_I+\frac t2R_I\right)\Omega,
&& |I|=2,\\
\mathcal K_I^{(3)}
&=\frac1r\left(48\chi\tau_I+3\chi H_I+\frac t2R_I\right)\Omega,
&& |I|=3.
\end{aligned}
\tag{5}
$$

Then

$$
\boxed{
\sum_{|I|=2}\|\mathcal K_I^{(2)}\|^2
+\sum_{|I|=3}\|\mathcal K_I^{(3)}\|^2
=1920s^2.
}
\tag{6}
$$

This is a positive identity for the actual ground state. In particular, it keeps the scalar cubic invariant and the three-form fermion multiplier together as $H_I+16\tau_I$.

To prove it, use the exact mixed anticommutator and the singlet condition:

$$
\begin{aligned}
Q_\alpha(\chi C_\beta\Omega)
&=\frac{\sqrt2}{r}
\left[\chi M_{\alpha\beta}+\frac{i}{2}tC_\alpha C_\beta\right]\Omega,\\
M_{\alpha\alpha}\Omega
&=-i(r\partial_r+D/2)\Omega,\\
M_{\alpha\beta}\Omega
&=\sum_{|I|=2}(\gamma^I)_{\alpha\beta}
\left(-\frac{9i}{16}F_I\right)\Omega
+\sum_{|I|=3}(\gamma^I)_{\alpha\beta}
\left(3\tau_I+\frac{3i}{16}F_I\right)\Omega
\quad(\alpha\ne\beta).
\end{aligned}
\tag{7}
$$

Here $D=9(N^2-1)$. For each fixed $\beta$, all sixteen charge norms on the first line equal the common energy of $\chi C_\beta\Omega$. The same-charge radial identity gives

$$
\|Q_\alpha(\chi C_\beta\Omega)\|^2=s^2
\quad\text{for every }\alpha,\beta,\qquad
Q_\alpha(\chi C_\alpha\Omega)
=-i\sqrt2\left(\chi\mathscr T\Omega+\tfrac12\chi'\Omega\right).
\tag{8}
$$

Thus the sum of the off-diagonal charge norms is $240s^2$. The Clifford completeness identity

$$
C_\alpha C_\beta
=\delta_{\alpha\beta}
+\frac1{16}\sum_{|I|=2,3}(\gamma^I)_{\alpha\beta}Z_I,
\qquad
\sum_{\alpha,\beta}
(\gamma^I)_{\alpha\beta}(\gamma^J)_{\alpha\beta}
=16\delta_{IJ}
\tag{9}
$$

makes the off-diagonal sum equal to one eighth of the left side of (6). This proves the coefficient $1920$.

There is a useful covariance refinement:

$$
\boxed{
\langle\mathcal K_I,\mathcal K_J\rangle
=16s^2\delta_{IJ}
\quad (|I|,|J|\in\{2,3\}).
}
\tag{10}
$$

For its proof, regard $Q_\alpha(\chi C_\beta\Omega)$ for $\alpha<\beta$ as an alternating map from $\Lambda^2(\mathbf{16})$ into the physical Hilbert space. Its squared norm on every real decomposable unit two-form is $s^2$, by the common charge form identity and the same-charge calculation for any real unit spinor. The Gram operator is Spin(9) invariant. The representation $\Lambda^2(\mathbf{16})=36\oplus84$ is multiplicity free and real, so this Gram is a real symmetric operator. A symmetric quadratic form on $\Lambda^2(\mathbf{16})$ vanishing on all decomposable two-forms lies in the space of Plücker quadratic relations, naturally $\Lambda^4(\mathbf{16})$. There is no Spin(9) invariant in that space: the invariant Clifford degrees are only zero, eight, and sixteen, as established by the three-dimensional invariant matrix algebra. Hence the Gram is $s^2I$. Equation (9), whose increasing-index gamma vectors have squared norm eight, then gives (10).

In particular,

$$
\sum_{|I|=2}\|\mathcal K_I^{(2)}\|^2=576s^2,
\qquad
\sum_{|I|=3}\|\mathcal K_I^{(3)}\|^2=1344s^2.
\tag{11}
$$

Only (6) is needed for the full-response estimate below.

## Angular positive form

Use the physical rotation convention

$$
J_{ij}=L_{ij}+\frac i4F_{ij},\qquad
L_{ij}=X_j\cdot p_i-X_i\cdot p_j.
\tag{12}
$$

Since $J_{ij}\Omega=0$, one has $H_{ij}\Omega=-4L_{ij}\Omega$. Thus (5) and (11) give the exact angular positive form

$$
\boxed{
\sum_{i<j}
\left\|
\frac{\chi}{r}L_{ij}\Omega+\frac{t}{72r}R_{ij}\Omega
\right\|^2
=\frac49s^2.
}
\tag{13}
$$

This relates the actual orbital angular derivative to the radial spinor energy, with an explicit bounded radial Clifford correction. It is stronger than inserting the full kinetic-energy norm into the angular expression.

Let $\mathfrak R_2$ be the cutoff expectation of the two-form part of $\mathscr G_6$. The exact coefficient from [the selected core response, equation (5)](selected-core-bound.md) gives

$$
\begin{aligned}
\mathfrak R_2
&=-\frac9{64}\operatorname{Re}\sum_{|I|=2}
\left\langle\frac{\chi}{r}\mathcal A_I\Omega,
\frac{\chi}{r}H_I\Omega\right\rangle\\
&=\frac9{16}\operatorname{Re}\sum_{i<j}
\left\langle\frac{\chi}{r}\mathcal A_{ij}\Omega,
\frac{\chi}{r}L_{ij}\Omega\right\rangle.
\end{aligned}
\tag{14}
$$

The second adjoint family on $128$ is retained in $\mathcal A_{ij}$. The exact contractions are

$$
\begin{aligned}
\sum_{|I|=2}\mathcal A_IR_I
&=896\Pi_{44}+960(\Pi_{84}+\Pi_{128}),\\
\sum_{|I|=2}\mathcal A_I^2
&=\frac{6272}{9}\Pi_{44}
+800\Pi_{84}
+\left(800+\frac{32}{231}\right)\Pi_{128}.
\end{aligned}
\tag{15}
$$

The additional $32/231$ in the last line comes from that companion adjoint. Its contracted cross product with the physical adjoint is zero by Schur's lemma and Hilbert--Schmidt orthogonality.

Solving (5) for $\chi H_I\Omega/r$ in (14) gives

$$
\boxed{
\begin{aligned}
\mathfrak R_2
={}&-\int\frac{\chi t}{r^2}
\left\langle\Omega,
\left[7\Pi_{44}+\frac{15}{2}(\Pi_{84}+\Pi_{128})\right]\Omega
\right\rangle\,dX\\
&+\frac1{64}\operatorname{Re}\sum_{|I|=2}
\left\langle\frac{\chi}{r}\mathcal A_I\Omega,
\mathcal K_I^{(2)}\right\rangle.
\end{aligned}
}
\tag{16}
$$

Consequently,

$$
\boxed{
|\mathfrak R_2|
\leq
\frac{15}{2}c(b+c)
+\frac38\sqrt{800+\frac{32}{231}}\,cs.
}
\tag{17}
$$

The factor $3/8$ uses (11); using only (6) gives the slightly larger factor $\sqrt{30}/8$. Either bound has constants independent of rank and retains the actual zero-state correlation.

## Full core extraction

The two-form and three-form contractions together satisfy

$$
\begin{aligned}
\sum_{|I|=2,3}\mathcal A_IR_I&=3584I,\\
\sum_{|I|=2,3}\mathcal A_I^2
&=\frac{30464}{9}\Pi_{44}
+\frac{16816}{5}\Pi_{84}
+\frac{1294336}{385}\Pi_{128}
\leq\frac{30464}{9}I.
\end{aligned}
\tag{18}
$$

One efficient derivation is to use the full radial $\mathfrak{so}(16)$ Casimir:

$$
\sum_I R_I^2=3840I,\qquad
\sum_I\mathcal P(R_I)R_I=-256I.
\tag{19}
$$

The second coefficient follows by expanding the commutator-square Casimir on the selected pure degree-eight matrices; the normalized $\mathfrak{so}(16)$ Casimirs are $30$ on the radial spin module and $64$ on degree eight. The explicit channel coefficients in [the selected core response](selected-core-bound.md) then give

$$
\sum_I\mathcal P(R_I)^2
=\frac{512}{9}\Pi_{44}
+\frac{176}{5}\Pi_{84}
+\frac{13056}{385}\Pi_{128},
\tag{20}
$$

which proves the second line of (18). In particular, both companion families on $128$ are included.

Define

$$
\mathcal Y=F_2+\mathcal P(F_2),
\qquad
\mathfrak C_\chi
=\frac1{64}\operatorname{Re}\sum_{|I|=2,3}
\left\langle\frac{\chi}{r}\mathcal A_I\Omega,\mathcal K_I\right\rangle.
\tag{21}
$$

The full degree-six response has the exact extraction

$$
\boxed{
\langle\chi^2\mathscr G_6\rangle_\Omega
=\frac12\langle\chi^2\mathcal Y\rangle_\Omega
-28(c^2-a)
+\mathfrak C_\chi
+\langle\chi^2\mathscr E_6\rangle_\Omega.
}
\tag{22}
$$

Here $\mathscr E_6$ is the already established higher-contraction remainder, with $\|\mathscr E_6\|\leq4200\sqrt{855}/r^2$. The new cross term obeys

$$
\boxed{
|\mathfrak C_\chi|
\leq C_{\rm pol}\,cs,\qquad
C_{\rm pol}=\frac{\sqrt{30}}8\sqrt{\frac{30464}{9}}.
}
\tag{23}
$$

To see the three-form part of (22), solve (5) for $3\chi H_I\Omega/r$ and use

$$
F_2=-\frac3{2r^2}\sum_{|I|=3}\tau_IR_I.
\tag{24}
$$

The scalar cubic contribution is then exactly $\mathcal Y/2$. The remaining scalar contraction from both ranks is $-3584\int\chi t\|\Omega\|^2/r^2\,/128=-28(c^2-a)$. Equations (6) and (18) give (23). No term proportional to the nonnegative cubic-invariant square has been discarded.

## Conditional rank improvement

The established truncated radial energy estimate gives, when $\operatorname{supp}\chi\subset[r_-,R]$,

$$
\frac{s^2}{m}
\leq\frac12\left(\frac b{\sqrt m}+\frac c{\sqrt m}\right)^2
+\frac{3\sqrt2}{r_-}
\sqrt{\frac{b^2}{2m}+\kappa_NR},
\qquad
\kappa_N=4\sqrt{2N(N^2-1)}.
\tag{25}
$$

Under the unproved cutoff premise (4), this implies $s^2/m=O(N^{1/3})$. Therefore

$$
\frac{cs}{m}=O(N^{-2/3}),\qquad
\frac{bc}{m}=O(N^{-4/3}),\qquad
\frac{c^2}{m}=O(N^{-5/3}).
\tag{26}
$$

Equations (17) and (22)--(23) consequently yield

$$
\boxed{
\frac{|\mathfrak R_2|}{m}=O(N^{-2/3}),\qquad
\frac{
\left|\langle\chi^2\mathscr G_6\rangle_\Omega
-\tfrac12\langle\chi^2\mathcal Y\rangle_\Omega\right|
}{m}
=O(N^{-2/3}).
}
\tag{27}
$$

The former full-fiber coefficient estimate had order $N^{1/3}$ for the two-form part. The actual-state identity thus gains one power of $N$ for this part, conditional on (4). It leaves $\langle\chi^2\mathcal Y\rangle_\Omega$ in the full response. Neither assertion in (27) bounds the complete selected energy by $O(N^{-2/3})$ or proves the existence of the cutoff sequence.

## Selected energy and remaining term

Let $\mathfrak e_j,m_j$ be the selected energies and scalar Gram masses, and let $F_{\rm rad}=F_2+F_{\rm mix}/2$. Before applying the projected-potential Ward identity, the exact positive weighted energy is

$$
\mathfrak E_\chi:=\sum_jj\,\mathfrak e_j
=\frac12\|(\chi'-8\chi/r)\Omega\|^2
+\left\langle\chi^2
\left[\mathscr G_6+\mathcal Y-3F_{\rm rad}\right]\right\rangle_\Omega.
\tag{28}
$$

This is equivalent to the formulation with $\mathcal W+9\mathcal Z$ and its Yukawa cutoff source in [the selected response transfer, equation (33)](selected-response-transfer.md). Inserting (22) instead yields

$$
\boxed{
\mathfrak E_\chi
=\frac12b^2+20a+4c^2
+\frac32\left\langle\chi^2
\left[\mathcal Y-2F_{\rm rad}\right]\right\rangle_\Omega
+\mathfrak C_\chi
+\langle\chi^2\mathscr E_6\rangle_\Omega.
}
\tag{29}
$$

All terms involving a derivative of the cutoff are explicit. An equivalent version, using the exact radial spinor energy identity, is

$$
\mathfrak E_\chi
=8s^2+\frac32\langle\chi^2\mathcal Y\rangle_\Omega
-\frac72b^2+28a
+\mathfrak C_\chi
+\langle\chi^2\mathscr E_6\rangle_\Omega.
\tag{30}
$$

These formulas expose the required signed cancellation. Positivity of $\mathfrak E_\chi$ provides a lower restriction on that combination, not the upper bound needed for a trial estimate.

Since $m=\sum_jjm_j$, one still has

$$
\lambda_{256}^D(R)
\leq\min_{j:m_j>0}\frac{\mathfrak e_j}{m_j}
\leq\frac{\mathfrak E_\chi}{m}.
\tag{31}
$$

The presently proved estimates do not make (29) or (30) of order $N^{-1}$. Even the error $\mathfrak C_\chi/m$ is only conditionally $O(N^{-2/3})$. For comparison, the stronger but still unproved estimate $s^2/m=O(N^{-1/3})$ on the same annulus would make that cross term $O(N^{-1})$; the signed Yukawa term would still require control.

## Central Ward cancellation

The central degree-eight and degree-sixteen Ward identities do not directly bound their Yukawa part separately. The following calculation makes the cancellation explicit.

Let $(A,\ell)$ be either $(21\Pi_{44}-11\Pi_{84},8)$ or $(\Gamma,16)$, and define the Hermitian radial matrices

$$
D_I(A)=i\sum_{\alpha,\beta}
(\gamma^I)_{\alpha\beta}\,\iota_\beta\iota_\alpha A.
\tag{32}
$$

Here the contractions are in the normalized $C$ generators. Their complete contraction satisfies

$$
\sum_{|I|=2,3}D_I(A)R_I=-16\ell(\ell-1)A.
\tag{33}
$$

This follows from skew-gamma completeness and $\sum_{\alpha,\beta}(\iota_\beta\iota_\alpha A)C_\alpha C_\beta=\ell(\ell-1)A$.

The full Hermitian central polynomial response from the preceding Ward identity can be written as

$$
\boxed{
\mathscr U_A
=\frac1{16r^2}\operatorname{Herm}
\left[
9\sum_{|I|=2}D_I(A)H_I
-3\sum_{|I|=3}D_I(A)(H_I+16\tau_I)
\right]+\mathscr E_A,
}
\tag{34}
$$

with

$$
\|\mathscr E_A(X)\|
\leq\frac{8400\sqrt{855}\,\|A\|}{r^2}.
\tag{35}
$$

The bound follows from the same third and fourth distinct contractions as for $\mathscr E_6$, using $\|\iota_I A\|\leq\|A\|$. Crucially, the degree-one contribution $-3\sum\tau_ID_I(A)/r^2$ combines with the three-form part of the inverse-square response to produce $H_I+16\tau_I$. Their large terms cancel before an estimate is taken.

Let $a_A(r)=\langle\Phi(r),A\Phi(r)\rangle$, where $\Phi=r^{(D-1)/2}\Omega$. Combining (34) with the exact central Ward source gives

$$
\boxed{
\begin{aligned}
\operatorname{Re}\sum_I
\left\langle\frac{\chi}{r}D_I(A)\Omega,\mathcal K_I\right\rangle
={}&8\ell\int
\left(\frac{\chi^2}{r^2}
+(\ell-3)\frac{\chi\chi'}r\right)a_A(r)\,dr\\
&+16\langle\chi^2\mathscr E_A\rangle_\Omega.
\end{aligned}
}
\tag{36}
$$

Thus these two central identities give controlled linear correlations of the shifted vectors $\mathcal K_I$. Their right sides are bounded by a rank-independent constant times $bc+c^2$. They do not, merely by isolating the degree-one term, prove that the corresponding Yukawa expectation is small.

## Surviving correlation

The finite Clifford coefficient of $\mathfrak C_\chi$ is not a constant linear combination of the two controlled derivative families in (36). This can be seen explicitly, with both companion components retained.

Write $D_{8,I}=D_I(K_8)$ and $D_{16,I}=D_I(\Gamma)=-\Gamma R_I$, and let $\widetilde R=i\widetilde Z$ denote the companion family on $128$ with the normalizations of [the selected core response](selected-core-bound.md). The contractions are

$$
\begin{aligned}
D_{8,I}
&=-\frac{21}{2}R_{I,44,44}
+\frac{11}{2}R_{I,84,84}
-\frac{\sqrt{231}}2\widetilde R_{I,36},
&& |I|=2,\\
D_{8,I}
&=-\frac52(R_{I,44,84}+R_{I,84,44})
+\frac{11}{2}R_{I,84,84}
+\frac{\sqrt{55}}2\widetilde R_{I,84},
&& |I|=3.
\end{aligned}
\tag{37}
$$

For a direct coefficient derivation, set $S_{K,I}=\sum_{\alpha,\beta}(\gamma^I)_{\alpha\beta}C_\alpha K_8C_\beta$. Exterior contraction gives $D_{8,I}=iS_{K,I}/2-\{R_I,K_8\}/4$. On $128$, the projected vector-spinor models of the preceding notes give $S_{K,ij}=-68iX_{ij}+152iY_{ij}$ and $S_{K,ijk}=12i(3X_{ijk}+2Y_{ijk})$. In the fixed companion normalization these are $-\sqrt{231}\,\widetilde Z_{ij,36}$ and $\sqrt{55}\,\widetilde Z_{ijk,84}$, respectively. The even blocks of $S_K$ vanish by chirality, yielding (37).

Solving for the coefficients of $\mathcal A_I$ gives

$$
\begin{aligned}
\mathcal A_I
&=\frac{949}{1152}R_I
+\frac{109}{44352}D_{8,I}
+\frac5{4928}\Gamma D_{8,I}
+\frac{11}{1152}D_{16,I},
&& |I|=2,\\
\mathcal A_I
&=\frac{2635}{2688}R_I
-\frac{109}{24640}D_{8,I}
-\frac9{4928}\Gamma D_{8,I}
-\frac{11}{2688}D_{16,I},
&& |I|=3.
\end{aligned}
\tag{38}
$$

The four families on the right have pure Clifford degrees two, six, ten, and fourteen. In particular, the nonzero degree-ten family is absent from (36). Its occurrence cannot be removed by a constant linear combination of those two central Ward identities. Clifford-degree orthogonality is a Hilbert--Schmidt statement; it gives no sign for the correlations weighted by the actual $\Omega$. No further nonpositive or absorbable form for this surviving correlation, or for the Yukawa term in (29), has been established here.

The positive identity (6), its angular consequence (13), and the extraction (22) are actual zero-state results. They improve the two-form estimate and identify the remaining signed correlation more precisely. They do not settle the selected $O(N^{-1})$ Dirichlet bound or the separate positive full-space eigenvalue question.
