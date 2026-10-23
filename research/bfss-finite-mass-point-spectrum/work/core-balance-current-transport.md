# Actual balance graph coefficient and current transport

**Batch 86 continuation.** The [graph-excess calibration](core-balance-graph-excess-calibration.md) gives a quantitative actual Gaussian variance-mixture comparison from excess above the coefficient $192$. The [endpoint theorem](core-balance-endpoint-rigidity.md) gives native form and output-energy rigidity if that coefficient is attained, and exhibits free physical monogenics preventing a scalar-oscillator contradiction. The actual matching upper coefficient remains unproved.

## Result

The original physical source satisfies two further quantitative constraints. First, the balance variance threshold at $r^2=3$, $U=4$ forces an explicit lower coefficient for its actual balance-image energy:

$$
\boxed{\qquad
\liminf\frac{q_L[B\Psi]}{h^2}\ge192.
\qquad}
\tag{1}
$$

The existing uniform graph upper bound is used only at its original spectral and capped-source scope. No graph control is inferred from $\|B\Psi\|$. An independently proved upper coefficient below $192$ would exclude that well component; the existing bound with an unspecified constant does not.

Second, the actual normal variable $Y=B/\sqrt h$ has a characteristic-function transport equation and a fourth-cumulant identity with the full angular current operator retained. The latter states that its non-Gaussian fourth cumulant is a covariance between $Y^2$ and that current operator, up to a controlled $O(h^{1/4})$ source remainder. Neither the current operator nor its fluctuations are replaced by a scalar.

An exact potential-image energy identity identifies the signed current-force term from batch 84 as an excess of the complete potential-charge row energy. These are batch-85 derivations, pending independent review. They do not establish a small connected conditional fermion defect, a sharp upper graph coefficient or actual well avoidance. The original finite-mass point-spectrum question remains unresolved.

## Exact balance-image inequality

Use the original complete physical form and actual multipliers

$$
\begin{gathered}
h=(N^2-1)^{-1},\qquad
L=-h^2\Delta+2\Phi+2U\ge0,\qquad B=\Phi+2U,\\
\|Q_\alpha f\|^2=q_L[f],\qquad
P_\alpha^2=2UI,\qquad
\{Q_\alpha,P_\alpha\}=2B.
\end{gathered}
\tag{2}
$$

For a normalized compact physical form vector $\Psi$, or an actual native Dirichlet input on a bounded capped annulus, set

$$
e=q_L[\Psi],\qquad u=\langle\Psi,U\Psi\rangle>0,\qquad
b=\|B\Psi\|,\qquad
q_B=q_L[B\Psi],\qquad p_*^2=\sup 2U.
\tag{3}
$$

Here $q_B$ is the actual multiplication-image form energy. Domain membership follows at fixed rank from compact smooth coefficients; any uniform estimate for $q_B$ is a separate premise. An unchanged environment can be retained when the physical factor satisfies (2).

Pair the potential anticommutator with $B\Psi$ and sum all sixteen labels. This gives

$$
\begin{gathered}
R_B=\frac1{16}\sum_\alpha
\operatorname{Re}\langle Q_\alpha\Psi,P_\alpha B\Psi\rangle,
\qquad |R_B|\le p_*b\sqrt e,\\
2b^2=\frac1{16}\sum_\alpha
\operatorname{Re}\langle Q_\alpha B\Psi,P_\alpha\Psi\rangle+R_B,\\
\boxed{\qquad
q_B\ge\frac{(2b^2-p_*b\sqrt e)_+^2}{2u}.
\qquad}
\end{gathered}
\tag{4}
$$

There is an exact positive-square decomposition. Define the real scalar $c_B=(2b^2-R_B)/(2u)$. Then

$$
\boxed{
q_B=\frac{(2b^2-R_B)^2}{2u}
+\frac1{16}\sum_\alpha
\|Q_\alpha B\Psi-c_BP_\alpha\Psi\|^2.
}
\tag{5}
$$

The remainder is orthogonal to the potential row for the real part of its averaged inner product. Equation (5) follows by expanding the square and using $\frac1{16}\sum\|P_\alpha\Psi\|^2=2u$. It retains every outgoing charge component.

