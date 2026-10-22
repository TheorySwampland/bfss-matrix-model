# Uniform-time stability of the full oscillator pressure

Every noncommuting tuple supported in at most eight spatial directions has an explicit neighborhood on which the full averaged oscillator pressure is strictly negative at every positive time. The neighborhood needs no positive color-frequency gap. Under the usual BFSS color cap and a positive base commutator energy, a sufficient radius is independent of matrix rank. This strengthens the preceding fixed-time neighborhood, whose convenient curvature bound decayed exponentially at large time. A second application gives explicit neighborhoods of every strict one-sided determinant class even when a perturbation changes its common color kernel.

This is a seventy-fourth-batch derivation, pending independent review. It uses the established [triality deficit](core-triality-oscillator-majorization.md) and [quadratic pressure stability](core-quadratic-pressure-stability.md). All zero modes, all sixteen spinor components and the true averaged transverse matrix are retained. The theorem does not assert that the outgoing physical source is captured by these neighborhoods.

## Exact curvature

Let $D_1,\ldots,D_9$ be self-adjoint matrices on an n-dimensional complex color space. Use

$$
A_D=\sum_i\gamma_i\otimes D_i,
\qquad (L_Dw)_{ij}=D_iw_j-D_jw_i,
\qquad
\mathcal P_c(D)=\tfrac12\operatorname{Tr}\log\cosh(cA_D)
-\operatorname{Tr}\log\cosh(c\sqrt{L_D^*L_D}).
\tag{1}
$$

For $\varphi_c(s)=\log\cosh(c\sqrt s)$, define

$$
f(x)=\frac{\tanh x-x\operatorname{sech}^2x}{x^3},
\qquad f(0)=\frac23,
\qquad b_*=\tanh1-\operatorname{sech}^21>0.
\tag{2}
$$

The exact curvature is

$$
-\varphi_c''(s)=\frac{c^4}{4}f(c\sqrt s).
\tag{3}
$$

The integral representation

$$
f(x)=2\int_0^1v^2\operatorname{sech}^2(xv)
\frac{\tanh(xv)}{xv}\,dv
\tag{4}
$$

shows that f is positive and decreasing. The two positive factors in the integrand are decreasing; for the second, $\tanh u-u\operatorname{sech}^2u\ge0$ follows by differentiating its numerator. That numerator, denoted $b(u)$, is itself increasing because $b'(u)=2u\operatorname{sech}^2u\tanh u\ge0$. Thus

$$
f(x)\ge b_*\quad(0\le x\le1),
\qquad b(x)\ge b_*\quad(x\ge1).
\tag{5}
$$

There is also a factor-four improvement of the earlier triality curvature deficit. For a base b with $b_9=0$, let $\Lambda_b=\sum_i b_i^2$, $M_b=L_b^*L_b$ and $\mathcal C_b=\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2$. Clifford orthogonality and direct multiplication of $(M_b)_{ij}=\delta_{ij}\Lambda_b-b_jb_i$ give

$$
\begin{gathered}
\tfrac12\operatorname{Tr}A_b^4=8\operatorname{Tr}\Lambda_b^2+8\mathcal C_b,
\qquad \operatorname{Tr}M_b^2=8\operatorname{Tr}\Lambda_b^2,\\
\boxed{\mathcal P_c(b)\le-4k_c(K)\mathcal C_b,}
\qquad k_c(K)=\frac{c^4}{4}f(cK),
\qquad K\ge\|A_b\|.
\end{gathered}
\tag{6}
$$

For the second moment of M, its diagonal and cross terms contribute $7\operatorname{Tr}\Lambda_b^2$, while the last sum is $\sum_{i,j}\operatorname{Tr}(b_jb_i^2b_j)=\operatorname{Tr}\Lambda_b^2$. To obtain the displayed inequality, apply the established full concave-function comparison to $\varphi_c(s)+k_c(K)s^2/2$, which is concave on $[0,K^2]$ and vanishes at zero. The exact averaged compression gives $M_b\le K^2I$, so this interval contains both spectra. Subtracting its quadratic terms gives $(k_c/2)(\tfrac12\operatorname{Tr}A_b^4-\operatorname{Tr}M_b^2)=4k_c\mathcal C_b$. The earlier proof retained only the deficit in the compression splitting and did not use the additional concavity deficit in its average. The improvement is valid for every such twice differentiable concave function, not only log cosh.

Unlike the earlier sufficient coefficient $c^4\operatorname{sech}^4(cK)/6$, the exact coefficient satisfies

$$
k_c(K)\sim\frac{c^4}{6}\quad(c\downarrow0),
\qquad
k_c(K)\sim\frac{c}{4K^3}\quad(c\longrightarrow\infty).
\tag{7}
$$

The second relation is what permits a neighborhood independent of c.

## Common neighborhood at every time

