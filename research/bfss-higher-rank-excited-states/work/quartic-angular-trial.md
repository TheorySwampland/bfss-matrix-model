# Quartic angular trial

Date: 2026-10-20. Batch: 066. Status: two new exact bosonic moments and actual finite residual matrices after adding the first potential leakage channel. New numerical searches and nearby rational trial vectors are retained separately. No independent continuum constant or successful parent certificate is supplied.

The unit [ENTRY](../ENTRY.md) was read fully. This continues the actual SU(3) construction in [Gaussian residual moment](gaussian-residual-moment.md), with its physical highest fermion vector \(s=s_3\), ordinary type \((8,8,8,0)\), Hamiltonian \(H=T+V+B\), and exact full-image residual convention. No old numerical calculation or independent review was repeated.

## New scalar moment

For the normalized Gaussian with coordinate variance \((2\omega)^{-1}\), the new moments are

$$
\boxed{
\langle V^3\rangle=\frac{14137740}{\omega^6},
\qquad
\langle V^4\rangle=\frac{8478047655}{2\omega^8}.}
\tag{1}
$$

They supplement
\(\langle V\rangle=216\omega^{-2}\) and
\(\langle V^2\rangle=52326\omega^{-4}\).
All four are expectations of the actual quartic potential, with no bosonic truncation in the residual.

Here is a finite exact derivation that avoids expanding a polynomial in 72 coordinates. Add an independent scalar Gaussian center to each of the nine traceless Hermitian \(3\times3\) matrices. It drops out of every commutator, so the normalized potential moments are unchanged. In the resulting full Hermitian Gaussian,

$$
\mathbb E(X_I)_{ab}(X_J)_{cd}
=\frac{\delta_{IJ}\delta_{ad}\delta_{bc}}{2\omega},
\qquad
V=\frac12\sum_{I,J}
\left[\operatorname{tr}(X_I^2X_J^2)
-\operatorname{tr}(X_IX_JX_IX_J)\right].
\tag{2}
$$

For \(V^m\), choose the first or second cyclic word at each vertex. Denote that choice by \(\epsilon\in\{0,1\}^m\). A Wick pairing \(\pi\) acts on \(4m\) slots. Each matrix-index loop contributes \(3\), and each independent spatial-index component contributes \(9\). If \(\gamma_\epsilon\) is the product of the chosen vertex cycles and \(c(\pi)\) counts the spatial components, then

