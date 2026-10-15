# One further physical source gain

## Result

The actual second source has one more native form derivative. For the same form representative $k_\alpha^0$ used in the [second-source theorem](core-diffuse-second-source.md), the complete physical equation can be written

$$
\boxed{
\mathsf A k_\alpha^0=b_{h,\alpha}+e_{h,\alpha},
\qquad
\|b_{h,\alpha}\|_{\mathcal H_{\mathsf A}}\le Ch^{-1/4},
\qquad
\|e_{h,\alpha}\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/8},
\qquad
\|k_\alpha-k_\alpha^0\|\le Ch^{3/4}.
}
\tag{1}
$$

This yields a new physical scale $\mathsf C_h=h^{1/6}\mathsf A$ for the complete raw response:

$$
\boxed{
\|\mathbf1_{(T,\infty)}(\mathsf C_h)k_\alpha\|^2
\le C/T^3+Ch^{5/12}/T+Ch^{3/2},\qquad T\ge1.
}
\tag{2}
$$

Every weak limit of the actual scaled measures has bounded third moment. The preceding $h^{1/4}\mathsf A$ measure therefore concentrates at zero. These estimates are unconditional with respect to $\ell$ and keep the full force, Gauss cancellation, Clifford module and original physical realization.

This is one finite source gain. No arbitrary-order induction is proved, and no limit over the number of source derivatives is taken. On $\ell\to0$, the raw response can still escape every fixed finite $\mathsf A$ band while obeying (2). The result does not force its mass to vanish. This sixty-fifth-batch derivation is pending independent review.

## Actual interface

Keep the original global physical Hamiltonian or its native full Dirichlet realization, with both fermion parities and every spin type. Use

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad\delta=hs,\\
L=-h^2\Delta+V,\quad V=2\Phi+2U,\quad
\Phi=\delta\mathcal J(\mathcal A(y)),\quad\mathsf A=L/h,\\
\Pi=\mathbf1_{[0,\varepsilon]}(L),\quad u\in\operatorname{Ran}\Pi,
\quad\|u\|=1,\quad\varepsilon\le C_0h^{5/3},\quad w=gu,\\
P_\alpha=c(sb e_\alpha),\quad R_\alpha=c(E(y)e_\alpha),
\quad W_\alpha=c(E(\nabla U)e_\alpha),\quad a=6U/x^2,\\
F_j=g h\partial_j u,\quad
(J_\alpha\psi)_j=\sqrt h(\partial_jP_\alpha)\psi,
\quad H_\alpha=J_\alpha^*\mathbf F,\quad r_\alpha=H_\alpha/\sqrt h,\\
k_\alpha^0=-r_\alpha-iW_\alpha w+iaR_\alpha w.
\end{gathered}
\tag{3}
$$

All actual observations and buffers are real gauge-invariant scalars supported in fixed compact interior balanced annuli. There $0<x_-\le x\le\rho$, $s\|\mathcal A(y)\|\le M$ and $|\nabla g|\le Cs$. Constants may depend on the fixed buffers and on the finite collection of operators below, but not on rank. The actual $g$ has only the accepted first weak derivative bound.

The preceding theorem supplies the actual bounds

$$
\begin{gathered}
\|H_\alpha\|\le C\sqrt h,
\quad q_{\mathsf A}[H_\alpha]\le Ch^{3/4},
\quad \|\mathsf Aw\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/4},\\
\|k_\alpha-k_\alpha^0\|\le Ch^{3/4},
\quad \|k_\alpha\|+\|k_\alpha^0\|\le C,\\
q_{\mathsf A}[W_\alpha\psi]
\le Cq_{\mathsf A}[\psi]+Ch^{-1/4}\|\psi\|^2
\end{gathered}
\tag{4}
$$

