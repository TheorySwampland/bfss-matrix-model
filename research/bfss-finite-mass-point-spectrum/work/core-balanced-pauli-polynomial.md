# Balanced Pauli pair polynomial and the actual penalty

## Result and scope

The explicit Pauli polynomial has a partially filled version whose value is an exact eigenvector of the original fermion field and satisfies the actual balance equation $\Phi+2U=0$. It has a concentrated color Casimir and survives a proper constant color window. The construction retains the original balance square after that compression; it does not replace $PB^2P$ by $(PBP)^2$.

The same balanced vector gives a positive floor for the uncompressed harmonic Golden--Thompson comparison with every fixed nonnegative balance penalty $\kappa B^2$. The floor is uniform over all spatial harmonic frequencies. Its proof uses the actual penalized matrix exponential on a positive-volume neighborhood. Thus the balance penalty alone does not remove this static comparison obstruction.

The direct compressed polynomial bound pays a larger coherent degree cost. On the radius-two core its balanced large-time coefficient is nonpositive for every filling fraction in this family. This is a limitation of that lower certificate, not an upper estimate for the compressed comparison. Actual source occupation is a separate question; the companion [thin-tube heat argument](core-actual-heat-source-bridge.md) addresses it with the true kinetic operator.

These batch-96 derivations await independent review.

## An exact balanced pair state

Set $N=2m$, $d=N^2-1$, $k=N^2$ and $h=d^{-1}$. Fix $1\le j\le k$ and write $\theta_N=j/k$. At the Pauli tuple

$$
y_1^0=\frac a{\sqrt N}\sigma_3\otimes I_m,\qquad
y_2^0=\frac b{\sqrt N}\sigma_1\otimes I_m,\qquad
y_i^0=0\quad(i\ge3),\qquad a^2+b^2=x^2,
\tag{1}
$$

the accepted spectrum gives

$$
G_N=\|\Phi(y^0)\|=\frac{4Nx}{\sqrt d},
\qquad
U(y^0)=\frac{2d}{N^2}a^2b^2.
\tag{2}
$$

Use the gauge-invariant complex polarization, Kramers matrix $J$, and polynomial $P_-(z)=(D(z)^2-D(z))/2$ from [the full ground polynomial](core-compressed-pauli-polynomial.md), equations (6)--(9). Put $\mathcal B(z)=P_-(z)J$. The negative one-particle band at (1) has complex dimension $2k$ and consists of $k$ symplectic pairs. Define

$$
\boxed{
F_{N,j}(z)=
\frac{1}{j!\sqrt{\binom{k}{j}}}
\left(\frac12\sum_{\alpha,\beta}\mathcal B(z)_{\alpha\beta}
a_\alpha^\dagger a_\beta^\dagger\right)^j|0\rangle.
}
\tag{3}
$$

This is a gauge-equivariant polynomial, with degrees between $j$ and $2j$. In a symplectic basis of the negative band its center value is

$$
\psi_{N,j}:=F_{N,j}(y^0)
=\binom{k}{j}^{-1/2}
\sum_{\substack{S\subset\{1,\ldots,k\}\\|S|=j}}
\prod_{r\in S}a_{r,1}^\dagger a_{r,2}^\dagger|0\rangle,
\qquad
\|\psi_{N,j}\|=1.
\tag{4}
$$

Each occupied pair contributes $-G_N/k$. Hence

$$
\Phi(y^0)\psi_{N,j}=-g_N\psi_{N,j},
\qquad
g_N=\theta_NG_N.
\tag{5}
$$

Choose the amplitudes by

$$
\boxed{
a^2b^2=\frac{jxN}{d^{3/2}},
\qquad
a^2,b^2=\frac{x^2\pm\sqrt{x^4-4jxN/d^{3/2}}}{2}.
}
\tag{6}
$$

They are real and positive when $0<jxN/d^{3/2}\le x^4/4$. For a sequence $\theta_N\to\theta>0$, the strict limiting condition is $\theta<x^3/4$. With (6),

$$
2U(y^0)=g_N,\qquad
B(y^0)\psi_{N,j}=0,\qquad B=\Phi+2U,
\qquad
U(y^0)\longrightarrow2\theta x.
\tag{7}
$$