If $e=o(h)$ and $b^2=O(h)$, then $R_B=o(h)$. On a shrinking scalar-well component, $u\to4$ and the accepted [physical uncertainty](core-balance-graph-uncertainty.md#scalar-well-capture) gives $\liminf b^2/h\ge8\sqrt6$. Inserting these facts into (4) proves (1). More generally, an actual upper coefficient $\limsup q_B/h^2\le C_{\rm graph}$ implies

$$
\limsup\frac{b^2}{h}\le\sqrt{2C_{\rm graph}},\qquad
\limsup(\mathcal K-\mathcal F)
\le\sqrt{2C_{\rm graph}}-12
\tag{6}
$$

at this well. The second conclusion uses the exact batch-84 current identity and its vanishing source remainder. Thus $C_{\rm graph}<192$ competes with the necessary bound $\mathcal K-\mathcal F\ge8\sqrt6-12+o(1)$. Merely knowing $C_{\rm graph}<\infty$ does not.

## Potential-image energy compensation

Retain exactly the signed current $\mathcal K$ and force $\mathcal F$ defined in [the fourth-moment current note](core-balance-fourth-moment-current.md#actual-density-and-current). Its potential frame is $\mathbf p=s\mathbf b$, $P_\alpha=c(\mathbf pe_\alpha)$, and its Cartesian quadratic coefficient is $N_j=\mathbf p(\partial_j\mathbf p)^{\mathsf T}-(\partial_j\mathbf p)\mathbf p^{\mathsf T}$. Direct expansion of the complete matrix form gives

$$
\boxed{
\frac1{16}\sum_\alpha q_L[P_\alpha\Psi]
=\operatorname{Re}q_L(\Psi,2U\Psi)
+16h\langle r^2\rangle+4h(\mathcal K-\mathcal F).
}
\tag{7}
$$

All terms can be identified without assigning a sign to the current. The scalar derivative term is $h^2\langle\Delta U\rangle=16h\langle r^2\rangle$, because each entry of $\mathbf p$ is harmonic and $\Delta U=16dr^2$. The matrix derivative cross term uses

$$
\frac1{16}\sum_\alpha[P_\alpha,\partial_jP_\alpha]
=\frac i4\mathcal J(N_j),
\qquad
\frac1{16}\sum_\alpha2P_\alpha[\Phi,P_\alpha]
=-\frac{hs}{4}\mathcal J(M_G).
\tag{8}
$$

These are respectively $4h\mathcal K$ and $-4h\mathcal F$ after taking the actual expectation. The conventions for $\mathcal J$ and $M_G$ are exactly those of the preceding note.

The remaining physical form pairing has a controlled original-source bound. If $U\le U_+$ and $g=\|\,|\nabla U|\Psi\|$, the scalar charge product rule gives

$$
\left|q_L(\Psi,2U\Psi)\right|
\le\sqrt e\left(2U_+\sqrt e+2hg\right).
\tag{9}
$$

It is $o(h)$ when $e=o(h)$ and $g=O(1)$. Hence the current-force combination is precisely the excess potential-row energy in (7), up to this controlled term. Its positive potential-row energy is not an additional independent copy of the source energy: the same row also satisfies $Q_\alpha P_\alpha\Psi=2B\Psi-P_\alpha Q_\alpha\Psi$.

## Original source module for transport

The following stronger statements use the original actual capped spectral source, not an arbitrary low-energy vector. Normalize that observation only when its norm stays bounded below. Write

$$
\mathsf A=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,\qquad
Y=B/\sqrt h,\qquad
\|f\|_{\mathcal H}^2=\|f\|^2+q_L[f]/h.
\tag{10}
$$

The accepted [position-energy module](core-diffuse-position-energy.md#actual-input-and-notation) and [vanishing second response](core-diffuse-second-response.md#convention-and-actual-input) give, on the same compact balanced region,

$$
\begin{gathered}
\|S_\alpha\Psi\|+\|YS_\alpha\Psi\|\le Ch^{1/4},\qquad
\|Y\Psi\|_{\mathcal H}+\|Y^2\Psi\|_{\mathcal H}\le C,\\
T_\alpha=[S_\alpha,Y],\qquad
C_\alpha=[Y,T_\alpha],\\
\|T_\alpha f\|\le C\|f\|_{\mathcal H},\qquad
\|C_\alpha f\|\le Ch^{1/4}\|f\|_{\mathcal H},\qquad
[Y,P_\alpha]=-i\sqrt h\,G_\alpha,
\qquad \|G_\alpha\|\le C.
\end{gathered}
\tag{11}
$$

The estimate for $T_\alpha$ is the accepted local sharp first-commutator estimate; the estimate for $C_\alpha$ is its separately proved second-response improvement. $C_\alpha$ in this subsection denotes that Hermitian response, not the normal-spin multiplier. The actual phases $e^{itY}$ preserve this local form space uniformly for bounded $t$, as established in the same response argument. These inputs retain the original global or full native Dirichlet realization.

Define the symmetric current operator

$$
\boxed{
Z=-\frac1{64}\sum_\alpha[T_\alpha,P_\alpha]
=-\frac1{4h}\left(\frac1{16}\sum_\alpha[[Q_\alpha,B],P_\alpha]\right).
}
\tag{12}
$$

It is used on the compact physical form module, without claiming a separate self-adjoint realization. The full expression from batch 84 is retained:

$$
Z=4r^2I-\frac{ihs^2}{32}\sum_I
\{\mathcal J(M_I),\mathscr C_I\}
-\frac s{16}\mathcal J(M_G).
\tag{13}
$$

In particular $\langle Z\rangle=4\langle r^2\rangle+\mathcal K-\mathcal F$. There is a uniform bound $\|Z\Psi\|\le C$: equation $\{S_\alpha,P_\alpha\}=2Y$ gives $\|P_\alpha\Psi\|_{\mathcal H}\le C$, so each $[T_\alpha,P_\alpha]\Psi$ is bounded by (11). This uses the actual source module and the local first-commutator estimate; it does not assert that $Z$ is bounded on the full Hilbert space.

## Characteristic-function transport

Set $F_t=e^{itY}$ and $\varphi(t)=\langle\Psi,F_t\Psi\rangle$. For every bounded interval $|t|\le T_0$, the original source satisfies

$$
\boxed{
\varphi'(t)=-t\,\langle\Psi,F_tZ\Psi\rangle
+O_{T_0}(h^{1/4}).
}
\tag{14}
$$

Here and below the errors are uniform under the original fixed observation and a fixed positive lower bound on its norm. To derive (14), use the exact algebraic identity

$$
\left\{S_\alpha,\frac12\{F_t,P_\alpha\}\right\}
=2YF_t+\frac12[[S_\alpha,F_t],P_\alpha].
\tag{15}
$$

The expectation of its left side is $O(h^{1/4})$, since $P_\alpha$ is bounded and $S_\alpha\Psi=O(h^{1/4})$. Duhamel's formula, the bounded phase action on $\mathcal H$, and the second-response estimate in (11) give

$$
[S_\alpha,F_t]f
=itF_tT_\alpha f+O_{T_0}(h^{1/4}\|f\|_{\mathcal H}),
\qquad
\|[F_t,P_\alpha]\|\le C_{T_0}\sqrt h.
\tag{16}
$$

Apply the first estimate to $\Psi$ and $P_\alpha\Psi$. The remaining commutator $[F_t,P_\alpha]T_\alpha\Psi$ is $O(\sqrt h)$. Substituting into (15), averaging all labels, and using $\varphi'(t)=i\langle YF_t\rangle$ proves (14).

Equation (14) is a current version of a Stein identity. A Gaussian characteristic equation would require replacing its current expectation by a fixed scalar times $\varphi(t)$. No such replacement is proved. The current expectation need not itself be the Fourier transform of a positive measure, because $Z$ need not commute with $Y$.

## Fourth-cumulant transport

The same actual module permits a polynomial test without assuming a norm bound for $Y^3\Psi$ or a form bound for the raw outgoing charge. Let

$$
m_k=\langle\Psi,Y^k\Psi\rangle\quad(1\le k\le4),
\qquad m_4=\|Y^2\Psi\|^2.
\tag{17}
$$

All four moments are finite and uniformly bounded by (11). The potential anticommutator gives $m_1=O(h^{1/4})$. The linear and cubic symmetrized tests yield

$$
\boxed{
m_2=\langle\Psi,Z\Psi\rangle+O(h^{1/4}),
\qquad
m_4=3\operatorname{Re}\langle Y^2\Psi,Z\Psi\rangle
+O(h^{1/4}).
}
\tag{18}
$$

For the cubic identity use (15) with $F_t$ replaced algebraically by $Y^3$. Its commutator is exactly

$$
[S_\alpha,Y^3]
=3Y^2T_\alpha-2YC_\alpha-C_\alpha Y.
\tag{19}
$$

The left-side charge pairing is $O(h^{1/4})$. Indeed pair its $Y^3P_\alpha$ term by moving one $Y$ onto $S_\alpha\Psi$, and pair its $P_\alpha Y^3$ term by moving one $Y$ onto $P_\alpha S_\alpha\Psi$. The remaining factors are bounded: $Y^2\Psi$ is bounded, while $Y^2P_\alpha\Psi=P_\alpha Y^2\Psi+Y[Y,P_\alpha]\Psi+[Y,P_\alpha]Y\Psi$ is bounded using $\|Y\|\le C/\sqrt h$ on the cap and $\|[Y,P_\alpha]\|\le C\sqrt h$. Also $YP_\alpha S_\alpha\Psi=P_\alpha YS_\alpha\Psi+[Y,P_\alpha]S_\alpha\Psi$ is $O(h^{1/4})$.

In the right side of (19), commuting $P_\alpha$ through $3Y^2T_\alpha$ leaves $3Y^2[T_\alpha,P_\alpha]$ plus an $O(\sqrt h)$ expectation. Here $YT_\alpha\Psi=T_\alpha Y\Psi+C_\alpha\Psi$ is bounded by (11). Every term containing $C_\alpha$ has expectation $O(h^{1/4})$: move the outer $Y$ onto $\Psi$ or $P_\alpha\Psi$, and use symmetry of $C_\alpha$ to place it on those bounded form inputs. Thus no derivative of a norm-small remainder is assigned an unproved graph bound. Inserting (12) proves the cubic part of (18).

The actual centered fourth cumulant therefore satisfies

$$
\boxed{
\begin{aligned}
\kappa_4(Y)
&:=\langle(Y-m_1)^4\rangle
-3\langle(Y-m_1)^2\rangle^2\\
&=3\operatorname{Re}\left\langle
(Y^2-m_2)\Psi,(Z-m_2)\Psi
\right\rangle+O(h^{1/4}),\\
|\kappa_4(Y)|
&\le3\sqrt{m_4-m_2^2}\,
\|(Z-m_2)\Psi\|+O(h^{1/4}).
\end{aligned}
}
\tag{20}
$$

The centering error is controlled because $m_1=O(h^{1/4})$ and the moments through order four are bounded. Equation (20) retains the non-Gaussian current fluctuation. In particular, a scalar approximation to $Z$ on the actual source would be a substantive additional input, not a consequence of the quadratic normal-phase energy response.

This cumulant concerns the complete scalar spectral distribution of $Y$ in the spatial source. It is distinct from the conditional connected four-Majorana defect $\mathcal W$ in the earlier Gaussian-defect note. Neither quantity is identified with the other. The present formula does not prove that either is small.

## Domain and remaining coefficient

The graph inequality and energy compensation begin on compact smooth physical vectors and extend by fixed-rank form approximation, with the actual multiplication images retained. The transport argument uses the stronger original module (11) at its established scope. Polynomial tests are first applied at fixed rank, where $Y$ is a bounded smooth multiplier on the compact region; the uniform estimates then move the necessary powers to controlled inputs. No self-adjoint Dirichlet charge, charge invariance of a native spectral interval, or raw-charge form norm is asserted.

The exact positive row decomposition isolates the coefficient needed for exclusion, and the current transport identities isolate the operator fluctuation needed for a Gaussian closure. The existing source estimates bound both only by unspecified constants. Their signs and numerical sizes remain part of the actual physical problem. Consequently these results provide sharper necessary constraints and a further non-Gaussian transport equation, rather than a well-avoidance theorem.

The research-unit entry was reread in full. Accepted inputs are the physical charge algebra, original position-energy source module, proved vanishing second response, and the batch-83 and batch-84 uncertainty and current identities. One focused helper derived the sharp graph row decomposition and the potential-image energy compensation. The characteristic and fourth-cumulant transport are derived here. No other unit, forum, `AGENTS2.md`, old-note edit, shared metadata or commit was used.
