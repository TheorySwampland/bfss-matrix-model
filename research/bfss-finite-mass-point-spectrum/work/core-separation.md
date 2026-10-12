# Separation of the natural-scale core

## Result

The actual supercharges give a quantitative way to convert a local spectral-count bound into escape from the natural radius. This avoids inferring a spectral gap from uniqueness of the zero state. It also improves the pointwise fermion bound, and hence the previously established radial barrier's constant.

The subsequent [boundary-domain calculation](core-count.md) proves an infinite gauge-invariant defect in the canonical supersymmetric partner of the ordinary Dirichlet operator. It identifies the boundary trace that a charge-based count must control; the conditional spectral criterion below remains unchanged.

Put

$$
d=N^2-1,\qquad D=9d,\qquad s_N=\sqrt d\,N^{-1/6}.
$$

Let $H_{B_R}^D$ denote the physical Dirichlet form realization on the ambient ball $B_R$, including every rotation type and both fermion parities. Its eigenvalues $\lambda_j^D(R)$ are counted with multiplicity. No self-adjoint Dirichlet supercharge is assumed.

For a real gauge-invariant cutoff $0\le\chi\le1$ supported in $B_R$, define

$$
\kappa_\chi=\frac12\|\nabla\chi\|_\infty^2.
$$

If $P_\varepsilon$ is the exact global eigenspace projection at $\varepsilon>0$ and $g=\lambda_{256}^D(R)-\varepsilon>0$, then

$$
\boxed{
\|\chi P_\varepsilon\|^2
\le\frac{2\kappa_\chi}{g}
+\frac{1024\kappa_\chi}{\varepsilon}.}
\tag{1}
$$

Consequently a cutoff of width comparable to $s_N$, together with an actual local bound

$$
\lambda_{256}^D(R_N)\ge\frac{b/2+\gamma}{N},
\qquad \gamma>0,
\tag{2}
$$

would force every normalized exact eigenstate in $\varepsilon\in[a/(2N),b/(2N)]$, $a>0$, to have core probability $O(N^{-2/3})$. Equation (1) is uniform on its entire eigenspace, even if the multiplicity is infinite. No ground-state tail, radius moment, or initial localization of all superpartners is required.

The missing part is a bound such as (2) beyond the radial turning region. Uniqueness of the accepted zero state does not supply it. The direct coefficient calculation below proves an improved exponential barrier for every fixed

$$
\boxed{
0<c<c_*:=\left(\frac{81}{32\sqrt2}\right)^{1/3}
=1.2141528\ldots,
\qquad r\le cs_N,}
\tag{3}
$$

but does not cross every fixed multiple of $s_N$. The natural-scale core and proper-block channel issue therefore remains open.

## Localization of the full positive multiplet

On an exact positive eigenspace the normalized charges $C_\alpha=Q_\alpha/\sqrt\varepsilon$, $\alpha=1,\ldots,16$, are bounded Hermitian generators of $\mathrm{Cl}_{16}(\mathbb C)$. The accepted charge algebra therefore gives

$$
\mathcal E_\varepsilon\simeq\mathbb C^{256}\otimes\mathcal K,
\qquad C_\alpha=\gamma_\alpha\otimes I.
\tag{4}
$$

This is the exact representation discussed in [multiplet-equation.md](multiplet-equation.md); no adiabatic channel is used.

Let $A=P_\varepsilon\chi^2P_\varepsilon$ on this eigenspace and $M=\|A\|=\|\chi P_\varepsilon\|^2$. The scalar symbol gives
$\|[Q_\alpha,\chi]\|\le\sqrt{\kappa_\chi}$.
Using $[Q_\alpha,\chi^2]=2\chi[Q_\alpha,\chi]$ and $\|P_\varepsilon\chi\|=\sqrt M$ yields the mass-dependent bound

$$
\|[C_\alpha,A]\|
\le2\sqrt{\kappa_\chi/\varepsilon}\sqrt M.
\tag{5}
$$

