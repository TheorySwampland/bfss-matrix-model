# Charged creation comparison

Constant-coefficient fermionic creation polynomials of bounded degree do not generate the entire adjoint multiplicity space from singlets in the actual BFSS Clifford module. Linear Majoranas already fail at \(SU(11)\). More generally, a generating family must reach degree at least \((2/\log16-o(1))\log n\) as the color rank \(n\) grows, although the adjoint is a fixed low-charge representation.

This is a limitation of a proposed neutralization frame, not a failure of charged trace domination. At zero effective coupling, the desired trace comparison already follows from the nonnegative free Fock character. Increasing polynomial degree may still give a useful frame, but its smallest singular value and the energy cost after polar normalization remain unproved.

The [entry](../ENTRY.md) was reread in full. The earlier [adjoint CAR comparison](../../bfss-low-temperature-energy/work/adjoint-car-comparison.md) proves a stronger, different obstruction on the coordinate-dependent BFSS Hilbert space: every constant fermion-only contraction family has a pointwise kernel because of an orbital representation absent from the finite fermion module. The result below concerns the finite fermion module itself, where unrestricted Clifford operators do span every linear map and that older obstruction does not apply.

## Fermion module and charge multiplicity

Put \(G=SU(n)\), \(d=n^2-1\), and

\[
\mathcal F_n=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_n\mathbb C)
=\bigoplus_\lambda V_\lambda\otimes A_\lambda,
\qquad
m_\lambda=\dim A_\lambda.
\tag{1}
\]

The sixteen real Majorana species generate the full Clifford algebra. Let \(m_0=\dim\mathcal F_n^G\), and write \(m_{\rm ad}\) for the adjoint multiplicity.

For \(U\in U(n)\), the free Fock character is

\[
\chi_{\mathcal F}(U)
=\det(1+\operatorname{Ad}U)^8\ge0.
\tag{2}
\]

It is unchanged by multiplying \(U\) by a scalar phase, so normalized \(SU(n)\) and \(U(n)\) integrals of this character and the expressions below agree. Character projection gives the probability representation

\[
\boxed{
\frac{m_{\rm ad}}{m_0}
=\mathbb E_{\mu_n}\!\left[|\operatorname{Tr}U|^2-1\right],
\qquad
d\mu_n(U)=\frac{\chi_{\mathcal F}(U)}{m_0}\,dU.
}
\tag{3}
\]

Indeed, \(\chi_{\rm ad}(U)=|\operatorname{Tr}U|^2-1\). If the eigenangles are \(\theta_1,\ldots,\theta_n\), then

\[
\chi_{\mathcal F}(U)
=2^{8(n-1)}
\prod_{i<j}\bigl[2+2\cos(\theta_i-\theta_j)\bigr]^8.
\tag{4}
\]

The following estimates use this exact positive character measure; they do not concern a phase-quenched interacting BFSS path integral.

## A quadratic multiplicity lower bound

Set \(Q(U)=|\operatorname{Tr}U|^2\). On \(Q\le\eta n^2\), arithmetic–geometric mean in (4) gives

\[
\chi_{\mathcal F}(U)
\le
2^{8(n-1)}
\left[
2+2\frac{\eta n^2-n}{n(n-1)}
\right]^{4n(n-1)}
\le
\exp\left\{4n^2\log[2(1+\eta)]+O(n)\right\}.
\tag{5}
\]

Here \(\sum_{i<j}\cos(\theta_i-\theta_j)=(Q-n)/2\). The first bracket is nonnegative whenever the indicated event is nonempty.

A lower bound on the normalization comes from a small eigenangle arc. In the Cayley coordinates \(\theta_i=2\arctan x_i\), normalized Haar measure has eigenvalue density

\[
\frac{2^{n^2}}{n!(2\pi)^n}
\prod_i(1+x_i^2)^{-n}
\prod_{i<j}(x_i-x_j)^2\,dx.
\tag{6}
\]

For \(0<a<1\), restricting \(|x_i|\le a\) gives