This is exact finite-rank balance. It is not a consequence of a scalar color--potential inequality.

Here balance means the equation $B\psi=0$. It does not mean equal Pauli amplitudes $a=b$; the amplitudes in (6) are generally unequal.

## Color mean and concentration

Let $W$ be the negative band. The compression of a one-particle gauge generator to $W$ lies in its compact symplectic Lie algebra, because the gauge action commutes with the Kramers antiunitary. Its second quantization annihilates every pair state (4). The outside--outside part annihilates the outside vacuum. Only the outside--inside part acts, and the one-body density on $W$ is $\theta_N I_W$.

Consequently each gauge-generator variance is $\theta_N$ times that of the fully filled negative band. With $r=a^2b^2/x^4$, the accepted full-ground trace therefore gives the exact mean

$$
\boxed{
\langle C_G\rangle_j
=\theta_N\bigl[N^3(2-r)-4Nr\bigr],
\qquad
\mu_{N,j}:=\left\langle\frac{C_G}{Nd}\right\rangle_j
=\theta_N\left[2-r+\frac{2-5r}{d}\right].
}
\tag{8}
$$

The state in (4) is generally not quasifree. To obtain concentration without treating it as such, form the genuine pure quasifree state

$$
\Omega_{\theta_N}
=\prod_{r=1}^{k}
\left(\sqrt{1-\theta_N}
\sqrt{\theta_N}\,a_{r,1}^\dagger a_{r,2}^\dagger\right)|0\rangle.
\tag{9}
$$

Its $2b$-particle sector is $\psi_{N,b}$ with probability $p_b=\binom{k}{b}\theta_N^b(1-\theta_N)^{k-b}$. The gauge Casimir preserves particle number. Its mean in (9) equals the mean in the $b=j$ sector by the linear dependence in (8). The law of total variance and the accepted uniform quasifree estimate imply

$$
p_j\,\operatorname{Var}_{\psi_{N,j}}(C_G)
\le\operatorname{Var}_{\Omega_{\theta_N}}(C_G)
\le4128N^2d.
\tag{10}
$$

For $0<j<k$, the integer $j$ is a mode of the binomial law with parameter $j/k$. Its variance is at most $N^2/4$. Chebyshev's inequality puts at least $3/4$ of its mass in $|b-j|<N$, an interval containing at most $2N-1$ integers. Since $p_j$ is maximal,

$$
p_j\ge\frac{3}{8N},\qquad
\boxed{
\operatorname{Var}_{\psi_{N,j}}\!\left(\frac{C_G}{Nd}\right)
\le\frac{11008N}{d}.
}
\tag{11}
$$

At $j=k$, the stronger quasifree bound $4128/d$ applies directly. If a constant color spectral projection $P_N$ retains an interval of half-width $w_N$ around (8), then

$$
p_N^{\rm col}:=\|P_N\psi_{N,j}\|^2=1-\delta_N,\qquad
\delta_N\le\frac{11008N}{dw_N^2}.
\tag{12}
$$

Thus $Nw_N^2\to\infty$ suffices, and any fixed window containing the limiting mean in its interior captures asymptotically full norm. For the balanced family,

$$
r\longrightarrow\frac{\theta}{x^3},
\qquad
\mu_{N,j}\longrightarrow
\theta\left(2-\frac{\theta}{x^3}\right).
\tag{13}
$$

## Compression of the original balance square

Let $P=P_N$, $Q=I-P$ and $v=P\psi_{N,j}/\sqrt{1-\delta_N}$. For sufficiently large $N$ this is defined. The exact eigenvector equation (5) gives

$$
\begin{aligned}
\langle v,P\Phi Pv\rangle+g_N
&=\frac{\langle Q\psi_{N,j},(\Phi+g_N)Q\psi_{N,j}\rangle}
{1-\delta_N},\\
\left|\langle v,P\Phi Pv\rangle+g_N\right|
&\le (G_N+g_N)\frac{\delta_N}{1-\delta_N}.
\end{aligned}
\tag{14}
$$

No ground-state positivity is used in (14). From $B\psi_{N,j}=0$ one also obtains