This factor $\sqrt M$ is useful: discarding it would give only an $O(N^{-1/3})$ conclusion at the natural radius.

Average conjugation over the $2^{16}$ Clifford words. The resulting conditional expectation has the form

$$
\mathcal T(A)=I_{256}\otimes B.
$$

Telescoping each word and using its average length eight gives

$$
\|A-\mathcal T(A)\|
\le16\sqrt{\kappa_\chi/\varepsilon}\sqrt M=:e.
\tag{6}
$$

Choose a unit multiplicity vector with $B$ expectation within $\eta>0$ of $\|B\|$. On the associated irreducible 256-dimensional subspace $S$, the localized Gram matrix satisfies

$$
P_S\chi^2P_S\ge mI_S,
\qquad m=M-2e-\eta.
\tag{7}
$$

For every $u\in S$, exact IMS gives

$$
q[\chi u]=\varepsilon\|\chi u\|^2
+\frac12\int|\nabla\chi|^2|u|^2
\le\varepsilon\|\chi u\|^2+\kappa_\chi\|u\|^2.
\tag{8}
$$

If $m>0$, localization is injective on $S$ and its 256-dimensional image has Rayleigh quotient at most $\varepsilon+\kappa_\chi/m$. Min–max therefore implies $m\le\kappa_\chi/g$ under the premise of (1). If $m\le0$, the same final inequality is immediate. Letting $\eta\downarrow0$ gives

$$
M\le\frac{\kappa_\chi}{g}
+32\sqrt{\kappa_\chi/\varepsilon}\sqrt M.
$$

Young's inequality proves (1). All localized vectors are in the physical Dirichlet form domain by bounded Lipschitz multiplication and the charge product rule. The proof does not require the charges to preserve a Dirichlet operator domain.

For a cutoff equal to one on $B_{cs_N}$ and zero outside $B_{Cs_N}$, $C>c$ fixed, one may take $\kappa_\chi\le C_\chi((C-c)s_N)^{-2}$. Under (2), both terms in (1) are $O(Ns_N^{-2})=O(N^{-2/3})$. Proving (2) for sufficiently large fixed $C$ for every requested inner $c$ would therefore establish the desired core escape.

## Projection away from the zero state

Let $\Omega$ be the accepted unique normalized global zero state. Define constrained Dirichlet Rayleigh levels $\nu_j^D(R)$ by restricting the physical Dirichlet form to

$$
\{u\in D(q_{B_R}):\langle\Omega,u\rangle=0\}.
$$

This is a closed codimension-one form restriction, not an assertion that the local Dirichlet operator commutes with the global zero-state projection. Its compact embedding gives the usual min–max levels.

The localized 256-dimensional space in (7) has an intersection of dimension at least 255 with this hyperplane. Therefore the same proof gives

$$
\boxed{
\nu_{255}^D(R)>\varepsilon
\quad\Longrightarrow\quad
\|\chi P_\varepsilon\|^2
\le\frac{2\kappa_\chi}{\nu_{255}^D(R)-\varepsilon}
+\frac{1024\kappa_\chi}{\varepsilon}.}
\tag{9}
$$

This is an actual local-rank criterion after projecting away from $\Omega$. Orthogonality removes one dimension; it does not by itself bound the remaining local spectrum. Without additional local information on $\Omega$, claiming that all 256 cutoff vectors remain in $\Omega^\perp$ would be incorrect.

## A sharper criterion with two partners

If one can establish the stronger second-level gap, two actual superpartners suffice and give smaller constants. Take a definite-parity normalized eigenstate $\Psi$ and one real charge $Q$, and put

$$
\Psi'=Q\Psi/\sqrt\varepsilon,\qquad
m=\|\chi\Psi\|^2,\quad m'=\|\chi\Psi'\|^2.
$$

