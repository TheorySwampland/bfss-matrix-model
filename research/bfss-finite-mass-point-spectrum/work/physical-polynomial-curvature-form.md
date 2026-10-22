# Polynomial rank control of the weak curvature form

Batch 77 continuation: the [fixed-rank charge form envelope](physical-charge-form-envelope.md) gives $C_n(q+\sqrt q\,\lVert u\rVert)$ and weighted actual allocation. It complements the polynomial-rank estimate below; no useful rank-uniform strict rate follows.

Batch 76 continuation: [full low-energy curvature compression](low-energy-curvature-compression.md) now tends to zero in operator norm at each fixed rank. The [actual squeeze correction](low-energy-squeeze-compression.md) has a stronger explicit threshold rate, and [quadratic Ward resonance](point-quadratic-ward-resonance.md) gives moment-sensitive physical source bounds. These results do not supply useful uniform rank control for the original mass window.

The signed quadratic part of a physical charge has a polynomial, rather than exponential, rank bound on its weak form. A two-parameter induction also proves infinitesimal relative form boundedness with an explicit polynomial rank cost. This sharpens the quantitative domain input to the primitive-source argument; its powers are still too large to close the natural mass window.

The improvement keeps two pieces of information that the original fixed-rank proof discarded: the leading-one charge comparison, and the common norm budget of the retained core and exterior coefficients. No change to the physical Hamiltonian, frame, complete current or child gauge constraint is made. This is a seventy-fifth-batch derivation, pending independent review.

## Result

Let $h_N$ be the prescribed physical relative Hamiltonian, let $Q=Q_v$ be a physical charge for a real unit spinor, and write $Q=D+M_N$. Put $q_N[u]=\|Qu\|^2$. There are constants $A,B>0$, independent of $N\ge2$ and $0<t\le1$, such that

$$
\boxed{
|M_N[u,u]|
\le AtN\,q_N[u]+Bt^{-4}N^{28}\|u\|^2,
\qquad u\in D(q_N).
}
\tag{1}
$$

Here $M_N[\cdot,\cdot]$ is the signed continuous form, not the absolute-value multiplication form. In particular, taking $t=1$ replaces the earlier estimate $c_N\le C_0^N(1+N^{28})$ by a polynomial bound. The energy coefficient in (1) is only linear in rank, and is kept separate from the larger norm coefficient.

For every $0<\eta\le1$, choosing $t=\eta/(AN)$ after increasing $A\ge1$ gives

$$
\boxed{
|M_N[u,u]|\le\eta q_N[u]+C\eta^{-4}N^{32}\|u\|^2.
}
\tag{2}
$$

The proof uses the accepted [complete one-refinement current](gated-chart-current.md), [common-frame charge estimate](common-frame-connection.md) and [weak form domain](physical-virial-domain.md). It does not infer a positive supersymmetric energy gap from the ordinary bosonic filling bound.

## Quantitative one-step input

Fix $t\in(0,1]$ throughout the induction over the child rank n, and use the same physical root partition and extraction at floor

$$
R_n=\rho t^{-2}n^{14},
\tag{3}
$$

where $\rho$ is one sufficiently large fixed constant. For a compact physical input u, let $a_0u$ be the retained core and let $\eta_j$ be all actual exterior coefficients. Their contraction gives

$$
\|a_0u\|^2+\sum_j\|\eta_j\|^2\le\|u\|^2.
\tag{4}
$$

Each exterior coefficient has two proper physical children of ranks $m_j,k_j\ge1$, with $m_j+k_j=n$, and a free center. Their complete canonical form is $q_{s,j}$. Rank one has no quadratic multiplier.

The exact current identity remains

$$
-3M_n[u,u]+\mathfrak c_{C_n}[u,u]
=-3M_n[a_0u,a_0u]
-3\sum_j M_{s,j}[\eta_j,\eta_j]
+\mathcal E_n[u],
\qquad \|C_n\|\le Cn.
\tag{5}
$$

Every fast, normal, band, original-tail, cutoff and scalar-patch term is included in $\mathcal E_n$. Substitution of (3) into the published all-form budgets gives

$$
\boxed{|\mathcal E_n[u]|
\le Ct\bigl(q_n[u]+\|u\|^2\bigr).}
\tag{6}
$$

The t dependence in (6) is explicit. The dominant normal coefficient is $n^7R_n^{-1/2}=\rho^{-1/2}t$; the largest other cross coefficient is $n^{81/4}R_n^{-3/2}=\rho^{-3/2}t^3n^{-3/4}$. The remaining displayed current coefficients have at least this much smallness for $t\le1$. Their common energy budget is