for compact physical form inputs in an enclosing support. Thus a localized $W_\alpha$ is bounded on $\mathcal H_{\mathsf A}$ and its dual with norm at most $Ch^{-1/8}$.
The accepted buffered ordinary estimate is
$\|\zeta u\|+\|h\nabla(\zeta u)\|+\|h^2\operatorname{Hess}(\zeta u)\|\le C$.
Its auxiliary $\zeta$ can be constructed by the ball average in the preceding theorem; it does not impose a second derivative on $g$.

## Finite source family

Fix a spin label $\alpha$, suppressed in coefficient vectors. Write
$D_j=h\partial_j$, $\pi_j=-ih\partial_j$, $\mathcal A_j=\partial_j\mathcal A$ and
$B_j=(\partial_jb)e_\alpha$.
Define three physical differential expressions,

$$
\begin{aligned}
T_0&=\sqrt h\,s\,c(b(\pi)e_\alpha),\\
T_1&=\sum_jc(\mathcal A B_j)D_j,\\
T_2&=\sum_jc(\mathcal A_jb e_\alpha)D_j.
\end{aligned}
\tag{5}
$$

Their coefficients are gauge equivariant, so they map compact physical inputs to compact physical outputs. The new finite-family estimate is

$$
\boxed{
\|gT_i u\|_{\mathcal H_{\mathsf A}}\le Ch^{1/4},
\qquad i=0,1,2.
}
\tag{6}
$$

The proof below establishes the actual commutator sources for these three expressions. It does not substitute the norm of their principal symbols for an operator estimate with variable coefficients.

## Linear-coefficient quadratic quantization

Two new second-order expressions occur in those commutators. Their left symbols are

$$
F^{(1)}(y,\xi)=\mathcal A(\xi)Db_y(\xi)e_\alpha,
\qquad
F^{(2)}(y,\xi)=\mathcal A(y)b(\xi)e_\alpha.
\tag{7}
$$

Each is linear in $y$ and quadratic in $\xi$. If $O_l$ is its $l$th scalar left-quantized component, let
$T_F=\sum_lc_lO_l$,
$U_{j,l}=\operatorname{Op}_{\rm left}(\partial_{\xi_j}F_l)$ and
$V_{j,l}=\operatorname{Op}(\partial_{y_j}F_l)$.
The $V_j$ have constant coefficients. In both cases the coefficient contraction is
$\sum_j\partial_{y_j}\partial_{\xi_j}F=16N E(\xi)e_\alpha$.
With $D_l^{\rm lin}=16N(E(\pi)e_\alpha)_l$, the exact identities are

$$
\begin{aligned}
O_l^*&=O_l-ihD_l^{\rm lin},\\
[O_l,O_m]&=-ih\sum_j
(U_{j,l}V_{j,m}-U_{j,m}V_{j,l}),\\
T_F^*T_F-\sum_lO_l^*O_l
&=-ih\sum_j\bigl(c(U_j)c(V_j)-U_j\cdot V_j\bigr)\\
&\quad-ih\bigl(c(D^{\rm lin})T_F-D^{\rm lin}\cdot O\bigr).
\end{aligned}
\tag{8}
$$

Here $c(U_j)=\sum_lc_lU_{j,l}$, and similarly for $V_j$. The products in (8) retain their written order. The identities follow by moving the two momentum derivatives across a coefficient linear in $y$; there is no omitted second derivative of that coefficient. The Clifford split then separates the scalar diagonal and the antisymmetric commutator.

For a compact input $\psi$, put
$n=\|\psi\|$, $K_1=\|h\nabla\psi\|$ and
$K_2=\|h^2\operatorname{Hess}\psi\|$.
The constant-coefficient columns satisfy

$$
\|c(V)\psi\|_{\rm col}\le C\sqrt N K_2,
\qquad
\|V\psi\|_{\rm col}\le C\sqrt N K_2,
\qquad
\|c(D^{\rm lin})\psi\|\le CNK_1.
\tag{9}
$$

