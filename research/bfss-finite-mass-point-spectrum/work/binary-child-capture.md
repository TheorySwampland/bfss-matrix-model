# Binary tube and low-energy child capture

## Result

The actual complement theorem in [Relative binary gate](binary-relative-gate.md#actual-complement-on-a-narrow-tube) holds on a narrow internal tube. Combining that width with the already proved [full child spectral-window barrier](low-window-radial-bound.md) gives a further restriction on its usefulness for low-energy children. For a balanced split, a tube truncated at center radius $R$ has exponentially small overlap with a genuine low-energy child filter whenever $R$ lies below a fixed small multiple of $N^{17/6}$. The local complement theorem itself begins at the much smaller scale $N^{3/2}$.

This is a necessary scale for nonnegligible **tensor child observation** in that particular tube. It does not say that a full parent eigenstate has its child energy below the chosen cutoff, that it lies in this tube, or that its radius is bounded above. No parent atom or massive-window exclusion follows. This twenty-fourth-batch consequence uses only the two stated actual estimates and their geometric normalization.

## Geometric inclusion

The twenty-fifth-batch [absolute-width complement theorem](binary-background-band.md#absolute-width-complement) replaces this particular narrow tube by a fixed small operator ratio. Its permitted balanced internal operator radius is of order $N$ at center radius $N^{3/2}$, so the $N^{17/6}$ consequence below does not apply to that new theorem. The calculation here remains valid for the original tube (1).

Write $N=n+m$, $M=nm$, and $\kappa=\sqrt{N/M}$. In the ordered slice, the mass-normalized scalar center is $c$, its axis separation is $d=\kappa c_e$, and the internal matrices are $u_i=u_i^{(n)}\oplus u_i^{(m)}$. The complement theorem assumes

$$
\left(\sum_i\|u_i\|_{\rm op}^2\right)^{1/2}
\le a d,\qquad a+\tau^2\le\frac{c_{\rm t}}{M},
\qquad \tau=|c_\perp|/c_e\le1.
\tag{1}
$$

Here $c_{\rm t}$ is the fixed small absolute tube constant. For either child of size $k\in\{n,m\}$, its canonical trace radius therefore satisfies

$$
r_k^2=\sum_i\operatorname{tr}\bigl(u_i^{(k)}\bigr)^2
\le k\sum_i\|u_i\|_{\rm op}^2
\le\frac{c_{\rm t}^2 k d^2}{M^2}.
\tag{2}
$$

If additionally $|c|\le R$, then $d\le\kappa R$. Thus every scalar cutoff $\Gamma_R$ with $|\Gamma_R|\le1$ supported in this tube and this center ball obeys the pointwise support inclusion

$$
|\Gamma_R|\le\mathbf1_{\{r_k\le L_k(R)\}},
\qquad
L_k(R)=\frac{c_{\rm t}\sqrt{k}\,\kappa R}{M}.
\tag{3}
$$

The cutoff may depend on both children, all center coordinates and the fast variables. Only its support enters (3).

## Spectral observation

Let $\Pi_{k,b}=\mathbf1_{[0,b/(2k)]}(H_k)$ be the actual physical child filter, where $b>0$ is fixed. On its tensor product with arbitrary spectator and fast spaces, (3) gives

$$
\|\Gamma_R(\Pi_{k,b}\otimes I)\|^2
\le\|\mathbf1_{\{r_k\le L_k(R)\}}\Pi_{k,b}\|^2.
\tag{4}
$$

This inequality uses no commutator between the cutoff and the projection. It follows by applying the pointwise domination and the child operator bound to every spectator fiber.

Put $\mathfrak s_k=\sqrt{k^2-1}\,k^{-1/6}$. For each fixed $0<c_{\rm b}<c_*=(81/(32\sqrt2))^{1/3}$, the established low-window estimate supplies $\alpha>0$ such that

$$
L_k(R)\le c_{\rm b}\mathfrak s_k
\quad\Longrightarrow\quad
\boxed{
\|\Gamma_R(\Pi_{k,b}\otimes I)\|^2
\le\exp\!\left[-\alpha k^2+O_b(k^{1/3}+\log k)\right].
}
\tag{5}
$$

The estimate includes the child zero state, positive atoms and the continuous part. It also applies to the smaller child cutoff $[0,b/(2N)]$, since $k\le N$. This is a statement about a canonical physical child projection; the unrestricted complement form in the preceding note does not itself impose this spectral projection.

In particular, for a sequence with $k\to\infty$, an observation norm bounded below by a fixed positive number requires the center-radius scale

$$
\boxed{
R\gtrsim \frac{M\mathfrak s_k}{\sqrt{k}\,\kappa}
\asymp M^{3/2}N^{-1/2}k^{1/3}.
}
\tag{6}
$$

The implicit constant depends on the fixed tube constant and barrier fraction. Reaching this scale is only necessary; it is not a lower bound on the overlap once the scale is reached.

## Comparison

For a balanced split, $M\asymp N^2$ and $k\asymp N$. For a $1+(N-1)$ split, take the large child $k=N-1$ and $M\asymp N$. The three different requirements are then

| Requirement | Balanced split | One large child and one color |
| --- | --- | --- |
| Operator-norm gate captures the scalar fast Gaussian | $R\asymp N^{5/6}$ | $R\asymp N^{1/3}$ |
| Small first inverse-fast normal correction | $R\gg N^{3/2}$ | $R\gg N^{2/3}$ |
| Narrow complement tube can have nonnegligible low-energy large-child overlap | $R\gtrsim N^{17/6}$ | $R\gtrsim N^{4/3}$ |

The actual complement inequality holds with a sufficiently large fixed coefficient at the second row's scale; the strict asymptotic inequality in that row is required when the first correction is to tend to zero. The third row concerns the internal width of that same sufficient complement theorem. These powers are neither competing claims about one universal physical radius nor parent point-spectrum bounds.

For example, at the balanced complement scale $R\asymp N^{3/2}$, (3) gives $L_k(R)=O(N^{-1/2})$, while a low-energy child's natural radius is of order $N^{5/6}$. The stronger small-ball form from the spectral-window note, with exponent of order $k^2$, even gives

$$
\|\Gamma_R(\Pi_{k,b}\otimes I)\|^2
\le\exp[-cN^2\log N]
\tag{7}
$$

for some $c>0$ and all sufficiently large balanced ranks. The width comparison alone already explains why local complement positivity at $N^{3/2}$ does not give a populated low-child channel there.

The useful next improvement is therefore not merely a larger center cutoff. A complement estimate on substantially wider internal block configurations, with their actual nonlinear band and slow localization source, is needed to approach the natural mass-window geometry. The present result identifies that requirement without assuming that the full parent state admits the desired tensor reduction.