$$
\boxed{
\begin{aligned}
\langle v,PB^2Pv\rangle
&=\|Bv\|^2
\le(G_N+g_N)^2\frac{\delta_N}{1-\delta_N},\\
\langle v,(PBP)^2v\rangle
&\le G_N^2\frac{\delta_N}{1-\delta_N}.
\end{aligned}
}
\tag{15}
$$

For the second line use $PBQ=P\Phi Q$. The first line is the cost required by the form restriction of the actual penalized operator

$$
L_\kappa=-h^2\Delta+2U+2\Phi+\kappa B^2,
\qquad
P L_\kappa P.
\tag{16}
$$

In particular,

$$
\langle v,P(2\Phi+\kappa B^2)Pv\rangle
\le-2g_N+
\left[2(G_N+g_N)+\kappa(G_N+g_N)^2\right]
\frac{\delta_N}{1-\delta_N}.
\tag{17}
$$

Every fixed $\kappa\ge0$ has vanishing error in (17). For a fixed interior window the general bound (11) also pays $\kappa_N=o(N)$ at the center; for $j=k$, its stronger variance pays $\kappa_N=o(d)$. These center estimates alone do not supply a full-volume theorem uniform over growing $\kappa_N$.

## The paid polynomial diagonal

The trace-norm estimate for $\mathcal B(z)$ and its Takagi pair expansion give

$$
\|F_{N,j}(z)\|
\le\binom{k}{j}^{-1/2}
\left[\frac{ek}{j}
\left(\frac12+\frac{2|z|^2}{x^2}\right)\right]^j.
\tag{18}
$$

For a circular complex Gaussian in the two active adjoint components with covariance $\varkappa^{-1}I$, one has $(\mathbb E|Z|^{4j})^{1/(2j)} \le(2d+2j)/\varkappa$. If $w_l$ are the homogeneous invariant coefficient tensors, their exact Wick norm is therefore bounded by

$$
\boxed{
\mathfrak D_{N,j}(\varkappa)
:=\sum_l l!\varkappa^{-l}\|w_l\|^2
=\mathbb E\|F_{N,j}(Z)\|^2
\le\binom{k}{j}^{-1}
\left[\frac{ek}{j}
\left(\frac12+\frac{4(d+j)}{\varkappa x^2}\right)\right]^{2j}.
}
\tag{19}
$$

The positive coherent physical oscillator diagonal consequently satisfies, for every configuration and every constant color projection,

$$
\boxed{
PA(y)P\ge
\frac{m_0e^{-a_{\rm osc}|y|^2}}
{\mathfrak D_{N,j}(\varkappa)}
|PF_{N,j}(y)\rangle\langle PF_{N,j}(y)|.
}
\tag{20}
$$

This is the same invariant-coefficient Cauchy--Schwarz proof as for the fully filled seed. It applies directly to the exponential of $P(2\Phi+\kappa B^2)P$ using (17). It does not project an uncompressed exponential.

## A fixed penalty still leaves an uncompressed comparison floor

The overlap of (4) with its gauge translate is nonnegative. Indeed, if $s_1,\ldots,s_k$ are the quaternionic principal cosines between $W$ and its gauge translate, symplectic principal bases give

$$
\langle\psi_{N,j},U_g\psi_{N,j}\rangle
=\frac{e_j(s_1^2,\ldots,s_k^2)}{\binom{k}{j}}\ge0.
\tag{21}
$$

The vector is fixed by the common stabilizer $I_2\otimes U(m)$. Near that stabilizer, the accepted projection-angle bound gives $s_r^2\ge1-4\epsilon^2$, and hence the overlap is at least $(1-4\epsilon^2)^j\ge(1-4\epsilon^2)^k$. Thus the complete ground-overlap packing bound from [the anisotropic calculation](core-anisotropic-harmonic-phase-floor.md), equation (10), is also a valid lower bound for (21).

Let $K_N(\rho)$ be the capped star body used in that calculation. It has volume at least half the radius-$\rho$ ball. Rotate the Pauli tuple so that every one of its nine component norms is $x/3$. This preserves (5), (7), (21) and the cap. On its translated body put

