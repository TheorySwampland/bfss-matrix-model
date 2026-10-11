# Scalar-channel transverse width

For the frozen all-scalar fast vacuum in canonical trace normalization, the total transverse variance is exactly

$$
\boxed{\quad
\mathbb E_c\|z\|^2
=8\sum_{i<j}\frac1{|c_i-c_j|}
\geq
\frac{2\sqrt2\,N(N-1)^{3/2}}{R_c},
\qquad R_c^2=\sum_i|c_i|^2.
\quad}
$$

Moreover, the Gaussian mass in a narrow normal-fiber tube $\|z\|\leq\delta R_c$ is exponentially small below the scale $R_c\asymp N^{5/6}$. The bounds are uniform over the center shape and require no lower bound on the minimum pair separation.

This is an exact statement about the frozen quadratic fast vacuum. It is not a radius theorem for eigenvectors of the full BFSS operator, a bound on the full nonlinear distance to the commuting variety, or a justified rank-uniform Born–Oppenheimer expansion. The source package is the accepted input at commit adc7f12. The deduction has not been independently reviewed.

## Normalization

Let $c_1,\ldots,c_N\in\mathbb R^9$ be distinct centers with $\sum_i c_i=0$. Set

$$
d_{ij}=|c_i-c_j|,\qquad
M=\frac{N(N-1)}2,\qquad
R_c^2=\sum_i|c_i|^2.
$$

For a color pair $i<j$, use the trace-orthonormal Hermitian generators

$$
T_{ij}^{(1)}=\frac{E_{ij}+E_{ji}}{\sqrt2},
\qquad
T_{ij}^{(2)}=\frac{-i(E_{ij}-E_{ji})}{\sqrt2}.
$$

Removing the linear gauge direction leaves eight spatial directions orthogonal to $c_i-c_j$, each with two real color coordinates. Thus there are sixteen real transverse coordinates $z_{ij}$ per pair. Their Euclidean squared norm is their contribution to $\sum_I\operatorname{Tr}Z_I^2$.

The accepted proof of Lemma “The neutral fast line,” under “The oscillator at scalar centers,” in [the fast-analysis source](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) gives

$$
H_{\mathrm{osc},ij}
=\frac12\left(p_{ij}^2+d_{ij}^2|z_{ij}|^2\right).
$$

Its bosonic ground energy is $8d_{ij}$, canceled by the unique even fermionic ground vector. The normalized bosonic wavefunction and its probability density are therefore

$$
\chi_{ij}(z_{ij})
=\left(\frac{d_{ij}}\pi\right)^4
 e^{-d_{ij}|z_{ij}|^2/2},
\qquad
|\chi_{ij}|^2
=\left(\frac{d_{ij}}\pi\right)^8
 e^{-d_{ij}|z_{ij}|^2}.
\tag{1}
$$

Each real coordinate has variance $1/(2d_{ij})$, giving

$$
\mathbb E|z_{ij}|^2=\frac8{d_{ij}}.
\tag{2}
$$

The sixteen real coordinates here are eight complex physical modes. If one instead uses the off-diagonal matrix entry $w=(z^{(1)}-iz^{(2)})/\sqrt2$, its trace-norm contribution is $2|w|^2$; retaining that factor gives the same constant eight.

Different color pairs are orthogonal normal summands, so the frozen bosonic probability measure is their product. Each pair vacuum is neutral under the residual color torus. Imposing gauge neutrality therefore does not add a probabilistic conditioning that would destroy this product measure. The normalized fermionic vector does not affect the bosonic probability.

At coupling $h$ in the accepted charge notation, the physical oscillator frequency is $h d_{ij}$. All formulas below extend by replacing $d_{ij}$ by $h d_{ij}$ in (1) and (2).

## Variance bound

The centered configuration identity is

$$
\sum_{i<j}d_{ij}^2=N R_c^2.
\tag{3}
$$

Let

$$
D=\left(\frac1M\sum_{i<j}d_{ij}^2\right)^{1/2}
=R_c\sqrt{\frac2{N-1}}
\tag{4}
$$

be the root-mean-square pair distance. Jensen's inequality for $s\mapsto s^{-1/2}$ gives

$$
\sum_{i<j}\frac1{d_{ij}}
\geq\frac{M}{D}
=\frac{N(N-1)^{3/2}}{2\sqrt2\,R_c}.
\tag{5}
$$

Writing $S=\|z\|^2=\sum_{i<j}|z_{ij}|^2$, equations (2) and (5) yield

$$
\mathbb E_c S
=8\sum_{i<j}\frac1{d_{ij}}
\geq\frac{2\sqrt2\,N(N-1)^{3/2}}{R_c},
\tag{6}
$$

and hence

$$
\frac{\mathbb E_c S}{R_c^2}
\geq\frac{2\sqrt2\,N(N-1)^{3/2}}{R_c^3}.
\tag{7}
$$

Thus a vanishing relative root-mean-square width requires

$$
R_c\gg N^{5/6}.
\tag{8}
$$

More generally, at coupling $h$, the necessary condition is $hR_c^3\gg N^{5/2}$. This is a necessary condition on the frozen Gaussian's relative width; it is not sufficient for a controlled channel approximation.