$$
\mathfrak F_n\le C\left[q_n[u]
+\left(\rho^{-2}t^4n^{-4}+\rho^{-1}t^2n^{-13/2}\right)\|u\|^2\right],
\qquad
\sum_jq_{s,j}[\eta_j]\le C(q_n[u]+\|u\|^2)
\tag{7}
$$

when this coarser bound is used only to estimate $\mathcal E_n$. The slow coefficient $1+n^{14}/R_n=1+\rho^{-1}t^2$ remains uniformly bounded. The finite-step squeeze commutator separately satisfies

$$
|\mathfrak c_{C_n}[u,u]|
\le Cn\,q_n[u]^{1/2}\|u\|.
\tag{8}
$$

For the child energy in the induction, (7) would lose too much information. Use instead the complete charge intertwiner. If $D_\alpha$ denotes the corrected common-frame charge, $D_\alpha^0$ its canonical direct-sum charge and $F$ the actual contraction, then $D_\alpha^0=D_\alpha+K_\alpha$ with $\|K_\alpha\|\le Cn^2/R_n$. The leading-one estimate gives

$$
\begin{aligned}
\left(q_n[a_0u]+\sum_jq_{s,j}[\eta_j]\right)^{1/2}
&\le(1+\kappa_n)q_n[u]^{1/2}+\alpha_n\|u\|,\\
\kappa_n&\le C\rho^{-3/2}t^3n^{-7/4},
\qquad \alpha_n\le C\rho^{-1}t^2n^3.
\end{aligned}
\tag{9}
$$

The additional $K_\alpha F$ term is included in $\alpha_n$. This follows by the triangle inequality in the complete sixteen-charge row; no child spectral equation is used.

Choose $\rho$ so that $\kappa_n\le1/(32n)$ for all $n\ge2$. Young's inequality with parameter $1/(8n)$ then gives

$$
\boxed{
\sum_jq_{s,j}[\eta_j]
\le\left(1+\frac1{4n}\right)q_n[u]
+C_\rho t^4 n^7\|u\|^2.
}
\tag{10}
$$

Indeed $(1+1/(8n))(1+1/(32n))^2\le1+1/(4n)$, and $(1+8n)\alpha_n^2\le C_\rho t^4n^7$. The core energy in (9) is nonnegative and may be dropped here.

## Core and exterior induction

Assume (1) at every proper child rank. Tensoring the child forms with their spectators is valid. A grading before a child's multiplier acts on a different factor and is a self-adjoint unitary commuting with that child's form; splitting that grading into its two eigenspaces preserves the bound. Thus

$$
|M_{s,j}[\eta_j,\eta_j]|
\le At(n-1)q_{s,j}[\eta_j]
+Bt^{-4}(m_j^{28}+k_j^{28})\|\eta_j\|^2.
\tag{11}
$$

The free center contributes no multiplier and only nonnegative energy. Convexity on the allowed integer splits gives

$$
m_j^{28}+k_j^{28}\le(n-1)^{28}+1
\le n^{28}-n^{27}.
\tag{12}
$$

For the last inequality, $(n-1)[n^{27}-(n-1)^{27}]\ge1$ at every integer $n\ge2$.

On the core, $M_n(X)^2=V_B(X)I$ and $V_B(X)\le C|X|^4$. Its support lies inside $|X|\le CR_n$, so

$$
|M_n[a_0u,a_0u]|
\le C\rho^2t^{-4}n^{28}\|a_0u\|^2.
\tag{13}
$$

Choose $B\ge4C\rho^2$. Since $n^{28}/4\le n^{28}-n^{27}$ for $n\ge2$, (4), (11)–(13) imply

$$
\begin{aligned}
|M_n[a_0u,a_0u]|+\sum_j|M_{s,j}[\eta_j,\eta_j]|
\le{}&At(n-1)\sum_jq_{s,j}[\eta_j]\\
&+Bt^{-4}(n^{28}-n^{27})\|u\|^2.
\end{aligned}
\tag{14}
$$

The core and exterior norm costs have been combined using their actual common contraction. Adding both costs separately as unrestricted multiples of $\|u\|^2$ would destroy this gain.

Use (10) in (14). Its energy coefficient is at most $At(n-1)(1+1/(4n))\le At(n-3/4)$, and its new norm term is at most $CA t^5n^8\|u\|^2$. By (8) and another Young inequality,

