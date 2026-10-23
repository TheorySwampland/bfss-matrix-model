# A linear native-time entropy rate from the actual fermion commutator

**Batch 83 update.** The [scalar Gibbs Dirichlet representation](core-thermal-gibbs-dirichlet.md) keeps the actual scalar weight and identifies the limitation of a single scalar Poincaré gap. The [exact weighted midpoint identity](core-thermal-gibbs-midpoint.md) reduces the full heat-trace ratio to conditional mean half-path operators, retaining chronological entropy and endpoint cancellation. The [terminal-frame theorem](core-thermal-polar-terminal-frame.md) rules out a positive polar-only asymptotic decay rate at fixed rank; it neither limits the true chronological entropy proved here nor settles increasing rank at fixed native time.

## Result

The full chronological fermion entropy has a positive rate proportional to native time on every bounded capped annulus, outside an event whose unweighted bridge probability is exponentially small in that same time. The proof tracks the commutator of the current linear generator with its transported polarization. Its quadratic variation is controlled by the complete adjoint–Clifford Casimir, so the argument never differentiates the current fermion sea or a low-temperature covariance. This removes the large-time deterioration in the earlier [covariance estimate](core-thermal-entropy-anti-concentration.md).

The result retains the actual killed bridge and pays the entire scalar weight on the exceptional event. Its explicit rate is still too small to overcome the [actual scalar well](core-scalar-balance-well.md). Thus this is an accumulated temporal-loss theorem, not a closure of the original spectral problem. The complementary [polar-loss identity](core-thermal-polar-loss.md) explains why noncommuting deterministic paths alone cannot provide the required time rate.

Let $d=N^2-1$, $h=d^{-1}$, $\delta=(Nd)^{-1/2}$, and let the actual bounded Dirichlet domain obey

$$
D\subset\{y:r_0\le |y|\le R,\ \tau(y)\le M_0/\sqrt N\},
\qquad 0<r_0\le R,\quad M_0>0.
\tag{1}
$$

Use the original doubled native operator and its complete instantaneous scalar comparison:

$$
\begin{aligned}
\mathscr H_D&=-h^2\Delta_D+2U+2\Phi,\\
\mathscr L_{td,D}&=-h^2\Delta_D+2U-(td)^{-1}\mathfrak F_{td},
\qquad
\mathfrak F_{td}(y)=\log\operatorname{Tr}_{\mathcal F}e^{-2td\Phi(y)}.
\end{aligned}
\tag{2}
$$

Set the following positive constants, which depend only on the geometry:

$$
\begin{aligned}
L&=12M_0,&
q&=\frac{8192r_0^2}{L^2},&
B&=64L(L+1),&
c&=\frac{128}{L}+32L,\\
K_0&=8\log2+\frac92\log\frac{eR^2}{18},&
A_0&=8\sqrt2R+\max\{K_0,0\}+1,\\
\varepsilon&=
\min\left\{
\frac{q}{16c},\quad
\frac{3q^2}{4096B^2L},\quad
\frac{q^2}{2^{22}LA_0}
\right\}>0.
\end{aligned}
\tag{3}
$$

Then, at every $t\ge1$ and every rank,

$$
\boxed{
\operatorname{Tr}e^{-td\mathscr H_D}
\le
\exp\left[d\left(8\log2-\frac{\varepsilon t}{4}\right)\right]
\operatorname{Tr}e^{-td\mathscr L_{td,D}}
+e^{-td}.
}
\tag{4}
$$

In particular, for $t\ge T=\max\{1,64\log2/\varepsilon\}$,

$$
\boxed{
\operatorname{Tr}e^{-td\mathscr H_D}
\le e^{-(\varepsilon/8)td}
\operatorname{Tr}e^{-td\mathscr L_{td,D}}
+e^{-td}.
}
\tag{5}
$$

No limit or exchange of time and rank is needed. All soft fermion modes remain in the full trace and entropy. This is a batch-82 forward derivation, pending independent review.

## Native-time polarization and energy defect

Use physical native time $0\le s\le t$, rather than unit-interval time. The actual bridge based at $x\in D$ and its linear one-particle generator are

$$
\begin{aligned}
dY_s&=-\frac{Y_s-x}{t-s}\,ds+\sqrt{\frac2d}\,dW_s,
\qquad Y_0=Y_t=x,\\
a_y&=2d\delta A_y,\qquad m=16d,\\
\|a_y\|&\le L\quad(y\in D),\qquad
\|a_z\|_{\rm HS}^2=128d|z|^2.
\end{aligned}
\tag{6}
$$