The partner is normalized, has the same energy, and has opposite parity. Their cutoff vectors remain orthogonal, and their form cross term vanishes. Write
$e=\|\nabla\chi\,\Psi\|^2/2$ and $e'=\|\nabla\chi\,\Psi'\|^2/2$.
Expanding $Q(\chi\Psi)=\chi Q\Psi+[Q,\chi]\Psi$ and comparing with exact IMS cancels the identical $e$ terms and gives

$$
|m-m'|\le2\sqrt{m'e/\varepsilon}.
\tag{10}
$$

The same argument applies with the two partners exchanged. If $g_2=\lambda_2^D(R)-\varepsilon>0$, min–max forces $\min(m,m')\le\kappa_\chi/g_2$. Applying (10) with the smaller mass on its right gives

$$
\boxed{
\|\chi\Psi\|^2
\le\frac{\kappa_\chi}{g_2}
+\frac{2\kappa_\chi}{\sqrt{g_2\varepsilon}}.}
\tag{11}
$$

Parity decomposition proves the same bound for a general eigenstate. Thus a rank-uniform second Dirichlet gap above the mass window would give $O(N^{-2/3})$ escape without any ground-state quantile assumption. The 256th-level criterion is less demanding about the number of possible low local levels.

## Exact comparison with the zero state

The direct ground-state comparison identifies precisely what global orthogonality does under localization. Put

$$
a=\|\chi\Omega\|^2,\quad b=\|\chi\Psi\|^2,
\quad t=\langle\chi\Omega,\chi\Psi\rangle,
\quad e_0=q[\chi\Omega].
$$

The actual charge equation gives

$$
\varepsilon t
=\langle Q(\chi^2\Omega),Q\Psi\rangle,
\qquad
|t|^2\le\frac1{2\varepsilon}
\int|\nabla\chi^2|^2|\Omega|^2
\le\frac{4e_0}{\varepsilon}.
\tag{12}
$$

One also has $|t|^2\le4\kappa_\chi a/\varepsilon$ by retaining the factor $\chi^2$. At natural width this is $O(N^{-2/3})a$: the normalized local ground direction is almost orthogonal to the localized positive state, using the actual equation rather than a tail ansatz.

There is an exact two-dimensional matrix identity. Let $u_0=\Omega$, $u_1=\Psi$, let $G$ be their cutoff Gram matrix, and put

$$
C_{ij}=\frac12\int|\nabla\chi|^2u_i^*u_j,
\qquad P_1=\operatorname{diag}(0,1).
$$

The cutoff Ritz matrix is

$$
M_\chi=\frac\varepsilon2(P_1G+GP_1)+C,
\qquad
\operatorname{tr}(G^{-1}M_\chi)
=\varepsilon+\operatorname{tr}(G^{-1}C)
\tag{13}
$$

whenever $G$ is invertible. If the cutoff is chosen with $|\nabla\chi|^2/2\le k(1-\chi^2)$, then $C\le k(I-G)$. A cosine transition of width $w$ has this property with $k=\pi^2/(8w^2)$. Since $0\le G\le I$, the determinant obeys $\det G\ge a+b-1$. The trace variational principle and $H_{B_R}^D\ge0$ consequently give, when $\lambda_2^D(R)>\varepsilon$,

$$
b\le1-a+
\frac{k}{\lambda_2^D(R)-\varepsilon+k}.
\tag{14}
$$

For $a+b\le1$ this bound is immediate; otherwise it follows by inserting $\operatorname{tr}(G^{-1}C)\le k(2-a-b)/(a+b-1)$ in (13). Equations (12)–(14) are genuine BFSS cutoff comparisons. They do not infer a rank-uniform gap from the existence of $\Omega$.

The fixed-rank moments through every order below five in [ground-measure.md](ground-measure.md) have constants depending on the unknown exterior starting radius. They do not imply even a positive rank-uniform ground-state quantile inside $Cs_N$. The partner arguments (1) and (11) avoid needing this information, but still require the actual local spectral gap or count.

## Conditional radial trial mechanism

The actual zero mode also gives a concrete condition under which a proposed local gap would fail. This condition is not established by the available inner-radius bound.

Fix an integer $J$. Suppose there are $J$ disjoint radial support intervals inside $[0,Cs_N]$, with smaller plateau intervals carrying ground-state probabilities at least $p_j>0$, independently of rank. Assume real radial cutoffs $f_{j,N}$ can equal one on those plateaus, have the indicated disjoint supports, and satisfy $|f'_{j,N}|\le L_j/s_N$, where $L_j$ is independent of rank. These hypotheses specify a macroscopic radial spread of the actual $\Omega_N$, with room for the inner and outer transitions; they do not follow merely from a lower bound on its radius.

The exact real scalar identity gives

$$
\|f_{j,N}\Omega_N\|^2\ge p_j,
\qquad
q[f_{j,N}\Omega_N]
=\frac12\int|\nabla f_{j,N}|^2|\Omega_N|^2
\le\frac{L_j^2}{2s_N^2}.
$$

The support separation makes both their Gram and form cross terms zero. These are actual physical Dirichlet trial vectors, so

$$
\boxed{
\lambda_J^D(Cs_N)
\le\frac1{s_N^2}\max_{1\le j\le J}\frac{L_j^2}{2p_j}
=O(N^{-5/3}).}
\tag{14a}
$$

Intersecting their span with $\Omega_N^\perp$ gives the same upper bound for the constrained level $\nu_{J-1}^D$ when $J\ge2$. Thus two such packets would prevent the second-gap premise in (11); 256 such packets would prevent (2). A mere two-packet spread does not establish the latter conclusion.

Neither the existing lower-radius barrier nor finite fixed-rank moments supplies these packet masses. In particular, they do not rule out concentration of $\Omega_N$ in a shell whose width is $o(s_N)$. Equation (14a) is therefore a precise possible failure mechanism, not a counterexample to the desired gap and not a construction of a positive eigenvalue. It uses the valid variational scalar identity without treating the scalar ground-state line as an invariant subspace.

## Improved fermion bound and radial barrier

The fermion multiplier is a quadratic Clifford operator. With $16d$ real generators collected in $\theta$, write it, up to an irrelevant sign convention, as

$$
F(X)=-\frac i2\theta^t\mathsf A(X)\theta,
\qquad
\mathsf A(X)=\sum_I\operatorname{ad}(X_I)\otimes\Gamma^I.
$$

Here the adjoint matrices are real antisymmetric in the trace-orthonormal basis. Real skew normal form and $\theta_j^2=1/2$ give the exact full-fiber norm

$$
\|F(X)\|=\frac14\operatorname{Tr}|\mathsf A(X)|.
$$

The spatial gamma trace and the color Casimir identity give

$$
\operatorname{Tr}(\mathsf A^*\mathsf A)=32N|X|^2.
$$

Schatten Cauchy–Schwarz in dimension $16d$ therefore proves

$$
\boxed{
\|F(X)\|\le B_N|X|,
\qquad B_N=4\sqrt{2Nd}.}
\tag{15}
$$

This improves the earlier convenient constant $24\sqrt{Nd}$ without changing the rank power. The full physical Dirichlet operator consequently satisfies

$$
H_{B_R}^D\ge
\max\left\{0,\frac{(D-2)^2}{8R^2}-B_NR\right\}.
\tag{16}
$$

The positive term follows from the vector-valued Hardy inequality and $r\le R$; nonnegativity follows from restriction of the global physical form. At $R=cs_N$ its lower bound has leading size

$$
dN^{1/3}\left(\frac{81}{8c^2}-4\sqrt2c\right),
$$

which is positive precisely for $c<c_*$ in (3).

More strongly, substituting (15) into the already proved radial comparison in [radial-barrier.md](radial-barrier.md) gives, for every fixed $b>0$ and $c<c_*$,

$$
\boxed{
\left\|\mathbf1_{\{r\le cs_N\}}
\mathbf1_{[0,b/(2N)]}(h_N)\right\|^2
\le\exp\{-\kappa_cN^2+O_{b,c}(N^{1/3}+\log N)\},
\qquad \kappa_c>0.}
\tag{17}
$$

The comparison discriminant is now $d^2(81-32\sqrt2C^3)+O(d)$ at an outer radius $Cs_N$, explaining the improved constant. This conclusion still includes the zero state and low-energy continuum. The same zero-state cutoff argument in [exterior-radius.md](exterior-radius.md) also improves its necessary exterior starting-radius bound to $\liminf R_{N,\mathrm{ext}}/s_N\ge c_*$. No assertion of sharpness is made.

## What the direct heat bound supplies

The physical ball operator has compact resolvent. Its eigenvalue count below $E\ge0$ is bounded by the unrestricted scalar Dirichlet heat trace times the fermion dimension. Equation (15), min–max, and the free diagonal heat-kernel bound give, for every $t>0$,

$$
n_D(E;R)\le
2^{8d}\,\operatorname{vol}(B_R)(2\pi t)^{-D/2}
e^{t(E+B_NR)}.
$$

Optimizing at $t=D/[2(E+B_NR)]$ yields the actual coefficient-based estimate

$$
\boxed{
n_D(E;R)\le
\frac{2^{8d}R^D}{\Gamma(D/2+1)}
\left[\frac{e(E+B_NR)}D\right]^{D/2}.}
\tag{18}
$$

Let $\widetilde s_N=((D-2)^2/(8B_N))^{1/3}\sim c_*s_N$. At $R=c\widetilde s_N$ and $E=O(N^{-1})$, Stirling's formula makes the logarithm of this upper bound

$$
d\left[8\log2+\frac92\log\left(\frac{e^2c^3}{4}\right)\right]+o(d).
\tag{19}
$$

Already at $c=1$ its coefficient is $9-\log2=8.30685\ldots$. It is therefore far too large to prove $n_D(E;R)<256$ at or beyond the new turning radius. Restricting to gauge-invariant states makes this an admissible upper bound; it does not justify replacing that large value by a small count. Subtracting one global zero mode likewise does not supply such an improvement.

The failure here is concrete. The available pointwise Yukawa comparison becomes negative beyond a fixed turning constant; its trace estimate counts exponentially many possible local fermion and spatial modes. The scalar ground-weight form is not an invariant spectral subspace, as [ground-transform-coupling.md](ground-transform-coupling.md) proves for the actual BFSS operator. The local Dirichlet boundary also does not preserve the exact global supercharge multiplets, so the global index cannot be substituted for its ordinary low-energy count.

No controlled proper-block trial at total radius $O(N^{5/6})$ has been constructed here, so failure of (2) at that scale is not asserted. Conversely, none of the accepted uniqueness, moment, radial, or far-scalar results proves (2). The new usable target is the physical 256th local Dirichlet level, or the 255th level after the actual zero-state form constraint. Establishing its rank-uniform bound beyond (3), or exhibiting actual proper-block low modes that prevent it, would determine whether this route can cross the remaining core.

## Eleventh-batch continuation

The [entire-window transfer theorem](core-window-transfer.md) strengthens the consequence of the ordinary 256th-level premise. If $\lambda_{256}(R_1)\ge B/(2N)$ and $0<a<b<B$, then the global spectral projection onto $[a/(2N),b/(2N)]$ has norm inside $B_{R_0}$ bounded by $C_m(1+(R_1-R_0)/\sqrt N)^{-m}$ for every fixed $m$, once the radius gap exceeds its fixed multiple of $\sqrt N$. This includes continuous spectral vectors and requires no zero-state or inner-seed premise. It still does not prove the local count beyond the turning region.

The supporting [soft-flow theorem](core-soft-flow.md) quantifies how low levels can fall toward zero when a 256-level count fails, and the [whole-packet comparison](core-projection-count.md) rounds positive packets to multiples of 256 using only the outer lower gap. The resulting soft positive global vectors need not be atoms.
