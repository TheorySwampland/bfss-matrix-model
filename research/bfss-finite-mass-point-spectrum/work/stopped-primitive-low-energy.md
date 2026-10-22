# Weighted angular source and primitive low-energy escape

## Result and scope

The angular cutoff source of an actual low-energy point state can be controlled globally, including its unbounded exterior. The conclusion uses the accepted full-window radial barrier and inverse moments, together with the exact point-state IMS identity. It does not assume a position moment.

Write

$$
d=N^2-1,\qquad D=9d,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
r=|X|,\qquad \rho=(1+r^2)^{1/2},\qquad
W(X)=\frac{V_B(X)}{r^4}\quad(r>0).
\tag{1}
$$

Fix $b>0$. There is a constant $A_0$ such that for every fixed $A>A_0$, every $s,L\ge0$, and every normalized actual point state satisfying $0<E\le b/(2N)$,

$$
\boxed{
\|\rho^s\mathbf1_{\{W\ge A/N\}}\psi\|
\le C_{b,A,s,L}N^{-L}
}
\tag{2}
$$

at sufficiently large rank. A smooth scalar physical cutoff $b_N$ can consequently be chosen with

$$
\begin{gathered}
\operatorname{supp}b_N\subset
\{r\ge c\mathfrak s_N,\ W\le2A/N\},\\
\boxed{
\|\rho^s(1-b_N)\psi\|
+\max_\alpha\|\rho^t[Q_\alpha,b_N]\psi\|
\le C_{s,t,L}N^{-L}
}
\qquad(s,t,L\ge0).
\end{gathered}
\tag{3}
$$

In particular $t=5/2$ supplies the strong undifferentiated source weight used by the accepted canonical threshold-division theorem. The source in (3) is the actual scalar-cutoff source before any channel analysis; it does not include or remove the inherited connection produced by that analysis.

At fixed rank, every bounded-energy orthonormal point sequence has a complementary statement: for each fixed $\kappa>0$ and every fixed $s\ge0$,

$$
\boxed{
\|\rho^s\mathbf1_{\{W\ge\kappa\}}\psi_j\|\longrightarrow0.
}
\tag{4}
$$

Its ordinary kinetic, bosonic potential and absolute Yukawa energies outside $W<\kappa$ also tend to zero. Therefore the unbounded bosonic energy of a primitive near-zero sequence is confined into every angular neighborhood of the commuting cone, and the scalar angular cutoff source tends to zero even after multiplication by $\rho^{5/2}$.

The note also gives dimension-independent local cancellation bounds for the kinetic, bosonic and Yukawa energy measures. Those bounds quantify where the large Ward leakage can be carried, and show that the kinetic and bosonic angular energy measures have the same commuting-supported limits at a fixed accumulating rank.

This is a seventy-third-batch forward derivation, pending independent review. The exact entry was reread in full. The accepted inputs are the [full low-window inverse moment bound](low-window-radial-bound.md), [balanced core observation](core-balanced-barrier.md), [rank-independent potential force bound](core-potential-observation.md), and the [finite-moment Ward identities and primitive reduction](stopped-point-mass-reduction.md). The previously established radial norm exclusion is used as an input, not reported again as new work. No external literature, forum, partner unit or research calculation is used. The finite-mass question and fixed-rank near-zero exclusion remain open.

## Actual scalar identity and angular derivative

The canonical normalization is $K=-\tfrac12\Delta$, $h_N=K+V_B+V_F$, and

$$
\|V_F(X)\|\le\lambda_Nr,\qquad
\lambda_N=4\sqrt{2Nd}.
\tag{5}
$$

For a real compact scalar physical multiplier $f$ and a normalized actual point vector,

$$
\frac12\|\nabla(f\psi)\|^2
+\int f^2\langle\psi,(V_B+V_F-E)\psi\rangle
=\frac12\int|\nabla f|^2|\psi|^2.
\tag{6}
$$

The point equation is used exactly here. This identity does not replace a general spectral packet's Hamiltonian pairing by its pointwise energy density. Bounded multiplier approximation extends (6) whenever its displayed terms are integrable; the weighted constructions below first use compact outer cutoffs.

The accepted canonical force estimate is

$$
|\nabla V_B|^2\le8r^2V_B.
\tag{7}
$$

