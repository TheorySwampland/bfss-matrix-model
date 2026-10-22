# Commuting cloud obstruction to a thin separated cover

Bounds on the normalized radius and quartic potential do not force a commuting configuration into a source-preserving cover by transversely thin, genuinely separated blocks. A nine-dimensional grid gives an exact obstruction: if every retained block has transverse radius \(a\) and distinct blocks are separated by \(R\), the retained fraction is at most of order \((a/R)^8\), even when the number of blocks and their longitudinal directions are unrestricted.

This applies to recursive spectral partitions with actual gaps, including any fixed collection of nine directional constructions. It does not identify rounded center separation with a true spectral gap. The examples below are pointwise commuting configurations, not claims about their probability in the BFSS Gibbs state. They show which geometric conclusion cannot follow from radius/potential envelopes alone.

## Matrix meaning of a thin block

For a commuting tuple, write
\[
X_i=\operatorname{diag}(c_1^i,\ldots,c_N^i),\qquad
c_a\in\mathbb R^9,\qquad
\sum_a c_a=0.
\]
Then
\[
w=\frac{W}{N^2}=\frac1{2N}\sum_a|c_a|^2,\qquad
v=\frac{V}{N^2}=0.
\tag{1}
\]

A joint spectral block \(B\) is a subset of the points. Choose a longitudinal unit vector \(u_B\) and its center \(\bar c_B\). A bound on the eight transverse internal matrices implies
\[
\max_{a\in B}|P_{u_B^\perp}(c_a-\bar c_B)|\le a.
\tag{2}
\]
Thus the point set lies in a tube of radius \(a\) around the line
\(\bar c_B+\mathbb R u_B\).
If the hypothesis instead gives eight separate bounds
\(\|A_{B,j}^{\perp}\|_{\rm op}\le a_\perp\),
use \(a=\sqrt8\,a_\perp\). If it bounds
\(\|\sum_{j\perp} (A_{B,j}^{\perp})^2\|_{\rm op}\le a_\perp^2\),
use \(a=a_\perp\).

The longitudinal extent is unrestricted. In particular, this formulation allows the actual longitudinal eigenvalue differences to be retained exactly while removing a longitudinal internal-amplitude error.