After a spatial rotation, write $D=(b_1,\ldots,b_8,Z)$ and $b=(b_1,\ldots,b_8,0)$. Set

$$
z_2=\|Z\|_{\rm HS},\qquad z_1=\|Z\|_1,
\qquad K\ge3\left\|\sum_{i=1}^9D_i^2\right\|^{1/2}>0.
\tag{8}
$$

For $D(s)=(b_1,\ldots,b_8,sZ)$, $|s|\le1$, this K bounds both $\|A_{D(s)}\|$ and $\|L_{D(s)}\|$. Spatial reflection makes $\mathcal P_c(D(s))$ even in s, so its derivative at zero vanishes. The previous trace-Hessian estimate and trace-norm estimate give two simultaneous bounds:

$$
\left|\mathcal P_c(D)-\mathcal P_c(b)\right|
\le\min\{4c^2\tanh^2(cK)z_2^2,\ 16cz_1\}.
\tag{9}
$$

For the second bound, $A_{Ze_9}=\gamma_9\otimes Z$ has trace norm $16z_1$, and $L_{Ze_9}$ has eight copies of the singular spectrum of Z. The two trace Lipschitz costs are therefore $8cz_1$ each. No spectral gap or eigenvalue differentiability of the norm is needed.

Fix $0\le\theta<1$ and assume $\mathcal C_b>0$ and

$$
\boxed{
4K^2z_2^2\le\theta b_*\mathcal C_b,
\qquad
16K^3z_1\le\theta b_*\mathcal C_b.
}
\tag{10}
$$

Then, simultaneously for every $c>0$,

$$
\boxed{
\mathcal P_c(D)
\le-(1-\theta)c^4f(cK)\mathcal C_b<0.
}
\tag{11}
$$

To prove this, first let $cK\le1$. The first bound in (9), $\tanh(cK)\le cK$, and (10) give an error at most $\theta b_*c^4\mathcal C_b\le4\theta k_c(K)\mathcal C_b$. If $cK\ge1$, the second bound in (9) gives at most $\theta b_*c\mathcal C_b/K^3\le4\theta k_c(K)\mathcal C_b$, by (5). Combine either estimate with (6). The two regimes cover every positive time, including their common endpoint.

For a Hilbert–Schmidt-only criterion, $z_1\le\sqrt n\,z_2$ yields the sufficient condition

$$
z_2\le\min\left\{
\frac{\sqrt{\theta b_*\mathcal C_b}}{2K},
\frac{\theta b_*\mathcal C_b}{16\sqrt n\,K^3}
\right\}.
\tag{12}
$$

This is an actual neighborhood of every fixed noncommuting eight-direction tuple. Indeed, keep any one missing direction of that base. The projection of a nearby full-nine tuple onto the other eight directions still has commutator square bounded below, its K stays bounded above, and its omitted component tends to zero. Hence strict versions of (10) hold on a sufficiently small neighborhood. Arbitrary perturbations of the original eight components are included by evaluating $\mathcal C_b$ at the projected new tuple, rather than freezing the old base without an error estimate. No common kernel or positive-frequency multiplicity is fixed during the perturbation.

The zero-point excess follows by dividing (11) by c and taking $c\to\infty$. The elementary scalar limit $c^{-1}\log\cosh(ca)\to|a|$ applies to every finite list of eigenvalues, including zeros. Thus

$$
\operatorname{Tr}|L_D|-\tfrac12\operatorname{Tr}|A_D|
\ge\frac{(1-\theta)\mathcal C_b}{K^3}>0.
\tag{13}
$$

Here $|L_D|=(L_D^*L_D)^{1/2}$. This is a consequence at zero temperature; the finite-temperature statement (11) is stronger.

## Actual adjoint scaling

Let $d=N^2-1$, $D_i=\operatorname{ad}_{y_i}$ on traceless color matrices, and

$$
c=t\sqrt{d/N},\qquad
\tau(y)=\left\|\sum_i y_i^2\right\|^{1/2}
\le\frac{M_0}{\sqrt N}.
\tag{14}
$$

Choose a real unit spatial vector n, put $y_n=\sum_i n_i y_i$ and $b_i=y_i-n_i y_n$, and define

$$
\zeta=\|y_n\|_{\rm HS},
\qquad U_b=\frac d{2N}\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2>0.
\tag{15}
$$

The exact adjoint Hilbert–Schmidt identity and its trace-norm consequence give

$$
\mathcal C_{\operatorname{ad}b}=\frac{4N^2}{d}U_b,
\qquad z_2^2=2N\zeta^2,
\qquad z_1\le\sqrt{2Nd}\,\zeta.
\tag{16}
$$

The valid common bound is $K=6M_0/\sqrt N$. Substitution into (10) gives the exact sufficient conditions