Homogeneity gives $X\cdot\nabla V_B=4V_B$. Consequently

$$
\nabla W=r^{-4}(I-\omega\otimes\omega)\nabla V_B,
\qquad \omega=X/r,
\qquad
\boxed{|\nabla W|^2\le\frac{8W}{r^2}.}
\tag{8}
$$

There is no rank or fermion-dimension factor in (8). The set $W=0$ on the unit sphere consists exactly of commuting traceless Hermitian tuples. Across changing rank, small $W$ alone does not give a uniform distance to that set.

## A weighted exterior cone estimate

Fix $0<\kappa\le1$ and a radius $R\ge1$ such that

$$
\frac{\lambda_N}{R^3}+\frac E{R^4}\le\frac\kappa4.
\tag{9}
$$

Let $\xi_R(r)$ vanish for $r\le R$, equal one for $r\ge2R$, and satisfy $|\xi_R'|\le C/R$. On $\operatorname{supp}\xi_R\cap\{W\ge\kappa/2\}$,

$$
V_B-\lambda_Nr-E\ge\frac\kappa4r^4.
\tag{10}
$$

For an integer $m\ge1$, put $t_j=\kappa/2+j\kappa/(2m)$, $0\le j\le m$. Choose smooth $a_j(W)$, $1\le j\le m$, equal to zero below $t_{j-1}$ and one above $t_j$, with $|a_j'|\le C m/\kappa$. Put $a_0=1$. The previous cutoff is one on the support of the next cutoff and its derivative. Equation (8) gives

$$
|\nabla a_j(W)|^2
\le\frac{C m^2}{\kappa r^2}
\mathbf1_{\{t_{j-1}<W<t_j\}}.
\tag{11}
$$

For any real $u$, test (6) with

$$
f_L=r^{u-2}\xi_R(r)a_j(W)\chi(r/L),
\tag{12}
$$

where $\chi$ is a fixed compact outer cutoff and $L>4R$. The derivative of the radial power and the outer cutoff is bounded by $C_u r^{u-3}$ on their supports. The angular derivative is bounded by (11). Discarding the nonnegative kinetic term and using (10) gives, after Fatou at $L\to\infty$,

$$
\boxed{
I_u^{(j)}
\le C_{u,m}\kappa^{-2}I_{u-3}^{(j-1)}
+C_{u,m}\kappa^{-1}R^{2u-6}
\|\mathbf1_{\{R\le r\le2R\}}\psi\|^2,
}
\tag{13}
$$

where

$$
I_u^{(j)}=
\int r^{2u}\xi_R^2a_j(W)^2|\psi|^2.
\tag{14}
$$

The estimate is used only when the previous right side is finite. This avoids presuming the moment being proved. In particular the outer-cutoff source is bounded by the already controlled $I_{u-3}^{(j-1)}$; it is not paid by an unknown higher moment. The term involving $\xi_R'$ is supported in the displayed inner annulus. Constants may depend on the fixed cutoff profiles, $u$ and $m$, but not on rank, $R$, the outer cutoff or the eigenvector. The factor $\kappa^{-2}$ includes one inverse power from the potential barrier and one from the angular derivative; the radial terms need only $\kappa^{-1}$.

Iterating (13) $m$ times gives three radial powers per step. This is an estimate for the actual unprojected point state, not an assumed channel coefficient.

## Global rank-uniform angular source

Choose once and for all

$$
0<c<\frac12\rho_{\rm bal},\qquad
\rho_{\rm bal}=\left(\frac{81}{16\sqrt2}\right)^{1/3},
\qquad R_N=c\mathfrak s_N.
\tag{15}
$$

The accepted balanced observation gives

$$
\|\mathbf1_{\{r\le2R_N\}}\psi\|^2
\le C_be^{-c_bd},
\tag{16}
$$

uniformly over the entire low spectral range and hence over the point states considered here. The accepted inverse-moment estimate gives, for each fixed $p>0$,

$$
\langle r^{-p}\rangle_\psi\le C_{b,p}\mathfrak s_N^{-p}.
\tag{17}
$$

Put $\kappa_N=A/N$. Since

$$
\frac{N\lambda_N}{R_N^3}
=\frac{4\sqrt2}{c^3}\frac{N^2}{d},
\qquad
\frac{NE}{R_N^4}\le\frac b{2R_N^4}\longrightarrow0,
\tag{18}
$$

