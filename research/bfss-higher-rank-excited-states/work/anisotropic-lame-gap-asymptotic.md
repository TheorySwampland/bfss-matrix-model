# Fixed-order Lamé gap asymptotic

This note proves the high-index gap asymptotic for the fixed irrational Lamé order used by the anisotropic corridor. It supplies the consecutive-gap area ratio that was not assumed in [the critical escape-scale argument](anisotropic-critical-escape-scale.md#frozen-logarithm-without-an-edge-singularity). The proof uses an exact identity between the real and imaginary period monodromies, followed by real-variable ODE estimates. No large-order Lamé limit is taken.

The normalized, centered Hill operator is

$$
L=-\frac{d^2}{dx^2}+V(x),\qquad
V(x)=\sum_{m\ne0}v_m e^{2imx},
\qquad
v_m=-\frac{4|m|q^{|m|}}{1-q^{2|m|}},
\qquad q=e^{-\pi}.
\tag{1}
$$

Its real period is $\pi$. Set

$$
\nu=\frac{\sqrt5-1}{2},\qquad \nu(\nu+1)=1.
$$

Let $\lambda_{n,-}<\lambda_{n,+}$ be the two edges near $n^2$, and let $g_n=\lambda_{n,+}-\lambda_{n,-}$.

## Result

As $n\to\infty$ with the potential fixed,

$$
\boxed{
g_n=\frac8\pi\sin(\pi\nu)\,nq^n
\left[1+O\!\left(\frac1n\right)\right].
}
\tag{2}
$$

In particular,

$$
\frac{g_{n+1}}{g_n}
=q\,\frac{n+1}{n}\left[1+O(n^{-1})\right]
\longrightarrow q.
\tag{3}
$$

For the frozen physical child, put

$$
a_H=(H/4)^{1/4},\qquad K=K(1/2),\qquad
\alpha=\frac{\pi}{2K}.
$$

With the physical growth-rate scale $\kappa_n$ and gap area $\mathcal S_n$ defined in the cited local normal form, the consequences are

$$
\boxed{
\kappa_n=
\frac{4a_H\alpha}{\pi}\sin(\pi\nu)\,q^n
\left[1+O(n^{-1})\right],
}
\tag{4}
$$

$$
\boxed{
\mathcal S_n=
\frac{8a_H^2\alpha^2}{\pi\sqrt3}\sin^2(\pi\nu)\,q^{2n}
\left[1+O(n^{-1})\right].
}
\tag{5}
$$

Thus

$$
\boxed{\frac{\mathcal S_{n+1}}{\mathcal S_n}
=q^2\left[1+O(n^{-1})\right]\longrightarrow e^{-2\pi}.}
\tag{6}
$$

All constants in the remainder bounds are independent of $n$; the physical constants may depend on the fixed energy $H>0$.

## Meromorphic representation

Define

$$
\widetilde V(z)=
\sum_{j\in\mathbb Z}
\csc^2\!\left(z+i\pi(j+\tfrac12)\right).
\tag{7}
$$

The summands decay exponentially as $|j|\to\infty$, locally uniformly in $z$ away from their poles. Hence (7) defines a meromorphic function. Its periods are $\pi$ and $i\pi$, the latter by reindexing $j$. Its poles are precisely

$$
p\in\pi\mathbb Z+i\pi(\mathbb Z+\tfrac12).
$$

Exactly one summand is singular at each such point, and

$$
\widetilde V(z)=\frac1{(z-p)^2}+O(1).
\tag{8}
$$

For $\operatorname{Im}w>0$,

$$
\csc^2w=-4\sum_{m\ge1}m e^{2imw};
$$

for $\operatorname{Im}w<0$, the corresponding expansion uses $e^{-2imw}$. On the real axis, summing the first formula over $j\ge0$ gives the coefficient

$$
-4m\sum_{j\ge0}e^{-2\pi m(j+1/2)}
=-\frac{4m q^m}{1-q^{2m}}
$$

of $e^{2imx}$. Summing over $j\le-1$ gives the identical coefficient of $e^{-2imx}$. Absolute convergence justifies the rearrangement. Neither expansion has a constant Fourier term, so $\widetilde V$ has mean zero. Therefore $\widetilde V=V$ on the real axis and supplies the meromorphic continuation of (1). No additional constant is present.

Reindexing also shows $V(-z)=V(z)$. The reality of the Fourier coefficients gives $V(\bar z)=\overline{V(z)}$ wherever both sides are regular.

Choose the base point

$$
x_*=\pi/2.
$$

The horizontal segment from $x_*$ to $x_*+\pi$ and the vertical segment from $x_*$ to $x_*+i\pi$ avoid all poles. Along the vertical segment,

$$
W(y):=V(x_*+iy)
=\sum_{j\in\mathbb Z}
\operatorname{sech}^2\!\left(y+\pi(j+\tfrac12)\right).
\tag{9}
$$

This is a real, bounded, smooth, even, $\pi$-periodic function of real $y$. The horizontal potential $U(t):=V(x_*+t)$ is likewise real, bounded, even, and $\pi$-periodic.

## Exact monodromy identity

Consider

$$
-u''+V(z)u=\lambda u.
\tag{10}
$$

Use the state $(u,u_z)^T$ at $x_*$. Let $A(\lambda)$ be transfer along the horizontal period. It is real for real $\lambda$, has determinant one by the Wronskian identity, and has the form

$$
A=\begin{pmatrix}a&b\\c&a\end{pmatrix},
\qquad a^2-bc=1.
\tag{11}
$$

For completeness, equal diagonal entries follow solely from evenness and periodicity. If $F(t)$ is the fundamental matrix based at zero and $R=\operatorname{diag}(1,-1)$, evenness gives $F(-t)=RF(t)R$, while periodicity gives $F(-\pi)=F(\pi)^{-1}$. Consequently $RA R=A^{-1}$, which forces the two diagonal entries to agree.

On the vertical segment set $w(y)=u(x_*+iy)$. Equation (10) becomes

$$
w_{yy}=(\lambda-W(y))w.
\tag{12}
$$

Let its real transfer matrix in the state $(w,w_y)^T$ be

$$
N=\begin{pmatrix}d&B\\C&d\end{pmatrix},
\qquad d^2-BC=1.
\tag{13}
$$

The same reflection argument proves the equal diagonal entries. Since $(w,w_y)^T=D(u,u_z)^T$ with $D=\operatorname{diag}(1,i)$, the vertical monodromy in the original state is

$$
T=D^{-1}ND
=\begin{pmatrix}d&iB\\-iC&d\end{pmatrix}.
\tag{14}
$$

The rectangle with vertices $x_*$, $x_*+\pi$, $x_*+\pi+i\pi$, $x_*+i\pi$ contains exactly the pole $p=\pi+i\pi/2$. Periodicity identifies the transfers on opposite sides. Thus the rectangle's monodromy is a commutator of $A$ and $T$, up to inversion or conjugation according to the path convention; these operations do not change its trace in $SL(2,\mathbb C)$.

The local indicial equation at $p$ is

$$
r(r-1)=1.
$$

Its roots are $-\nu$ and $\nu+1$. Their difference is $\sqrt5\notin\mathbb Z$, so the two Frobenius solutions have local monodromy eigenvalues $e^{-2\pi i\nu}$ and $e^{2\pi i\nu}$. It follows that

$$
\operatorname{tr}[A,T]=2\cos(2\pi\nu).
\tag{15}
$$

The underlying identification of the period commutator with one loop around the pole is also stated in the proof of Lemma 13, p. 874, of [Morales-Ruiz, Ramis and Simó, “Integrability of Hamiltonian systems and differential Galois groups of higher variational equations” (2007)](https://www.numdam.org/item/10.1016/j.ansens.2007.09.002.pdf). Here the rectangle and its single pole give the relation directly.

Set $J=bC+cB$. Direct multiplication yields

$$
AT-TA=
\begin{pmatrix}-iJ&0\\0&iJ\end{pmatrix},
\qquad
\det(AT-TA)=J^2.
$$

For arbitrary $A,T\in SL(2,\mathbb C)$,

$$
\det(AT-TA)
=\det\!\left(ATA^{-1}T^{-1}-I\right)
=2-\operatorname{tr}[A,T].
$$

Together with (15), this proves the exact identity

$$
\boxed{(bC+cB)^2=4\sin^2(\pi\nu).}
\tag{16}
$$

No sign choice is needed below. Since $0<\nu<1$, its positive square root is $2\sin(\pi\nu)>0$.

## Real-period derivative estimate

Write $k=\sqrt\lambda$ for large positive real $\lambda$. On $0\le t\le\pi$, let $s(t,\lambda)$ and $r(t,\lambda)$ solve the horizontal equation with initial states $(0,1)^T$ and $(1,0)^T$, respectively. Then

$$
b(\lambda)=s(\pi,\lambda),\qquad
c(\lambda)=r_t(\pi,\lambda).
$$

Their Volterra equations are

$$
s(t,\lambda)=\frac{\sin kt}{k}
+\int_0^t\frac{\sin k(t-\tau)}k\,U(\tau)s(\tau,\lambda)\,d\tau,
\tag{17}
$$

$$
r(t,\lambda)=\cos kt
+\int_0^t\frac{\sin k(t-\tau)}k\,U(\tau)r(\tau,\lambda)\,d\tau.
\tag{18}
$$

The integral operator on $C[0,\pi]$ has norm at most $\pi\|U\|_\infty/k$, which is less than $1/2$ for large $k$. Therefore, uniformly in $t$,

$$
s=\frac{\sin kt}{k}+O(k^{-2}),\qquad
r=\cos kt+O(k^{-1}).
\tag{19}
$$

The $\lambda$ derivative of the kernel is uniformly $O(k^{-2})$. Differentiating (17) and inverting the same Volterra operator gives

$$
s_\lambda
=\frac{t\cos kt}{2k^2}-\frac{\sin kt}{2k^3}
+O(k^{-3}).
\tag{20}
$$

Indeed, $s=O(k^{-1})$, the differentiated-kernel term is $O(k^{-3})$, and applying the original integral operator to the displayed free derivative also contributes $O(k^{-3})$. Similarly, differentiating (18) gives

$$
r_\lambda=-\frac{t\sin kt}{2k}+O(k^{-2}).
\tag{21}
$$

Differentiating (18) first in $t$ yields

$$
r_t(t,\lambda)
=-k\sin kt+
\int_0^t\cos k(t-\tau)\,U(\tau)r(\tau,\lambda)\,d\tau.
$$

By (19)--(21), the $\lambda$ derivative of this integral is $O(k^{-1})$. Consequently

$$
\begin{aligned}
b_\lambda(\lambda)
&=\frac{\pi\cos\pi k}{2k^2}
-\frac{\sin\pi k}{2k^3}+O(k^{-3}),\\
c_\lambda(\lambda)
&=-\frac{\pi}{2}\cos\pi k
-\frac{\sin\pi k}{2k}+O(k^{-1}).
\end{aligned}
\tag{22}
$$

Fix any constant $M_0$. Uniformly for $|\lambda-n^2|\le M_0$,

$$
k=n+O(n^{-1}),\qquad
\sin\pi k=O(n^{-1}),\qquad
\cos\pi k=(-1)^n[1+O(n^{-2})].
$$

Thus (22) gives the estimates needed to resolve exponentially small edge separation:

$$
\boxed{
b_\lambda(\lambda)=\frac{(-1)^n\pi}{2n^2}+O(n^{-3}),
\qquad
c_\lambda(\lambda)=-\frac{(-1)^n\pi}{2}+O(n^{-1}).
}
\tag{23}
$$

These are estimates on a fixed-width spectral window; no differentiation across an exponentially shrinking window or division by a small gap is involved.

## Identification of the edge

Let $\lambda_{D,n}$ be the $n$th Dirichlet eigenvalue on $[0,\pi]$ for $U$, indexed by $n\ge1$, and let $\lambda_{N,n}$ be the Neumann eigenvalue indexed by the free eigenvalue $n^2$, with $n\ge0$. Min--max gives

$$
|\lambda_{D,n}-n^2|\le\|U\|_\infty,\qquad
|\lambda_{N,n}-n^2|\le\|U\|_\infty.
\tag{24}
$$

They are zeros of $b$ and $c$, respectively. Choose $M_0>\|U\|_\infty$. For large $n$, (23) shows that each of $b,c$ has at most one zero in the window $|\lambda-n^2|\le M_0$; (24) supplies those zeros.

The Hill discriminant is $\Delta=2a$, and (11) gives

$$
\Delta(\lambda)^2-4=4b(\lambda)c(\lambda).
\tag{25}
$$

Hence each zero is a periodic or antiperiodic edge. Also $a=r(\pi,\lambda)=\cos\pi k+O(k^{-1})=(-1)^n+O(n^{-1})$ on the window. At an edge $a^2=1$, so both edges have $a=(-1)^n$. They are distinct: if $b=c=0$, (16) would contradict $\sin(\pi\nu)>0$.

There are exactly two periodic or antiperiodic eigenvalues in this window for sufficiently large $n$, either by the usual Hill spectral ordering or directly by min--max in the corresponding boundary-value space, whose free pair is $n^2,n^2$ and whose neighboring eigenvalues recede from this window. Thus $\lambda_{D,n}$ and $\lambda_{N,n}$ are precisely $\lambda_{n,-},\lambda_{n,+}$ in some order.

One can also see directly that the interval between these two roots is a gap. By (23), $b_\lambda$ and $c_\lambda$ have opposite signs throughout the window; therefore $bc>0$ between the roots. Equation (25) then gives $|\Delta|>2$. In particular,

$$
g_n=|\lambda_{D,n}-\lambda_{N,n}|.
\tag{26}
$$

## Vertical-period estimate and gap width

Put $M=\|W\|_\infty$ and suppose $\lambda>M$. The coefficient $\lambda-W(y)$ in (12) is positive and lies between $\lambda-M$ and $\lambda+M$. Its sine-type solution, with initial state $(0,1)^T$, is positive for $y>0$, and its cosine-type solution has positive derivative for $y>0$. Thus $B,C>0$.

For

$$
k_-=\sqrt{\lambda-M},\qquad k_+=\sqrt{\lambda+M},
$$

comparison with the constant-coefficient equations gives

$$
\frac{\sinh(\pi k_-)}{k_-}
\le B(\lambda)\le
\frac{\sinh(\pi k_+)}{k_+},
\qquad
k_-\sinh(\pi k_-)
\le C(\lambda)\le
k_+\sinh(\pi k_+).
\tag{27}
$$

For example, these comparisons follow by writing the integral equation with kernel $(y-\tau)(\lambda-W(\tau))$ and iterating its positive kernel. The same iteration for the cosine-type solution, followed by its derivative equation, proves the bounds for $C$.

Because $k_\pm=k+O(k^{-1})$, (27) implies

$$
B(\lambda)=\frac{e^{\pi k}}{2k}[1+O(k^{-1})],
\qquad
C(\lambda)=\frac{k e^{\pi k}}2[1+O(k^{-1})].
\tag{28}
$$

At $\lambda=\lambda_{D,n}=n^2+O(1)$ this becomes

$$
B(\lambda_{D,n})
=\frac{e^{\pi n}}{2n}[1+O(n^{-1})].
\tag{29}
$$

Since $b(\lambda_{D,n})=0$, the exact identity (16) now yields

$$
|c(\lambda_{D,n})|
=\frac{2\sin(\pi\nu)}{B(\lambda_{D,n})}
=4n\sin(\pi\nu)q^n[1+O(n^{-1})].
\tag{30}
$$

The real mean value theorem between $\lambda_{D,n}$ and $\lambda_{N,n}$, combined with (23), gives

$$
\begin{aligned}
g_n
&=\frac{|c(\lambda_{D,n})-c(\lambda_{N,n})|}
{|c_\lambda(\xi_n)|}\\
&=\frac{4n\sin(\pi\nu)q^n[1+O(n^{-1})]}
{\frac{\pi}{2}[1+O(n^{-1})]},
\end{aligned}
$$

where $\xi_n$ lies between the two edges. This proves (2), with an error relative to the exponentially small gap itself.

## Physical normalization and area

The frozen transverse equation is

$$
\ddot z+
\left[3e^2+2a_H^2\operatorname{cn}^2(2a_Ht\mid1/2)\right]z=0.
\tag{31}
$$

Set $x=2a_Ht$ and then $\xi=\alpha x$. Using $\operatorname{cn}^2=1-\operatorname{sn}^2$, its period-$\pi$ spectral equation is

$$
-z_{\xi\xi}
+\frac{1}{2\alpha^2}\operatorname{sn}^2(\xi/\alpha\mid1/2)z
=\frac1{\alpha^2}
\left(\frac{3e^2}{4a_H^2}+\frac12\right)z.
\tag{32}
$$

Subtracting the mean $\mu$ of the potential on the left gives exactly the centered potential (1), and the centered spectral parameter is

$$
\lambda(e)=\frac{3e^2}{4a_H^2\alpha^2}+c_0,
\qquad c_0=\frac1{2\alpha^2}-\mu.
\tag{33}
$$

The fixed constant $c_0$ has no effect on the asymptotic calculation. At either high-index edge,

$$
e=\frac{2a_H\alpha}{\sqrt3}\,n[1+O(n^{-2})],
\qquad
\frac{d\lambda}{de}
=\frac{\sqrt3\,n}{a_H\alpha}[1+O(n^{-2})].
$$

The mean value theorem in (33) therefore gives the physical edge width

$$
e_{n,+}-e_{n,-}
=\frac{a_H\alpha}{\sqrt3\,n}\,g_n[1+O(n^{-2})].
\tag{34}
$$

The accepted local logarithm and gap-area calculation in [the critical escape-scale note](anisotropic-critical-escape-scale.md#frozen-logarithm-without-an-edge-singularity) gives

$$
e_{n,+}-e_{n,-}
=\frac{2\kappa_n}{\sqrt3}[1+O(n^{-1})],
\qquad
\mathcal S_n
=\frac{\pi\kappa_n^2}{2\sqrt3}[1+O(n^{-1})].
\tag{35}
$$

Here $\kappa_n$ is the positive norm of the symmetric part of the real Floquet logarithm at its zero rotation coefficient, and

$$
\mathcal S_n=\int_{e_{n,-}}^{e_{n,+}}\gamma_n(e)\,de,
$$

with $\gamma_n$ the positive growth rate in physical time. Combining (34)--(35) gives

$$
\boxed{\kappa_n=
\frac{a_H\alpha}{2n}\,g_n[1+O(n^{-1})].}
\tag{36}
$$

Substitution of (2) into (36), followed by (35), proves (4)--(6).

## Consecutive ratio and tail

Write

$$
C_{\mathcal S}
=\frac{8a_H^2\alpha^2}{\pi\sqrt3}\sin^2(\pi\nu)>0.
$$

Equation (5) means that there are fixed $C,N$ and numbers $\varepsilon_n$ such that

$$
\mathcal S_n=C_{\mathcal S}q^{2n}(1+\varepsilon_n),
\qquad |\varepsilon_n|\le C/n\qquad(n\ge N).
\tag{37}
$$

Thus, after increasing $N$ if needed,

$$
\frac{q^2}{2}
<\frac{\mathcal S_{n+1}}{\mathcal S_n}
<2q^2
\qquad(n\ge N).
\tag{38}
$$

For every fixed nonnegative integer $\ell$,

$$
\frac{\mathcal S_{n+\ell}}{\mathcal S_n}
=q^{2\ell}[1+O(n^{-1})].
\tag{39}
$$

The constants can be chosen uniformly when $\ell$ ranges over any fixed finite set. The entire high-index tail has the sharp asymptotic

$$
\begin{aligned}
\sum_{m\ge n}\mathcal S_m
&=C_{\mathcal S}q^{2n}
\sum_{j\ge0}q^{2j}(1+\varepsilon_{n+j})\\
&=\frac{C_{\mathcal S}q^{2n}}{1-q^2}[1+O(n^{-1})]\\
&=\boxed{\frac{\mathcal S_n}{1-q^2}[1+O(n^{-1})].}
\end{aligned}
\tag{40}
$$

The error estimate follows directly from $|\varepsilon_{n+j}|\le C/n$ and the convergent geometric series. These results supply fixed positive relative scales for finitely many neighboring gap areas. Matching an actual trajectory through infinitely many gaps remains a separate dynamical question.

The new argument in this note is (7)--(30); the physical consequence uses the explicitly cited accepted local normal form. No previous numerical certificate was rerun.
