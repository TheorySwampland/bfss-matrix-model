# Penalized centroid source

A penalty per retained center gives a convex source envelope with actual block means on its smooth branches. Its normalized Moreau field has an exact positive signed source-error budget, including active mixtures. The construction also has an operator-norm plateau at the coincident tuple, whose Gaussian contact is exponentially small when the penalty exceeds the Gaussian matrix scale.

The [entry](../ENTRY.md) was read in full. This construction removes lattice rounding of the retained block means, which caused the mismatch in [quantized plateau contact obstruction](quantized-plateau-contact-obstruction.md). It does not yet control the complete current at arbitrary transitions or prove an actual Gibbs contact bound.

## Projection envelope

Let \(\mathcal P=(P_1,\ldots,P_k)\) be an orthogonal decomposition of \(\mathbb C^N\), with positive ranks \(n_p\). Its tuple conditional expectation is

\[
(\Pi_{\mathcal P}X)_I
=\sum_{p=1}^k\frac{\operatorname{Tr}(P_pX_I)}{n_p}P_p.
\tag{1}
\]

On the traceless tuple space, this is an orthogonal projection of rank \(9(k-1)\). Its image consists of commuting tuples scalar on the chosen blocks. For \(\kappa>0\), define

\[
p_{\mathcal P}=\kappa N(k-1),
\qquad
\Phi_\kappa(Z)
=\sup_{\mathcal P}
\left\{\frac12|\Pi_{\mathcal P}Z|^2-p_{\mathcal P}\right\}.
\tag{2}
\]

All block numbers \(1\le k\le N\) and all ranks are included. At each fixed rank there are finitely many rank patterns and compact unitary families, so the supremum is attained. The one-block projection is zero, giving

\[
0\le\Phi_\kappa(Z)\le\frac12|Z|^2.
\tag{3}
\]

The scalar is finite, convex, even, gauge invariant, and spatially invariant. It is not homogeneous. Each active partition contributes the gradient

\[
C=\Pi_{\mathcal P}Z,
\qquad Z\cdot C=|C|^2,
\qquad \frac12|C|^2-p_{\mathcal P}=\Phi_\kappa(Z).
\tag{4}
\]

Thus \(\partial\Phi_\kappa(Z)\) is the convex hull of active actual centroids.

Fix \(\lambda>0\), and define

\[
\begin{aligned}
Z&=\operatorname{prox}_{\lambda\Phi_\kappa}(X),
&q&=\nabla(\Phi_\kappa)_\lambda(X),\\
X&=Z+\lambda q,
&B&=(1+\lambda)q=\nabla\Psi_{\kappa,\lambda}(X),\\
\Psi_{\kappa,\lambda}&=(1+\lambda)(\Phi_\kappa)_\lambda,
&0\le DB&\le\mathsf L I,\qquad
\mathsf L=\frac{1+\lambda}{\lambda}.
\end{aligned}
\tag{5}
\]

The derivative bound holds almost everywhere. The field is odd and equivariant, with \(B(0)=0\) and linear growth. It is a global convex gradient, so its exact gauge normality is retained.

## Signed source budget

Represent \(q=\mathbb E_{\rm act}C\) using active centroids at \(Z\), and put

\[
\overline p=\mathbb E_{\rm act}p_{\mathcal P},\qquad
\nu=\mathbb E_{\rm act}|C-q|^2,
\qquad r=X-B=Z-q.
\tag{6}
\]

Equation (4) gives

\[
Z\cdot q=|q|^2+\nu
=2\Phi_\kappa(Z)+2\overline p.
\tag{7}
\]

In particular \(|B|^2\le X\cdot B\), hence \(|B|\le|X|\). Direct expansion, without using homogeneity, proves

\[
\boxed{
X\cdot(X-B)=|r|^2+(1+\lambda)\nu\ge0,
\qquad
X\cdot B=2\Psi_{\kappa,\lambda}(X)+2(1+\lambda)\overline p.
}
\tag{8}
\]

For any comparison partition \(\mathcal P_0\), retain its single quadratic branch in (2) when taking the Moreau infimum. The envelope of an orthogonal-projection quadratic is explicit, and gives

\[
\Psi_{\kappa,\lambda}(X)
\ge\frac12|\Pi_{\mathcal P_0}X|^2
-(1+\lambda)p_{\mathcal P_0}.
\tag{9}
\]

Combining (8)–(9) yields the exact comparison budget

\[
\boxed{
\begin{aligned}
0\le|X-B|^2
&\le X\cdot(X-B)\\
&\le|X-\Pi_{\mathcal P_0}X|^2
+2(1+\lambda)(p_{\mathcal P_0}-\overline p)\\
&\le|X-\Pi_{\mathcal P_0}X|^2
+2(1+\lambda)\kappa N(k_0-1).
\end{aligned}
}
\tag{10}
\]

The active penalty average has a favorable sign and has not been silently discarded in the stronger line. This budget controls the arithmetic Ward pairing as well as the ordinary source norm. It is valid at active-partition transitions.

On a smooth single-active branch, \(q=\Pi_{\mathcal P}Z\), so \(\Pi_{\mathcal P}X=(1+\lambda)q=B\). The output centers are therefore the actual block means of \(X\), with

\[
X\cdot(X-B)=|X-B|^2
\quad\text{on that branch}.
\tag{11}
\]

The partition is chosen through the scalar optimization itself. There is no subsequent orientation-dependent correction of a quantized source, which could destroy the gradient property.

## Gaussian source budget

Let \(Y=X+\sigma G\), \(\sigma^2=a_0/(2N)\), with standard Gaussian \(G\) in dimension \(D_N=9(N^2-1)\), and put \(\overline B(X)=\mathbb E B(Y)\). Hold the comparison partition \(\mathcal P_0\) fixed when averaging (10). Then