any fixed

$$
A>A_0:=\frac{16\sqrt2}{c^3}
\tag{19}
$$

makes (9) valid for all sufficiently large $N$. The same $A$ works for every finite number of angular layers: all thresholds in (13) remain between $\kappa_N/2$ and $\kappa_N$.

Fix $s\ge0$ and take $m>s/3$. Apply (13) repeatedly with the exponents $s,s-3,\ldots,s-3m$. The final exponent is negative, so (17) controls its right side. The inner-annulus terms use (16); for fixed $m,s$ they carry only powers of $R_N$ and $\kappa_N^{-1}$. Therefore

$$
\begin{aligned}
\int_{\{r\ge2R_N,\ W\ge\kappa_N\}}
r^{2s}|\psi|^2
&\le C_{b,A,s,m}\kappa_N^{-2m}
\mathfrak s_N^{2s-6m}
+\operatorname{poly}_{s,m}(N)e^{-c_bd}\\
&\le C_{b,A,s,m}N^{5s/3-3m}
+\operatorname{poly}_{s,m}(N)e^{-c_bd}.
\end{aligned}
\tag{20}
$$

The expression $\operatorname{poly}_{s,m}(N)$ denotes a fixed finite power bound for these specified exponents; no uniformity as $m\to\infty$ is asserted. The inner ball contributes at most $(1+4R_N^2)^s$ times (16). Since $m$ can be chosen arbitrarily large but fixed before $N\to\infty$, (20) proves (2). In particular this is a global weighted statement, whereas the accepted angular observation was stated inside fixed natural-radius annuli.

Let $\theta$ be smooth with $\theta=0$ on $(-\infty,1]$ and $\theta=1$ on $[2,\infty)$. Define the retained scalar multiplier

$$
b_N(X)=\xi_{R_N}(r)\bigl[1-\theta(W/\kappa_N)\bigr].
\tag{21}
$$

It is smooth away from the origin and identically zero near the origin, so it is an admissible global physical multiplier. Its support has the geometry stated in (3). The difference $1-b_N$ is supported either in the forbidden inner ball or in $W\ge\kappa_N$. Thus every fixed polynomially weighted difference in (3) is rapidly small by (2) and (16).

The physical Clifford symbol has the exact norm

$$
[Q_\alpha,b_N]=-ic_\alpha(db_N),\qquad
|c_\alpha(db_N)\psi|^2=\frac12|\nabla b_N|^2|\psi|^2.
\tag{22}
$$

The radial derivative is supported in $R_N\le r\le2R_N$ and costs a fixed power of $N$ after any fixed weight. The angular derivative is supported in $\kappa_N\le W\le2\kappa_N$ and satisfies

$$
|\nabla\theta(W/\kappa_N)|^2
\le\frac{C}{\kappa_Nr^2}.
\tag{23}
$$

For $t\ge1$, its squared $\rho^t$-weighted source is bounded by $C\kappa_N^{-1}$ times the moment in (2) with exponent $s=t-1$. Smaller nonnegative $t$ are bounded by the case $t=1$. The polynomial factor $\kappa_N^{-1}$ is absorbed by choosing one additional fixed decay order in (2). This proves the source estimate in (3), simultaneously for all sixteen charges.

For a normalized actual point multiplet, the conclusion has its literal source form:

$$
Q_\alpha\Phi=q\Phi\Gamma_\alpha
\quad\Longrightarrow\quad
Q_\alpha(b_N\Phi)-q(b_N\Phi)\Gamma_\alpha
=[Q_\alpha,b_N]\Phi,
\qquad
\|\rho^{5/2}[Q_\alpha,b_N]\Phi\|=O(N^{-L})
\tag{24}
$$

for every fixed $L$. The bounds can be summed over normalized columns, so they do not introduce a multiplet-dimension loss. No right charge relation is assigned to a single arbitrary eigenvector when it has not been organized into such a multiplet.

The ordinary energy discarded by this cutoff is also rapidly small. With $a_N=1-b_N$, (2), (16), and $V_B\le Cr^4$ give $\|V_B^{1/2}a_N\psi\|=O(N^{-L})$. Exact scalar IMS gives