$$
R=x+\rho,\qquad
\Delta_U=2x\rho+16\rho^2,\qquad
U_{+,N}=\left(\sqrt{U(y^0)}+\Delta_U\right)^2,
\qquad
V=4\sqrt2R.
\tag{22}
$$

The actual field obeys $\|\Phi\|\le V$ there. The matrix in the original penalized exponential is the polynomial

$$
W_\kappa(y)=\Phi(y)+\frac{\kappa}{2}B(y)^2,
\qquad
\deg W_\kappa\le8,\qquad
\|W_\kappa(y)\|
\le V+\frac{\kappa}{2}(V+2U_{+,N})^2.
\tag{23}
$$

For every fixed $\kappa$, the right side is bounded uniformly in $N$ on this star body. This bound is needed only there, not on an uncapped ambient ball.

Write $A_{\boldsymbol\ell}$ for the exact physical anisotropic oscillator diagonal, $\ell_i=2t\omega_i$, $c_i=\ell_i/(2t\sinh\ell_i)$, $w(y)=(\sqrt{dc_i}y_i)_i$, and $b_i=(\ell_i^2-2\ell_i\coth\ell_i)/(4t)$. The uncompressed comparison for (16) is exactly

$$
\mathcal C_{N,\kappa}(t,\boldsymbol\ell;\Omega_N)
=m_{\boldsymbol\ell}
\int_{\Omega_N}e^{d\sum_i b_i|y_i|^2-2tdU(y)}
\sum_{l\ge0}\frac1{l!}
\left\|R_l(w(y))e^{-tdW_\kappa(y)}\right\|_{\rm HS}^2\,dy.
\tag{24}
$$

At the center, $W_\kappa\psi_{N,j}=-g_N\psi_{N,j}$ for every $\kappa$. Retain this one column. Its coherent tail can be truncated at $l\le d$ for all sufficiently large fixed $t$, uniformly in the frequencies, exactly as in the anisotropic ground argument: the coherent mean is at most $dx^2/(2t)$ and the overlap penalty is no worse than that argument's rank-exponential bound.

Taylor-expand $e^{-tdW_\kappa}$ to order $M=O_\kappa(td)$ using (23). The resulting vector polynomial has degree at most $d+8M$. The star-body center-value inequality then has

$$
\frac1d\log\mathcal K(9d,d+8M)
=9\log t+O_\kappa(1)+o_N(1).
\tag{25}
$$

The Taylor remainder is exponentially smaller than the retained center norm for sufficiently large fixed $t$ and then large $N$. This follows from the factorial remainder with any coefficient larger than $e^2$ times the fixed bound in (23). No Fock dimension is introduced. Thus the entire anisotropic spatial argument applies to (24), with $G_N$ replaced by $g_N$ and with the same nine-frequency normalization cost.

For any domain containing the gauge and spatial-rotation saturation of the stated translated body, one obtains

$$
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\boldsymbol\ell\ge0}
\frac1d\log\mathcal C_{N,\kappa}(t,\boldsymbol\ell;\Omega_N)
\ge
\left[
8\theta x
-2\left(\sqrt{2\theta x}+\Delta_U\right)^2
-\frac{81}{4(x-3\rho)^2}
\right]t
-\frac{27}{2}\log t-C_\kappa.
}
\tag{26}
$$

Here $\kappa\ge0$ is fixed before the rank limit, while the harmonic infimum is taken before that limit. The constants may depend on $\kappa$, the fixed filling and the neighborhood. In particular this is not an estimate uniform over arbitrary $\kappa_N\to\infty$.

At vanishing neighborhood width the coefficient is

$$
\gamma_{\rm bal}^{\rm full}(x,\theta)
=4\theta x-\frac{81}{4x^2},
\qquad
\gamma_{\rm bal}^{\rm full}>0
\ \Longleftrightarrow\
16\theta x^3>81.
\tag{27}
$$

For a strictly interior example take

$$
\theta_N=1,\qquad x=\frac{1999}{1000},\qquad
\rho=\frac1{100000}.
\tag{28}
$$