\[
\boxed{
\frac{|X-\overline B(X)|^2}{2N}
\le\frac{|X-\Pi_{\mathcal P_0}X|^2}{2N}
+(1+\lambda)\kappa(k_0-1)
+\frac{9a_0}{4}.
}
\tag{12}
\]

Indeed \(X-\overline B=\mathbb E[Y-B(Y)]\), and the mean squared comparison error increases by at most \(D_N\sigma^2\).

The signed arithmetic quantity also remains controlled. Gaussian integration by parts gives

\[
X\cdot(X-\overline B)
=\mathbb E[Y\cdot(Y-B(Y))]
-\sigma^2\mathbb E\operatorname{Tr}(I-DB(Y)).
\tag{13}
\]

The first term is nonnegative and bounded by the averaged comparison budget. The absolute value of the second is at most \(\sigma^2D_N\max(1,\mathsf L-1)\). Thus

\[
\boxed{
\frac{|X\cdot(X-\overline B)|}{2N}
\le\frac{|X-\Pi_{\mathcal P_0}X|^2}{2N}
+(1+\lambda)\kappa(k_0-1)+C_\lambda a_0.
}
\tag{14}
\]

These are pointwise inequalities at the original \(X\). They may be integrated against the actual Gibbs density without replacing its position marginal by a shifted state. The comparator may be chosen separately for each original \(X\); it remains fixed inside that point's Gaussian expectation.

## Active center separation

Let \(\mathcal P\) be active at the proximal point \(Z\), with centers \(c_p\) and block ranks \(n_p\). Merge two blocks \(p,q\). The projection energy decreases by
\(n_pn_q|c_p-c_q|^2/[2(n_p+n_q)]\), and the penalty decreases by \(\kappa N\). Active optimality therefore forces

\[
\boxed{
|c_p-c_q|^2
\ge2\kappa N\left(\frac1{n_p}+\frac1{n_q}\right)
\ge8\kappa.
}
\tag{15}
\]

Every active atom has distinct centers with this gap. The scaled atom \((1+\lambda)C\) has gaps larger by \(1+\lambda\). A convex active mixture need not be commuting, so (15) is not a gap assertion for \(B\) at a transition.

Comparison with the zero branch also gives

\[
\kappa N(k-1)\le\frac12|C|^2\le\frac12|Z|^2.
\tag{16}
\]

This controls active center number by the proximal radius. It does not alone control the affine span of different active partitions.

## Coincident plateau and Gaussian risk

For every partition,

\[
|\Pi_{\mathcal P}Y|^2
=\sum_{p,I}n_p\left|\frac{\operatorname{Tr}(P_pY_I)}{n_p}\right|^2
\le N\sum_I\|Y_I\|_{\rm op}^2.
\tag{17}
\]

Every nonzero branch has \(k\ge2\) and pays at least \(\kappa N\). Hence

\[
\boxed{
\sum_I\|Y_I\|_{\rm op}^2<2\kappa
\quad\Longrightarrow\quad
\Phi_\kappa(Y)=0,\qquad B(Y)=0.
}
\tag{18}
\]

The Moreau assertion follows because \(0\in\partial\Phi_\kappa(Y)\), so the proximal point for input \(Y\) is \(Y\) itself. Thus this plateau applies to arbitrary noncommuting tuples and is independent of rank.

At the coincident input \(X=0\), Gaussian Stein and (18) yield

\[
\begin{aligned}
0\le\operatorname{Tr}\overline H(0)
&=\frac1\sigma\mathbb E\langle G,B(\sigma G)\rangle\\
&\le\mathsf L\,\mathbb E\left[
|G|^2\mathbf1_{\{\sum_I\|\sigma G_I\|_{\rm op}^2\ge2\kappa\}}
\right].
\end{aligned}
\tag{19}
\]

The Hermitian Gaussian net estimate used in [Gaussian horizontal contact](gaussian-horizontal-contact.md) implies, for universal positive constants \(c,C\),

\[
\Pr\left(\sum_I\|\sigma G_I\|_{\rm op}^2\ge2\kappa\right)
\le C\exp\left(-cN\frac\kappa{a_0}\right)
\quad\text{if }\kappa/a_0\ge C.
\tag{20}
\]

Cauchy–Schwarz in (19), with \(\mathbb E|G|^4=D_N(D_N+2)\), therefore proves the quantitative full Gaussian plateau bound

\[
\boxed{
\frac{\operatorname{Tr}\overline H(0)}{N^2}
\le C_\lambda\exp\left(-cN\frac\kappa{a_0}\right)
\qquad(\kappa/a_0\ge C).
}
\tag{21}
\]

The constants in the exponent may change from (20). At the origin \(Q_a=I\), so this is also the full horizontal contact there for every gauge cutoff. Unlike a purely conic center cap, the penalty suppresses the planar Gaussian response at the coincident tuple.

## Remaining task

For any actual comparator with \(k_0\) retained centers, equations (12) and (14) give a normalized source cost of its squared projection error plus \(O_\lambda(\kappa k_0+a_0)\). An actual quantization or truncation estimate must supply that comparator before a particular mass scaling is claimed.

Equations (15) and (21) provide center separation for each active atom and a genuine Gaussian plateau at coincidence. Even a general commuting input with wide retained blocks can still have a planar horizontal contact, as shown in [centroid width contact](centroid-width-contact.md). The present results do not yet bound the contact or complete current at general active mixtures, and no inverse minimum gap for such a mixture has been introduced. The unresolved geometric work is to exploit the penalty against transitions that split, merge, or move retained blocks while keeping the complete physical current and its boundary terms.