For $F^{(2)}$, the first bound uses
$\sum_j|\mathcal A_jb(\xi)e_\alpha|^2=18N|b(\xi)e_\alpha|^2$.
For $F^{(1)}$, it uses
$\sum_j|\mathcal A(\xi)(\partial_j\partial b)(\xi)e_\alpha|^2\le CN|\xi|^4$.
These are ordinary Fourier estimates for constant coefficients.

The variable first-order column $c(U)$ requires the collective Clifford integration identity from the preceding theorem. For $F^{(2)}$, its coefficient matrices are
$L_{jk}=\mathcal A\partial_j\partial_kb\,e_\alpha$.
Their collective principal metric obeys
$\sum_jL_j^*L_j\le16\|\mathcal A\|^2NI$;
their total Hilbert–Schmidt norm is at most $C\|\mathcal A\|\sqrt{Nd}$; and their total derivative and divergence norms are at most $CN\sqrt d$.
For $F^{(1)}$, the matrices are
$L_{jk}=\mathcal A_jB_k+\mathcal A_kB_j$.
Their collective metric is bounded by $CN(\|\mathcal A\|^2+x^2)I$, their total Hilbert–Schmidt norm by $CNx$, and their derivative and divergence norms by $CN\sqrt d$.
In both cases the divergence of $L_j$ is $16N E_je_\alpha$.
Applying the integration identity collectively gives the sufficient common bounds

$$
\begin{gathered}
\|c(U)\psi\|_{\rm col}
\le C\sqrt N\bigl(K_1+\sqrt{nK_1}\bigr),\qquad
\|(c(U)^*-c(U))\psi\|_{\rm col}\le Cn,\\
\|U\psi\|_{\rm col}\le C\sqrt N K_1,
\qquad
\|(U^*-U)\psi\|_{\rm col}\le Cn.
\end{gathered}
\tag{10}
$$

The collective metric is used before taking a norm. Summing separate operator norms for the individual $j$ would lose the gain in (10).

The scalar column in (8) is also small. For $F^{(2)}$, it is just $\mathcal A(y)b(\pi)\psi$, so its norm is bounded by $C\|\mathcal A\|K_2$.
For $F^{(1)}$, commuting $\mathcal A(\pi)$ once past $Db_y$ gives a correction $16ihN E(\pi)e_\alpha$. The remaining scalar column satisfies
$\|\pi(Db_y(\pi)\psi)\|\le C\|\mathcal A\|K_2+Ch\sqrt N K_1$.
Thus both cases satisfy

$$
\|O\psi\|_{\rm col}
\le C\|\mathcal A\|K_2+ChNK_1.
\tag{11}
$$

Insert (9)–(11) into the quadratic form of (8), moving $U_j$ to its adjoint on the left. The term containing $D^{\rm lin}$ is bounded by
$ChNK_1\|T_F\psi\|+ChNK_1\|O\psi\|_{\rm col}$.
Absorb the first of these terms. Since
$\|\mathcal A\|^2\le C/N$, $hN\le C\sqrt h$ and $h^2N^2\le Ch$, one obtains

$$
\boxed{
\|\operatorname{Op}_{\rm left}(c(F^{(i)}))\psi\|
\le Ch^{1/4}(n+K_1+K_2),\qquad i=1,2.
}
\tag{12}
$$

This estimate includes the derivatives of the position coefficient. In particular, it does not regard $c(\mathcal A(y)b(\pi))$ as multiplication by a pointwise bounded matrix followed by the Clifford Fourier multiplier $c(b(\pi))$.

## Full first commutator

We use one general cubic contraction estimate. Put $\Gamma_j=\mathcal J(\mathcal A_j)$. For any real one-particle column $(v_j)_j$, let
$S_v=\sum_j\mathcal A_jv_j$.
The Clifford element
$\sum_jc(v_j)\Gamma_j-(i/2)c(S_v)$ is pure Hermitian degree three. Its anticommutator gradient, the full $\Gamma_j$ column, and the rectangular one-adjoint-copy Lie–Clifford bound from the preceding theorem imply