$$
\zeta^2\le\frac{\theta b_*N^2}{72dM_0^2}U_b,
\qquad
\zeta\le\frac{\theta b_*N^3}{864\sqrt2\,d^{3/2}M_0^3}U_b.
\tag{17}
$$

Since $d<N^2$, the simpler, rank-independent conditions

$$
\boxed{
\zeta^2\le\frac{\theta b_*}{72M_0^2}U_b,
\qquad
\zeta\le\frac{\theta b_*}{864\sqrt2\,M_0^3}U_b
}
\tag{18}
$$

imply (17) for every $N\ge2$. Formula (11), $cK\le6tM_0$ and monotonicity of f therefore prove

$$
\boxed{
\frac{\mathcal P_c(y)}d
\le-4(1-\theta)t^4f(6tM_0)U_b
\qquad(t>0).
}
\tag{19}
$$

The favorable rate is asymptotic to $-8(1-\theta)t^4U_b/3$ at small t and to $-(1-\theta)tU_b/(54M_0^3)$ at large t. These limits describe the displayed upper bound, without claiming the true pressure has the same asymptotics. For fixed positive lower bound on $U_b$ and fixed $M_0$, (18) admits a positive omitted-direction radius uniformly in rank and time.

The direction may be chosen using the original nine-by-nine Gram and commutator matrices. Set

$$
G^y_{ij}=\operatorname{Re}\operatorname{Tr}(y_i y_j),
\qquad
J^y_{ij}=\sum_k\operatorname{Re}\operatorname{Tr}
([y_i,y_k]^*[y_j,y_k]),
\qquad \mathcal C_y=\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2.
\tag{20}
$$

Then $\zeta^2=n^{\mathsf T}G^yn$ and $U_b=d(\mathcal C_y-n^{\mathsf T}J^yn)/(2N)$. This retains the loss of commutator energy in the omitted direction. Smallness of the smallest spatial Gram eigenvalue alone is insufficient when the corresponding projected tuple is nearly commuting.

## Local heat consequence and unresolved capture

On the already defined translated native Dirichlet tube, the full interacting heat bound is

$$
\frac1d\log\operatorname{Tr}e^{-td\mathscr H_\Omega}
\le\frac{\eta^2}{t}-\log2+\frac{\mathcal P_c(y)}d
+t\left[12\epsilon|y|
+\frac{2M_{\rm tube}^2\eta^4}{\epsilon}+8\sqrt2\eta\right].
\tag{21}
$$

At centers satisfying (18), substitute (19) directly in (21). The pressure contribution then remains favorable at every heat time; there is no additional frequency-time restriction from this comparison. The native tube parameters and all other error terms keep their original restrictions. In particular, increasing t can still enlarge the full quartic, translation and boundary costs in (21).

The theorem removes the earlier exponentially shrinking pressure-neighborhood radius and allows arbitrarily small or zero color frequencies. It does not prove concentration of an actual low-energy source near a spatially deficient tuple. The recently controlled cone $V_B/r^4\le A/N$ supplies neither (18) nor a lower bound on its projected $U_b$. The original coherent covariance, native cover and uncovered fallback still require their own estimates. Neither an exact massive eigenstate sequence nor exclusion of such a sequence follows from this local pressure result alone.

## A strict comparison with a changing kernel

The same mechanism also treats a full-nine base B satisfying the strict [one-sided determinant criterion](core-averaged-pressure-determinant.md), with coefficient $\kappa=8h(a)-2h(-b)>0$. Write

$$
\mathcal C_B=\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2>0,
\qquad B_2^2=\sum_i\|B_i\|_{\rm HS}^2,
\qquad z^2=\sum_i\|Z_i\|_{\rm HS}^2,
\qquad D=B+Z.
\tag{22}
$$

Choose K to bound the spin and wedge norms on both paths $sB$ and $B+sZ$, $0\le s\le1$, and require also $K\ge\|\sum_iB_i^2\|^{1/2}$. For example, the valid common value

$$
K=3\left[
\left\|\sum_i B_i^2\right\|^{1/2}
+\left(\sum_i\|Z_i\|^2\right)^{1/2}
\right]
\tag{23}
$$

uses operator norms in the last sum. The column-operator triangle inequality and the established spin/wedge row bounds justify this value. The old strict determinant deficit gives $\mathcal P_c(B)\le-\kappa c^4f(cK)\mathcal C_B/4$.

There need not be a vanishing first derivative at B. Instead the full trace Hessian, as a quadratic form in arbitrary matrix tuples E, has the bound $|D^2\mathcal P_c(X)[E,E]|\le8c^2\tanh^2(cK)\sum_i\|E_i\|_{\rm HS}^2$ on these paths. Its bilinear norm has the same bound by the spectral theorem for this real symmetric Hessian. Integrating along $sB$ from $D\mathcal P_c(0)=0$, then using Taylor's formula along $B+sZ$, gives

