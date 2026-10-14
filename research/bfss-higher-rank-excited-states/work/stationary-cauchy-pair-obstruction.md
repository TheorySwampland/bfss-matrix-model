# Stationary Cauchy-pair obstruction

Date: 2026-10-14. Batch: 043. Status: an exact trace-normalization identity, an elementary elliptic counterexample, and a source-to-boundary compatibility criterion. These results do not evaluate the compatibility defect of the particular BFSS Poisson jet. The unit [ENTRY](../ENTRY.md) was read in full.

## Physical question

Let $P_h=\mathbb H_h-E$ and let $\mathcal P_h$ be the physical approximate Poisson map of [the stationary contact construction](stationary-contact-poisson-map.md). Its residual is $r_h=P_h\mathcal P_ha=O_{L^2}(h^3)$. Use the complete physical Cauchy trace

$$
\mathcal T_hu=(\gamma u,\gamma h\nabla_nu).
\tag{1}
$$

The second component is the actual conormal, with density, gauge, and frame terms restored. Multiplying it by $h/2$ recovers the unscaled Green row used in that construction. Both rows in (1) include the full fast complement.

The [local stationary correction](local-stationary-schur-correction.md) supplies an exact local solution $Z_ha=\mathcal P_ha-\mathcal R_hr_h$, with complete trace change $O(h^{3/2})$. The sharper high-fast trace change is $O(h^{5/2})$. These are upper bounds for a changed Cauchy pair. Exact preservation of the pair is the separate problem

$$
P_hw=-r_h,\qquad \mathcal T_hw=0,
\tag{2}
$$

with polynomially bounded norms on a fixed slab. Smallness of $r_h$ does not imply solvability of (2) in that class.

## Coefficient normalization

Let $S_h=\mathcal T_h\mathcal P_h$ on a chosen Hilbert source space, and suppose a bounded left inverse $\Gamma_h$ obeys $\Gamma_hS_h=I$. Write the trace of an exact corrected map as

$$
K_h=\mathcal T_hZ_h=S_h+E_h.
$$

If $\|\Gamma_hE_h\|<1$, the coefficient-normalized exact map is $\widetilde Z_h=Z_h(I+\Gamma_hE_h)^{-1}$. Its full trace satisfies the exact algebraic identity

$$
\boxed{
\mathcal T_h\widetilde Z_h-S_h
=(I-S_h\Gamma_h)E_h(I+\Gamma_hE_h)^{-1}.
}
\tag{3}
$$

Thus $\Gamma_h\mathcal T_h\widetilde Z_h=I$ preserves the selected input coefficient. It preserves the complete prescribed pair only if the right side of (3) vanishes. For the Hilbert left inverse $\Gamma_h=(S_h^*S_h)^{-1}S_h^*$, the operator $S_h\Gamma_h$ is the orthogonal projection onto $\operatorname{Ran}S_h$, and (3) is precisely the remaining perpendicular trace defect. Restriction to a finite-dimensional microlocal source space does not alter this identity.

## Fixed-slab counterexample

The obstruction already occurs for a rank-one input to a constant-coefficient Hermitian two-channel operator. Fix $\nu,k,L>0$ and set

$$
P_h=
\begin{pmatrix}
-h^2\partial_s^2/2-\nu^2/2&0\\
0&-h^2\partial_s^2/2+k^2/2
\end{pmatrix},
\qquad -L<s<L.
\tag{4}
$$

The first channel is propagating and the second is elliptic. For $a\in\mathbb C$, define

$$
\mathcal P_ha(s)=
\binom{e^{i\nu s/h}a}{h^3e^{i\nu s/h}a}.
\tag{5}
$$

Every fixed semiclassical derivative of this field is bounded uniformly by $C|a|$, and

$$
P_h\mathcal P_ha=
\binom{0}{\tfrac12(k^2+\nu^2)h^3e^{i\nu s/h}a}.
\tag{6}
$$

Extraction of the first channel's value at $s=0$ is an exact left inverse of its source trace. The exact corrected field $Z_ha=(e^{i\nu s/h}a,0)^t$ preserves that coefficient exactly. Its elliptic value and conormal rows differ from those of (5) by $(-h^3a,-i\nu h^3a)$.

An exact solution preserving both prescribed rows must instead have elliptic component

$$
u_Q(s)=\frac{h^3a}{2}
\left[
\left(1+\frac{i\nu}{k}\right)e^{ks/h}
+\left(1-\frac{i\nu}{k}\right)e^{-ks/h}
\right].
\tag{7}
$$

It grows exponentially on a fixed slab. Consequently no polynomially bounded exact family can preserve the full pair in (5), despite the $O(h^3)$ residual and the one-dimensional source space.

More quantitatively, if an exact elliptic component has $L^2(-L,L)$ norm at most $Ch^{-N}$, its coefficients in $Ae^{ks/h}+Be^{-ks/h}$ obey

