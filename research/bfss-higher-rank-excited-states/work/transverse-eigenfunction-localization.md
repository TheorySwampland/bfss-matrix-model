# Transverse eigenfunction localization

Date: 2026-10-12. Status: a new estimate for eigenfunctions of the actual physical BFSS operator, with a cutoff proof below; not independently reviewed. No absence theorem or unrestricted radial moment theorem is claimed.

## Result

Fix a finite rank $N\ge2$. Write

\[
H_N=-\frac12\Delta+V_4(X)I+V_F(X),\qquad
r=|X|,\quad s=\sqrt{1+r^2},\quad U(X)=\frac{V_4(X)}s.
\]

There is a constant $a_N>0$, independent of the eigenvalue, such that every physical $L^2$ eigenfunction $H_N\psi=E\psi$ satisfies

\[
\boxed{e^{a_N U}\psi\in L^2.}
\tag{1}
\]

More precisely, for normalized $\psi$,

\[
\int (1+U)e^{2a_NU}|\psi|^2\le C_{N,E},
\qquad
\int s^{-1}e^{2a_NU}
\bigl(|\nabla\psi|^2+V_4|\psi|^2\bigr)\le C_{N,E}.
\tag{2}
\]

The estimate requires no prior separate kinetic, quartic, Yukawa, or radial moments. It is a transverse estimate: in a regular commuting valley it has the fast Gaussian scale $\exp(c r|Y|^2)$; on a cone uniformly separated from the commuting locus it gives $\exp(c r^3)$ integrability. It leaves the slow radial decay inside the valleys unresolved.

The operator and closed physical form are those of the supplied threshold paper, [Section 1, equations `eq:model-charge` and `eq:model-form`](../input/openai/threshold-bound-state/sections/01-introduction.tex), with the square identity in [Section 2, Proposition `prop:square`](../input/openai/threshold-bound-state/sections/02-algebra.tex), at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The proof uses these accepted operator identifications, finite-dimensional polynomial bounds, and eigenfunction localization. It does not substitute a channel Hamiltonian for $H_N$.

## Polynomial estimate

For constants depending only on $N$ and the fixed normalization,

\[
\|V_F(X)\|\le c_Nr,\qquad
0\le V_4(X)\le b_Nr^4,\qquad
|\nabla V_4(X)|\le d_Nr\sqrt{V_4(X)}.
\tag{3}
\]

The last inequality follows directly by writing $V_4$ as a positive constant times the squared norm of the quadratic commutator map $\mathcal C(X)=([X_i,X_j])_{i<j}$: its derivative has norm at most a constant times $r$. It is valid also where $V_4=0$.

Since $|\nabla s|\le1$, equations (3) imply

\[
|\nabla U|
\le\frac{|\nabla V_4|}{s}+\frac{V_4}{s^2}
\le k_N\sqrt{V_4},
\qquad |\nabla U|^2\le K_NV_4.
\tag{4}
\]

Here $V_4/s^2\le\sqrt{b_N}\sqrt{V_4}$ was used. Choose $a_N>0$ with $K_Na_N^2\le1/2$.

## Initial weighted domain estimate

Set $\rho=s^{-1/2}$. Local elliptic regularity makes an eigenfunction smooth on compact sets. Gauge averaging permits the physical weak eigen-equation to be tested against arbitrary compactly supported test functions, so the usual local differential equation and integration by parts apply. All multipliers used below are gauge invariant and preserve the physical subspace.

For a real compactly supported Lipschitz multiplier $g$, the exact eigenfunction localization identity is

\[
\frac12\|\nabla(g\psi)\|^2
+\int g^2\langle\psi,(V_4I+V_F-EI)\psi\rangle
=\frac12\int|\nabla g|^2|\psi|^2.
\tag{5}
\]

It follows first for smooth multipliers and then by local approximation. Let $g=\rho\chi_R$, where $\chi_R$ is a radial cutoff equal to one on $r\le R$, supported on $r\le2R$, with $|\nabla\chi_R|\le C/R$. Since $r\rho^2\le1$ and $|\nabla\rho|$ is bounded, (3) and (5) give

\[
\frac12\|\nabla(\rho\chi_R\psi)\|^2
+\int V_4\rho^2\chi_R^2|\psi|^2
\le C_{N,E}\|\psi\|^2
\]

uniformly for $R\ge1$. Fatou's lemma and the product rule yield

\[
\int s^{-1}\bigl(|\nabla\psi|^2+V_4|\psi|^2\bigr)<\infty.
\tag{6}
\]

This step does not assume the moments that it proves. It supplies precisely the integrability needed to remove spatial cutoffs at each fixed exponential truncation in the next step.

## Exponential estimate

For $L>0$, define the Lipschitz weights