The singular drift is used only on the middle half of the interval. These are unconditioned bridge coefficients; no domain or scalar Gibbs conditioning has been imposed.

Define the exact one-particle propagator and its positive-polar memory by

$$
R_s'=R_sa_{Y_s},\quad R_0=I,\qquad
h_s=\frac1{2s}\log(R_s^*R_s),\qquad
J_s=\tanh\frac{t h_s}{2}.
\tag{7}
$$

Thus the thermal memory generator in the chronological entropy identity is $t h_s$. The complete Gaussian covariance is $(I-J_s)/2$. The particle-hole symmetry gives $\operatorname{Tr}J_s=0$, and $J_s$ is a Hermitian contraction. If the preceding path has stayed in $D$, singular-value bounds for $R_s$ and its inverse give $\|h_s\|\le L$.

Write

$$
\ell_s=\operatorname{Tr}|a_{Y_s}|-\operatorname{Tr}(J_sa_{Y_s})\ge0,
\qquad
\mathcal A_t=\int_0^t\ell_s\,ds.
\tag{8}
$$

The nonnegativity uses only that $J_s$ is a Hermitian contraction. Let $\mathcal E_{td}$ denote the exact full-Fock chronological entropy from [the original path identity](core-thermal-path-entropy.md). For any memory $J$ and current $a$, its Gaussian relative entropy satisfies

$$
D(\varrho_{th}\Vert\varrho_{ta})
=\mathfrak F(ta)-\mathcal S_{th}
-\frac t4\operatorname{Tr}(Ja)
\ge \frac t4\bigl(\operatorname{Tr}|a|-\operatorname{Tr}(Ja)\bigr)
-\mathcal S_{th}.
\tag{9}
$$

Here $\mathfrak F(G)=\frac12\operatorname{Tr}\log(2\cosh(G/2))\ge\frac14\operatorname{Tr}|G|$, and $0\le\mathcal S_{th}\le(m/2)\log2=8d\log2$. Integrating with the exact factor $ds/t$ proves the useful deterministic estimate

$$
\boxed{
\mathcal E_{td}[2\Phi(Y)]
\ge\frac14\mathcal A_t-8d\log2.
}
\tag{10}
$$

The entropy of the memory is an explicit startup debit. It does not grow with $t$. No hard-band projection has discarded a soft-mode contribution.

## Defect controls the commutator and polarization

Put $X_s=i[J_s,a_{Y_s}]$, a Hermitian matrix. Two algebraic inequalities link the energy defect to both the tracked process and its noise.

For every Hermitian contraction $J$ and Hermitian $a$ with $\|a\|\le L$,

$$
\boxed{
\|[J,a]\|_{\rm HS}^2
\le8L\bigl(\operatorname{Tr}|a|-\operatorname{Tr}(Ja)\bigr).
}
\tag{11}
$$

To prove this, diagonalize $a$ with eigenvalues $\lambda_i$. Use $(\lambda_i-\lambda_j)^2\le2L(|\lambda_i|+|\lambda_j|)$, $\sum_{j\ne i}|J_{ij}|^2\le1-J_{ii}^2$, and $1-J_{ii}^2\le2(1-\operatorname{sgn}(\lambda_i)J_{ii})$. The resulting sum is exactly bounded by the right side of (11).

Also, $\operatorname{Tr}|a|\ge\operatorname{Tr}a^2/L$ and $\|a-LJ\|_{\rm HS}^2\ge0$ imply

$$
\operatorname{Tr}|a|-\operatorname{Tr}(Ja)
\ge\frac{\operatorname{Tr}a^2}{2L}
-\frac L2\|J\|_{\rm HS}^2.
\tag{12}
$$

Consequently, while the actual path stays in $D$,

$$
\boxed{
\|X_s\|_{\rm HS}^2\le8L\ell_s,\qquad
\|J_s\|_{\rm HS}^2
\ge\frac{128r_0^2}{L^2}d-\frac2L\ell_s.
}
\tag{13}
$$

Thus small energy defect forces substantial polarization as well as a small current commutator. A fully soft memory is not a way to evade the forthcoming noise bound: (12) already charges it a positive energy defect.

## Actual force noise and memory speed

The [complete adjoint–Clifford calculation](core-thermal-polar-flow.md) gives, for $B_{ia}=\gamma_i\otimes\operatorname{ad}_{t_a}$,

$$
\sum_{i,a}\|[B_{ia},Z]\|_{\rm HS}^2
\ge8N\left\|Z-\frac{\operatorname{Tr}Z}{m}I\right\|_{\rm HS}^2,
\qquad
a_{e_{ia}}=2\sqrt{\frac dN}\,B_{ia}.
\tag{14}
$$