Mean width alone would not show that most Gaussian norm lies outside a narrow tube: very close pairs can dominate a mean. The next bound controls the probability directly and does not have that weakness.

## Small-ball bound

Each pair variable $|z_{ij}|^2$ has a gamma distribution of shape eight and rate $d_{ij}$. Consequently, for $t>0$,

$$
\mathbb E_c e^{-tS}
=\prod_{i<j}\left(1+\frac{t}{d_{ij}}\right)^{-8}.
\tag{9}
$$

The function $d\mapsto\log(1+t/d)$ is convex and decreasing on $(0,\infty)$:

$$
\frac{d^2}{dd^2}\log(1+t/d)
=\frac{t(2d+t)}{d^2(d+t)^2}>0.
$$

Jensen's inequality and the comparison of arithmetic mean with root-mean-square therefore imply

$$
\sum_{i<j}\log(1+t/d_{ij})
\geq M\log(1+t/D).
$$

Set $K=8M=4N(N-1)$. Equation (9) becomes the uniform bound

$$
\mathbb E_c e^{-tS}\leq(1+t/D)^{-K}.
\tag{10}
$$

For $u>0$, exponential Markov inequality gives

$$
\mathbb P_c(S\leq u)
\leq e^{tu}(1+t/D)^{-K}.
$$

If $a=Du/K<1$, the optimal choice is $t=K/u-D>0$, and thus

$$
\boxed{\quad
\mathbb P_c(S\leq u)
\leq \exp[-K I(a)],
\qquad
I(a)=a-1-\log a,
\qquad 0<a<1.
\quad}
\tag{11}
$$

For the tube $u=\delta^2R_c^2$,

$$
a=
\frac{\delta^2R_c^3}
     {2\sqrt2\,N(N-1)^{3/2}}.
\tag{12}
$$

At coupling $h$, the same formula holds with $a$ replaced by

$$
a_h=
\frac{h\delta^2R_c^3}
     {2\sqrt2\,N(N-1)^{3/2}}.
\tag{13}
$$

The squared $L^2$ norm of the frozen vacuum in the tube is the probability in (11); its $L^2$ norm is bounded by $\exp[-K I(a)/2]$.

## Rank consequence

For fixed $\delta>0$ and canonical coupling, write $R_c=\rho_NN^{5/6}$ with $\rho_N\to0$. Equations (11) and (12) imply

$$
\log\mathbb P_c(\|z\|\leq\delta R_c)
\leq-(12+o(1))N^2\log(1/\rho_N).
\tag{14}
$$

In particular this probability is $\exp[-\omega(N^2)]$. If $R_c=N^\beta$ with $\beta<5/6$, the more explicit form is

$$
\log\mathbb P_c(\|z\|\leq\delta R_c)
\leq-(10-12\beta+o(1))N^2\log N.
\tag{15}
$$

For example, at $R_c=L\sqrt N$ with fixed $L,\delta>0$,

$$
\log\mathbb P_c(\|z\|\leq\delta R_c)
\leq-4N^2\log N+O(N^2).
\tag{16}
$$

At the critical scale $R_c=\rho N^{5/6}$ with constant $\rho$, the probability still decays as $\exp[-cN^2]$ whenever $\delta^2\rho^3<2\sqrt2$.

These inequalities are uniform over every distinct centered configuration with a prescribed upper bound $R_c\leq L_N$: replace $R_c$ in (12) by $L_N$. They therefore remain valid after integrating against any slow-center probability distribution supported there, in the direct-integral model whose conditional fast state is the frozen Gaussian. Small center separations only strengthen the obstruction; no minimum-separation hypothesis is needed.

If a fixed-width relative tube is to retain a nonvanishing amount of this Gaussian norm, (11) requires, asymptotically,

$$
R_c^3\geq
\frac{2\sqrt2}{\delta^2}
 N(N-1)^{3/2}(1-o(1)).
\tag{17}
$$

The bound does not assert that this condition is sufficient.

## Interpretation and limit

The $N^{5/6}$ scale also appears in [the interior escape estimate](interior-escape.md), which concerns actual low-form-energy states, and in [the conditional virial radius estimate](virial-radius.md). Here its origin is different and explicit: there are order $N^2$ transverse oscillator modes, while the root-mean-square center separation at raw radius $R_c$ is only order $R_c/\sqrt N$. Their aggregate variance is therefore at least order $N^{5/2}/R_c$.

In the finite-mass rescaling $x=\sqrt N\,y$, the coupling becomes $h=N^{3/2}$. An all-scalar configuration with bounded $R_y$ then has $hR_y^3\ll N^{5/2}$, so its frozen fast vacuum cannot concentrate inside a fixed narrow relative tube. This identifies a concrete failure of uniform narrow-channel geometry at that rescaled radius.

The tube here is defined by the Euclidean perpendicular normal fiber at a fixed commuting configuration. Large normal displacement may enter another gauge or cluster chart, and the actual dynamics may reorganize into non-scalar blocks. The estimate therefore does not prove that an eigenstate avoids the entire commuting variety or exclude a massive-window eigenbranch. It shows that an argument relying on uniformly narrow, fully separated scalar Gaussian fibers must work at a larger radius or introduce additional cluster structure.
