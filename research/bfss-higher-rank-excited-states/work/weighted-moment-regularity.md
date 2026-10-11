# Weighted moment regularity

Date: 2026-10-12. Status: an unconditional bounded-field virial identity and an exact frozen-channel obstruction to a multiplet argument. No first-moment theorem for actual BFSS eigenvectors, energy upper bound, or absence theorem is obtained.

## Result

Write the specified physical Hamiltonian as $H=T+V_4+V_F$, with $T=-\Delta/2$, and put

\[
m=9(N^2-1),\qquad a(X)=\sqrt{1+|X|^2}.
\]

Every physical form-domain vector has finite separate energy pieces after multiplication by the weight $a^{-1}$. Consequently every $L^2$ eigenvector satisfies the bounded-field virial identity

\[
\begin{aligned}
\int a^{-1}\langle\psi,(4V_4+V_F)\psi\rangle
={}&\int\left(a^{-1}|\nabla\psi|^2
 -a^{-3}|X\cdot\nabla\psi|^2\right)\\
&-\frac14\int(\Delta^2a)|\psi|^2.
\end{aligned}
\tag{1}
\]

All integrals in (1) are absolutely convergent. Its right side is strictly positive for a nonzero vector. The weight cannot simply be removed: the calculation does not establish the separate unweighted expectations required in [global-matching-identity.md](global-matching-identity.md).

Using the entire positive-energy supersymmetry multiplet does not remove the fast Yukawa cancellation. An exact frozen-channel multiplet below has the same negative fast Yukawa expectation in every one of its 256 states.

## Source and normalization

The supplied [charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex), `prop:square` and `lem:domains`, fixes the normalization and the common physical charge domain. For a unit real spinor $v$,

\[
Q_v^2=H,\qquad
\|Q_v\psi\|^2=q_H[\psi],\qquad
\|[Q_v,f](X)\|=\frac{|\nabla f(X)|}{\sqrt2}
\tag{2}
\]

for a real scalar multiplier $f$. The source is accepted with the authority specified in [input/README.md](../input/README.md), at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.