The memory $J_s$ has finite variation away from zero. Thus $X_s$ has exactly the martingale noise $i[J_s,da_{Y_s}]$. Denote its covariance operator on the real Hilbert space of Hermitian matrices by $Q_s$. From (6), (13), and (14),

$$
\boxed{
\begin{aligned}
\operatorname{tr}Q_s
&=\frac8N\sum_{i,a}\|[J_s,B_{ia}]\|_{\rm HS}^2
\ge64\|J_s\|_{\rm HS}^2
\ge qd-\frac{128}{L}\ell_s,\\
\|Q_s\|&\le1024.
\end{aligned}
}
\tag{15}
$$

For the last inequality, the noise map obeys $\|[J_s,a_z]\|_{\rm HS}\le2\|a_z\|_{\rm HS}$, and the physical diffusion coefficient is $2/d$. There is no missing factor of $d$ in the covariance operator norm.

The exact polar flow bounds the memory velocity, rather than replacing it by an arithmetic past average. The covariance-velocity estimate from the polar-flow note, rewritten in native time, is

$$
\|J_s'\|_{\rm HS}
\le2\left(1+\frac{t}{4s}\right)\|a_{Y_s}-h_s\|_{\rm HS}
\le32L\sqrt d,
\qquad \frac t4\le s\le\frac{3t}4.
\tag{16}
$$

For completeness, in a memory eigenbasis the covariance derivative has multiplier $(f(th_i)-f(th_j))\coth(s(h_i-h_j))$, where $f(u)=(1+e^u)^{-1}$. Its magnitude is at most $1+t/(4s)$, including coincident eigenvalues. Multiplication by $-2$ converts covariance velocity to $J_s'$; $\|a-h\|_{\rm HS}\le2L\sqrt{16d}$ gives (16).

By the linearity of $a_y$, the finite-variation part of $X_s$ is