$$
\langle V^m\rangle_{\omega=1}
=2^{-3m}\sum_{\pi}\sum_\epsilon
(-1)^{|\epsilon|}
3^{\#\operatorname{cycles}(\gamma_\epsilon\pi)}
9^{c(\pi)}.
\tag{3}
$$

One may fix the spatial pattern \(I,I,J,J\) at every vertex and conjugate its color cycle by the transposition of slots one and two when \(\epsilon_v=1\). This is a change of variables in the complete pairing sum; it reduces repeated spatial bookkeeping.

The [integer pairing program](quartic_wick_moment.cpp) evaluated

| \(m\) | Wick pairing count | Signed sum before \(2^{-3m}\) | Exact moment |
| --- | ---: | ---: | ---: |
| \(3\) | \(10395\) | \(7238522880\) | \(14137740\) |
| \(4\) | \(2027025\) | \(17363041597440\) | \(8478047655/2\) |

The accumulation uses 128-bit integers. These are finite algebraic contractions, not sampling estimates. The fourth-moment computation enumerates \(15!!\) pairings and uses one CPU process; it performs no configuration-space grid calculation.

## Actual added channel

Put \(r=|X|\), and define the fermion-valued polynomial

$$
Z(X)=\left(V(X)-\frac6{37}r^4\right)s.
\tag{4}
$$

The potential satisfies \(\Delta V=48r^2\), while
\(\Delta r^4=296r^2\) in 72 dimensions. Hence

$$
\Delta Z=0.
\tag{5}
$$

It is a genuine degree-four harmonic polynomial, gauge invariant, and a highest vector of the same exact ordinary type as \(s\). It is precisely the angular potential leakage from the first radial channel in the preceding note. The three initial angular polynomials are now

$$
P_0=s,\qquad P_1=Bs,\qquad P_2=Z.
\tag{6}
$$

For each channel of harmonic degree \(l=0,1,4\), respectively, add the first \(L\) radial polynomials

$$
L_n^{35+l}(\omega r^2),\qquad 0\le n<L.
\tag{7}
$$

They multiply the corresponding polynomial from (6), evaluated at \(\sqrt\omega X\), times \(e^{-\omega r^2/2}\), with the unitary dilation factor \(\omega^{18}\). This choice makes the trial Gram matrix diagonal and independent of \(\omega\). Every vector is an actual gauge-singlet Schwartz vector, and no approximate symmetry projector is used.

## Complete finite matrix

At unit width, write a polynomial term as \(r^{2a}V^bB^k s\). Only \(b\le1,k=0\), or \(b=0,k=1\), occur in the initial basis. Define

$$
\mathcal M(a,b,k)
=\left\langle r^{2a}V^b B^k\right\rangle_{\omega=1},
\qquad s_0=36.
\tag{8}
$$

The complete list needed for the three-channel full Hamiltonian image is

$$
\begin{aligned}
\mathcal M(a,b,0)&=(36+2b)_a\,v_b,\qquad 0\le b\le4,\\
\mathcal M(a,b,2)&=8\mathcal M(a+1,b,0),\\
\mathcal M(a,0,4)&=254880(38)_a,\\
\mathcal M(a,b,k)&=0\quad\text{if }k\text{ is odd},
\end{aligned}
\tag{9}
$$

where

$$
(v_0,v_1,v_2,v_3,v_4)
=\left(1,216,52326,14137740,\frac{8478047655}{2}\right).
\tag{10}
$$

The first and third lines of (9) are radial Gaussian insertion. The second follows from spatial and color invariance of the \(r^{2a}V^b\)-weighted coordinate covariance, together with
\(\langle s,B(X)^2s\rangle=12\sum_{I\le6,a}(x_I^a)^2\).
Thus all mixed moments required here reduce exactly to (1), (10), and the accepted fourth Yukawa moment.

The kinetic image is computed before taking any inner product:

$$
T\!\left(Pe^{-r^2/2}\right)
=\left[(36+\deg P)P-\frac{r^2P}{2}
-\frac{\Delta P}{2}\right]e^{-r^2/2}.
\tag{11}
$$

For the monomials present here,

$$
\begin{aligned}
\Delta(r^{2a}V^bB^k s)
={}&2a(72+2a-2+8b+2k)r^{2a-2}V^bB^k s\\
&+48b\,r^{2a+2}s ,
\qquad b,k\in\{0,1\},\quad bk=0.
\end{aligned}
\tag{12}
$$

Multiplication gives the \(V\) and \(B\) images exactly. The [new matrix program](angular_leakage_trial.py) contracts all those full images using (9). Let \(G,R,T,V,B\) denote the resulting unit-width Gram, radius-square, and form matrices, and let \(TT,VV,BB,TV,TB,VB\) denote the image-pair matrices, with the mixed names including both orders. Then

$$
\begin{aligned}
\mathsf H_\omega&=\omega T+\omega^{-2}V+\omega^{-1/2}B,\\
\mathsf J_\omega&=\omega^2TT+\omega^{-4}VV
+\omega^{-1}(BB+TV)+\omega^{1/2}TB+\omega^{-5/2}VB,\\
\mathsf Y_\omega&=G+\omega^{-1}R.
\end{aligned}
\tag{13}
$$

Here \((\mathsf J_\omega)_{ij}=\langle Hv_i,Hv_j\rangle\). It retains the parts outside the trial space, including the quadratic Yukawa image and the odd potential image. The true residual is
\(\mathsf J_\omega-2e\mathsf H_\omega+e^2G\); it is never replaced by the square of a compressed Hamiltonian.

All matrices before diagonal Gram normalization are rational. The JSON records retain every entry, so the construction is independently reproducible without the numerical optimizer.

## Evaluated trial

For a unit trial \(u\), the optimal energy center is \(\langle H\rangle_u\). The numerical search minimized the residual-moment product by the exact scalar identity

$$
\eta m=\frac2{3\sqrt3}\inf_{\delta>0}
\frac{(\eta^2+\delta m)^{3/2}}{\delta}.
\tag{14}
$$

Thus each search point in \((\omega,e,\delta)\) requires only the lowest generalized eigenvalue of the actual finite penalty matrix. The search ranges were
\(0.8\le\omega\le9\), \(20\le e\le180\), and \(0.02\le\delta\le5000\).
The displayed minima are exploratory numerical results on those ranges; no global-optimum theorem is asserted.

| Angular channel | Radial level per channel | Trial dimension | Center \(e\) | Product \(\eta m\) |
| --- | ---: | ---: | ---: | ---: |
| \(s,Bs,Z\) | \(1\) | \(3\) | \(73.28236685\) | \(102.76048627\) |
| \(s,Bs\) | \(3\) | \(6\) | \(94.11388523\) | \(81.24385011\) |
| \(s,Bs,Z\) | \(3\) | \(9\) | \(93.73755030\) | \(81.01664164\) |

The second row is a new full-residual calculation on the enlarged radial basis, not a rerun of the earlier form-energy search. The previous common-width two-vector result was approximately \(103.3624\). The comparison isolates the small gain from this first potential angular channel; most of the observed improvement here comes from the radial enlargement.

The three new records are [three channels, one level](angular-leakage-trial-3-1.json), [two channels, three levels](angular-leakage-trial-2-3.json), and [three channels, three levels](angular-leakage-trial-3-3.json). Each stores a nearby rational trial separately from the numerical minimizing vector. A rational square width makes its dilation and every Hamiltonian coefficient rational. Its center, variance, moment, and product squared are then evaluated by exact rational arithmetic from the full matrices.

For the nine-dimensional trial, the rational width is

$$
\omega=\frac{6241}{1681}=\left(\frac{79}{41}\right)^2,
\tag{15}
$$

and the stored rational coefficient vector gives

$$
e\simeq93.70847788,\qquad
\eta m\simeq81.01670004.
\tag{16}
$$

The decimals in (16) only display the exact rational data retained in the record. No rounding-dependent matrix truncation is used in that candidate.

This trial would need an independently certified interval background constant \(C_I<1/81.01670004\) to pass the parent criterion. None has been obtained. The observed small angular improvement instead motivates adding the larger quadratic Yukawa leakage; that independent continuation is recorded in [Yukawa angular trial](yukawa-angular-trial.md).
