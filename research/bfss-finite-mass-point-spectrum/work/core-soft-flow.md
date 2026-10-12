# Quantitative downward flow below a Dirichlet count gap

If an inner physical BFSS ball has a level of index at most 255 below $b/(2N)$, while the outer ball keeps its 256th level above $(b+\varepsilon)/(2N)$, that selected level must fall to the spatial localization scale:

$$
\boxed{
\lambda_j(R_0)\le\frac b{2N},\quad
\lambda_{256}(R_1)\ge\frac{b+\varepsilon}{2N},\quad
1\le j\le255
\quad\Longrightarrow\quad
\lambda_j(R_1)\le
\frac{C_{\varepsilon/b}}{(R_1-R_0)^2}.
}
\tag{1}
$$

Here $b,\varepsilon>0$, and the finite constant depends only on their ratio. The statement holds at every fixed $N\ge2$ and every pair $0<R_0<R_1$ satisfying the displayed spectral hypotheses. At $R_i=C_i s_N$, it gives $\lambda_j(R_1)=O(N^{-5/3})$ and $2N\lambda_j(R_1)=O(N^{-2/3})$. The proof has no logarithmic loss.

The input is the accepted finite-radius master inequality in [core-radius-flow.md, equations (1)–(6)](core-radius-flow.md). The new step is a scale-uniform bound on the duration of a positive energy plateau, followed by summation over geometric energy bands. No uniform tightness or spatial tail bound for the global zero state is assumed. Written 2026-10-12, eleventh batch.

## Uniform plateau bound

Fix $q>1$. There is an explicit finite constant $C(q)$ such that, for any energy $e>0$, any radius interval $[r_0,r_1]$ of width $T$, and any $j\in\{1,\ldots,255\}$,

$$
e\le\lambda_j(r_1)\le\lambda_j(r_0)\le qe,
\qquad
\lambda_{256}(r_1)\ge q^2e
\quad\Longrightarrow\quad
T\sqrt e\le C(q).
\tag{2}
$$

In particular, $C(q)$ is independent of $e$, $N$, the radii, and $j$. The independence from $e$ is essential when summing plateaux approaching zero.

Here is one explicit choice. Set $m_*=255$ and define

$$
\begin{aligned}
\delta_q&=\min\left\{\frac1{4096},\frac{q^2-q}{2048}\right\},
&n_q&=\left\lfloor\frac{m_*q^2}{\delta_q}\right\rfloor+1,\\
h_q&=\frac3{4096},
&g_q&=\frac{3(q^2-q)}{2048},\\
D_q&=16m_*q^2\left(1+\frac{q^2}{g_q}\right),
&H_q&=\frac{2m_*^2q^4}{h_q^2},
\end{aligned}
\tag{3}
$$

and

$$
\begin{aligned}
Z_q=\max\left\{
1,\frac{4m_*q^2}{g_q},
\frac{4(3q^2+2)D_q}{g_q},
\sqrt{\frac{8q^2H_q}{g_q}}
\right\},
\qquad
C(q)=n_q(1+Z_q).
\end{aligned}
\tag{4}
$$

These constants certify uniformity; they are not optimized.

To prove (2), normalize the first 255 eigenvalues by $e$ and clip them at $q^2$:

$$
F_*(R)=\sum_{i=1}^{255}\min\{\lambda_i(R)/e,q^2\}.
$$

This is nonincreasing and lies between zero and $255q^2$. Partition $[r_0,r_1]$ into $n_q$ equal radius intervals. On one interval $[s_0,s_1]$, the drop of $F_*$ is strictly less than $\delta_q$. Each individual clipped eigenvalue then drops by less than $\delta_q$ on that interval.

At $s_0$, divide $[1/4,1/2]$ into 256 equal cells and choose an open cell containing none of the normalized eigenvalues. There are at most 255 eigenvalues below $q^2$, by the assumed 256th-level bound and domain monotonicity. Similarly choose an empty open cell after dividing

$$
\left[q+\frac{q^2-q}{4},\ q+\frac{3(q^2-q)}4\right]
$$

into 256 equal cells. Let $K$ count eigenvalues at or below the lower endpoint of the first chosen cell, and $J$ count those at or below the lower endpoint of the second. The persistent selected level ensures

$$
0\le K<j\le J\le255.
$$

The cell widths and the bound on each clipped drop give endpoint thresholds for the finite-radius master inequality satisfying