$$
b_s=i[J_s',a_{Y_s}]
-\frac{i[J_s,a_{Y_s}-a_x]}{t-s},
\qquad
\|b_s\|_{\rm HS}
\le64\left(L^2+\frac Lt\right)\sqrt d
\le B\sqrt d
\quad(t\ge1).
\tag{17}
$$

This is where tracking the current linear generator matters: there is no Itô Laplacian of a thermal covariance, and hence no drift growing as a power of the total heat time. The only randomness entering the memory is its adapted finite-variation response.

## Stopped accumulation estimate

Stop the bridge, its memory and $X_s$ at the first exit from $D$, starting the stopping rule at time zero. Freeze all these processes afterwards. Before that exit their coefficients obey (13), (15), and (17). After it their drift and noise vanish. On the physical event $Y\subset D$, the stopped and original processes coincide.

Use the continuous tent weight supported on the middle half:

$$
w(s)=
\begin{cases}
4s/t-1,&t/4\le s\le t/2,\\
3-4s/t,&t/2\le s\le3t/4,\\
0,&\text{otherwise},
\end{cases}
\quad
\int w=\frac t4,\quad
\int w^2=\frac t6,\quad
\|w'\|_\infty=\frac4t.
\tag{18}
$$

Writing the stopped process as $dX_s=b_s\,ds+dM_s$, Itô's formula and integration by parts give

$$
0=\int w'\|X_s\|_{\rm HS}^2\,ds
+2\int w\langle X_s,b_s\rangle\,ds
+\int w\operatorname{tr}Q_s\,ds+\mathcal M,
\qquad
\mathcal M=2\int w\langle X_s,dM_s\rangle.
\tag{19}
$$

All terms have their stopping indicators. On the event $Y\subset D$ and $\mathcal A_t\le\eta td$, (13), (15), and (17) yield

$$
\begin{aligned}
\int w\operatorname{tr}Q_s\,ds
&\ge td\left(\frac q4-\frac{128\eta}{L}\right),\\
\left|\int w'\|X_s\|_{\rm HS}^2\,ds\right|
&\le32L\eta d,\\
2\left|\int w\langle X_s,b_s\rangle\,ds\right|
&\le\frac{4B}{\sqrt3}\sqrt{L\eta}\,td,\\
\langle\mathcal M\rangle
&\le32768L\eta\,td.
\end{aligned}
\tag{20}
$$

The drift estimate uses Cauchy–Schwarz with $\int w^2=t/6$ and $\int\|X_s\|^2\le8L\mathcal A_t$. The martingale bracket uses the operator bound in (15), not its extensive trace.

If $t\ge1$ and

$$
0<\eta\le
\min\left\{\frac{q}{16c},\quad
\frac{3q^2}{4096B^2L}\right\},
\tag{21}
$$

the two linear errors in (20) together are at most $qtd/16$, and the square-root error is at most $qtd/16$. Equation (19) therefore forces $\mathcal M\le-qtd/8$. The continuous exponential martingale inequality, applied without conditioning on the event, proves

$$
\boxed{
\mathbb P_x\{Y\subset D,\ \mathcal A_t\le\eta td\}
\le
\exp\left[-\frac{q^2}{2^{22}L\eta}\,td\right],
\qquad x\in D,\quad t\ge1.
}
\tag{22}
$$

This is the accumulated noise statement. Its exponent increases linearly with the native duration, with a rank-uniform constant. In particular, (10) and (22) give the same bound for the event $Y\subset D$ and $\mathcal E_{td}\le(\eta t/4-8\log2)d$.

## Paying the scalar weight

The exact chronological trace norm bound expresses the full heat trace through the actual scalar path weight multiplied by $e^{-\mathcal E_{td}}$. On the event $\mathcal A_t>\eta td$, use (10). On its complement, use the unconditional probability (22) and an absolute bound on that same scalar weight.

Since $U\ge0$ and $\|\Phi(y)\|\le4\sqrt2R$ on $D$,

$$
\mathfrak F_{td}(y)\le8d\log2+8\sqrt2\,tdR,
\qquad
|D|(4\pi t/d)^{-9d/2}
\le\left(\frac{eR^2}{18t}\right)^{9d/2}.
\tag{23}
$$

The second estimate uses only the containing ball. Thus, for every $\eta$ in (21),

$$
\begin{aligned}
\operatorname{Tr}e^{-td\mathscr H_D}
\le{}&
e^{d(8\log2-\eta t/4)}
\operatorname{Tr}e^{-td\mathscr L_{td,D}}\\
&+
\exp\left[
d\left(
K_0-\frac92\log t+
\left(8\sqrt2R-\frac{q^2}{2^{22}L\eta}\right)t
\right)\right].
\end{aligned}
\tag{24}
$$

Take $\eta=\varepsilon$ from (3). The exceptional term is at most $e^{-td}$ for every $t\ge1$, because $q^2/(2^{22}L\varepsilon)\ge A_0$. This proves (4), and the stated startup threshold proves (5). No claim has been made that a killed or scalar-weighted bridge preserves an unweighted probability estimate; the whole exceptional scalar weight has instead been paid explicitly.

## Quantitative limitation and next target

The theorem gives a new positive asymptotic time rate, whereas the previous covariance certificate had a threshold decaying as $t^{-4}$. Nevertheless the present constants do not close the scalar well. A nonempty capped annulus has $M_0\ge r_0$. The first entry in (3), together with $c\ge32L$ and $L\ge12r_0$, gives

$$
\boxed{
\frac{\varepsilon}{4}
\le\frac{4r_0^2}{L^3}
\le\frac1{432r_0}.
}
\tag{25}
$$

On the scalar well, $r_0^2$ is close to three and its scalar trace grows at least as $\exp[td(5/4-o(1))]$. Consequently the first term of (4) remains exponentially large there. Equation (25) limits this explicit certificate; it is not an upper bound on the actual energy-defect rate or chronological entropy.

The useful new reduction is now quantitative and time-stable: a sufficient improvement would control the integrated actual defect $\mathcal A_t$ at a rate exceeding $5td$, up to the fixed $8d\log2$ entropy debit, while paying the exceptional scalar weight. Equations (11)–(15) show why any small-defect path must simultaneously suppress a current commutator and maintain a noisy polarization. A sharper estimate on that coupled process, or a source-dependent restriction excluding the well, would address information that the present norm caps do not use. The separate polar-loss note records an exact endpoint loss and a deterministic recurrence obstruction; it does not replace this actual diffusion step.

## Provenance

The own-unit ENTRY was read in full for this batch. Accepted inputs are the full-Fock chronological identity, the actual native bridge representation, the exact polar covariance velocity, and the complete adjoint–Clifford commutator gap. The new derivation is the native-time energy defect, its control of both commutator size and polarization noise, the stopped accumulated estimate, and its fully weighted linear-time heat consequence. No external source, numerical certificate, independent broad review, other research unit, forum, partner material, AGENTS2.md, old-file edit, shared metadata edit or commit was used. The original increasing-rank positive point-spectrum question remains unresolved.