$$
|A|+|B|\le C' h^{-N-1/2}e^{-kL/h}.
\tag{8}
$$

Indeed, the diagonal entries of its two-by-two $L^2$ Gram matrix are $\frac{h}{2k}(e^{2kL/h}-e^{-2kL/h})$, while its off-diagonal entries are $2L$. Its smallest eigenvalue is bounded below by $c h e^{2kL/h}$ for small $h$. Equation (8) follows. Thus the elliptic trace change required by polynomial boundedness is at least

$$
h^3\sqrt{1+\nu^2}\,|a|-O(h^{-N-1/2}e^{-kL/h}).
\tag{9}
$$

Local analytic existence of the solution (7) therefore does not resolve the required uniform problem.

## Boundary compatibility

The scalar half-line model gives an exact residual formula. Put

$$
P_{Q,h}=-\frac{h^2}{2}\partial_s^2+\frac{k^2}{2},
\qquad s\ge0,
\qquad D=u(0),\quad N=hu'(0).
$$

Every bounded homogeneous solution has $N=-kD$. If a sufficiently decaying approximate field has residual $r=P_{Q,h}u$, integration against $e^{-ks/h}$ yields

$$
\boxed{
m_h:=N+kD=\frac2h\int_0^\infty e^{-ks/h}r(s)\,ds.
}
\tag{10}
$$

For every admissible exact correction, its trace change satisfies $\delta N+k\delta D=-m_h$. Therefore the minimum Euclidean distance of the prescribed pair from the admissible graph is

$$
\boxed{
\operatorname{dist}\bigl((D,N),\{(d,-kd)\}\bigr)
=\frac{|m_h|}{\sqrt{1+k^2}}.
}
\tag{11}
$$

Preserving $D$ forces $\delta N=-m_h$. The source norm gives

$$
|m_h|\le\sqrt{\frac{2}{kh}}\,\|r\|_{L^2}.
\tag{12}
$$

The loss $h^{-1/2}$ is sharp. For

$$
u_h(s)=A_h\frac{s}{h}e^{-ks/h},
\qquad A_h=\sqrt{\frac2k}\,h^{5/2},
\tag{13}
$$

one has $P_{Q,h}u_h=A_h k e^{-ks/h}$, $\|P_{Q,h}u_h\|_2=h^3$, and $(D,N)=(0,A_h)$. Hence the mandatory trace change is of order $h^{5/2}$. The exact same-pair solution is $A_h\sinh(ks/h)/k$, again exponentially large on a fixed positive interval. An independent propagating exact component can be added to give a unit-sized source without changing this obstruction.

For a general well-posed elliptic boundary problem, the same structure is expressed by its actual Dirichlet-to-Neumann map $\Lambda_h$. If $R_{D,h}$ is the actual zero-Dirichlet inverse with the other boundary conditions fixed, then

$$
m_h=N_hu_{\rm app}-\Lambda_hD_hu_{\rm app}
=N_hR_{D,h}r_h.
\tag{14}
$$

An exact admissible trace change must obey $\delta N-\Lambda_h\delta D=-m_h$. Formula (14) requires that the approximate field satisfy those same other boundary conditions. For the BFSS complement coupled to retained fields, the graph includes that coupling; one cannot substitute the scalar homogeneous graph independently of the retained field.

Residual size alone supplies no nonzero lower bound: if $u_{\rm app}=u_{\rm exact}+w$ and $w$ has zero complete Cauchy trace, then $r_h=P_hw$ is removable without changing either row. The quantity that can force a change is the nonzero boundary compatibility functional such as (10) or (14), rather than $\|r_h\|$ by itself.

## Exact support obstruction

There is a further conditional obstruction specific to complete physical traces. Suppose the prescribed two rows vanish on a nonempty open subset of the incoming section, and the exact elliptic equation is required on a connected neighborhood containing both that subset and a nonzero part of the prescribed trace. Elliptic Cauchy uniqueness followed by unique continuation forces any matching exact solution to vanish on that connected neighborhood. A nonzero pair of this kind is therefore incompatible even without a norm bound.

This condition can arise from the actual compact fast cutoff in a physical reconstruction. It applies only if the zero-trace annulus lies inside the domain where both exact matching and the exact equation are required. It does not apply when those requirements are restricted entirely to the cutoff-one interior. The physical domain and trace support must be specified before invoking it.

## Consequence

For the specified BFSS family, the residual correction and a bounded coefficient left inverse provide an exact local solution with a quantitatively nearby pair. They do not alone preserve the original full pair. The additional quantity to determine is its component outside the actual polynomially admissible Cauchy range. Formula (3) identifies the defect left by coefficient normalization; (10)--(14) show how an actual boundary source map can measure a forced correction. No nonzero value of that compatibility defect for the particular BFSS jet is established here.