$$
E_-\ge\frac e4,
\qquad E_+\le q^2e,
\qquad\Lambda\le q^2e,
\qquad
\Lambda-E_+\ge g_qe,
\tag{5}
$$

and, when $K>0$,

$$
E_--E_0\ge h_qe.
\tag{6}
$$

For $J=255$, the upper endpoint condition uses the assumed lower bound on $\lambda_{256}$ directly. The remaining cases use the individual clipped-drop bound. Eigenvalues at cell endpoints are included by the definition of $K,J$ and cause no ambiguity.

Suppose now that $T\sqrt e\ge C(q)$. On the selected interval, choose the collar width $\ell=e^{-1/2}$ and put

$$
z=\frac{T\sqrt e}{n_q}-1\ge Z_q.
$$

The available width after removing the collar is $z/\sqrt e$. The parameters $\alpha,d^2,\eta$ in the finite-radius master inequality obey

$$
\frac\alpha{\Lambda-E_+}
\le\frac{2m_*q^2}{g_qz}\le\frac12,
\qquad
d^2\le\frac{D_q}{z},
\qquad
\eta\le\frac{H_q}{z^2}.
\tag{7}
$$

The last estimate also holds when $K=0$, because then $\eta=0$. The packet dimension $J-K$ lies between 1 and 255, so it is not divisible by 256. The master inequality therefore requires

$$
\begin{aligned}
g_qe
&\le\Lambda-E_+\\
&\le\Lambda\left[d^2+(\sqrt\eta+d)^2\right]
+\frac{2d^2}{\ell^2}\\
&\le e\left[(3q^2+2)d^2+2q^2\eta\right]
\le\frac{g_qe}{2},
\end{aligned}
\tag{8}
$$

where the final inequality is exactly the last two requirements in (4). This contradiction proves (2).

## Geometric band sum

For the hypotheses of (1), write

$$
A=\frac b{2N},\qquad
B=\frac{b+\varepsilon}{2N},\qquad
q=\frac BA=1+\frac\varepsilon b>1,
\qquad
a=\lambda_j(R_1)>0.
$$

The strict positivity of the finite-ball Dirichlet Hamiltonian gives $a>0$. Define descending energy bands

$$
e_k=Aq^{-(k+1)},
\qquad [e_k,qe_k],
\qquad k=0,1,2,\ldots.
\tag{9}
$$

Continuity and monotonicity of the selected ordered eigenvalue imply that the radius preimage $I_k$ of each closed band is an interval, possibly empty or a single point. Throughout $[R_0,R_1]$, domain monotonicity gives $\lambda_{256}(R)\ge B$. Moreover,

$$
q^2e_k\le q^2e_0=qA=B.
$$

The uniform plateau bound thus applies to every nonempty $I_k$:

$$
|I_k|\le\frac{C(q)}{\sqrt{e_k}}.
\tag{10}
$$

Choose an integer $K_*$ with $e_{K_*}<a\le qe_{K_*}$. Since $\lambda_j(R_0)\le A$, the intervals $I_0,\ldots,I_{K_*}$ cover $[R_0,R_1]$. Shared endpoints, or a constant segment exactly at an energy-band endpoint, only cause harmless overcounting. Therefore

$$
\begin{aligned}
R_1-R_0
&\le\sum_{k=0}^{K_*}|I_k|\\
&\le\frac{C(q)}{\sqrt{e_{K_*}}}
\sum_{r=0}^{K_*}q^{-r/2}\\
&\le
\frac{C(q)\sqrt q}{(1-q^{-1/2})\sqrt a}.
\end{aligned}
\tag{11}
$$

Rearranging proves the explicit version of (1):

$$
\boxed{
\lambda_j(R_1)\le
\frac{qC(q)^2}{(1-q^{-1/2})^2}
\frac1{(R_1-R_0)^2},
\qquad q=1+\varepsilon/b.
}
\tag{12}
$$

Although the number of visited energy bands may grow as the selected level becomes small, the sum in (11) is geometric and is dominated by the last band. This is why a factor involving the logarithm of the energy ratio is absent.

## Natural radius and positive spectral direction

If $R_i=C_i s_N$ for fixed $0<C_0<C_1$, then $R_1-R_0\asymp N^{5/6}$. Equation (12) gives, uniformly over the selected index $j\le255$,

$$
\boxed{
\lambda_j(C_1s_N)=O(N^{-5/3}),
\qquad
2N\lambda_j(C_1s_N)=O(N^{-2/3}).
}
\tag{13}
$$