$$
\left\|\sum_jc(v_j)\Gamma_j\right\|
\le C\left(
\|v\|_{\rm op}\sqrt{Nd}
+\|v\|_{\rm HS}\sqrt N+|S_v|
\right).
\tag{13}
$$

This argument does not require $v$ to be a Jacobian. The positivity used to pass from the anticommutator gradient to the cubic operator is
$\sum_p(\{T_3,c_p\}/2)^2=T_3^2+2\tau(T_3^2)I$.

For $T_0$, the kinetic commutator is zero. The coefficient part of $[V,T_0]/h$ is a constant multiple of
$\sqrt h\,s^2 c(\mathcal A(y)b(\pi)e_\alpha)$, controlled by (12), because $\sqrt h s^2\le1$.
The differentiated potential contributes the following three complete types:

$$
\sqrt h\,s\delta\sum_{j,l}
c((\partial_j\partial_l b)e_\alpha)\Gamma_j\pi_l,
\qquad
\sqrt h\,s\sum_{j,l}
c((\partial_j\partial_l b)e_\alpha)(\partial_jU)\pi_l,
\qquad
h\sqrt h\,s\sum_{j,l}
c((\partial_j\partial_l b)e_\alpha)(\partial_j\partial_lV).
\tag{14}
$$

Fixed numerical factors and factors of $i$ in this list are immaterial to its bounds; all three derivative contributions are included.
The first operator has constant coefficients. Its symbol is the derivative of the cubic contraction used in (13), and has norm at most $C\sqrt{Nd}|\xi|$. Its full prefactor times this bound is
$\sqrt h\,s\delta\sqrt{Nd}=N^{-1/2}=O(h^{1/4})$.
For the second, put $L_l=\sum_j(\partial_j\partial_l b)e_\alpha\,\partial_jU$.
Then $\|L\|_{\rm op}\le C$, $\|L\|_{\rm HS}\le C\sqrt N$ and
$|\operatorname{div}L|+\|\partial L\|_{\rm F}\le C\sqrt{Nd}$.
The variable-Clifford integration estimate gives $\|\sum_lc(L_l)\pi_l\psi\|\le C(n+K_1)$, since $h\sqrt N\sqrt{Nd}\le C$.
The relevant contraction for the last term is
$\sum_{j,l}(\partial_j\partial_l b)(\partial_j\partial_lU)=6d b$;
$\partial_j\partial_l\Phi=0$.
It is therefore $O(\sqrt h)$ on the actual input.
Together these estimates give $\|g[\mathsf A,T_0]u\|\le Ch^{1/4}$.

For a general first-order Clifford row $T_L=\sum_jc(L_j)D_j$, the exact full commutator is

$$
[\mathsf A,T_L]
=-2\sum_{j,l}c(\partial_lL_j)D_lD_j
-h\sum_jc(\Delta L_j)D_j
-2is\sum_jc(\mathcal A L_j)D_j
-\sum_jc(L_j)\partial_jV.
\tag{15}
$$

For $T_1$, the first term has symbol proportional to
$F^{(1)}+2F^{(2)}$; for $T_2$, it has symbol proportional to $F^{(1)}$.
Thus (12) handles the actual second derivatives in both cases.
The Laplacians are
$\Delta(\mathcal A B_j)=32N E_je_\alpha$ and
$\Delta(\mathcal A_jb e_\alpha)=0$.
Their contribution is $O(hN)=O(\sqrt h)$ on the actual packet.

For the third term, the coefficient rows are respectively
$M_j=\mathcal A^2B_j$ and
$M_j=\mathcal A\mathcal A_jb e_\alpha$.
Both satisfy, on the fixed support,

