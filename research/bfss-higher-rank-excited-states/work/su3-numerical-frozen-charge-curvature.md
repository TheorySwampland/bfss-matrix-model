# SU(3) numerical frozen charge curvature

Date: 2026-10-22. Batch: 076. This note evaluates the curvature constant in the actual true-normal frozen charge acting on the prescribed SU(3) binary Gaussian/fermion vacuum. It also gives numerical principal-symbol and geometric-divergence bounds for the unprojected lift defect. No linear-in-child-radius replacement of the curvature term is used.

The research [entry](../ENTRY.md) was read fully. The exact charge/vacuum identity is from [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), equations (9)–(15), with the Sylvester mechanism detailed in [normal fast Gaussian curvature](normal-fast-gaussian-curvature.md). The numerical matrix margins are the fixed [binary normal geometry](su3-explicit-binary-normal-geometry.md) and [connection/density estimate](su3-explicit-binary-connection-density.md). This is a new evaluation of their curvature and first-coefficient constants.

## Statement and coordinate

Use the actual binary base \(b=C+\operatorname{diag}(B,0)\), center radius \(r=|C|\), and true normal space

\[
K_i=-i(d_iI_2+B_i),\qquad
Lw=(K_iw)_i,\qquad S=L^*L,\qquad
\Pi=I-LS^{-1}L^*,\qquad N_b=\operatorname{Ran}\Pi.
\tag{1}
\]

The matrices act in the realification of the complex two-dimensional external color representation. The normal space has 32 real bosonic coordinates; the fast Clifford space has 64 real generators. Work on

\[
|B|\le r/4096,\qquad |Y|<1,
\qquad
\kappa(B)^2=\sum_{i<j}\|[B_i,B_j]_{\mathbb R}\|_{\rm HS}^2.
\tag{2}
\]

All finite-matrix bounds below also hold on the previously fixed larger cone \(|B|\le r/32\). Set

\[
W_c=S^{1/2},\qquad W_b=I_9\otimes W_c,
\qquad \Omega=(\Pi W_b\Pi)|_{N_b},
\qquad
\mathcal D=\sum_iK_i\otimes\Gamma^i,
\qquad F=|\mathcal D|.
\tag{3}
\]

Let \(\phi=g_\Omega\Omega_F\) be the normalized uncut Gaussian/fermion vacuum, with the same annihilation convention as the fixed-partition construction. Let
\(\chi_\kappa=c(b)^{-1}\zeta(Y)\phi\), where
\(\zeta=1-\theta(4|Y|-1)\) is the fixed cutoff, equal to one on \(|Y|\le1/2\), supported in \(|Y|<3/4\), and satisfying \(|\nabla\zeta|\le20\).
For every unit real charge spinor \(v\),

\[
\boxed{\quad
\|E_v\chi_\kappa\|
\le8\kappa(B)r^{-3/2}+3840e^{-3r/40},
\qquad r\ge112.
\quad}
\tag{4}
\]

For \(r\ge256\), the last term is at most \(r^{-1}\). In particular the actual domain \(r\ge1024\) from the full binary gap satisfies

\[
\|E_v\chi_\kappa\|
\le8\kappa(B)r^{-3/2}+r^{-1}.
\tag{5}
\]

The phase of \(\Omega_F\) does not enter this frozen-fiber estimate.

## Fermionic frequency mismatch

Put \(F_{ij}=[B_i,B_j]_{\mathbb R}\) and \(C_{ij}=[K_i,K_j]\). A traceless Hermitian \(2\times2\) matrix has operator norm equal to its Hilbert–Schmidt norm divided by \(\sqrt2\). Hence

\[
\|C_{ij}\|=\|F_{ij}\|_{\rm HS}/\sqrt2,
\qquad
\left\|\sum_{i<j}C_{ij}\otimes\Gamma^{ij}\right\|
\le3\sqrt2\,\kappa.
\tag{6}
\]

There are 36 spatial pairs in the Cauchy–Schwarz estimate in (6). The fixed gaps are

\[
W_c\ge\frac65r,
\qquad F\ge\frac98r,
\qquad \|L\|\le\frac54r,
\qquad \|S^{-1/2}\|\le\frac5{6r}.
\tag{7}
\]

For \(X=F-W_c\otimes I_{16}\), the exact Clifford square gives

\[
FX+X(W_c\otimes I_{16})
=-\sum_{i<j}C_{ij}\otimes\Gamma^{ij}.
\tag{8}
\]

The positive Sylvester inverse has norm at most
\((9r/8+6r/5)^{-1}=40/(93r)\).
Consequently