A recursive directional spectral partition with a genuine gap of at least \(R\) at every split has
\[
\operatorname{dist}(B,B'):=\inf_{x\in B,y\in B'}|x-y|\ge R
\quad(B\ne B').
\tag{3}
\]
Indeed, at the first split distinguishing two terminal blocks, their projections on the chosen unit direction differ by at least \(R\). This argument allows the direction to change at every split.

## Exact grid dilation lemma

Let \(\mathcal G\) be the midpoint \(h\)-grid in a nine-dimensional cube \(Q\) of side
\(D=mh\), so \(|\mathcal G|=m^9\).
Partition a retained subset into sets \(B_p\). Suppose

* \(\operatorname{dist}(B_p,B_q)\ge R>3h\) for \(p\ne q\);
* every \(B_p\) lies within distance \(a\) of a line \(\ell_p\), with arbitrary direction.

Then
\[
\boxed{
f:=\frac{|\bigcup_p B_p|}{m^9}
\le
\left(\frac{2a+3h}{2a+R}\right)^8
\left(1+\frac{R-3h}{D}\right)^9.}
\tag{4}
\]

To prove this, replace every retained grid point by its closed \(h\)-cube. The cells tile \(Q\), up to boundaries. For the union \(U_p\) of cells belonging to \(B_p\),
\[
|U_p|=h^9|B_p|,\qquad
U_p\subset\{\operatorname{dist}(x,\ell_p)\le b\},
\qquad b=a+\frac{3h}{2},
\]
because a nine-dimensional cell has radius \(3h/2\). Distinct \(U_p\) have distance at least \(R-3h\).

Choose \(0<\rho<(R-3h)/2\). Dilate \(U_p\) only in directions perpendicular to \(\ell_p\), by the factor
\[
\kappa=1+\frac{\rho}{b}.
\]
This affine map has determinant \(\kappa^8\), and moves each point by at most \(\rho\). Hence the dilated sets remain disjoint and all lie in the cube obtained by enlarging each face of \(Q\) outward by \(\rho\). Comparing volumes gives
\[
\kappa^8 h^9\sum_p|B_p|\le(D+2\rho)^9.
\]
Letting \(\rho\uparrow(R-3h)/2\) proves (4). Convexity of the blocks and a bound on their number are unnecessary.

For \(R\le D\), the simpler bound
\[
f\le2^9\left(\frac{2a+3h}{R}\right)^8
\tag{5}
\]
follows. Thus in the rank-first limit \(h\to0\), a condition
\[
R\to\infty,\qquad a^2/R\to0
\tag{6}
\]
forces \(a/R\to0\) and makes the retained fraction vanish.

If the retained set is a union of at most \(L\) different families, with separation required only within each family, apply (4) to each family and use the union bound. The right-hand side is multiplied by \(L\). Any fixed \(L\), in particular nine independent directional constructions, still has vanishing coverage in (6).

## Radius and current-source weight

Take \(Q=[-D/2,D/2]^9\). The grid has mean zero and
\[
\frac1{m^9}\sum_{c\in\mathcal G}|c|^2
=\frac34(D^2-h^2),\qquad
\max_{c\in\mathcal G}|c|^2=\frac94(D-h)^2.
\tag{7}
\]
For every retained subset \(S\),
\[
\boxed{
\frac{\sum_{c\in S}|c|^2}{\sum_{c\in\mathcal G}|c|^2}
\le3\frac{D-h}{D+h}\,\frac{|S|}{m^9}
\le3f.}
\tag{8}
\]
The same bound holds for each fixed coordinate source:
\[
\frac{\sum_{c\in S}(c^i)^2}{\sum_{c\in\mathcal G}(c^i)^2}
\le3f.
\tag{9}
\]

These are precisely bounds on the squared coefficients of the linear Majorana source, whose CAR square is the radius observable. They are not a bound on the current expectation at one classical configuration. If the retained coordinates are replaced by block centroids, Jensen's inequality only decreases the retained squared source:
\[
\sum_p|B_p|\,|\bar c_{B_p}|^2
\le\sum_{c\in S}|c|^2.
\tag{10}
\]
A final global traceless projection also cannot increase that norm.

Thus a cover satisfying (6) retains a vanishing fraction of the original radius source in this grid example. A small fraction of retained blocks or a small discarded-rank estimate cannot by itself repair the missing source.

## Mass-scale example within the known envelopes

Let \(s\downarrow0\) and choose
\[
D=s^{-\delta/2},\qquad
R=s^{-\alpha},\qquad
a=s^{-\gamma},\qquad
0<2\gamma<\alpha<\frac{\delta}{2},\qquad 0<\delta<1.
\tag{11}
\]
At each fixed \(s>0\), take the rank limit through \(N=m^9\), so \(h=D/m\to0\). The matrices are exactly diagonal and traceless. Their pointwise observables satisfy
\[
w\longrightarrow\frac38s^{-\delta},\qquad
w^2\longrightarrow\frac9{64}s^{-2\delta},\qquad
v=0,\qquad
sw\longrightarrow\frac38s^{1-\delta}.
\tag{12}
\]

These sizes fit within the established actual-state envelopes
\(\langle w\rangle\lesssim\log(e/s)/s\) and
\(\langle w^2\rangle\lesssim\log(e/s)/s^3\)
from [radius moment control](radius-packing-control.md#actual-radius-second-moment). Zero quartic potential fits the corresponding potential envelope as well. This is only a comparison of permitted scales; it does not manufacture an actual Gibbs measure from the point configurations.

At the same time,
\[
a^2/R=s^{\alpha-2\gamma}\to0,\qquad
R/D=s^{\delta/2-\alpha}\to0.
\]
Equation (4) therefore gives
\[
\boxed{
\limsup_{N\to\infty} f
=O\!\left(s^{8(\alpha-\gamma)}\right)\longrightarrow0.}
\tag{13}
\]
The retained radius source obeys the same vanishing rate by (8). Thus the desired transverse smallness and actual spectral separation cannot cover this dense commuting exterior cloud, even after a fixed number of recursive directional constructions.

## Bounded-radius cloud with rare rank

A second example separates rank fraction from radius-source weight while keeping all moments of the normalized radius bounded. Let \(D\) be a positive integer. Take two midpoint grids of side \(D\), each with \(m^9\) points and mesh \(h=D/m\), centered at \(+De_1\) and \(-De_1\). Add zero points until the total rank is
\[
N=2m^9D^2.
\tag{14}
\]
The nonzero cloud rank fraction is \(D^{-2}\), and symmetry makes every matrix traceless. The tuple still commutes exactly.

The mean squared radius within the two clouds is
\[
\frac{7D^2-3h^2}{4},
\]
so the normalized full radius is
\[
\boxed{
w=\frac78-\frac{3h^2}{8D^2},\qquad v=0.}
\tag{15}
\]
Every cloud point has \(|c|\ge D/2\). All radius source is carried by these rare, distant colors; the zero core carries none.

For the midpoint grid, the maximum squared radius in either cloud is
\[
\frac{17D^2-22Dh+9h^2}{4}.
\]
Its ratio to the cloud mean is at most \(17/7\), since \(0<h\le D\). Apply (4) to the intersection of each retained block with either cloud. Intersections still satisfy the tube and separation hypotheses. Hence the fraction of the total radius source retained by thin separated blocks is at most
\[
\boxed{
\frac{17}{7}
\left(\frac{2a+3h}{2a+R}\right)^8
\left(1+\frac{R-3h}{D}\right)^9.}
\tag{16}
\]
The same factor \(L\) applies for a union of \(L\) independently separated families.

For example, take \(D=R^2\) along an integer sequence, take rank first so \(h/R\to0\), and require \(a^2/R\to0\). Then (16) tends to zero although \(w\to7/8\). Discarding the entire nonzero cloud loses only the rank fraction \(D^{-2}\to0\), but loses all the radius source. This does not contradict uniform integrability of the scalar \(w\): here \(w\) itself is bounded. It is a failure of source control from a small *color-rank* fraction.

## Center separation and scope

Rounded centers separated by \(R\) need not satisfy (3). Neither gaps between rounded values nor distances from a retained point to a deleted buffer automatically imply pairwise separation of all terminal block spectra. The lemma is to be used only when the actual terminal point sets satisfy (3), as they do for recursive genuine spectral gaps.

Even without any gap assumption, a fixed number \(K\) of thin tubes cannot cover a fixed positive fraction of the full grid when \(a/D\to0\). Thickening cells as above, the intersection of one radius-\(b\) tube with \(Q\) has volume at most
\(3D\,\omega_8b^8\), where \(\omega_8\) is the unit eight-ball volume. Its projection onto the tube axis has length at most the cube diameter \(3D\). Thus
\[
f\le3K\omega_8\left(\frac{a+3h/2}{D}\right)^8.
\tag{17}
\]
This weaker bound applies to a fixed number of macroblocks even when only their centers are separated. It does not address a number of overlapping blocks growing without restriction.

The obstruction concerns joint spectral blocks of a commuting tuple, including the proposed recursive grid construction. It does not exclude a different approximation using non-invariant subspaces, averaged Hilbert–Schmidt control in place of operator-norm transverse control, or additional actual Gibbs information that suppresses these clouds. Such additional input is necessary before the local macroblock vacuum comparison becomes a global current estimate.