$$
\|M\|_{\rm op}\le C h^{1/2},
\quad \|M\|_{\rm HS}\le Ch^{1/4},
\quad
|\operatorname{div}M|+\|\partial M\|_{\rm F}\le Ch^{-1/4},
\quad
\left\|s\sum_jc(M_j)D_j\psi\right\|
\le Ch^{1/4}(n+K_1).
\tag{16}
$$

For the first row the stronger operator bound $C h^{3/4}$ is available. The last inequality follows from the variable-Clifford identity: its squared norm before multiplication by $s$ is at most
$C hK_1^2+ChnK_1$.
These derivative bounds use $\sum_j\mathcal A_j^*\mathcal A_j=18NI$ and the full Hessian column of $b$. For example,
$\operatorname{div}(\mathcal A\mathcal A_jb)=-50N b$, using $\mathcal A E=-2b$; only its norm is needed.

Finally, (13) bounds the Yukawa part of the last term in (15). For $v_j=\mathcal A B_j$, its contribution after multiplication by $\delta$ is $O(\sqrt h)$; for $v_j=\mathcal A_jb e_\alpha$, it is $O(h^{1/4})$.
The scalar force parts are
$c(\mathcal A Db(\nabla U)e_\alpha)$ and
$c(\mathcal A(\nabla U)b e_\alpha)$, of norms at most $C\|\mathcal A\|^2$ and $C|b e_\alpha|$, respectively. They are $O(\sqrt h)$ and $O(h^{1/4})$.
Every term of (15) has therefore been retained and bounded, giving

$$
\boxed{
\|gT_i u\|\le Ch^{1/4},
\qquad
\|g[\mathsf A,T_i]u\|\le Ch^{1/4},
\qquad i=0,1,2.
}
\tag{17}
$$

The norm bound for $T_0$ is its constant-coefficient Fourier estimate; that for $T_1$ is the preceding source estimate; and that for $T_2$ follows from the same variable-Clifford identity with
$\|L\|_{\rm op}\le C\|\mathcal A\|$,
$\|L\|_{\rm HS}\le C$ and derivative and divergence norms at most $CN$.

## Native form return

The scalar form product identity closes the finite family without introducing a new charge domain. At fixed rank it applies first on the interior smooth core and then by local regularity and form closure:

$$
q_{\mathsf A}[gT_i u]
=\operatorname{Re}\langle g^2T_i u,
T_i(Lu/h)+[\mathsf A,T_i]u\rangle
+h\bigl\||\nabla g|T_i u\bigr\|^2.
\tag{18}
$$

The estimates in (17) are local, using an outer $H^2$ buffer equal to one near the support of $g$.
They apply homogeneously to $Lu/\varepsilon$, which remains in the original spectral subspace. Hence the first source $T_i(Lu/h)$ is no larger than $C\varepsilon h^{-3/4}$ in local norm, and the commutator source is $O(h^{1/4})$.
The first pairing is therefore $O(h^{1/2})$, while the cutoff term is at most
$Chs^2h^{1/2}\le Ch$.
This proves (6). There is no assumption that $Q_\alpha$ preserves a native Dirichlet spectral window.

## Multiplication remainder

The differentiated-potential source and the force commutator also contain bounded multiplication remainders. The necessary two one-particle vectors are

$$
m(y)=s\,Db_y(\nabla U)e_\alpha,
\qquad n(y)=s\,\mathcal A E(\nabla U)e_\alpha.
\tag{19}
$$

For either vector, on the fixed support,

$$
|m|\le C,
\quad \|Dm\|_{\rm op}\le Cs,
\quad \|Dm\|_{\rm HS}\le C\sqrt d,
\quad |\Delta m|+\|D^2m\|_{\rm F}\le Cd,
\tag{20}
$$