\[
\boxed{\quad
\|F-W_c\otimes I_{16}\|
\le\frac{40\sqrt2}{31}\frac\kappa r
<2\frac\kappa r.
\quad}
\tag{9}
\]

## Normal-space leakage

Define \(\kappa_i^2=\sum_{j\ne i}\|F_{ji}\|_{\rm HS}^2\), so \(\sum_i\kappa_i^2=2\kappa^2\). The scalar-center/child triangle inequality gives

\[
\left(\sum_j\|K_j\|^2\right)^{1/2}
\le|d|+|B|/\sqrt2\le5r/4.
\]

Using the exact commutator identity
\([S,K_i]=-\sum_j(K_jC_{ji}+C_{ji}K_j)\), one obtains

\[
\|[S,K_i]\|\le\frac5{2\sqrt2}r\kappa_i.
\tag{10}
\]

The Sylvester equation
\(W_c[W_c,K_i]+[W_c,K_i]W_c=[S,K_i]\)
therefore gives

\[
\|[W_c,K_i]\|\le\frac{25}{24\sqrt2}\kappa_i,
\qquad
\|\mathcal U\|\le\frac{25}{24}\kappa,
\qquad \mathcal U:=W_bL-LW_c.
\tag{11}
\]

Only the off-diagonal block from the true normal space is needed. Since \(L^*\Pi=0\), it has the exact formula

\[
(1-\Pi)W_b\Pi=LS^{-1}\mathcal U^*\Pi.
\]

Thus

\[
\boxed{\quad
\|(1-\Pi)W_b\Pi\|
\le\frac{125}{144}\frac\kappa r<\frac\kappa r.
\quad}
\tag{12}
\]

This avoids counting the two adjoint blocks of the full commutator twice.

## Charge on the Gaussian

For a unit real spinor \(v\), define
\(C_vY=\sum_iY_i\otimes\Gamma^iv\).
The real gamma relations make \(C_v\) an isometry. Also
\(C_vW_b=(W_c\otimes I_{16})C_v\).
Equations (9) and (12) consequently give

\[
\boxed{\quad
\|C_v\Omega-FC_v\|
\le\left(\frac{40\sqrt2}{31}+\frac{125}{144}\right)\frac\kappa r
<3\frac\kappa r.
\quad}
\tag{13}
\]

The frozen charge here is already in the actual true-normal coordinate, so no spectral-slice shear term is added. True normality and the fermionic annihilation equation give the exact identity

\[
E_v\phi
=\theta_f\cdot J_F(C_v\Omega-FC_v)Y\phi,
\qquad J_F=\mathcal DF^{-1}.
\tag{14}
\]

For a real vector \(a\), the CAR normalization gives
\(\|\theta_f\cdot a\|=|a|/\sqrt2\).
The cut Gaussian satisfies

\[
\langle|Y|^2\rangle_{\chi_\kappa}
\le\frac{256}{255}\frac12\operatorname{Tr}_{32}\Omega^{-1}
\le\frac{256}{255}\frac{40}{3r}<\frac{14}{r}.
\tag{15}
\]

Multiplying (14) by the normalized cutoff therefore costs at most
\(3\sqrt7\,\kappa r^{-3/2}<8\kappa r^{-3/2}\).
The only additional term is \([E_v,\zeta]\phi/c\). Its norm is at most

\[
\frac{20}{\sqrt2}\sqrt{\frac{256}{255}}\sqrt{\Pr_\phi(|Y|>1/2)}
\le15\cdot256e^{-3r/40}.
\tag{16}
\]

The fixed Gaussian tail bound used here is
\(\Pr_\phi(|Y|>1/2)\le2^{16}e^{-3r/20}\), and \(c^2\ge255/256\) at \(r\ge112\). This proves (4). The function \(r e^{-3r/40}\) decreases for \(r\ge256\), and \(3840\cdot256<e^{3\cdot256/40}\), proving (5).

## Unprojected lift symbol

There is a separate useful first-coefficient consequence. Let
\(\mathcal A_v=Q_{3,v}J_\kappa-J_\kappa S_v\)
be the unprojected lift defect, with the same exact scalar-normal coordinate and physical half-density identification. The slow base has 36 coordinates: 27 complete child coordinates and nine center coordinates. The extra principal symbol on those derivatives is the ambient covector map

\[
\mathsf R=\mathsf H^{-*}\mathcal A_0^*,\qquad
\mathsf F=(C_\ell^*\mathsf R,-V\mathsf R),
\qquad V=LS^{-1/2}.
\tag{17}
\]