The [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:fast-line` and `fast:neutral-square`, supplies the common scalar-center fast vacuum used below. No claim about a frozen model is substituted for an actual BFSS eigenfunction.

## Weighted domain premise

At fixed rank the finite matrix multiplier obeys

\[
\|V_F(X)\|\le C_Na(X).
\]

Take $f=a^{-1/2}$. Equation (2) controls the charge norm of $f\psi$ by the original graph norm. First apply the Hamiltonian decomposition to compactly supported radial cutoffs of $f\psi$. Its negative Yukawa part is bounded by $C_N\|\psi\|^2$, uniformly in the cutoff. Taking the cutoff limit and then expanding $\nabla(f\psi)$ gives

\[
\boxed{\int a^{-1}\left(|\nabla\psi|^2+V_4|\psi|^2\right)
 \le C_N\left(q_H[\psi]+\|\psi\|^2\right).}
\tag{3}
\]

Also $\int a^{-1}\langle\psi,|V_F|\psi\rangle\le C_N\|\psi\|^2$. This uses no eigen-equation. In particular, it is not an unweighted moment estimate obtained from positive energy. The more detailed relation between unweighted energy pieces and radial moments is a separate issue.

## Bounded-field virial

Let $H\psi=E\psi$. Local elliptic regularity makes the following compactly supported commutator calculation legitimate. For a radial cutoff $\chi_R$, set

\[
v_R(X)=\chi_R(X)\nabla a(X),\qquad
A_R=\frac12(v_R\cdot p+p\cdot v_R).
\]

These operators preserve the physical gauge constraint. Pairing the eigen-equation against $A_R\psi$ gives $\langle i[H,A_R]\rangle=0$. The local identity is

\[
i[H,A_R]
=p_i\,\partial_i(v_R)_j\,p_j
 -\frac14\Delta\operatorname{div}v_R
 -v_R\cdot\nabla(V_4+V_F).
\tag{4}
\]

For the uncut field $v=\nabla a=X/a$,

\[
\partial_i v_j=\frac{\delta_{ij}}a-\frac{X_iX_j}{a^3},
\qquad
v\cdot\nabla(V_4+V_F)=a^{-1}(4V_4+V_F).
\]

On the escaping cutoff annulus, the additional kinetic coefficients are $O(R^{-1})=O(a^{-1})$ and the scalar coefficients are $O(R^{-3})$. Equation (3) therefore makes every additional term tend to zero. The potential terms converge absolutely by the same estimate. The limit of (4) is precisely (1). No membership in the domain of the uncut dilation generator is assumed.

A direct radial differentiation gives

\[
\Delta^2a
=-(m-1)(m-3)a^{-3}-6(m-3)a^{-5}-15a^{-7}.
\tag{5}
\]

The Hessian of $a$ is positive, and (5) is strictly negative for the physical dimensions. Thus (1) yields the unconditional sign statement

\[
\boxed{\int a^{-1}\langle\psi,(4V_4+V_F)\psi\rangle>0
\quad\text{if }\psi\ne0.}
\tag{6}
\]

There is no contradiction with fast-vacuum cancellation: $4V_4+V_F$ is positive to leading fast order. Neither (1) nor (6) bounds $E$ or supplies an unweighted first moment.

## Full multiplet cancellation

Consider one real color plane joining scalar centers separated by $r e_9$. Let $J^2=-I$ be its color complex structure. The transverse bosonic variable is $q\in\mathbb R^{16}$, and there are 32 real fast fermions. Put $M=J\otimes\gamma^9$. Choose the normalized neutral even spin ground vector $\chi$ satisfying

\[
(iI+M)\theta_f\chi=0,
\]

and the normalized Gaussian

\[
\phi_r(q)=(r/\pi)^4e^{-r|q|^2/2}.
\]

The source fast charge is

\[
E_v^{(r)}=\sum_{i=1}^8\left[
\theta_f(\gamma^iv)\cdot p_i^q
+r\theta_f(\gamma^i\gamma^9v)\cdot Jq_i\right].
\]

Since $p\phi_r=irq\phi_r$, its action is a linear combination of the annihilators $i\theta_f+M\theta_f$. Hence

\[
E_v^{(r)}(\phi_r\chi)=0
\quad\text{for every }v.
\]

The cancellation is quantitatively large:

\[
\langle T_f\rangle=\langle V_f\rangle=4r,
\qquad
V_{Y,f}\chi=-8r\chi.
\tag{7}
\]

Now add an independent abelian slow coordinate $y\in\mathbb R^9$ with sixteen slow Majoranas $\eta$. Using the fast parity $\Gamma_f$, define the frozen-channel charges

\[
D_\alpha^{(r)}=E_\alpha^{(r)}\otimes I
+\Gamma_f\otimes\eta(\gamma^ie_\alpha)(-i\partial_{y_i}).
\]

For $k\ne0$, let $E=|k|^2/2$ and

\[
c_\alpha=\sqrt2\,\eta\left(\frac{\gamma\cdot k}{|k|}e_\alpha\right),
\qquad \{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}.
\]

The full 256-column slow multiplet

\[
\Psi_r(y,q)u=e^{ik\cdot y}\phi_r(q)\chi\otimes u
\]

satisfies all sixteen equations exactly:

\[
D_\alpha^{(r)}\Psi_r=\sqrt E\,\Psi_r c_\alpha.
\tag{8}
\]

Nevertheless its fast compression is

\[
\Psi_r^\dagger V_{Y,f}\Psi_r=-8rI_{256},
\quad
\langle T_f\rangle_{\Psi_r}
=\langle V_f\rangle_{\Psi_r}=4rI_{256}.
\tag{9}
\]

Here the adjoint includes integration over the normalized fast coordinates at fixed $y$.

Thus tracing a complete multiplet does not cancel its Yukawa expectation. The Clifford generators act on the slow fermions and preserve the common fast vacuum. Tracing the full physical fermion fiber would be a different operation.

Equations (8) are generalized plane-wave equations, not $L^2$ equations in $y$. The model also freezes $r$ independently of $y$. It refutes an algebraic inference from the full multiplet equations; it does not disprove a moment theorem for genuine BFSS eigenvectors.

## Symbol limitation and remaining question

For the real full symbols $q_\alpha(X,\xi)$, gamma trace orthogonality gives

\[
\sum_\alpha q_\alpha(X,\xi)^2
=16\left(\frac{|\xi|^2}{2}+V_4(X)\right)I.
\]

Quantizing the square adds the differentiated-coefficient term $16V_F$. In the fast channel this correction has the same size as both positive pieces in (7). The Gaussian derivative has the complex momentum $\xi_q=irq$, so real-symbol positivity cannot be applied to that derivative jet. Consistently, on the physical domain all sixteen unweighted graph norms in (2) are identical.

What remains unresolved is whether the actual global eigen-equation, together with square integrability and all channel matching conditions, forces the first radial moment or the separate unweighted energy expectations to be finite. The full multiplet algebra alone supplies no such proof. Any further argument must add global decay information beyond the common fast vacuum and the weighted estimate (3).
