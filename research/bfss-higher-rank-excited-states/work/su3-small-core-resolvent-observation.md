# SU(3) small core resolvent observation

Date: 2026-10-23. Batch: 081. Every normalized physical eigenstate of the actual SU(3) Hamiltonian with energy in \([1/2,1]\) has mass at least \(2^{-2^{36146}}\) inside the fixed ball of radius three. An explicit radial Carleman estimate proves this from the accepted large-radius capture. The result retains every fermion component and ordinary type. It does not make the capture practical: the much smaller spatial radius comes with a much weaker numerical margin.

A smooth compact position observation then gives a compact finite-height resolvent norm test. This test requires neither a local Dirichlet spectral basis nor a complete radiation map. It avoids the bandwidth cost of converting weak position capture to a local spectral projection. A strict upper bound for its norm has not been obtained. The original higher-rank point-spectrum assertion remains unresolved.

The research [entry](../ENTRY.md) was read in full. The [actual physical capture](su3-numerical-physical-capture.md), [local spectral observation](su3-local-physical-spectral-observation.md) and [filtered radiation deficit](su3-filtered-radiation-deficit.md) are used at their stated scope. Their unchanged constants, cover and channel constructions are not repeated.

## Accepted input

Write \(H=H_3^{\rm phys}\), \(d=72\), \(r=|X|\), and use the complete ambient Clifford fiber before restricting to gauge singlets. The actual operator is

\[
H=-\tfrac12\Delta+V_4+V_F,
\qquad
0\le V_4(X)\le r^4,
\qquad
\|V_F(X)\|\le28r.
\tag{1}
\]

The quartic bound is also recorded in [quantitative pole conormal](quantitative-pole-conormal.md). The accepted numerical capture gives

\[
H\psi=E\psi,\quad \|\psi\|=1,\quad \tfrac12\le E\le1
\quad\Longrightarrow\quad
\|\mathbf1_{B_R}\psi\|^2\ge\kappa,
\qquad R=2^{6019},\quad\kappa=2^{-18034}.
\tag{2}
\]

Local elliptic regularity makes every such eigenvector smooth. All cutoffs below are radial in the original ambient coordinates. No gauge quotient, angular projection, child cutoff or selected fast vacuum occurs in the proof.

## Explicit radial estimate

For every compactly supported vector-valued \(v\in H^2(\mathbb R^{72})\) supported away from zero, and every positive half-integer \(\tau\ge36\),

\[
\boxed{
\|r^{-\tau}\Delta v\|_2
\ge\frac{\tau+1}{2}\|r^{-\tau-2}v\|_2.
}
\tag{3}
\]

Here and below “half-integer” means an integer plus \(1/2\). To prove (3), write \(t=\log r\), expand in spherical harmonics of degree \(l\), and put

\[
a=\tau+2-d/2=\tau-34,
\qquad v(e^t,\omega)=e^{at}w(t,\omega).
\]

Both weighted norms become unweighted norms in \(dt\,d\omega\). On the \(l\)-th harmonic the transformed Laplacian is

\[
\partial_t^2+2(\tau+1)\partial_t+c_l,
\qquad
c_l=(\tau+1)^2-(l+35)^2.
\tag{4}
\]

Its Fourier multiplier has squared modulus

\[
(c_l-\xi^2)^2+4(\tau+1)^2\xi^2
=c_l^2+\xi^4+
2\bigl((\tau+1)^2+(l+35)^2\bigr)\xi^2
\ge c_l^2.
\]

Since \(l+35\) is an integer and \(\tau+1\) a half-integer,

\[
|c_l|
\ge\tfrac12(\tau+1+l+35)
\ge\tfrac12(\tau+1).
\]

Plancherel and summation over the harmonics prove (3). Summation over the Clifford components introduces no fiber-dimension factor. The estimate is an ambient vector-valued identity, so it also holds for the physical vectors used here.

The eigenequation is

\[
\Delta\psi=A_E(X)\psi,
\qquad A_E=2(V_4+V_F-E).
\tag{5}
\]

On \(B_{4R}\), (1) gives \(\|A_E\|\le2^{10}R^4\). Hence, on the support \(r\le3R\),

\[
\|r^{-\tau}A_Ev\|
\le2^{14}R^6\|r^{-\tau-2}v\|.
\tag{6}
\]

For \(\tau+1\ge2^{16}R^6\), this term consumes at most half the right-hand coefficient of (3). The resulting estimate is

\[
\frac{\tau+1}{4}\|r^{-\tau-2}v\|
\le\|r^{-\tau}(\Delta-A_E)v\|.
\tag{7}
\]

