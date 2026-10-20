# Complete child free division

Date: 2026-10-20. Batch: 069. Status: a uniform numerical division bound for a nine-dimensional free center with an arbitrary complete child operator, and its weighted charge-source extension. The constants require no child spectral gap, finite channel restriction, point projection or limiting absorption estimate. The application to one exact tensor-product channel is complete. The covariant assembly of the actual BFSS hybrid channel remains separate; no full eigenstate capture or numerical physical eigenstate is asserted.

The unit [entry](../ENTRY.md) was read in full. This new estimate addresses the unresolved exterior constant in [finite damping reference construction](finite-damping-reference-construction.md). Its actual source interface is the [fixed-rank weighted current source](fixed-rank-weighted-current-source.md). It does not repeat an earlier numerical certificate or an independent audit.

Complete-child threshold division, including continuous child spectrum and its regularized Hamiltonian source, was already available in [fixed-rank threshold eigenvector source](fixed-rank-threshold-eigenvector-source.md#retained-source-criterion) and [fixed-rank bulk threshold source](fixed-rank-bulk-threshold-source.md#regularized-hamiltonian-source). The contribution here is quantitative: the explicit constant $4$, the charge multiplier constants $9$ and $6$, and the numerical two-weight bound that can be combined with a measured source tail. It does not claim the stronger half-power output moment supplied qualitatively by the earlier $5/2$-weight division theorem.

## Uniform scalar division

Let $T=-\Delta_y/2$ on $\mathbb R^9$, with an arbitrary Hilbert fiber $\mathscr G$. Suppose

$$
u,f\in L^2(\mathbb R^9;\mathscr G),\qquad
(T-e)u=f,\qquad
|y|^2f\in L^2,\qquad e\in\mathbb R.
\tag{1}
$$

The equation may initially be distributional. Then

$$
\boxed{
\|u\|_2\le4\||y|^2f\|_2.
}
\tag{2}
$$

The constant is independent of $e$ and of the fiber dimension. This is a bound for an already square-integrable solution. An arbitrary source with nonzero outgoing radiation does not satisfy its hypothesis.

Write $\Phi(p)=\widehat f(p)$ for the unitary Fourier transform and $s=|p|$. The assumption gives $\Phi\in H^2$ and

$$
\|\Delta_p\Phi\|_2=\||y|^2f\|_2.
\tag{3}
$$

Two elementary Hardy bounds in dimension nine are

$$
\|s^{-1}\nabla\Phi\|_2
\le\frac27\|D^2\Phi\|_2
=\frac27\|\Delta\Phi\|_2,
\qquad
\|s^{-2}\Phi\|_2
\le\frac4{35}\|\Delta\Phi\|_2.
\tag{4}
$$

For the first, apply the ordinary Hardy inequality to each first derivative. For the second, integration by parts with $\operatorname{div}(p|p|^{-4})=5|p|^{-4}$ gives

$$
\|s^{-2}\Phi\|_2\le\frac25\|s^{-1}\nabla\Phi\|_2.
\tag{5}
$$

The Hessian and Laplacian norms agree by Plancherel. These arguments apply componentwise, or directly to the Hilbert-valued norm, and extend by density. Sharp Rellich constants are unnecessary.

If $e\le0$, the Fourier equation and (4) immediately yield

$$
\|u\|_2
\le2\|s^{-2}\Phi\|_2
\le\frac8{35}\|\Delta\Phi\|_2.
\tag{6}
$$

Now suppose $e>0$ and put $k=\sqrt{2e}$. Away from the sphere $s=k$,

$$
\widehat u(p)=\frac{2\Phi(p)}{s^2-k^2}.
\tag{7}
$$

Square integrability forces the trace of $\Phi$ on that sphere to vanish. Indeed $\Phi$ has an $L^2(\mathbb S^8;\mathscr G)$-valued radial trace on every annulus around $k$, and a nonzero trace makes the quotient in (7) nonintegrable. There is no additional $L^2$ solution supported on the measure-zero sphere.

Split momentum space into

$$
\mathcal N_k=\{3k/4<s<5k/4\},
\qquad
\mathcal O_k=\mathbb R^9\setminus\mathcal N_k.
\tag{8}
$$

On $\mathcal O_k$,

$$
\frac1{|s^2-k^2|}\le\frac{25}{9s^2}.
\tag{9}
$$

On each side of $s=k$, the one-dimensional Hardy inequality with zero trace at $k$ gives

$$
\int_{3k/4}^{5k/4}
\frac{\|\Phi(s,\omega)\|^2}{(s-k)^2}\,ds
\le4\int_{3k/4}^{5k/4}
\|\partial_s\Phi(s,\omega)\|^2\,ds.
\tag{10}
$$

No zero boundary condition at the two other endpoints is needed. Since $s+k\ge7k/4$ on this annulus, comparison of its radial weights yields

$$
\int_{\mathcal N_k}
\frac{\|\Phi(p)\|^2}{(s^2-k^2)^2}\,dp
\le
\frac4{49}\frac{5^8}{3^6}
\|s^{-1}\nabla\Phi\|_2^2.
\tag{11}
$$

For example, the coefficient is obtained by bounding $s^8/(s+k)^2$ above by $(5k/4)^8/(7k/4)^2$, applying (10), and bounding the derivative weight $s^6$ below by $(3k/4)^6$. Thus it is independent of the shell radius.

Equations (4), (7), (9), and (11) give

$$
\begin{aligned}
\|u\|_2^2
&\le C_9^2\|\Delta\Phi\|_2^2,\\
C_9^2
&:=
4\left[
\left(\frac{25}{9}\frac4{35}\right)^2
+\frac4{49}\frac{5^8}{3^6}
\left(\frac27\right)^2
\right]\\
&=\frac{25705600}{1750329}<16.
\end{aligned}
\tag{12}
$$

This proves (2), including all real energies and the zero limit. The last rational expression is a new finite arithmetic evaluation of the displayed bound, not a BFSS spectral computation.

## Complete child operator

Let $K$ be any selfadjoint operator on a Hilbert space $\mathscr K$, and consider the strongly commuting tensor sum

$$
\mathcal M=T_y\otimes1+1\otimes K.
\tag{13}
$$

Suppose

$$
u,f\in L^2(\mathbb R^9;\mathscr K),\qquad
(\mathcal M-E)u=f,\qquad
|y|^2f\in L^2,\qquad E\in\mathbb R.
\tag{14}
$$

Then

$$
\boxed{
\|u\|_2\le4\||y|^2f\|_2.
}
\tag{15}
$$

To prove it, represent $K$ by its spectral direct integral. The center multiplication by $|y|^2$, its Fourier transform, and its weak derivatives act on the other factor. Hence Fubini gives, for almost every child spectral value $\lambda$, the hypotheses of (1) with $e=E-\lambda$ and with the corresponding multiplicity fiber. Apply the same constant in (2) to each fiber and integrate its square.

This argument includes all child point and continuous spectrum, arbitrary spectral multiplicity, and arbitrary threshold coincidences. It uses neither the distance from $E$ to a child threshold nor a uniform bound on the number of child eigenvalues. Positivity of $K$ is not needed for (15), although it will be used in the charge normalization below.

## Charge normalization

Assume now that $K=Q_{\rm c}^2\ge0$, where $Q_{\rm c}$ is a selfadjoint child charge. Let $c_1,\ldots,c_9$ be bounded selfadjoint operators satisfying

$$
\{c_i,c_j\}=2\delta_{ij},\qquad
\{Q_{\rm c},c_j\}=0.
\tag{16}
$$

The anticommutation is understood on the child charge domain. It implies that every $c_j$ commutes with $K$. The complete product charge is

$$
S=Q_{\rm c}+\frac1{\sqrt2}\sum_{j=1}^9c_jp_j,
\qquad
S^2=\mathcal M=K+\frac{|p|^2}{2}.
\tag{17}
$$

This fixes the center normalization used in all constants below. Put $r=\langle y\rangle$, and suppose the weak product-channel equations give

$$
(\mathcal M-E)u=SF+G,\qquad
u\in L^2,\qquad
r^2F,\ r^2G\in L^2,\qquad E\ge0.
\tag{18}
$$

No assumption that $SF\in L^2$ is made. It is a charge-form source.

In momentum space define

$$
m(p)=1+K+\frac{|p|^2}{2},\qquad
B(p)=m(p)^{-1/2},\qquad
A(p)=m(p)^{-1/2}S(p).
\tag{19}
$$

Both multipliers have norm at most one. Their bounded momentum derivatives can be estimated uniformly in the complete child spectrum. If $D_1$ denotes the norm of the row map $(v_j)_j\mapsto\sum_j(\partial_jA)v_j$ or its $B$ counterpart, and $D_2$ the norm of the Laplacian multiplier, usable bounds are

$$
\begin{array}{c|ccc}
 &\|\,\cdot\,\|&D_1&D_2\\ \hline
A&1&7/(2\sqrt2)&5\\
B&1&1/2&9/2
\end{array}
\tag{20}
$$

Here is the derivative calculation. Since $\partial_jm=p_j$,

$$
\begin{aligned}
\partial_jB&=-\tfrac12p_jm^{-3/2},\\
\Delta B&=-\tfrac92m^{-3/2}
+\tfrac34|p|^2m^{-5/2},\\
\partial_jA&=(\partial_jB)S+B\,c_j/\sqrt2,\\
\Delta A&=(\Delta B)S-m^{-3/2}c(p),
\qquad
c(p)=\frac1{\sqrt2}\sum_jc_jp_j .
\end{aligned}
\tag{21}
$$

The gradient row of $A$ is bounded by

$$
\frac1{2\sqrt2}+\sqrt{\frac92}
=\frac7{2\sqrt2}.
\tag{22}
$$

The two terms come respectively from $|p|m^{-1}/2$ and the Clifford row $(c_j/\sqrt2)_j$. Because $|p|^2\le2m$, the scalar coefficient in $\Delta B$ is nonpositive, so $\|\Delta B\|\le9/2$. The same first term multiplied by $S$ has norm at most $9/2$, and $\|m^{-3/2}c(p)\|\le1/2$, giving $\|\Delta A\|\le5$. The gradient row of $B$ has norm at most $1/2$. These bounds are valid for all $K\ge0$, including its continuous spectrum.

For either multiplier $D$, the Fourier product rule gives

$$
\|r^2DF\|_2
\le\|D\|\|r^2F\|_2
+2D_1\||y|F\|_2
+D_2\|F\|_2.
\tag{23}
$$

Since $|y|\le r^2/2$ and $1\le r^2$, (20) gives the numerical weighted multiplier bounds

$$
\boxed{
\|r^2AF\|_2\le9\|r^2F\|_2,\qquad
\|r^2BG\|_2\le6\|r^2G\|_2.
}
\tag{24}
$$

The constant $9$ rounds up $6+7/(2\sqrt2)$. These are inhomogeneous weights. Replacing $r^2$ by $|y|^2$ in this step would not control the undifferentiated term.

## Charge-source division

Let

$$
w=(\mathcal M+1)^{-1/2}u,\qquad
g=(\mathcal M+1)^{-1/2}(SF+G)=AF+BG.
\tag{25}
$$

The first expression defining $g$ is interpreted in the form dual; the second is a bounded Hilbert-space expression. Equation (18) implies

$$
(\mathcal M-E)w=g.
\tag{26}
$$

Here $w,g\in L^2$ and $r^2g\in L^2$ by (24). The complete-child estimate (15) yields

$$
\|w\|_2\le4\||y|^2g\|_2\le4\|r^2g\|_2.
\tag{27}
$$

Also (26) implies $w\in D(\mathcal M)$, since $\mathcal Mw=g+Ew\in L^2$. Consequently $u\in D((\mathcal M+1)^{1/2})$, and

$$
(\mathcal M+1)^{1/2}u
=(\mathcal M+1)w
=g+(E+1)w.
\tag{28}
$$

Combining (24), (27), and (28) proves

$$
\boxed{
\|(\mathcal M+1)^{1/2}u\|_2
\le
(4E+5)\left(9\|r^2F\|_2+6\|r^2G\|_2\right).
}
\tag{29}
$$

This supplies both the unweighted response and its complete child-plus-center form norm. It does not require differentiation of either source by the child charge.

There is a useful one-source form. If $q\in\mathbb R$ and

$$
(S-q)u=F,\qquad r^2F\in L^2,\qquad q^2\le M,
\tag{30}
$$

then in the weak sense

$$
(\mathcal M-q^2)u=(S+q)F.
\tag{31}
$$

Thus $G=qF$ in (29), giving the explicit band constant

$$
\boxed{
\|(\mathcal M+1)^{1/2}u\|_2
\le C(M)\|r^2F\|_2,\qquad
C(M)=(4M+5)(9+6\sqrt M).
}
\tag{32}
$$

For example $C(1)=135$. This is a numerical tensor-product estimate on the definite band $0\le q^2\le1$, not a numerical estimate for a completed rank-three BFSS exterior.

## Actual BFSS source interface

The actual weighted source theorem supplies Hilbert-valued charge columns with center weight $a+5/2$. It does not directly supply a Hamiltonian Hilbert source $r^2SF$. Equations (24)–(29) address exactly that distinction.

For a genuine global product-channel coefficient with equations

$$
Su-v=F,\qquad Sv-Eu=G,
\tag{33}
$$

the source in its Hamiltonian equation is $SF+G$ and (29) applies. On a fixed physical charge component $Q\psi=q\psi$, the actual corrected transfer is linear for its own $q$, so $v=qu$ and $G=qF$, as in the charge decomposition of the weighted source note. Formula (32) then applies to that component without an extra charge derivative or a second source iteration.

The complete normalized charge orbit remains necessary when converting statements about individual charge components into uniform weighted statements about the entire physical eigenspace. A radial weight is not being assumed to commute with the charge projections.

There is an immediate weight margin at an already admissible exterior source: on $r\ge R$,

$$
\|r^2F\|_2\le R^{-1/2}\|r^{5/2}F\|_2.
\tag{34}
$$

Thus the actual gain $5/2$ exceeds the loss $2$ in (32). This identifies a possible small exterior factor using known charge-source norms, with no child threshold gap or child spectral concentration input. It is not by itself an estimate for the total physical exterior.

Two specific assembly issues remain. The hybrid equation in the weighted source theorem retains its ordinary lateral columns $N_{\rm lat}$ separately. Those columns cannot all be inserted as small $r^{5/2}$ sources of one constant product charge merely because their current contributions cancel after assembly. Moreover, its common finite-row connection produces a covariant charge; a variable projection connection is not automatically the constant $S$ in (17), and different coarse rows can have different complete child Hilbert spaces.

The weighted common-row differences, curvature control and exact interface identities are therefore still needed to turn (34) into a global observation inequality. Simply applying (32) chart by chart and summing would count ordinary first-order cutoff columns whose weighted norms need not be small. The present note makes no such summation.

The established bridge is (15), (29), and (32): complete child spectrum, explicit constants, two center weights, and a valid charge-form source. The unresolved task is the physical hybrid assembly needed to extract a finite observation with a certified positive capture constant. No parent eigenvalue, parent projection, atom-free reference, or numerical BFSS capture constant was used or obtained.
