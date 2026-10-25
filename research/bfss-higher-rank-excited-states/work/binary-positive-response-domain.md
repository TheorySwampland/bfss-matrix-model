# Binary positive response domain

Date: 2026-10-25. Batch: 104. The [entry](../ENTRY.md) was read fully. The actual nonreal response of a positive child point state lies in the full force-multiplier domain, without a spatial cutoff. The response norm is $O(\eta^{-1/2})$, its equation error is $O(\eta^{1/2})$, and its full multiplier norm is $O(\eta^{-7/2})$. Every polynomial spatial moment and weighted derivative is finite. The proof uses the physical charge factorization, the positive-energy reduced limiting absorption estimate, and the actual force/potential relation. It keeps the entire output outside the selected point space, including the embedded continuum. These deductions await independent review.

## Statement and source

Write

$$
H=H_2=-\frac12\Delta+U+V_F,
\qquad \rho=\langle B\rangle,
\qquad F=\nabla U,
\qquad
\mathcal M=\frac14\bigl(|F|^2+V_F(F)\bigr).
\tag{1}
$$

Let $E$ range over a fixed finite set of actual positive child eigenvalues, and let $P_E=\mathbf1_{\{E\}}(H)$ retain the whole physical eigenspace and center Clifford spectator. Set

$$
S_E=(1-P_E)\mathcal MP_E,
\qquad
X_{E,\eta}=(H-E-i\eta)^{-1}S_E,
\qquad 0<\eta\le\eta_0\le1.
\tag{2}
$$

The [positive eigenfunction theorem](su2-positive-eigenfunction-decay.md) gives finite rank and Schwartz range of $P_E$. Thus $S_E$ is a finite-rank Schwartz source. All norms below are operator norms from its finite input space to the complete physical child Hilbert space. Constants may depend on the fixed set of eigenvalues, source seminorms and displayed weights, but not on $\eta$.

The same conclusions hold for any fixed finite-rank Schwartz source $S_E$ with $P_ES_E=0$. In particular they apply to $S_E=(1-P_W)\mathcal MP_E$ for a finite point window $P_W$ containing $P_E$. No projection is inserted in the multiplier output after constructing the response.

For every $s\ge0$,

$$
\boxed{
\begin{aligned}
\|\rho^sX_{E,\eta}\|&\le C_s\eta^{-(s+1/2)},\\
\|\rho^s\nabla X_{E,\eta}\|
+\|\rho^s\sqrt U\,X_{E,\eta}\|
&\le C_s\eta^{-(s+1)},\\
\|\rho^s U X_{E,\eta}\|
+\sum_{|\alpha|=2}\|\rho^s\partial^\alpha X_{E,\eta}\|
&\le C_s\eta^{-(s+3/2)},\\
\|\rho^sF X_{E,\eta}\|&\le C_s\eta^{-(s+2)},\\
\|\rho^s\mathcal M X_{E,\eta}\|&\le C_s\eta^{-(s+7/2)}.
\end{aligned}}
\tag{3}
$$

The uncut response therefore belongs to $D(H)\cap D(\mathcal M)$ and in fact has Schwartz range for each $\eta>0$. Its exact equation and remainder are

$$
(H-E)X_{E,\eta}=S_E+i\eta X_{E,\eta},
\qquad
\boxed{\|(H-E)X_{E,\eta}-S_E\|\le C\eta^{1/2}.}
\tag{4}
$$

The powers in (3) are sufficient upper bounds, not claimed sharp asymptotics. A Hilbert-space boundary value at $\eta=0$ is not asserted.

## Unweighted response and physical charge

The [positive continuous-channel estimate](su2-continuous-channel.md), equation (1), gives for every $s_0>1/2$ a uniform bound on

$$
\rho^{-s_0}(H-E-i\eta)^{-1}P_{\rm c}\rho^{-s_0},
\tag{5}
$$

where $P_{\rm c}$ removes the entire point spectrum. The other point eigenvalues have a positive distance from each fixed $E$ by the established local finiteness of the complete positive point spectrum. The zero eigenspace is also separated from $E>0$. Thus the remaining point contribution to the scalar resolvent pairing is uniformly bounded. Since $P_ES_E=0$ and $\rho^{s_0}S_E$ is bounded, (5) proves

$$
\|S_E^*(H-E-i\eta)^{-1}S_E\|\le C.
\tag{6}
$$

There is no weighted regularity assumption on $P_{\rm c}S_E$: the weights in (5) are paired directly with the original Schwartz source. The other-point bound uses an ordinary point separation, not a gap in the full spectrum.

The resolvent optical identity and (6) give

$$
\eta X_{E,\eta}^*X_{E,\eta}
=\operatorname{Im}\bigl(S_E^*(H-E-i\eta)^{-1}S_E\bigr),
\qquad
\|X_{E,\eta}\|\le C\eta^{-1/2}.
\tag{7}
$$