This deliberately elementary absorption uses the complete potential norm. It is weaker than a specially adapted Hermitian-weight estimate could be. No optimized continuation exponent is claimed.

## Propagation into a fixed ball

Let \(p(s)=6s^5-15s^4+10s^3\) on \([0,1]\), extended by zero to the left and one to the right. It is \(C^2\), with \(|p'|\le2\) and \(|p''|\le6\). Set

\[
\chi_{\rm in}(r)=p(r-1),
\qquad
\chi_{\rm out}(r)=1-p(r/R-2),
\qquad
v=\chi_{\rm in}\chi_{\rm out}\psi.
\tag{8}
\]

The inner derivatives are supported in \(1\le r\le2\); the outer derivatives in \(2R\le r\le3R\). The supports are disjoint. Their actual ambient bounds are

\[
|\nabla\chi_{\rm in}|\le2,
\quad |\Delta\chi_{\rm in}|\le148,
\qquad
|\nabla\chi_{\rm out}|\le2/R,
\quad |\Delta\chi_{\rm out}|\le77/R^2.
\tag{9}
\]

Write \(m=\|\psi\|_{L^2(B_3)}\). The localized eigenvalue identity and (1) give, for any real compact cutoff \(\theta\),

\[
\|\nabla(\theta\psi)\|^2
\le2E\|\theta\psi\|^2
+56\int r|\theta\psi|^2
+\||\nabla\theta|\psi\|^2.
\tag{10}
\]

Choose \(\theta=1\) on \(B_2\), zero off \(B_3\), and \(|\nabla\theta|\le2\). Then

\[
\|\nabla\psi\|_{L^2(B_2)}^2
\le174m^2<2^8m^2.
\tag{11}
\]

The corresponding cutoff equal to one on \(B_{3R}\), zero off \(B_{4R}\), and with gradient at most \(2/R\), gives

\[
\|\nabla\psi\|_{L^2(B_{3R})}^2
\le2+224R+4/R^2\le230R<2^8R.
\tag{12}
\]

Equations (9)--(12) bound the actual cutoff commutators, including the derivative term:

\[
\|[\Delta,\chi_{\rm in}]\psi\|\le2^8m,
\qquad
\|[\Delta,\chi_{\rm out}]\psi\|\le2^8R^{-1/2}.
\tag{13}
\]

Consequently (7) applied to (8) yields

\[
\frac{\tau+1}{4}\|r^{-\tau-2}v\|
\le2^8m+2^8(2R)^{-\tau}R^{-1/2}.
\tag{14}
\]

Suppose first that \(m<\sqrt\kappa/2\). By (2), the mass in \(B_R\setminus B_3\) is at least \(\sqrt\kappa/2\), and both cutoffs equal one there. Thus the left side of (14) is at least

\[
\frac{\tau+1}{8}R^{-\tau-2}\sqrt\kappa.
\tag{15}
\]

Take the explicit half-integer

\[
\tau=2^{36132}+\tfrac12.
\tag{16}
\]

It satisfies the absorption requirement in (7). It also satisfies

\[
2^{12}2^{-\tau}R^{3/2}
\le(\tau+1)\sqrt\kappa,
\tag{17}
\]

so the last term of (14) consumes at most half of (15). Therefore

\[
m^2\ge2^{-24}\kappa R^{-2\tau-4}.
\tag{18}
\]

If instead \(m\ge\sqrt\kappa/2\), (18) holds immediately. The argument covers both cases without assuming an a priori local lower bound. The exponent in (18) is

\[
24+18034+6019(2\tau+4)
=6019\,2^{36133}+48153<2^{36146}.
\]

We have therefore proved the fully numerical statement

\[
\boxed{
H\psi=E\psi,\quad \|\psi\|=1,\quad E\in[1/2,1]
\quad\Longrightarrow\quad
\|\mathbf1_{B_3}\psi\|^2\ge\kappa_c,
\qquad B=2^{36146},\quad\kappa_c=2^{-B}.
}
\tag{19}
\]

The estimate concerns the full original physical eigenfunction. The use of spherical harmonics in proving (3) is an orthogonal expansion of an identity, not an angular truncation of the observation.

## Compact position resolvent test

Choose once and for all a smooth radial function \(0\le\chi\le1\), equal to one on \(B_3\) and supported in \(B_4\). For \(\eta>0\) and \(E\in I=[1/2,1]\), define the actual full-resolvent observation

\[
\begin{aligned}
\mathcal K_\eta(E)
&=\chi\frac{\eta^2}{(H-E)^2+\eta^2}\chi\\
&=\eta\,\operatorname{Im}\bigl[\chi(H-E-i\eta)^{-1}\chi\bigr]
\ge0.
\end{aligned}
\tag{20}
\]

This is a bounded positive operator on the complete physical Hilbert space. It is compact. Indeed, with \(f_{E,\eta}(\lambda)=\eta^2/((\lambda-E)^2+\eta^2)\),

\[
\|f_{E,\eta}(H)\|\le1,
\qquad
\|Hf_{E,\eta}(H)\|\le E+\eta/2.
\tag{21}
\]

Local elliptic regularity on \(B_5\), followed by multiplication by \(\chi\), maps its output boundedly to \(H^2\) on a fixed bounded set. The coefficients of the actual matrix potential are bounded there. Rellich compactness gives compactness of (20), and restriction to the closed physical subspace preserves it. There is no local Dirichlet boundary condition in (20).

If \(H\psi=E\psi\) with \(E\in I\), functional calculus gives

\[
\mathcal K_\eta(E)
\succeq\chi|\psi\rangle\langle\psi|\chi,
\qquad
\|\mathcal K_\eta(E)\|\ge\|\chi\psi\|^2\ge\kappa_c.
\tag{22}
\]

Hence the strict sufficient test is

\[
\boxed{
\sup_{E\in I}\|\mathcal K_\eta(E)\|<\kappa_c
\quad\Longrightarrow\quad
\sigma_p(H)\cap I=\varnothing.
}
\tag{23}
\]

Only one positive height \(\eta\) is needed. No Hilbert--Schmidt norm, observation-rank factor, radiation projection or scattering completeness appears. The zero mode is retained in the resolvent; at positive \(E\) its contribution tends to zero with \(\eta\), and it cannot invalidate a strict upper-bound certificate. The related [large-core return observation](su3-finite-height-return-observation.md) retains the stronger original capture margin and derives its actual continuum-resolution cost.

The compact operator in (20) is generally of infinite rank. Compactness is sufficient for an operator-norm certificate; it does not supply its value or an efficient numerical representation. In particular a proof of (23) still has to cover every input direction in the physical space. Testing finitely many arbitrary vectors is not such a proof.

## Completeness of the finite-height criterion

There is an exact qualitative converse to (23): if the closed target band has no point spectrum, then its left side tends to zero as \(\eta\downarrow0\). This does not require absence of singular continuous spectrum.

For a fixed \(E\), introduce the compact operator \(B_0=(H+i)^{-1}\chi\). Its compactness follows from the same local elliptic argument, applied to the adjoint \(\chi(H-i)^{-1}\). Then

\[
\mathcal K_\eta(E)
=B_0^*g_{E,\eta}(H)B_0,
\qquad
g_{E,\eta}(\lambda)
=(1+\lambda^2)\frac{\eta^2}{(\lambda-E)^2+\eta^2}.
\tag{24}
\]

For \(E\in I\) and \(0<\eta\le1\), these scalar functions have one common finite upper bound. For fixed \(E\) they converge pointwise to \((1+E^2)\mathbf1_{\{E\}}\). Dominated spectral convergence is strong; compactness of \(B_0\) upgrades the sandwich to norm convergence:

\[
\mathcal K_\eta(E)\longrightarrow\chi\mathbf1_{\{E\}}(H)\chi
\quad\text{in operator norm.}
\tag{25}
\]

For each fixed \(\eta>0\), \(E\mapsto\|\mathcal K_\eta(E)\|\) is continuous. These norms decrease monotonically as \(\eta\downarrow0\), by the pointwise monotonicity of the positive Lorentz kernel. If there is no atom at any \(E\in I\), their limit is the continuous zero function. Compactness of \(I\) then makes the convergence uniform: otherwise a decreasing sequence of closed superlevel sets would have a nonempty intersection, contradicting (25). Thus

\[
\sigma_p(H)\cap I=\varnothing
\quad\Longrightarrow\quad
\lim_{\eta\downarrow0}\sup_{E\in I}\|\mathcal K_\eta(E)\|=0.
\tag{26}
\]

Together, (19), (23) and (26) show that a strict finite-height norm certificate exists if and only if this band is point-free. They do not provide a usable height or a computable norm margin for the actual BFSS operator. The nonquantitative convergence in (26) cannot be inserted as a numerical tail estimate.

## Optional local spectral conversion

The small-core capture can also be converted into an actual finite local observation, but doing so reveals a cost avoided by (20). Let \(H_{B_4}^{\rm phys}\) be the actual physical Dirichlet Hamiltonian and set

\[
\Lambda=(1+2B)^2,
\qquad
P_c=e_{B_4}\mathbf1_{[0,\Lambda]}(H_{B_4}^{\rm phys})r_{B_4}.
\tag{27}
\]

Use the Gaussian wave-frequency filter from the accepted local observation, now at \(t=1/(2B)\). Its value at the eigenvalue is one, its uniform norm is at most two, its local/global error across the unit buffer is at most \(4e^{-B}\), and its tail above \(\Lambda\) is at most \(2e^{-2B}\). These bounds do not require \(tE\ge8\): that condition was used there only for the sharper norm \(9/8\). Since

\[
2e^{-2B}+4e^{-B}\le\sqrt{\kappa_c}/4,
\]

the same decomposition gives

\[
\boxed{
\|P_c\psi\|^2\ge\frac9{64}\kappa_c>\frac18\kappa_c.
}
\tag{28}
\]

The projection is finite rank and has fixed position support. Its spectral ceiling satisfies \(\Lambda<2^{72296}\). A simple actual physical min--max construction already proves

\[
\operatorname{rank}P_c\ge B/2=2^{36145}.
\tag{29}
\]

For this lower bound choose one unit gauge-invariant fermion vector \(v_0\). Such a vector exists directly in the Clifford realization: pair the sixteen spinor components into eight complex adjoint fermion families and take their Fock vacuum. The gauge group acts on each adjoint family with determinant one, so its induced connected action fixes this vacuum. This is only a trial-vector construction; the observation itself retains the whole fiber.

On the shell \(1<r<2\), use the radial trial functions

\[
u_j(X)=|\mathbb S^{71}|^{-1/2}r^{-71/2}
\sqrt2\sin(j\pi(r-1))v_0,
\qquad 1\le j\le L,
\tag{30}
\]

extended by zero. They are orthonormal physical Dirichlet form vectors in \(B_4\). On their entire span, radial integration and (1) give

\[
q_H[u]\le
\left(\frac{\pi^2L^2}{2}+\frac{71\cdot69}{8}+72\right)\|u\|^2
<\bigl(5L^2+685\bigr)\|u\|^2.
\tag{31}
\]

Taking \(L=B/2\) puts this below \(\Lambda\), proving (29). This lower bound needs no asymptotic Weyl law or assumed channel reduction.

More generally, within this Gaussian wave-filter recipe, requiring both a spectral-tail estimate and a boundary estimate at a common tolerance \(\epsilon\) imposes

\[
t(\sqrt\Lambda-\sqrt M)^2\ge b,
\qquad
L^2/(2t)\ge b,
\qquad b=\log(4/\epsilon),
\]

and therefore

\[
\boxed{L(\sqrt\Lambda-\sqrt M)\ge\sqrt2\,b.}
\tag{32}
\]

This is a requirement of the displayed sufficient error bounds, not an impossibility theorem for all local observations. At \(\epsilon\) proportional to \(\sqrt{\kappa_c}\), the certified space-bandwidth product grows like \(\log(1/\kappa_c)=B\log2\). Small spatial support alone does not make (27) cheap. In contrast, (20) does not perform this local spectral conversion at all.

## Consequence for the research route

The new result closes an explicit point-state small-core capture question at fixed energy band, without assuming a radiation estimate or reducing the physical fiber. It supplies a direct compact-operator exclusion target that can, in principle, be bounded using a full local resolvent kernel. It does not improve the present numerical margin: an absolute-error computation using the new capture would need to resolve a quantity below \(2^{-B}\), and naive subtraction of order-one quantities would require order \(B\) bits. An analytic norm argument need not use such subtraction, so this is a precision warning for that implementation, not a lower bound on every possible proof.

The stronger large-core margin should therefore remain the first choice unless a genuinely stronger local kernel estimate is obtained on the fixed small core. Spatial compression, basis-free formulation, and control of the actual complete resolvent are separate issues. Neither the finite rank of (27), the compactness of (20), nor the qualitative converse (26) computes the required strict margin.

Finally, exclusion of \([1/2,1]\), even if later certified, would not decide unbounded positive point spectrum at fixed rank. A negative resolution of the original assertion needs an upper bound for the entire positive point spectrum at some rank \(N\ge3\); an affirmative resolution needs unbounded exact eigenvalues at every such rank. No conclusion across an unbounded energy range or across rank is obtained here.