$$
\|Q_\alpha(a_N\psi)\|^2
=E\|a_N\psi\|^2+\frac12\||\nabla a_N|\psi\|^2
=O(N^{-L}).
\tag{25}
$$

Cutoff closure justifies this identity for the bounded multiplier $a_N$. Since $D_\alpha=Q_\alpha-M_\alpha$ and $D_\alpha^2=K$, (25) gives $\|\nabla(a_N\psi)\|=O(N^{-L})$ as well. The same argument with fixed polynomial radial weights controls weighted discarded ordinary energy. This conclusion concerns actual point states and their scalar-cutoff source, not an independently chosen model packet.

## Fixed-rank compactness away from the commuting cone

Fix $N$, $E_{\max}<\infty$ and $\kappa>0$. Choose $R$ large enough that (9) holds for every $E\le E_{\max}$. The same iteration (13), now starting with a nonpositive exponent bounded by $R^{2u}$ on the exterior, gives

$$
\sup_{\substack{\|\psi\|=1,\ h_N\psi=E\psi\\0\le E\le E_{\max}}}
\|\rho^s\mathbf1_{\{W\ge\kappa\}}\psi\|
<\infty,
\qquad s\ge0.
\tag{26}
$$

No finite half-moment assumption is needed for this conical bound. The constants can depend on $N,E_{\max},\kappa,s$ and need not remain bounded as $\kappa\downarrow0$.

Let $\psi_j$ be an orthonormal bounded-energy point sequence at this rank. Orthogonality gives weak convergence to zero. A compact radial cutoff and (6), using the bounded Yukawa coefficient on its support, give a uniform local $H^1$ bound. Rellich compactness then gives local strong $L^2$ convergence to zero. Reapplying (6) with a compact cutoff shows local strong $H^1$ convergence as well.

For any fixed $s$, apply (26) at exponent $s+1$. The tail of the squared $\rho^s$-weighted norm beyond radius $L$ is bounded by $C/L^2$, uniformly in $j$. The remaining compact part tends to zero. This proves (4).

Let $a_\kappa$ be a fixed smooth angular cutoff, smoothed near the origin, whose nonzero region is contained in $W\ge\kappa/2$ and which equals one where $r\ge2$ and $W\ge\kappa$. Its derivative obeys $|\nabla a_\kappa|\le C_\kappa/\rho$ outside a compact set. Equation (4) and local convergence therefore give

$$
\boxed{
\|\rho^s a_\kappa\psi_j\|\to0,
\qquad
\max_\alpha\|\rho^t[Q_\alpha,a_\kappa]\psi_j\|\to0,
\qquad s,t\ge0.
}
\tag{27}
$$

In particular the source has $t=5/2$, with actual norm convergence to zero. As in (25), the weighted bosonic multiplier and the charge of $a_\kappa\psi_j$ tend to zero. Consequently

$$
\boxed{
\int_{\{W\ge\kappa\}}
\left(\frac12|\nabla\psi_j|^2
+V_B|\psi_j|^2
+|\langle\psi_j,V_F\psi_j\rangle|\right)
\longrightarrow0.
}
\tag{28}
$$

The small compact part near the origin is controlled by local $H^1$ convergence. Thus (28) is absolute energy depletion, not just depletion after dividing by a diverging total energy.

For a primitive sequence $E_j\downarrow0$, the preceding batch gives finite half moment and $\ell_j\to\infty$. Equations (27)--(28) show that this divergence lies wholly inside every fixed angular neighborhood of the commuting cone. By a diagonal choice, one may choose radii $R_j\to\infty$ and angular widths $\kappa_j\downarrow0$ slowly enough that an actual scalar cutoff retains norm tending to one on $r\ge R_j$, $W\le\kappa_j$, while its $\rho^{5/2}$-weighted charge source tends to zero. Every prescribed finite collection of weighted discarded norms can be made small in the same choice. No rate in $E_j$ is supplied: the constants in (26) can deteriorate as the cone narrows.

## Local ordinary-energy cancellation

For a normalized finite-half-moment point state, define scalar densities

$$
t(X)=\frac12|\nabla\psi(X)|^2,\qquad
v(X)=V_B(X)|\psi(X)|^2,\qquad
y(X)=\langle\psi(X),V_F(X)\psi(X)\rangle.
\tag{29}
$$