The exact amplitudes are those in (6). The radius is at most $1.99901<2$ and the native cap is at most $1.99916<2$. Substitution in (26) gives a coefficient greater than $2.92$. Its limiting color mean is $2-x^{-3}\approx1.874812$, so a fixed proper window such as $[9/5,39/20]$ captures its center vector by (12). The positive floor in (26), however, is an uncompressed statement; this norm retention alone does not transfer its exponentially small gauge weight.

For a rational check of the displayed rate, replace $\sqrt{2x}<2$ in its negative quartic term. The resulting rational lower bound is greater than $2.92396$.

## What the direct compressed certificate pays

For the actual color compression, use (19)--(20) instead of (21). At isotropic coherent parameter $\varkappa=dc$, fixed $\theta>0$ and $c\le1/2$,

$$
-\frac1d\log\mathfrak D_{N,j}(dc)
\ge\frac{2j}{d}\log c-C_{\theta,x}.
\tag{29}
$$

Combining this with the $9/2$ oscillator normalization gives the finite-rank linear frequency coefficient $A_{N,j}=9/2+2j/d$. Keep this coefficient until after optimizing the oscillator. Equations (17), (20), and the degree-eight transfer above yield the same logarithmic spatial loss as before, with limiting coefficient $9+A_\theta=27/2+2\theta$, where

$$
A_\theta=\frac92+2\theta.
\tag{30}
$$

More explicitly, for the actual compressed comparison of (16), every fixed $\kappa\ge0$ and fixed interior color window give

$$
\begin{aligned}
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\ell\ge0}\frac1d\log\mathcal C_{N,P,\kappa}
\ge{}&
\left[
8\theta x
-2\left(\sqrt{2\theta x}+\Delta_U\right)^2
-\frac{A_\theta^2}{(x-\rho)^2}
\right]t\\
&-\left(\frac{27}{2}+2\theta\right)\log t-C_{\kappa,\theta}.
\end{aligned}
\tag{31}
$$

At vanishing neighborhood width the balanced linear-in-$t$ coefficient supplied by this particular estimate is

$$
\boxed{
\gamma_{\rm bal}^{\rm poly}(x,\theta)
=4\theta x-\frac{(9/2+2\theta)^2}{x^2}.
}
\tag{32}
$$

Positive width decreases it. Positivity in (32) would require

$$
x^3>
\frac{(9/2+2\theta)^2}{4\theta}
=\frac{81}{16\theta}+\frac92+\theta.
\tag{33}
$$

The right side is strictly decreasing on $0<\theta\le1$ and has minimum $169/16>8$. Therefore no filling in this family gives a positive balanced radius-two floor through this compressed coefficient budget. The same obstruction already holds at zero neighborhood width and zero compression error.

Equation (33) does not show that the actual compressed comparison is small. It identifies the quantitative loss of the current positive polynomial lower bound. A more efficient gauge weight, a different seed family, or the true chronological operator can behave differently.

## Relation to the original source

Equations (7), (12), (15) and (20) show that balance, a proper color window and a genuine gauge diagonal can coexist at the level of an explicitly constructed fermion fiber. Equations (26)--(28) show that a fixed balance penalty cannot eliminate every uncompressed static comparison floor. Neither construction produces a low-energy physical section: its spatial derivative and actual occupation remain unaccounted for in those pointwise statements.

Every Pauli tuple used here is unitarily a direct sum of $N/2$ two-dimensional blocks, with broken-color count $q=N^2-2N$. Its fixed small capped neighborhood therefore lies in the thin block union addressed by the companion true-heat argument. A proved source estimate there is compatible with all the comparison floors above. It removes the need to infer source occupation from a static Pauli witness.

## Provenance

The entry and original problem were reread in full. Accepted own-unit inputs are the Pauli spectrum and Kramers structure, full-ground color traces, uniform quasifree Casimir variance, positive coherent diagonal, capped star-body estimate and polynomial center-value theorem. A focused helper derived the pair-state mean, binomial conditioning and coefficient norm, including the distinction between the original and compressed balance squares. The exact balanced amplitudes, penalized spatial transfer, all-frequency floor and compressed degree comparison are integrated above. The Markdown style skill remains applied. No external source, other research unit, forum or AGENTS2.md was used, and no unchanged result was broadly re-audited.