\[
\Pr_{\rm Haar}(|x_i|\le a\ \forall i)
\ge
\left(\frac{a}{1+a^2}\right)^{n^2}
\frac{2^n}{\pi^n(2n-1)!!}.
\tag{7}
\]

To obtain (7), use the Gram-determinant identity
\(\int_{[-1,1]^n}\Delta(x)^2dx=n!\prod_{k=0}^{n-1}h_k\), where the squared norm of the monic Legendre polynomial is

\[
h_k=\frac{2^{2k+1}}{(2k+1)\binom{2k}{k}^2}
\ge\frac{2\,4^{-k}}{2k+1}.
\tag{8}
\]

Every eigenangle difference on the restricted set has absolute value at most \(4\arctan a\). Equation (4) therefore gives

\[
m_0\ge
2^{8(n^2-1)}
\left(\frac{1-a^2}{1+a^2}\right)^{8n(n-1)}
\left(\frac{a}{1+a^2}\right)^{n^2}
\frac{2^n}{\pi^n(2n-1)!!}.
\tag{9}
\]

Choose \(a=1/6\). The leading logarithm of this lower bound is

\[
\log m_0\ge L n^2-O(n\log n),
\quad
L=8\log2+\log\frac6{37}+8\log\frac{35}{37}
=3.28146019\ldots.
\tag{10}
\]

For \(\eta=1/10\), the leading exponent in (5) is
\(4\log(11/5)=3.15382944\ldots<L\).
Consequently there are \(c>0\) and \(n_0<\infty\) such that

\[
\mu_n(Q\le n^2/10)\le e^{-cn^2},
\qquad n\ge n_0.
\tag{11}
\]

Equations (3) and (11) prove

\[
\boxed{
\frac{m_{\rm ad}}{m_0}
\ge\frac{n^2}{10}(1-e^{-cn^2})-1.
}
\tag{12}
\]

The elementary upper bound \(\chi_{\rm ad}(U)\le d\) gives
\(m_{\rm ad}/m_0\le d\).
Thus the ratio has quadratic order in rank. No large-\(n\) saddle-point hypothesis or existence of a character-measure limit was used.

### Exact finite-rank witness

A slightly sharper arc estimate proves linear failure already at \(n=11\). Let \(\delta=\arcsin(1/3)\), and restrict every eigenangle to \([-\delta,\delta]\). Writing \(\theta_i=2\delta x_i-\delta\), \(0\le x_i\le1\), gives

\[
|e^{i\theta_i}-e^{i\theta_j}|
=2|\sin[\delta(x_i-x_j)]|
\ge\frac23|x_i-x_j|.
\]

The Weyl integral and the Gram determinant on \([0,1]\) imply

\[
\Pr_{\rm Haar}(|\theta_i|\le\delta\ \forall i)
\ge
\left(\frac23\right)^{n(n-1)}
\left(\frac7{66}\right)^n\det H_n,
\quad
(H_n)_{ij}=\frac1{i+j+1},
\quad 0\le i,j<n.
\tag{13}
\]

Here \(\delta/\pi>7/66\) follows from \(\delta>1/3\) and \(\pi<22/7\). On this arc, every factor in the product (4) is at least \(32/9\). At \(n=11\), the bad event \(Q\le(3/20)n^2\) has the corresponding factor average at most \(213/100\). Hence

\[
\mu_{11}\!\left(Q\le\frac3{20}\,11^2\right)
\le B:=
\frac{(1917/3200)^{440}}
{(2/3)^{110}(7/66)^{11}\det H_{11}}
<\frac1{1900}<\frac1{1000}.
\tag{14}
\]

The strict rational inequality is reproducibly checked below. It yields

\[
\boxed{
\frac{m_{\rm ad}}{m_0}
>\frac{363}{20}\frac{999}{1000}-1
=\frac{342637}{20000}
=17.13185>16
\qquad(n=11).
}
\tag{15}
\]

## Degree required for a fermionic frame

Let \(\mathcal A_{\le q}\subset\operatorname{End}(\mathcal F_n)\) contain all constant-coefficient Clifford polynomials of degree at most \(q\). As a gauge representation,