Write $\ell=\|M_\alpha\psi-Q_\alpha\psi/3\|^2$ and $k=\ell+4E/9$. The accepted Ward identities give

$$
\int t=k,\qquad \int v=\ell+E/9,\qquad
\int y=4E/9-2\ell.
\tag{30}
$$

The corresponding cancellation is local in a quantitative weak sense. For every real bounded Lipschitz scalar test $f$,

$$
\boxed{
\left|\int f(t-v)\right|
\le\sqrt{E(4\ell+E/9)}\,\|f\|_\infty
+\sqrt{2k}\,\|\nabla f\|_\infty,
}
\tag{31}
$$

and

$$
\boxed{
\left|\int f(y+2v)\right|
\le\left(E+\sqrt{E(4\ell+E/9)}\right)\|f\|_\infty
+\frac3{\sqrt2}\sqrt k\,\|\nabla f\|_\infty.
}
\tag{32}
$$

One may first use gauge-invariant tests, for which multiplication preserves the physical space. The energy densities are gauge invariant, so averaging an arbitrary scalar test over the gauge group extends the conclusion without increasing its sup norm or Lipschitz constant.

To prove (31), fix one charge. Pointwise polarization gives

$$
|D_\alpha\psi|^2-v
=\operatorname{Re}\langle Q_\alpha\psi,
(D_\alpha-M_\alpha)\psi\rangle.
\tag{33}
$$

The squared norm of the second vector is $4\ell+E/9$, by the separated identities. Hence

$$
\bigl\||D_\alpha\psi|^2-v\bigr\|_{L^1}
\le\sqrt{E(4\ell+E/9)}.
\tag{34}
$$

This part is a total-variation estimate. To replace the Dirac density by the ordinary kinetic density, use $D_\alpha^2=K$ and integrate by parts with $f$. The two first-derivative commutator terms give

$$
\left|\int f\bigl(|D_\alpha\psi|^2-t\bigr)\right|
\le2\sqrt{\tfrac12}\sqrt k\,\|\nabla f\|_\infty
=\sqrt{2k}\,\|\nabla f\|_\infty.
\tag{35}
$$

The first term is bounded using $\|c_\alpha(df)\|=|df|/\sqrt2$ and $\|D_\alpha\psi\|=\sqrt k$; the scalar kinetic integration-by-parts term has the same bound. This is why no ambient-dimension factor occurs. Combining (34)--(35) proves (31).

The weak eigenvalue equation also gives

$$
\int f(t+v+y)
=E\int f|\psi|^2
-\frac12\operatorname{Re}
\int\nabla f\cdot\psi^\dagger\nabla\psi.
\tag{36}
$$

Its error is at most $E\|f\|_\infty+\sqrt{k/2}\|\nabla f\|_\infty$. Combining this with (31) proves (32). The established $H^1$, bosonic-form and Yukawa-integrability properties justify compact smooth tests; cutoff and $H^1$ approximation give the stated bounded Lipschitz version. No additional position moment is required.

There is also a direct comparison to the actual leakage density $r_\alpha(X)=|M_\alpha\psi-Q_\alpha\psi/3|^2$:

$$
\boxed{
\|r_\alpha-v\|_{L^1}
\le\frac23\sqrt{E(\ell+E/9)}+\frac E9.
}
\tag{37}
$$

Thus the leakage and bosonic densities, divided by $\ell$, have the same total-variation limit whenever $E/\ell\to0$. The ordinary kinetic comparison remains in bounded-Lipschitz dual norm; (35) does not give total-variation control of $t-v$.

For a finite-mass sequence, the current [bosonic filling bound](point-bosonic-filling-bound.md) gives $\ell\ge cN^{7/3}$. After division by $\ell$, the uniform error orders are

$$
C\left(N^{-5/3}\|f\|_\infty
+N^{-7/6}\|\nabla f\|_\infty\right)
\tag{38}
$$

in (31)--(32). The exact formulas remain available without this scaling specialization.

## Energy location at a primitive accumulation

At fixed rank, suppose $E_j$ is bounded and the orthonormal finite-moment sequence has $\ell_j\to\infty$. Dividing (31)--(32) by $\ell_j$ gives