$$
\left|\mathcal P_c(B+Z)-\mathcal P_c(B)\right|
\le4c^2\tanh^2(cK)z(2B_2+z).
\tag{24}
$$

The trace-norm bound is independently

$$
\left|\mathcal P_c(B+Z)-\mathcal P_c(B)\right|
\le C_Lc\sqrt n\,z,
\qquad C_L=8+6\sqrt2.
\tag{25}
$$

Indeed $\|A_Z\|_1\le\sqrt{16n}\|A_Z\|_{\rm HS}=16\sqrt n\,z$ and $\|L_Z\|_1\le\sqrt{9n}\|L_Z\|_{\rm HS}=6\sqrt{2n}\,z$. The trace Lipschitz factors are $c/2$ and c respectively. This argument does not require Z to have a missing spatial direction.

For $0\le\theta<1$, the conditions

$$
\boxed{
16K^2z(2B_2+z)\le\theta\kappa b_*\mathcal C_B,
\qquad
4C_LK^3\sqrt n\,z\le\theta\kappa b_*\mathcal C_B
}
\tag{26}
$$

therefore imply

$$
\boxed{
\mathcal P_c(B+Z)
\le-\frac{(1-\theta)\kappa c^4}{4}f(cK)\mathcal C_B<0
\qquad(c>0).
}
\tag{27}
$$

The proof is the same two-regime comparison: (24) pays at $cK\le1$, and (25) pays at $cK\ge1$. The zero-point deficit is at least $(1-\theta)\kappa\mathcal C_B/(4K^3)$.

This result applies in particular to the previous actual rank-six three-block Pauli tuple, whose coefficient is $8-8\log2-2\log3>0$ and whose common color kernel is nontrivial. Every sufficiently small arbitrary Hermitian perturbation, including one that mixes the blocks and removes that kernel, obeys (27). No continuity claim for the relative curvature operator across the zero eigenvalues is needed: the one-sided hypothesis is used only at B, and the full uncompressed pressure is compared directly at $B+Z$. The stronger assertion that the determinant inequality itself persists at every parameter is not established by (27).

Any base with a complete concave-function comparison also satisfies this theorem with $\kappa=4$. The second-moment identities in (6) hold for arbitrary nine-direction tuples; only their use of the complete concave comparison required a qualifying base. The common value (23) bounds all spectra needed in that argument. In particular, this applies to the [new orthogonal-coset class](core-orthogonal-coset-pressure.md), including its full-nine tuples with arbitrarily large matrix rank and nontrivial common color kernels.

For the actual adjoint representation, let b and y be the original matrix tuples, assume both $\tau(b),\tau(y)\le M_0/\sqrt N$, and put $\varepsilon=|y-b|_{\rm HS}$, $U_b=U(b)>0$. The cap is convex because $\tau$ is the column-operator norm, so $K=6M_0/\sqrt N$ is valid on both paths. Substitution of the adjoint identities into (26) shows that the rank-independent conditions

$$
\boxed{
\varepsilon(2|b|_{\rm HS}+\varepsilon)
\le\frac{\theta\kappa b_*}{288M_0^2}U_b,
\qquad
\varepsilon\le
\frac{\theta\kappa b_*}{216\sqrt2\,C_LM_0^3}U_b
}
\tag{28}
$$

are sufficient. Explicitly $B_2=\sqrt{2N}|b|_{\rm HS}$, $z=\sqrt{2N}\varepsilon$, and $\mathcal C_B=4N^2U_b/d$. The exact conditions contain the respective extra factors $N^2/d$ and $N^3/d^{3/2}$ on the right, both at least one; dropping them gives (28). The resulting full-nine rate is

$$
\boxed{
\frac{\mathcal P_c(y)}d
\le-(1-\theta)\kappa t^4f(6tM_0)U_b
\qquad(t>0).
}
\tag{29}
$$

Thus a family of qualifying bases with fixed positive lower bound on $U_b$ and bounded $|b|_{\rm HS},M_0$ has a positive full-tuple perturbation radius uniform in rank and time. Changing or removing its color zero modes is permitted. These neighborhoods still require a separate actual source observation before entering a global exclusion argument.

## Source and execution

The exact entry was reread in full, and the previous batch is substantive progress. The forum remains closed and there is no partner unit. The exact curvature already appears in the triality note; the new step uses the complete majorization and exact second moments to improve its coefficient by four, then combines it with two complementary perturbation bounds to obtain one all-time neighborhood and its rank-independent adjoint normalization. The same bounds with their actual first derivative retained extend every strict determinant class across changing color kernels. The proof is the displayed scalar and finite-dimensional trace argument, using the accepted local heat interface. No external source, numerical eigenvalue computation or unproved spectral gap is used as a premise.