\[
\mathcal A_{\le q}
\simeq\bigoplus_{k=0}^q
\Lambda^k(\mathbb C^{16}\otimes\mathfrak{sl}_n\mathbb C).
\tag{16}
\]

This includes annihilation operators as well as creation operators, so a failure for (16) applies also to a creation-only family. Put

\[
t_{{\rm ad},\le q}
=\dim\operatorname{Hom}_G(V_{\rm ad},\mathcal A_{\le q}).
\]

The image of the multiplication map
\(\mathcal A_{\le q}\otimes\mathcal F_n^G\to\mathcal F_n\)
has adjoint multiplicity at most
\(t_{{\rm ad},\le q}m_0\).
For \(q=1\), \(t_{{\rm ad},\le1}=16\), so (15) proves that all sixteen Majorana species acting on all singlets still fail to generate the adjoint sector at \(SU(11)\).

There is a rank-independent count for every degree:

\[
\boxed{
t_{{\rm ad},\le q}
\le\sum_{k=1}^q16^k p(k-1),
}
\tag{17}
\]

where \(p(j)\) is the ordinary partition number. The proof uses trace contractions with one distinguished output slot and \(k\) input slots. Adjoint invariants are spanned by products of matrix traces indexed by permutations; tracelessness removes permutations with singleton cycles. This standard adjoint–derangement connection is also developed in [Benkart–Doty, revised version](https://arxiv.org/html/math/0108106v3).

For clarity, the extra orbit count needed in (17) is as follows. The input group \(S_k\) acts by conjugating those permutations while fixing the output slot. An orbit is specified by the length \(\ell+1\ge2\) of the cycle containing the output, and by the cycle partition of the remaining \(k-\ell\) slots into parts at least two. The number of orbits is

\[
\sum_{\ell=1}^k p_{\ge2}(k-\ell)=p(k-1),
\tag{18}
\]

since \(p_{\ge2}(j)=p(j)-p(j-1)\). After tensoring the flavor space \((\mathbb C^{16})^{\otimes k}\) and selecting its combined alternating component, each permutation orbit contributes at most \(16^k\): by Frobenius reciprocity this component is a subspace of the flavor tensor space restricted to the orbit stabilizer. Matrix trace identities at smaller ranks can only reduce the dimension. This proves (17) uniformly in \(n\).

The elementary generating-function bound

\[
p(j)\le
\exp\!\left[\left(1+\frac{\pi^2}{6}\right)\sqrt j\right]
\quad(j\ge1)
\tag{19}
\]

is sufficient here. To see it, evaluate the partition generating product at \(z=e^{-1/\sqrt j}\) and use \(\log\prod_{\ell\ge1}(1-z^\ell)^{-1}=\sum_{r\ge1}[r(e^{r/\sqrt j}-1)]^{-1}\le(\pi^2/6)\sqrt j\). Thus

\[
\log t_{{\rm ad},\le q}
\le q\log16+O(\sqrt q+\log q).
\tag{20}
\]

Surjectivity requires
\(t_{{\rm ad},\le q}\ge m_{\rm ad}/m_0\).
Combining (12) and (20) proves the necessary growth

\[
\boxed{
q\ge
\left(\frac2{\log16}-o(1)\right)\log n.
}
\tag{21}
\]

In particular, no degree bound depending only on the fixed adjoint charge can hold uniformly in rank.

### Kernel of the reverse frame

Let \(P_0\) be the fermionic singlet projector and choose a complete orthonormal Clifford-monomial basis through degree \(q\). Its frame operator is

\[
Q_q=\sum_{\deg O_\nu\le q}O_\nu P_0O_\nu^\dagger.
\tag{22}
\]

The gauge action preserves the Clifford grading and its inner product, so \(Q_q\) is gauge invariant. Its range is precisely
\(\mathcal A_{\le q}\mathcal F_n^G\).
Consequently its adjoint-sector kernel has multiplicity at least

\[
m_{\rm ad}-t_{{\rm ad},\le q}m_0.
\tag{23}
\]

At every fixed \(q\), the fraction of adjoint multiplicity in this kernel is at least
\(1-O_q(n^{-2})\).
Every reverse contraction \(P_0O_\nu^\dagger\) annihilates these states. Hence no positive lower frame bound \(Q_q\ge\kappa P_{\rm ad}\), \(\kappa>0\), can hold.

This is a kernel for all operators through the stated degree, not an energy-invariant subspace of the effective operator \(C\). No low-energy concentration in it is claimed.

## Useful thermal comparison in the opposite direction

The existing CAR construction does give a stronger lower trace comparison than its original sixteen-copy min–max bound. Write

\[
S_\alpha\phi
=\sqrt{\frac2d}\sum_a e_a\otimes\psi_\alpha^a\phi,
\qquad \alpha=1,\ldots,16.
\tag{24}
\]

Every \(S_\alpha\) separately is an isometry from the singlet Hilbert space to the adjoint multiplicity space. Their average compression for the actual BFSS Hamiltonian is

\[
\frac1{16}\sum_\alpha S_\alpha^*h_{\rm ad}S_\alpha
=H_0-\frac{F}{4d}.
\tag{25}
\]

Let \(K_\alpha=S_\alpha^*h_{\rm ad}S_\alpha\). Isometric compression and eigenvalue min–max give \(z_{\rm ad}\ge\operatorname{Tr}_{\mathcal H_0}e^{-\beta K_\alpha}\) for every \(\alpha\). Averaging these inequalities and applying trace convexity proves the stronger exact comparison

\[
\boxed{
z_{\rm ad}(\beta;H)
\ge
\operatorname{Tr}_{\mathcal H_0}
\exp\!\left[-\beta\left(H_0-\frac{F}{4d}\right)\right].
}
\tag{25a}
\]

The right side is the singlet trace with Yukawa coefficient \(1-1/(4d)\). Alternatively, push the original singlet Gibbs density through the choice of \(S_\alpha\) with smallest target energy. Isometric embedding preserves its entropy exactly. Gibbs variation gives the useful expectation form

\[
\boxed{
\log z_{\rm ad}(\beta)
\ge\log z_0(\beta)+\frac{\beta}{4d}\langle F\rangle_0.
}
\tag{26}
\]

The required Yukawa moment is finite at each fixed rank and positive mass. No amplitude cutoff is needed. On a bounded-amplitude domain with \(\|F\|\le72dM\), this gives
\(z_{\rm ad}\ge e^{-18\beta M}z_0\),
removing the former factor \(1/16\). Its direction remains a lower bound for the charged trace.

For the actual effective fermion operator \(C=\sum_{I,a}B_{I,a}^2\), its scalar Clifford component is \(36nd\) and its remaining component has degree four. Therefore

\[
\frac1{16}\sum_\alpha S_\alpha^*C_{\rm ad}S_\alpha
=\left(1-\frac1{2d}\right)C_0+18n.
\tag{27}
\]

The same compression and trace-convexity argument for \(\mathcal Z_\lambda(a)=\operatorname{Tr}_{A_\lambda}e^{aC}\) gives

\[
\boxed{
\mathcal Z_{\rm ad}(a)
\ge e^{18an}
\mathcal Z_0\!\left(a\left[1-\frac1{2d}\right]\right).
}
\tag{27a}
\]

In particular,

\[
\log\mathcal Z_{\rm ad}(a)
\ge\log\mathcal Z_0(a)
+a\left(18n-\frac{\langle C\rangle_{0,a}}{2d}\right)
\ge\log\mathcal Z_0(a)-102an.
\tag{28}
\]

The last step uses the actual operator bound \(C\le240nd\) from [the effective charge bound](effective-charge-edge.md). At the original virtual-correction coefficient \(a=\beta/(2Nm^2)\), \(n\le N\), this allowance is at most \(51\beta/m^2\). It does not supply the needed upper comparison.

Sending \(a\to\infty\) in (27a) also bounds the gap between the largest effective eigenvalues:

\[
\max\operatorname{spec}C_0
-\max\operatorname{spec}C_{\rm ad}
\le
\frac{\max\operatorname{spec}C_0}{2d}-18n
\le102n.
\tag{28a}
\]

Thus the effective adjoint edge lies within a rank-linear allowance of the singlet edge, although the entire multiplicity trace still needs a separate upper comparison.

## What a growing-degree frame would have to prove

For the finite effective operator, suppose contractions
\(T_j:A_\lambda\to A_0\), \(1\le j\le r\),
have been constructed from a chosen family of fermion polynomials. Set

\[
T=(T_1,\ldots,T_r),\qquad
M=T^*T,\qquad
W=TM^{-1/2}.
\tag{29}
\]

If \(M\ge\kappa I\) for some \(\kappa>0\), then \(W\) is an isometry into \(A_0\otimes\mathbb C^r\). A lower Gram bound alone does not control its effective energy. Define

\[
D=T^*(C_0\otimes1)T-\frac12\{M,C_\lambda\}.
\tag{30}
\]

Direct multiplication gives the exact polar-normalization defect

\[
\boxed{
W^*(C_0\otimes1)W-C_\lambda
=M^{-1/2}DM^{-1/2}
+\frac12\left[M^{1/2},[C_\lambda,M^{-1/2}]\right].
}
\tag{31}
\]

The last term must be retained. If \(M\) commutes with \(C_\lambda\) and \(D\ge-\delta M\), then
\(W^*(C_0\otimes1)W\ge C_\lambda-\delta\).
Eigenvalue min–max yields

\[
\mathcal Z_\lambda(a)\le r e^{a\delta}\mathcal Z_0(a),
\qquad
\log\frac{\mathcal Z_\lambda(a)}{d_\lambda\mathcal Z_0(a)}
\le\log\frac r{d_\lambda}+a\delta.
\tag{32}
\]

Without commutation, a lower bound on the complete right side of (31) is needed. For the actual Hamiltonian, the corresponding sufficient comparison is
\(W^*(H_0\otimes1)W\le H_\lambda+\Delta\)
on the appropriate form domain, giving
\(z_\lambda\le r e^{\beta\Delta}z_0\).
Coordinate dependence also contributes kinetic derivatives through this normalization.

The degree obstruction (21) does not by itself rule out an acceptable entropy cost. The number of necessary adjoint multiplicity channels is only of order \(d\), consistent with the factor \(d_\lambda\) already present in the desired charge comparison. A growing-degree construction could potentially combine many polynomial operations into a much smaller carrier space. What remains missing is a quantitative frame and control of its full normalized energy defect, rather than an upper count of possible monomials or an averaged creation cost.

## Exact arithmetic record

The strict finite-rank inequality in (14) is checked using rational arithmetic:

~~~python
from fractions import Fraction as Q
from math import factorial

n = 11
det_h = Q(1)
for k in range(n):
    det_h *= Q(factorial(k)**4,
               factorial(2*k) * factorial(2*k+1))
bad_bound = (
    Q(1917, 3200)**440
    / (Q(2, 3)**110 * Q(7, 66)**11 * det_h)
)
assert bad_bound < Q(1, 1900)
assert Q(363, 20) * Q(999, 1000) - 1 > 16
~~~

The first upper bound is approximately \(0.00049751448\). The inequalities themselves use exact integers and fractions.

## Scope

The new obstruction holds in the exact sixteen-Majorana adjoint Clifford module at every coupling because it is algebraic. It concerns completeness of constant-coefficient polynomial frames, not the spectral weight assigned by a particular Gibbs state. At zero coupling the nonnegative character (2) already proves \(m_{\rm ad}\le d\,m_0\), fully consistent with the large multiplicity ratio and the frame kernel.

The available CAR energy estimate therefore has the easy trace direction. The reverse direction needs polynomial degree growing with rank even for the adjoint, followed by an injectivity estimate and the polar energy control in (31). The full nine-direction BFSS charged trace and the corresponding fast occupation bound remain unproved.