$$
\frac13|\mathfrak c_{C_n}[u,u]|
\le\frac{At}{4}q_n[u]+\frac{C}{At}n^2\|u\|^2.
\tag{15}
$$

Choose A large enough that the energy term $Ctq_n[u]/3$ from (6) is at most $Atq_n[u]/4$. The complete energy coefficient in (5) is then at most $Atn$. All remaining norm costs are bounded by

$$
C\left(At^5n^8+A^{-1}t^{-1}n^2+t\right)\|u\|^2.
\tag{16}
$$

Since $t\le1$ and $n\ge2$, increasing the fixed B makes (16) at most $Bt^{-4}n^{27}\|u\|^2$. This is exactly the norm reserve left in (14). Equation (5) therefore proves (1) at rank n. The induction starts at rank one with zero multiplier.

All estimates were first applied to compact physical cores, where the exact current is legitimate. Completion gives the same unique weak multiplier form as in the earlier domain theorem, because both extensions agree on that core. This proves (1) for the full physical charge graph domain.

## Bilinear and spectral consequences

Define the positive form and scalar function

$$
F_{N,t}=AtN h_N+Bt^{-4}N^{28},
\qquad f_{N,t}(\lambda)=AtN\lambda+Bt^{-4}N^{28}.
\tag{17}
$$

The two-sided diagonal bound (1) means $-F_{N,t}\le M_N\le F_{N,t}$ as forms. Equivalently, the bounded self-adjoint form sandwich $F_{N,t}^{-1/2}M_NF_{N,t}^{-1/2}$ has norm at most one. Hence

$$
|M_N[u,w]|
\le\|F_{N,t}^{1/2}u\|\,\|F_{N,t}^{1/2}w\|.
\tag{18}
$$

In particular all bounded spectral compressions are well defined, with

$$
\|\mathbf1_{[0,\Lambda]}(h_N)
 M_N\mathbf1_{[0,E_*]}(h_N)\|
\le\sqrt{f_{N,t}(\Lambda)f_{N,t}(E_*)}.
\tag{19}
$$

This is a compression of the weak form; an unrestricted strong multiplier domain is not asserted.

For an actual normalized finite-half-moment point vector of energy E, the strong multiplier is available. Put $R=M_N\psi-Q\psi/3$ and $\ell=\|R\|^2$. The accepted full-eigenspace compression and (18) give

$$
\begin{aligned}
\|F_{N,t}^{-1/2}M_N\psi\|^2&\le f_{N,t}(E),\\
\|F_{N,t}^{-1/2}R\|^2
&\le f_{N,t}(E)-\frac{E}{9f_{N,t}(E)}.
\end{aligned}
\tag{20}
$$

The second line subtracts the same-energy component by spectral orthogonality; it is not an estimate obtained by a triangle inequality. Therefore

$$
\boxed{
\frac{\|\mathbf1_{[0,\Lambda]}(h_N)R\|^2}{\ell}
\le\frac{f_{N,t}(\Lambda)f_{N,t}(E)}{\ell}.
}
\tag{21}
$$

For $E\le E_0$ and $t=1$, this is a polynomial-rank version of the [primitive leakage spectral estimate](stopped-primitive-moment-bootstrap.md). At fixed rank it retains the escape of normalized leakage as $\ell\to\infty$. Across rank, the displayed bound is useful when $\ell$ dominates the stated polynomial numerator. The established lower bound $\ell\gtrsim N^{7/3}$ in the mass window does not do so. No increasing-rank spectral escape or positive-point exclusion follows from (21) alone.

The original resolvent-dilation argument can also use (18) instead of an exponential $c_N$: its weak commutator sandwiches now have explicit polynomial rank constants at fixed nonreal parameter. This improves the quantitative input, while preserving the distinction between resolvent regularity and invariance of the unbounded charge domain under ordinary dilation.

## Scope and provenance

The new result is the conservative polynomial induction, including its tunable energy coefficient and infinitesimal relative form consequence. All one-refinement terms and all physical children are retained. No energy sign is assigned to the stopped quadratic multiplier, and no actual point vector is replaced by a trial or truncated state.

The exact unit entry was reread in full. The forum is closed and there is no partner unit. This proof uses the displayed all-form estimates in the accepted own-unit current and common-frame notes; unchanged derivations were not re-audited. No external source or numerical computation is a premise. The original finite-mass existence question remains unresolved. The next useful improvement would need substantially better natural-scale constants or an additional sign/cancellation mechanism, not merely fixed-rank finiteness of this form.