The second component is written in the actual ambient off-block space, so variation of the orbit frame \(V\) is retained. This is precisely the part multiplying slow derivatives; normal-connection, Gauss-spin, density and section-derivative terms belong to the multiplier inventory.

The binary symmetric-pair decomposition makes \(\operatorname{ad}(Y)\) off diagonal between \(\mathfrak k\) and \(\mathfrak n\). Its full SU(3) Hilbert–Schmidt norm squared is \(6|Y|^2\), and its two adjoint off-diagonal blocks have equal norm. Summing spatial components gives the exact finite-matrix identity

\[
\|\mathcal A_0\|_{\rm HS}^2=3|Y|^2.
\tag{18}
\]

The inherited bounds
\(\|\mathsf H^{-1}\|\le16/(19r)\) and
\(\|C_\ell\|\le5\sqrt2|Y|/(6r)\)
therefore imply, for \(r\ge32\),

\[
\|\mathsf F\|_{\rm HS}\le\frac32\frac{|Y|}{r}.
\tag{19}
\]

If \(a_j=c(\mathsf F_j)\chi_\kappa\) are the unprojected slow derivative coefficients, the physical Clifford norm and (15) give

\[
\boxed{\quad
\left(\sum_{j=1}^{36}\|a_j\|_{\rm fast,op}^2\right)^{1/2}
\le\frac32\sqrt7\,r^{-3/2}<4r^{-3/2}\le5r^{-3/2}.
\quad}
\tag{20}
\]

No derivative of the fast vacuum projection is used in this unprojected coefficient.

## Geometric divergence

The established first-coordinate bounds are

\[
\|d_b\mathsf H\|\le2,\qquad
\|d_b\mathcal A_0\|\le6|Y|/r,\qquad
\|d_bC_\ell\|\le7|Y|/r^2.
\tag{21}
\]

They include the derivative of \(Y=T_bz\) at fixed scalar-normal coordinate. Also

\[
\|d_bV\|
\le\frac1r\left(\frac{5\sqrt2}{6}+\frac{125}{96}\right)
<\frac{5}{2r},
\qquad
\|d_b\mathsf R\|\le8|Y|/r^2.
\tag{22}
\]

The first inequality follows by differentiating \(V=LS^{-1/2}\), using
\(\|dL\|\le\sqrt2\), \(\|dS^{-1/2}\|\le25/(24r^2)\), and \(\|L\|\le5r/4\). The second follows by differentiating (17), using (21) and \(\|\mathcal A_0\|\le\sqrt2|Y|\).

The slow and off-block components of \(d_b\mathsf F\) are bounded by \(18|Y|^2/r^3\) and \(11|Y|/r^2\), respectively. Thus

\[
\|d_b\mathsf F\|_{\rm op}\le12|Y|/r^2,
\qquad
|\operatorname{div}^{\rm cov}_b\mathsf F|
\le432|Y|/r^2.
\tag{23}
\]

The covariant divergence is the one appropriate to the prescribed normal and Clifford trivialization. Formula (22) includes the ambient orbit-frame derivative; the remaining normal-coordinate dependence is already included in (21). No arbitrary-frame derivative constant is introduced.

Consequently the purely geometric part of the coefficient divergence satisfies

\[
\boxed{\quad
\|c(\operatorname{div}^{\rm cov}\mathsf F)\chi_\kappa\|
\le432\sqrt7\,r^{-5/2}<1200r^{-5/2}.
\quad}
\tag{24}
\]

For the prescribed positive-phase many-body section, the [explicit fast-vacuum derivative](su3-explicit-fast-vacuum-derivative.md) supplies the directional bound \(\||Y|d_b\chi_\kappa\|\le1000r^{-3/2}\). Summing the squares over the 36 slow directions gives

\[
\||Y|\nabla_b^{\rm cov}\chi_\kappa\|
\le6000r^{-3/2}.
\tag{25}
\]

Equation (19) and the product rule therefore give the complete unprojected coefficient estimate

\[
\boxed{\quad
\|\operatorname{div}^{\rm cov}_b a\|_{\rm fast,op}
\le13200r^{-5/2}.
\quad}
\tag{26}
\]

The section input (25) includes its fixed phase; it is not inferred here from a one-particle projector derivative. The frozen curvature constant (4), principal symbol (20), and geometric divergence (24) were obtained independently of that section estimate. Completing the full actual charge multiplier and the physical-to-retained graph estimate additionally uses the normal-connection, Gauss-spin and density terms; this note does not identify the frozen operator with the full SU(3) Hamiltonian.