Choose one actual unit-spinor charge $D$. The authorized [charge-domain theorem](../input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains` and `alg:symbol`, at the adopted 2026-09-24 version and commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, gives its self-adjoint maximal realization on the physical space and

$$
D^2=H,
\qquad
\|[D,f](B)\|=\frac{|\nabla f(B)|}{\sqrt2}
\tag{8}
$$

for real scalar $f$. The square identity follows from the closed single-charge form identity in that lemma. Bounded scalar Lipschitz multipliers preserve $D(D)$ by its maximal-domain description. All weights below are radial, so preserve gauge invariance.

Write $z=E+i\eta$ and choose $\omega=\sqrt z$ with positive real and imaginary parts. On the fixed positive energy set,

$$
|\omega|\asymp1,
\qquad \operatorname{Im}\omega\asymp\eta.
\tag{9}
$$

Suppressing $E,\eta$ temporarily, define

$$
Y_+=(D+\omega)X,
\qquad Y_-=(D-\omega)X.
$$

Because $X\in D(H)=D(D^2)$, these are actual charge-domain vectors, and

$$
(D-\omega)Y_+=S_E,
\qquad (D+\omega)Y_-=S_E,
\qquad X=\frac{Y_+-Y_-}{2\omega}.
\tag{10}
$$

Moreover

$$
\|DX\|^2
=E\|X\|^2+\operatorname{Re}\langle X,S_E\rangle
\le C\eta^{-1},
\qquad \|Y_\pm\|\le C\eta^{-1/2}.
\tag{11}
$$

Equations (7) and (11) are understood on each input vector and then uniformly on the finite input unit sphere.

## Polynomial weight from a charge resolvent

Fix $s>0$. Choose a smooth nonnegative function $\chi$, zero below one and one above two. For $L\ge1$, set

$$
v(B)=\chi(\rho/L)(\rho/L)^s,
\qquad
v_N(B)=\frac{Nv(B)}{N+v(B)},
\qquad N\ge1.
\tag{12}
$$

The bounded weights $v_N$ increase to $v$ and obey

$$
|\nabla v_N|\le\frac{c_s}{L}(1+v_N),
\qquad
\|v_NS_E\|\le\frac{c_s}{L}\|\rho^{s+1}S_E\|,
\qquad
\rho^s\le c_sL^s(1+v).
\tag{13}
$$

The source estimate uses the support $\rho\ge L$ and $v_N\le v$; its exponent is intentionally more than needed. The derivative estimate follows from the product rule and remains uniform under the rational truncation. In particular each $v_N$ has bounded first derivatives and is an admissible multiplier in (8).

For either pair $(Y,\zeta)=(Y_+,\omega)$ or $(Y_-, -\omega)$, equation (10) gives

$$
(D-\zeta)v_NY=v_NS_E+[D,v_N]Y.
$$

Since $D$ is self-adjoint, $\|(D-\zeta)^{-1}\|\le|\operatorname{Im}\omega|^{-1}$. Therefore

$$
\|v_NY\|
\le\frac{\|v_NS_E\|}{\operatorname{Im}\omega}
+\frac{c_s}{L\operatorname{Im}\omega}
\bigl(\|Y\|+\|v_NY\|\bigr).
\tag{14}
$$

Choose $L=\max\{1,2c_s/(\operatorname{Im}\omega)\}$. Absorb the last term. The source term in (13) is then bounded independently of $\eta$, while (11) is $O(\eta^{-1/2})$. Monotone convergence gives

$$
\|(1+v)Y_\pm\|\le C_s\eta^{-1/2},
\qquad
\|\rho^sY_\pm\|\le C_s\eta^{-(s+1/2)}.
\tag{15}
$$

Finally (10) proves the first line of (3), including its uniform operator meaning. This argument retains the favorable unweighted estimate (11). Applying a weighted resolvent bound directly to the entire source would instead lose an unnecessary additional half power of $\eta$.

## Weighted kinetic and bosonic graph

All polynomial moments of $X$ are now finite. Apply ordinary IMS to $wX$, first with $w=\rho^t$ times a compact outer cutoff, where $t\ge0$. The equation in (4), the bound $\|V_F(B)\|\le C\rho$, and $\operatorname{Re}z=E$ give

$$
\begin{aligned}
\frac12\|\nabla(wX)\|^2+\|\sqrt U\,wX\|^2
={}&\operatorname{Re}\langle wX,wS_E\rangle
+E\|wX\|^2-\langle wX,V_FwX\rangle
+\frac12\|\nabla w\,X\|^2.
\end{aligned}
\tag{16}
$$

The established moments control the right side uniformly as the cutoff is removed. In particular its square root is bounded by a constant times

$$
\|\rho^tX\|^{1/2}\|\rho^tS_E\|^{1/2}
+\|\rho^{t+1/2}X\|
+\|\rho^{\max\{t-1,0\}}X\|.
$$

Equation (15) and Fatou's lemma therefore imply

$$
\boxed{
\|\rho^t\nabla X\|+\|\rho^t\sqrt U\,X\|
\le C_t\eta^{-(t+1)}.
}
\tag{17}
$$

The imaginary part of the spectral parameter contributes nothing to (16). The separate positive kinetic and potential terms are justified by this localized identity rather than assumed from the charge graph norm.

The actual [bosonic graph identity](binary-response-force-domain.md#actual-polynomial-graph-estimate) is, for compactly supported smooth $u$,

$$
\left\|\left(-\frac12\Delta+U\right)u\right\|^2
=\frac14\|\Delta u\|^2+\|Uu\|^2
+\int U|\nabla u|^2
-\frac12\int(\Delta U)|u|^2,
\qquad \Delta U=32|B|^2.
\tag{18}
$$

Together with the linear Yukawa bound this gives

$$
\|Uu\|+\|\Delta u\|
\le C\bigl(\|Hu\|+\|\rho u\|\bigr).
\tag{19}
$$

Take $u=\rho^tX$. Its distributional Hamiltonian is

$$
Hu=\rho^t(S_E+zX)
-\nabla\rho^t\cdot\nabla X
-\frac12(\Delta\rho^t)X.
\tag{20}
$$

Equations (15) and (17) bound every term in (20), while $\|\rho u\|\le C_t\eta^{-(t+3/2)}$. To pass (19) to $u$, insert a compact outer cutoff. The new Hamiltonian commutator tends to zero in $L^2$ since $u,\nabla u\in L^2$; local elliptic regularity supplies the compact $H^2$ domain. Thus

$$
\|\rho^tUX\|+\|\Delta(\rho^tX)\|
\le C_t\eta^{-(t+3/2)}.
\tag{21}
$$

The ordinary constant-coefficient $H^2$ identity on $\rho^tX$, followed by the weight product rule and (17), gives the second-derivative part of (3).

## Force multiplier and smooth domain

The actual force relation in [force comparison](binary-response-force-domain.md#force-comparison) is

$$
|F|^2\le8\rho^2U,
\qquad
\|\mathcal M(B)\|\le C(1+\rho^2U).
\tag{22}
$$

The first bound follows from $F_i=2(\tau I-A)B_i$, $A=\sum_iB_iB_i^{\mathsf T}$ and $0\le A\le\tau I$, $\tau=|B|^2$. The second retains the full Clifford norm of the Yukawa map and absorbs its linear $|F|$ contribution into $1+|F|^2$.

Use (17) at $t=s+1$ and (21) at $t=s+2$. This proves the last two lines of (3). In particular

$$
\boxed{
\|X_{E,\eta}\|\le C\eta^{-1/2},
\qquad
\|\mathcal M X_{E,\eta}\|\le C\eta^{-7/2}.
}
\tag{23}
$$

The same argument gives $\|\rho^s\mathcal M_+^{1/2}X_{E,\eta}\|\le C_s\eta^{-(s+2)}$, where $\mathcal M_+$ is the positive part of its finite Hermitian multiplication matrix. This conclusion uses the relation between the force and the quartic potential; treating $\mathcal M$ as an arbitrary degree-six polynomial would only give the weaker power $\eta^{-13/2}$.

For completeness, the equation $-\Delta X/2=S_E+zX-(U+V_F)X$ and the already proved moments imply all weighted second derivatives. Differentiating the equation and applying the same constant-coefficient local elliptic estimate inductively gives every weighted derivative. One sufficient uniform bound is

$$
\sum_{|\alpha|\le k}\|\rho^s\partial^\alpha X_{E,\eta}\|
\le C_{s,k}\eta^{-(s+2k+1/2)},
\qquad s\ge0,\quad k\in\mathbb N_0.
\tag{24}
$$

Indeed two further derivatives cost at most four additional spatial powers because $U+V_F$ has degree four; differentiated coefficients have lower degree. The induction starts with (15) and (17). This deliberately crude continuation is compatible with the stronger first- and second-derivative bounds in (3). Weighted Sobolev embedding then proves Schwartz range. Separately, the resolvent equation iterated against powers of $H$ gives $\|H^jX_{E,\eta}\|\le C_j\eta^{-1/2}$ for every fixed $j$.

Thus $HX_{E,\eta}$ and $\mathcal M X_{E,\eta}$ are bounded operators from the finite input space into the full physical Hilbert space. Their adjoints define the corresponding bounded rows $X_{E,\eta}^*H$ and $X_{E,\eta}^*\mathcal M$ on the respective domains. This supplies the actual-domain products needed for a finite-rank response correction. The derivation uses no spatial truncation of the response and leaves the continuous output intact; it does not by itself prove a propagated point-window approximation or an unregularized inverse.