There is also a direct global spectral consequence, which does not identify the global zero state. Let $U_j$ be the first $j$ outer-ball eigenvectors, extended by zero to the full configuration space, and let $P_{U_j}$ be their orthogonal projection. If $H_N$ denotes the global physical Hamiltonian, zero extension preserves the form value, so (12) implies

$$
\boxed{
\|\mathbf1_{[\tau,\infty)}(H_N)P_{U_j}\|^2
\le\frac{C_{\varepsilon/b}}{\tau(R_1-R_0)^2}
\quad(\tau>0).
}
\tag{14}
$$

At $\tau=c/(2N)$ and the natural radius, this squared-norm bound is $O(N^{-2/3})$. To separate the zero direction, use the accepted statement $\dim\ker H_N=1$ from the supplied threshold manuscript, [the main theorem in its introduction](../input/openai/threshold-bound-state/sections/01-introduction.tex), labelled `thm:main`, under the authority fixed by [the input register](../input/README.md). For $j\ge2$, the space

$$
U_j^0=U_j\cap\ker(H_N)^\perp
$$

has dimension at least $j-1$. Put $L=R_1-R_0$, $C=C_{\varepsilon/b}$, and choose $\tau>0$ with $\delta=C/(\tau L^2)<1$. The projection $P_\tau=\mathbf1_{(0,\tau]}(H_N)$ is injective on $U_j^0$, because (14) gives $\|P_\tau u\|^2\ge(1-\delta)\|u\|^2$. Its image $V_\tau=P_\tau U_j^0$ therefore satisfies

$$
\boxed{
\begin{gathered}
\dim V_\tau\ge j-1,
\qquad V_\tau\subset\mathbf1_{(0,\tau]}(H_N)\mathscr H_N,\\
q_H[v]\le\frac{C}{L^2(1-\delta)},
\qquad
\|\mathbf1_{B_{R_1}}v\|^2\ge1-\delta
\quad(v\in V_\tau,\ \|v\|=1).
\end{gathered}
}
\tag{15}
$$

For the form estimate, spectral projection cannot increase the form of $u$, and normalization costs at most $(1-\delta)^{-1}$. For the spatial estimate, write $v=P_\tau u/\|P_\tau u\|$ with $u\in U_j^0$ a unit vector supported in $B_{R_1}$. Then $\langle u,v\rangle=\|P_\tau u\|\ge\sqrt{1-\delta}$, and Cauchy–Schwarz on the ball gives the result.

At $\tau=c/(2N)$ and natural radii, these are at least $j-1$ positive spectral directions with core probability $1-O(N^{-2/3})$ and mass-scaled form energy $2Nq_H[v]=O(N^{-2/3})$. Thus the new estimate controls directions orthogonal to the zero state. It makes no assertion that those directions are positive spectral atoms or eigenvectors.

## Localization scale and limitation

The estimate reaches the energy scale set by the available radius width. In the plateau proof, a charge cutoff has a kinetic cost proportional to $\ell^{-2}$, while $\ell$ must fit inside the radius interval. Once $e(R_1-R_0)^2$ is bounded, that cost can be comparable to the selected energy and the master inequality need not give a contradiction. The present inputs consequently provide no further decay below the scale $(R_1-R_0)^{-2}$. This is a limitation of the argument, not a proof that the actual BFSS levels saturate that scale.

Neither (12) nor (14) implies approximation in norm to the global zero state. An energy estimate near zero controls projection onto a shrinking low-energy interval; zero-state uniqueness controls only the dimension of the exact kernel. Without a gap or another estimate excluding the positive spectral part of that interval, those two facts do not identify the corresponding subspaces. In particular, no uniform ground-state tail tightness, no exterior-norm estimate for that state, and no exclusion of positive global spectral atoms has been obtained here.

At fixed $N$ and fixed finite $R$, local elliptic compactness gives $\|\mathbf1_{B_R}\mathbf1_{(0,\tau]}(H_N)\|\to0$ as $\tau\downarrow0$. For example, factor the localized projection through the compact localized form resolvent $\mathbf1_{B_R}(H_N+1)^{-1/2}$ and use strong convergence of the positive spectral projections to zero. This fixed-rank statement supplies no uniform modulus when both $N$ and $R\asymp s_N$ grow. It therefore does not contradict the quantitative concentration in (15), and such a uniform modulus remains additional information.