\[
F_L=\min(a_NU,L),\qquad g_L=\rho e^{F_L}.
\]

At fixed $L$, equations (4) and (6) show that $g_L\psi$, $\nabla(g_L\psi)$, $\sqrt{V_4}g_L\psi$, and $|\nabla g_L|\psi$ are square integrable. The absolute Yukawa integral is finite because $r\rho^2\le1$ and $F_L\le L$. Thus $g_L\psi$ lies in the separate kinetic/quartic form domain and in the closed physical charge form domain. Applying (5) first to $g_L\chi_R$ and then taking $R\to\infty$ is justified by (6); cutoff derivative terms tend to zero. This gives (5) for $g_L$ without assuming integrability of the final untruncated weight.

Using the elementary bound

\[
\frac12|\nabla(\rho e^{F_L})|^2
\le e^{2F_L}\bigl(|\nabla\rho|^2+\rho^2|\nabla F_L|^2\bigr),
\]

together with $|\nabla\rho|^2\le1/4$, equation (4), and the choice of $a_N$, one can discard the nonnegative kinetic term in (5) to obtain

\[
\int \left(\frac12U-C_0\right)e^{2F_L}|\psi|^2\le0,
\qquad C_0=c_N+E+\frac14.
\tag{7}
\]

Here the negative Yukawa contribution obeys $\rho^2V_F\ge-c_NI$, and $E\rho^2\le E$. The positive BFSS energy assumption is not otherwise used; $E\ge0$ follows from the specified operator.

On $U>4C_0$, the coefficient in (7) is at least $U/4$. On its complement, $e^{2F_L}\le e^{8a_NC_0}$ uniformly in $L$. Consequently,

\[
\int_{U>4C_0}Ue^{2F_L}|\psi|^2
\le4C_0e^{8a_NC_0}\|\psi\|^2.
\tag{8}
\]

The complementary region has bounded $U$ and bounded exponential weight. Monotone convergence as $L\to\infty$ proves the first estimate in (2), hence (1).

Returning to (5), its right-hand side is bounded uniformly in $L$ by a constant times

\[
\int(1+U)e^{2F_L}|\psi|^2.
\]

The negative potential contribution has the same bound. Therefore $\|\nabla(g_L\psi)\|$ is uniformly bounded. Fatou's lemma and the product rule, again using (4) and (8), prove the weighted derivative estimate in (2).

## Geometric meaning

On any fixed closed cone on which $V_4(X)\ge\delta r^4$, one has $U\ge(\delta/\sqrt2)r^3$ for $r\ge1$. Equation (1) therefore gives cubic-exponential integrability on that cone. This is a restriction of the global weighted estimate, not an Agmon estimate requiring boundary data on an artificial angular boundary.

In a regular singleton chart, let the separated commuting centers have size $r$ and let $Y$ denote coordinates normal to the commuting manifold after removing gauge directions. On a compact set of separated center shapes and for $|Y|\le\varepsilon r$ with sufficiently small fixed $\varepsilon$, the transverse Hessian is positive and

\[
c r^2|Y|^2\le V_4(X)\le C r^2|Y|^2.
\]

Thus $U$ is comparable to $r|Y|^2$, which is the fast oscillator's Gaussian exponent. The constants need not remain uniform when center shapes approach a further cluster face; equation (1) itself remains global and requires no chosen cluster partition.

The fast vacuum is concentrated where $|Y|\asymp r^{-1/2}$ and hence $U=O(1)$. Equation (1) places no increasing radial weight on that part of the wavefunction. It therefore cannot be used to infer $\int r|\psi|^2<\infty$, exponential radial decay, or absence of positive embedded eigenvalues.

## First moment criterion

If the additional first spatial moment

\[
\int s|\psi|^2<\infty
\tag{9}
\]

holds, take $g=\chi_R$ in (5). The Yukawa bound (3) gives, uniformly in $R$,

\[
\frac12\|\nabla(\chi_R\psi)\|^2
+\int V_4\chi_R^2|\psi|^2
\le E\|\psi\|^2+c_N\int r|\psi|^2+O(R^{-2})\|\psi\|^2.
\]

Taking the cutoff limit gives finite $\langle T\rangle$ and $\langle V_4\rangle$, while (3) directly gives finite $\langle|V_F|\rangle$. Thus the conditional strict bounds in [global-matching-identity.md](global-matching-identity.md) apply whenever (9) holds. The separate [moment analysis](eigenfunction-moment.md) treats this criterion and genuine exterior spectral gaps in more detail.

The unresolved step for arbitrary embedded BFSS eigenstates is the first radial moment (9), or another estimate sufficient to pass the unweighted global virial limit. The transverse estimate proves actual localization away from valleys but does not resolve this slow-channel question.