and the same bounds hold with $n$ in place of $m$. In (20), $D$ denotes ordinary coefficient differentiation, rather than the semiclassical derivative $D_j$ in (5).
For the Hilbert–Schmidt bounds, use the identities
$\|Db\|_{\rm HS}=4\sqrt N x$,
$\|\operatorname{Hess}b\|_{\rm F}\le C\sqrt{Nd}$,
$\|\operatorname{Hess}U\|\le C$ and $\|D^3U\|_{\rm F}\le Cd$.
The Laplacian contractions are multiples of $d s b$ because
$\operatorname{Hess}b:\operatorname{Hess}U=6d b$,
$Db_y(y)=2b$,
$\sum_j\mathcal A_jE(\operatorname{Hess}U\,e_j)e_\alpha=-6d b e_\alpha$ and
$\Delta\nabla U=32dy$.

Apply the variable-Clifford identity to the derivative row of $m$ or $n$. Equations (20) give a local $O(h^{-1/4})$ bound for its contraction with $h\nabla u$.
The terms $h\Delta m$ and $h\Delta n$ are bounded.
Their potential commutators divided by $h$ are bounded as well: a Clifford-linear coefficient has commutator frequency at most $\delta\|\mathcal A\|$, and $\delta\|\mathcal A\|/h\le C$.
The same scalar product identity as (18) proves

$$
\|c(m)w\|_{\mathcal H_{\mathsf A}}
+\|c(n)w\|_{\mathcal H_{\mathsf A}}
\le Ch^{-1/8}.
\tag{21}
$$

For the Yukawa multiplication remainder, put
$T(y)=\sum_jc(B_j)\Gamma_j$ and $M_1=T(y)/N$.
It is linear in $y$ and bounded on the support by the preceding cubic estimate. Its constant derivative contraction has Fourier symbol bounded by $Cs|\xi|$.
Its Clifford degrees are one and three, so its commutator with $\Phi$, divided by $h$, is bounded on the support. This also follows by applying the finite-degree frequency bound to unitary conjugation by $e^{it\Phi}$.
Since $\Delta M_1=0$, (18) gives
$\|M_1w\|_{\mathcal H_{\mathsf A}}\le Ch^{-1/8}$.
Consequently the complete multiplication part of the physical gradient source satisfies

$$
\left\|\sqrt h\,g\sum_j(\partial_jP_\alpha)(\partial_jV)u
\right\|_{\mathcal H_{\mathsf A}}
\le Ch^{3/8},
\qquad
\sum_j(\partial_jP_\alpha)(\partial_jV)
=2s\delta T(y)+2c(m).
\tag{22}
$$

No component of the cubic source is discarded in this estimate.

## Complete gradient source

Choose an outer observation $\zeta=1$ near the support of $g$ and put
$H_\alpha^{\rm out}=J_\alpha^*(\zeta h\nabla u)$.
In the interior where $\zeta=1$, the complete physical source is

$$
\mathsf A H_\alpha^{\rm out}
=-\sqrt h\sum_j(\partial_jP_\alpha)(\partial_jV)u
+\frac{H_\alpha(Lu)}h
+4T_0u-2i\sqrt h\,s^2T_1u.
\tag{23}
$$

Here $H_\alpha(Lu)$ means the same buffered normalized-Jacobian construction applied to the original spectral vector $Lu$. Its local form norm is bounded by $C\varepsilon h^{1/4}$ using the accepted normalized-Jacobian bound, so its contribution after division by $h$ is $O(h^{11/12})$.
The signs and factors in (23) come from
$2\sqrt h\operatorname{Hess}P:D^2=-4T_0$ in $C_\alpha^*\mathbf F$ and from the complete Yukawa coefficient term there. Thus (6), (22) and $\sqrt h s^2\le1$ show that the source in (23), after multiplication by $g$, has physical form norm at most $Ch^{1/4}$.

The actual $H_\alpha=gH_\alpha^{\rm out}$ has the whole cutoff commutator
$[\mathsf A,g]H_\alpha^{\rm out}$.
For a physical charge $S_\beta$, let $M_g=[S_\beta,g]$, with $\|M_g\|\le Ch^{1/4}$.
Then

