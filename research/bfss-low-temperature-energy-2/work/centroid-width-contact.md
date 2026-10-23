# Centroid width contact

Actual block means do not eliminate every planar horizontal contact. A stable branch of the penalized centroid envelope already has a positive planar contact when each retained block has a nonzero transverse width. The residual is orthogonal and block-traceless, so this effect is distinct from lattice rounding of the retained means.

This note records one explicit example and its Gaussian persistence. It does not infer a lower bound for an actual Gibbs expectation. The [entry](../ENTRY.md) was read in full; the source is the one in [penalized centroid source](penalized-centroid-source.md).

## Strict centroid branch

Take \(N=4n\) and four equal color groups. At the proximal input \(Z\), use the four commuting joint values

\[
z_1=(d/2,w),\quad z_2=(d/2,-w),\quad
z_3=(-d/2,w),\quad z_4=(-d/2,-w),
\qquad d^2=16\kappa,\quad w^2=\kappa.
\tag{1}
\]

All remaining spatial coordinates are zero. The intended partition joins the first two groups and joins the last two groups. Its two blocks each have rank \(N/2\), and its centroid tuple is

\[
C_1=\operatorname{diag}
(dI_n/2,dI_n/2,-dI_n/2,-dI_n/2),
\qquad C_I=0\quad(I\ne1).
\tag{2}
\]

For this commuting input, maximizing the projection score over unitary block decompositions reduces to classical partitions of the joint values. For fixed ranks, the score is a convex function of the doubly stochastic overlap matrix: each block contribution is the squared norm of its weighted sum divided by its fixed rank. A permutation maximizes that convex function. Allowing all ranks then gives the usual centroid partition problem. Repeated identical points need not be split: with fixed centers they may be assigned to one minimizing center, after which recomputing centroids cannot increase squared error. Unnecessary coincident centers only increase the penalty.

The exact best scores, divided by \(N\), for one through four nonempty centers are

\[
\begin{array}{c|cccc}
k&1&2&3&4\\ \hline
N^{-1}\bigl(\tfrac12|\Pi Z|^2-\kappa N(k-1)\bigr)
&0&\kappa&\kappa/4&-\kappa/2.
\end{array}
\tag{3}
\]

For two centers, the other partitions have strictly smaller scores. The horizontal split gives \(-\kappa/2\); a one-corner versus three-corner split gives \(-\kappa/6\); diagonal pairing gives \(-\kappa\). For three centers, the best choice splits one vertical block and keeps the other intact. Four centers reproduce the entire input, and more centers cannot improve that projection energy while paying a larger penalty.

The two vertical centroids in (2) are therefore the unique active output, up to relabeling. The strict score gap and the positive fixed-rank orbit Hessian make this a smooth branch. The latter can also be read directly from the two-block center formula: every cross-block denominator is \((z_i-z_j)\cdot(c_i-c_j)=d^2>0\).

Fix \(\lambda>0\), and now form the actual Moreau input

\[
X=Z+\lambda C,
\qquad B_{\kappa,\lambda}(X)=(1+\lambda)C.
\tag{4}
\]

The output is exactly the two-block conditional expectation of \(X\). Its residual has entries \(\pm w\) only in the second spatial coordinate, with zero trace inside each block. In particular,

\[
X\cdot(X-B)=|X-B|^2=N\kappa,
\qquad \frac{|X-B|^2}{2N}=\frac\kappa2.
\tag{5}
\]

## Horizontal contact

Put \(D=(1+\lambda)d\). A cross-block root joining opposite transverse signs has input and centroid differences

\[
x_{ij}=(D,\pm2w),\qquad b_{ij}=(D,0),
\qquad \mu=D^2+4w^2.
\tag{6}
\]

On either real-root tuple space, the branch Hessian is
\(b_{ij}b_{ij}^{\mathsf T}/(x_{ij}\cdot b_{ij})=e_1e_1^{\mathsf T}\).
Its hard horizontal trace is \(4w^2/\mu\). There are \(4n^2=N^2/4\) such real-root directions. The same-sign cross roots have zero hard horizontal trace, and the retained center subspace contributes only \(9\) dimensions. Consequently

\[
\boxed{
\frac{\operatorname{Tr}[P_{\rm hor}(X)DB(X)]}{N^2}
=\frac1{16(1+\lambda)^2+4}+\frac9{N^2}.
}
\tag{7}
\]

This is a stable actual-centroid branch. No label rounding or decision-surface current was used to produce the first term.

## Gaussian persistence

Let \(\overline B\) be the Gaussian smoothing with covariance \(a_0I/(2N)\), let \(\overline H=D\overline B\), and put \(\mathsf L=(1+\lambda)/\lambda\). Exact equivariance and convexity give

\[
\overline H A_X=A_{\overline B},
\qquad 0\le\overline H\le\mathsf L I,
\qquad
\|A_{\overline B-B(X)}\|_{\rm HS}
\le3\mathsf L N\sqrt{a_0}.
\tag{8}
\]

The last bound is the global Lipschitz estimate, so individual Gaussian samples need not stay inside the smooth branch.

Let \(P_\times\) project onto the opposite-sign cross roots in (6). Their common input inertia is \(\mu\), and

\[
\|P_{\rm hor}(X)A_{B(X)}P_\times\|_{\rm HS}^2
=\frac{N^2D^2w^2}{\mu}.
\tag{9}
\]

As in the positive-form argument for the quantized example, \(Q_a(X)\ge P_{\rm hor}(X)\) and (8) imply, for every \(a>0\),

\[
\boxed{
\frac{\operatorname{Tr}[Q_a(X)\overline H(X)]}{N^2}
\ge\frac1{\mathsf L\mu}
\left(\frac{Dw}{\sqrt\mu}-3\mathsf L\sqrt{a_0}\right)_+^2.
}
\tag{10}
\]

Thus when \(a_0/\kappa\to0\), uniformly over \(N=4n\) and the gauge cutoff,

\[
\liminf\frac{\operatorname{Tr}(Q_a\overline H)}{N^2}
\ge
\frac{16(1+\lambda)^2}
{\mathsf L[16(1+\lambda)^2+4]^2}>0.
\tag{11}
\]

The exact nonzero limit of the unsmoothed branch is already displayed in (7); the lower bound (11) suffices for Gaussian persistence.

## Full-source interpretation

The block-traceless source in (5) has normalized squared amplitude \(\kappa/2\), despite the planar scalar contact. A statewise source decomposition that bounds such an entire orthogonal component by \(O(\kappa)\) can use the full arithmetic–Duhamel Ward comparison; it must not try to bound only the component's scalar contact or discard its angular boundary term.

The penalty removes lattice rounding of the retained means and suppresses noise-created centers at coincidence. It does not make every individual root direction equal to its block-center difference when the blocks have width. The useful next reduction is therefore to remove width-scale components as complete Ward sources and estimate the remaining macroscopic relative motion, retaining every induced boundary current. This note supplies no actual Gibbs probability estimate for the example and no global source decomposition of that kind.