$$
\frac{t_j-v_j}{\ell_j}\longrightarrow0,
\qquad
\frac{y_j+2v_j}{\ell_j}\longrightarrow0
\tag{39}
$$

in bounded-Lipschitz dual norm. Equations (28) and (39) imply that the normalized angular kinetic and bosonic measures have identical subsequential limits on the fixed sphere $S^{D-1}$, and every such limit is supported on $W=0$. Their total masses tend to one. The signed Yukawa measure has uniformly bounded total variation, by $|y_j|\le\lambda_Nr|\psi_j|^2$ and the accepted comparison $\langle r\rangle_j=O(\ell_j)$; its angular limit is minus twice the same probability measure. Angular test functions are cut off near the origin before applying (39), and the removed compact energy tends to zero by local convergence.

These energy measures need not equal the angular probability measure of $|\psi_j|^2$. No such identification is made.

The same local identity gives a radial energy-location estimate. Let $f$ equal one on $r\le R$, vanish above $R+L$, and satisfy $|\nabla f|\le1/L$. The pointwise Yukawa lower bound and (32) imply

$$
\boxed{
\int_{\{r\le R\}}v
\le\frac{\lambda_N(R+L)}2
+\frac{E+\sqrt{E(4\ell+E/9)}}2
+\frac{3\sqrt k}{2\sqrt2\,L}.
}
\tag{40}
$$

For fixed $N$, choose $R=a\ell_j$ and $L=\varepsilon\ell_j$, let $j\to\infty$, and then let $\varepsilon\downarrow0$. Equations (31) and (40) give

$$
\boxed{
\limsup_j\frac1{\ell_j}\int_{\{r\le a\ell_j\}}v_j
\le\frac{\lambda_Na}{2},
\qquad
\limsup_j\frac1{\ell_j}\int_{\{r\le a\ell_j\}}t_j
\le\frac{\lambda_Na}{2}.
}
\tag{41}
$$

At least $1-\lambda_Na/2$ of either normalized ordinary-energy measure therefore lies beyond radius $a\ell_j$ when $a<2/\lambda_N$. This concerns the energy distribution, rather than only its expected-radius consequence.

For changing rank, use $R=a\ell/\lambda_N$ and $L=\varepsilon\ell/\lambda_N$ in (40). The normalized upper bound becomes $(a+\varepsilon)/2$ plus errors of orders $\sqrt{E/\ell}+E/\ell+\lambda_N/(\varepsilon\ell^{3/2})$. Those errors vanish under the finite-mass scaling and the preceding $N^2$ leakage lower bound. There is no upper tightness assertion for these energy measures after rescaling the radius by $\ell/\lambda_N$.

## Remaining physical source

The new global cutoff (21) supplies an actual normalized point packet in $r\ge c\mathfrak s_N$, $W\le2A/N$ and pays its scalar source with every fixed polynomial position weight. At a first fixed-rank positive accumulation, (26)--(28) similarly pay all scalar transitions outside any fixed commuting cone, and a diagonal choice narrows that cone.

Neither conclusion pays the intrinsic connection of the complete canonical forest. After applying its unchanged analysis $F$, the source still has the form

$$
P_I\bigl(e_\alpha-B_\alpha\eta\bigr),
\qquad
B_\alpha=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,
\tag{42}
$$

with the complete coefficient on the source side. The new scalar source may be included in $e_\alpha$ in its actual order, using whatever weighted mapping property is already proved for that analysis. No estimate here upgrades the full $B_\alpha\eta$ to the $5/2$ weight, replaces it by a stopped diagonal compression, or makes its on-threshold component vanish.

Also $W\le A/N$ is an angular commutator constraint, not a rank-uniform neighborhood of separated matrix blocks. Large-rank generic configurations may already have quartic ratio of order $1/N$. The cutoff therefore does not by itself satisfy the separated-chart hypotheses of the earlier local mass-window exclusion theorem.

The first accumulating rank must now realize a more specific mechanism: an actual primitive point sequence with diverging ordinary energy, commuting-supported angular energy measures, negligible weighted scalar transition source, and a remaining retained channel connection capable of supporting that sequence. The present estimates isolate that connection from scalar angular localization errors. They do not exclude it, do not construct the required finite-mass eigenstates, and do not decide the original existence question.