$$
[\mathsf A,g]H_\alpha^{\rm out}
=S_\beta M_gH_\alpha^{\rm out}
+M_gS_\beta H_\alpha^{\rm out}.
\tag{24}
$$

The first term is $O_{\mathcal H_{\mathsf A}'}(h^{3/4})$.
The second is $O_{L^2}(h^{5/8})$, using the improved outer bound
$q_{\mathsf A}[H_\alpha^{\rm out}]\le Ch^{3/4}$ from (4).
After division by $\sqrt h$, these give respectively $O(h^{1/4})$ and $O(h^{1/8})$ in the form dual. Hence

$$
\boxed{
\mathsf A r_\alpha=b_{r,\alpha}+e_{r,\alpha},
\qquad
\|b_{r,\alpha}\|_{\mathcal H_{\mathsf A}}\le Ch^{-1/4},
\qquad
\|e_{r,\alpha}\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/8}.
}
\tag{25}
$$

In particular, a derivative of the actual cutoff is never assigned a new form derivative. Its contribution remains in the weaker error space.

## Complete force source

The coefficient identity $\mathcal A b=E(\nabla v)$, with $U=s^2v$, gives
$W_\alpha=s^2c(\mathcal A b e_\alpha)$.
Differentiating it once identifies the complete derivative contraction in the force commutator:

$$
[\mathsf A,W_\alpha]u
=-2s^2(T_1+T_2)u-32R_\alpha u-2ic(n)u.
\tag{26}
$$

Equations (6), (21) and the accepted position form bound show that
$g[\mathsf A,W_\alpha]u$ has physical form norm at most $Ch^{-1/4}$.
The remaining cutoff term in $[\mathsf A,W_\alpha]w$ is exactly
$-2h\,c(E(\operatorname{Hess}U\,\nabla g)e_\alpha)u$.
It is $O_{L^2}(h^{3/4})$ by the operator norm of $\operatorname{Hess}U$ and the first derivative bound on $g$.

Now write
$\mathsf A(W_\alpha w)=W_\alpha\mathsf Aw+[\mathsf A,W_\alpha]w$.
The first term has form-dual norm at most $Ch^{1/8}$ by (4): the localized $W_\alpha$ multiplier costs $h^{-1/8}$, while $\mathsf Aw$ is $O(h^{1/4})$ in that dual. Therefore

$$
\boxed{
\mathsf A(W_\alpha w)=b_{W,\alpha}+e_{W,\alpha},
\qquad
\|b_{W,\alpha}\|_{\mathcal H_{\mathsf A}}\le Ch^{-1/4},
\qquad
\|e_{W,\alpha}\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/8}.
}
\tag{27}
$$

The last term in $k_\alpha^0$ has the accepted actual source
$\mathsf A(aR_\alpha w)=6iaP_\alpha w+O_{\mathcal H_{\mathsf A}'}(h^{1/4})$.
Here $aP_\alpha w$ has bounded physical form norm. Combining it with (25) and (27) proves the full equation (1), including the force and position contributions. The physical Gauss cancellation is already present in the exact normalized-Jacobian source (23); no unprojected covariant contraction replaces it.

## Spectral consequence

For a nonnegative operator $A$, if $Af=b+e$ with $b\in\mathcal H_A$ and $e\in\mathcal H_A'$, the spectral theorem gives

$$
\|\mathbf1_{(R,\infty)}(A)f\|^2
\le \frac{2}{R^3}q_A[b]
+\frac{C}{R}\|e\|_{\mathcal H_A'}^2,
\qquad R\ge1.
\tag{28}
$$

The first term uses one form derivative of the actual source $b$. It is the additional information absent from the preceding $L^2$ source estimate.
Apply (28) to (1), set $R=T h^{-1/6}$ and add the squared norm of $k_\alpha-k_\alpha^0$. This proves (2).

Define the actual measure

$$
\eta_{h,\alpha}(E)
=\|\mathbf1_E(h^{1/6}\mathsf A)k_\alpha\|^2.
\tag{29}
$$

It is asymptotically tight as $h\to0$. To obtain the third-moment statement, fix $T<\infty$ and apply $\mathsf A^{1/2}$ to the spectral truncation of (1). One obtains

$$
\|(h^{1/6}\mathsf A)^{3/2}
\mathbf1_{[0,T]}(h^{1/6}\mathsf A)k_\alpha^0\|
\le C+C(T+\sqrt T)h^{5/24}.
\tag{30}
$$

The form-regular source contributes $h^{1/4}\|\mathsf A^{1/2}b_{h,\alpha}\|\le C$.
The dual source on $\mathsf A\le T h^{-1/6}$ contributes at most
$h^{1/4}\sqrt{T h^{-1/6}(1+T h^{-1/6})}\,h^{1/8}$, which is bounded by the displayed error.
Continuous compactly supported truncations of $t^3$ give the same bound. At each fixed truncation the norm difference between $k_\alpha$ and $k_\alpha^0$ tends to zero; then one passes to a weak limit and increases the truncation. Thus no form or operator domain for the original $k_\alpha$ is inferred.

At the preceding scale, for every fixed $\delta>0$ and sufficiently small $h$,

$$
\|\mathbf1_{(\delta,\infty)}(h^{1/4}\mathsf A)k_\alpha\|^2
\le C\delta^{-3}h^{1/4}+C\delta^{-1}h^{1/2}+Ch^{3/2}
\longrightarrow0.
\tag{31}
$$

Therefore every bounded continuous test at that old scale converges to its value at zero times $\|k_\alpha\|^2$, up to a vanishing error.

## Remaining boundary

The higher source estimate is based on the finite family (5) and its explicitly bounded first commutator. A further step would require new bounds for the commutators of the form-regular source in (1). The argument does not supply them automatically, does not bound constants uniformly in the number of commutators, and does not establish an arbitrary fixed $h^\delta\mathsf A$ scale.

On the conditional branch $\ell\to0$, the accepted fixed-band escape still holds. A nonzero mass could therefore remain at physical energies diverging more slowly than $h^{-1/6}$, or in the finite-moment distribution (29). The negative branch's new actual conclusion that active annihilators kill the raw response asymptotically places it in the active vacuum; that conclusion was communicated during this batch and is not used to prove (1). It supplies no positive physical gap for the remaining inactive amplitude by itself.

The common positive-potential observation still has
$\mathcal E_h=\widehat\mu_h(\nu^{-2})+o(1)$.
Uniform physical form multipliers pass the new norm-tight scale to the actual scalar and quadratic angular responses by the accepted spectral-split argument. Neither this coupling nor the present finite source gain proves that the common raw defect vanishes. The original finite-mass point-spectrum problem and observation lower bound remain open.

## Provenance

The new derivation is the actual variable-coefficient quadratic quantization (7)–(12), the complete finite commutator and native form return (13)–(18), the multiplication and whole-cutoff source control (19)–(27), and the lower physical scale with third-moment constraint (28)–(31). One existing helper derived the quantized coefficient estimates and the finite source closures while the complete physical source and spectral consequence were assembled in parallel. Coordination with the negative branch used messages about the actual active-vacuum conclusion and the new physical scale; no partner local or linked derivation was read. No external source, numerical research calculation, additional helper, other research unit or excluded batch material was used. Accepted earlier proofs were not re-audited.

## Sixty-sixth-batch continuation

The sixty-sixth-batch [vacuum source](core-diffuse-vacuum-source.md) completes one further finite weak source step, obtaining scale $h^{1/8}\mathsf A$, a limiting fourth moment and the actual next-source vacuum constraint on finite bands. Fixed-energy escape remains possible.
