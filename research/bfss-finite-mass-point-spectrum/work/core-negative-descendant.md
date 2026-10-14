# The negative descendant retains the endpoint constraint

## Result

The actual negative-endpoint descendant from [endpoint stability](core-endpoint-stability.md) has three further properties. Its aggregate energy has an explicit leading coefficient. After division by $\sqrt h$, it retains both the negative endpoint equation and the joint multiplication constraint. Its actual Hamiltonian spectral observables at scale $h$ asymptotically match the variable multiplication operator $6\nu_y/x$.

These statements concern the actual global physical Hamiltonian and its native full Dirichlet realization. They do not put the descendant back in the original mass window, and they do not replace a variable energy by a single eigenvalue. The construction is conditional on a negative-endpoint approximation on the enclosing balanced observation; it does not prove that such an approximation occurs or exclude it.

Use the accepted notation

$$
h=d^{-1},\qquad s=\sqrt{d/N},\qquad \delta=hs,
\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),
\quad \|u\|\le1,\quad \varepsilon\le C_0h^{5/3}.
\tag{1}
$$

All scalar observations have compact interior support in a balanced positive-potential region

$$
0<x_-\le x\le x_+,\qquad
\nu_y=\sqrt{2s^2v(y)}\ge\nu_0>0,\qquad
s\|A(y)\|\le K,
\tag{2}
$$

and admit the enclosing scalar cutoffs with first derivatives $O(s)$ used in the preceding theorem. Write

$$
\begin{aligned}
a_\beta&=x^{-1}C_\beta-i\nu_y^{-1}T_\beta,\\
\mathscr C&=f+2x^3V,\qquad
\Phi=x\mathscr C-\nu_y^2,\\
G_\ell&=hJ_\ell-8sI_\ell(y),\qquad
J_\ell=\mathcal J(I_{\rm color}\otimes\ell),\\
I_\ell(y)&=\langle y_p,[y_q,y_r]\rangle,
\qquad \ell=\gamma^{pqr},\quad p<q<r.
\end{aligned}
\tag{3}
$$

There are eighty-four indices $\ell$. For a scalar observation $\chi$ and an enclosing observation $\chi_{\rm out}$, put

$$
z_\ell=\chi G_\ell u,\qquad
v_\ell=h^{-1/2}z_\ell,\qquad
W=\frac{6\nu_y}{x},\qquad
D=\left(\sum_\beta\|\chi_{\rm out}a_\beta u\|^2\right)^{1/2},
\qquad
\tau=\sqrt D+h^{1/6}.
\tag{4}
$$

Assume $D=o(1)$ when an asymptotic assertion is made. The accepted balanced constraint estimates give $\|\chi\mathscr C u\|=O(\sqrt h)$ and $q_L[\chi\mathscr C u]=O(h^2)$, with the same estimates on the required enclosing observations.

The preceding theorem already supplies

$$
\sum_\ell\|z_\ell\|^2\le Ch,\qquad
\sum_\ell q_L[z_\ell]\le Ch^2,\qquad
\left\|\bigl((L-hW)z_\ell\bigr)_\ell\right\|_{-h,L}
\le Ch^{3/2}\tau.
\tag{5}
$$

If $\|\chi u\|\ge b_0>0$, it also supplies a lower bound $ch$ for the row norm for sufficiently large rank. The new conclusions below therefore apply to a row with nonvanishing normalized norm. No relative statement is made for a row whose norm might vanish.

These are fifty-first-batch direct analytic derivations from accepted inputs, pending independent review. No external reference or numerical computation is used in the proofs. An exploratory helper calculation that supplies no accepted conclusion is disclosed in the final section.

## A form estimate for every physical input

The exact identity $12G_\ell=\sum_{\alpha,\beta}\ell_{\beta\alpha}\{C_\beta,Q_\alpha\}$ gives a useful bound beyond the original packet:

$$
\boxed{
\sum_\ell\|G_\ell z\|^2
\le C_R\bigl(q_L[z]+h\|z\|^2\bigr)
}
\tag{6}
$$

for every compact physical form vector supported in $x\le R$. Unlike the later endpoint applications, this bound does not require a relative smallness assumption on $q_L[z]/\|z\|^2$.

Let $e=q_L[z]$ and $n=\|z\|$. The compact potential estimate gives

$$
\|T_\beta z\|^2\le e+C_Rn^2.
\tag{7}
$$

Using $C_\beta^2=x^2$, the exact unnormalized commutator
$[L,C_\beta]=-2ihQ_\beta+6ihT_\beta$, and scalar IMS,

$$
\begin{aligned}
q_L[C_\beta z]
={}&q_L[xz]-h^2n^2\\
&+\operatorname{Re}
\langle C_\beta z,(-2ihQ_\beta+6ihT_\beta)z\rangle\\
\le{}&C_R(e+hn^2).
\end{aligned}
\tag{8}
$$

Here $\|Q_\alpha(xz)\|\le R\sqrt e+hn$, and the remaining terms follow from (7) and Cauchy--Schwarz. The anticommutator identity then bounds $G_\ell z$ by the finite sum of $C_\beta Q_\alpha z$ and $Q_\alpha C_\beta z$, proving (6). All domain statements in this argument follow by compact physical form approximation.

## Endpoint and joint-constraint inheritance

Apply (6) to $z=\chi a_\beta u$. The actual scalar IMS estimate proved in the preceding batch is

$$
\sum_\beta q_L[\chi a_\beta u]
\le C(h+\varepsilon)D_\chi+E_\chi,
\qquad
D_\chi^2=\sum_\beta\|\chi a_\beta u\|^2,
\qquad
E_\chi=h^2\sum_\beta\||\nabla\chi|a_\beta u\|^2.
\tag{9}
$$

The scalar cubic part of $G_\ell$ commutes with $a_\beta$. Its remaining commutator is a single Clifford vector:

$$
[a_\beta,G_\ell]
=ih\,c\bigl((I_{\rm color}\otimes\ell)
(E(n)-iF(n))e_\beta\bigr),
\qquad
\|[a_\beta,G_\ell]\|\le Ch.
\tag{10}
$$

Therefore

$$
\boxed{
\sum_{\ell,\beta}\|a_\beta z_\ell\|^2
\le C\left[
h(D_\chi+D_\chi^2)+\varepsilon D_\chi+E_\chi+h^2
\right].
}
\tag{11}
$$

For $|\nabla\chi|\le Cs$, one has $E_\chi\le Ch^2s^2=O(h^{3/2})$. If $D=o(1)$ on the enclosing observation, (11) gives

$$
\sum_{\ell,\beta}\|a_\beta v_\ell\|^2=o(1).
\tag{12}
$$

Thus the actual descendant retains the same negative endpoint. This is a norm statement proved through the actual charge form; it is not an assertion that the multiplier $G_\ell$ preserves a pointwise endpoint fiber exactly.

The joint constraint is inherited as well. Since the scalar pieces commute,

$$
\mathscr C z_\ell
=G_\ell(\chi\mathscr C u)
+\chi[\mathscr C,G_\ell]u,
\qquad
[\mathscr C,G_\ell]=hx^{-1}[\Phi,J_\ell].
\tag{13}
$$

On (2), the one-particle trace-norm estimate gives

$$
\|[\Phi,J_\ell]\|
\le\frac{\delta}{4}\|[I_{\rm color}\otimes\ell,A(y)]\|_1
\le8s\mu_y\le8K.
\tag{14}
$$

The accepted constraint-image estimates and (6) show
$\|G_\ell(\chi\mathscr C u)\|=O(h)$. Equation (13) then yields

$$
\boxed{
\sum_\ell\|\mathscr C z_\ell\|^2\le Ch^2,
\qquad
\sum_\ell\|\mathscr C v_\ell\|^2\le Ch.
}
\tag{15}
$$

The descendant has order-$h$ energy while satisfying these same two multiplier constraints asymptotically. Applying a theorem that requires the original $O(h^{5/3})$ spectral interval to this descendant would still require a separate argument.

## An exact leading energy and intensity

For each cubic invariant, its three nonzero gradient components are the corresponding color brackets. Every unordered spatial pair belongs to seven of the eighty-four triples. Consequently

$$
\sum_{p<q<r}|\nabla I_{pqr}(y)|^2
=7\sum_{i<j}\|[y_i,y_j]\|^2
=14v(y).
\tag{16}
$$

Since $\nabla G_\ell=-8s\nabla I_\ell$ is scalar,

$$
\sum_\ell|\nabla G_\ell|^2
=896s^2v(y)=448\nu_y^2.
\tag{17}
$$

Insert (17) into the exact matrix multiplier formula from the preceding batch:

$$
\begin{aligned}
\sum_\ell q_L[\chi G_\ell u]
={}&\operatorname{Re}
\left\langle\chi^2\sum_\ell G_\ell^2u,Lu\right\rangle
+h^2\sum_{j,\ell}\|(\partial_j(\chi G_\ell))u\|^2\\
&-224h^2\langle\chi u,\Phi\chi u\rangle.
\end{aligned}
\tag{18}
$$

The spectral source is $O(\varepsilon\sqrt h)=O(h^{13/6})$. The pure cutoff-gradient term is $O(h^{5/2})$, and its cross term with $\chi\nabla G_\ell$ is $O(h^{9/4})$. These follow from $|\nabla\chi|\le Cs$, the enclosing $G$-row norm $O(\sqrt h)$, and the bounded coefficients in (17). Thus

$$
\begin{aligned}
\sum_\ell q_L[z_\ell]
&=h^2\langle\chi u,(448\nu_y^2-224\Phi)\chi u\rangle
+O(h^{13/6})\\
&=672h^2\|\chi\nu_yu\|^2
-224h^2\operatorname{Re}\langle\chi u,x\mathscr C\chi u\rangle
+O(h^{13/6}).
\end{aligned}
\tag{19}
$$

In particular the actual joint-constraint bound gives

$$
\boxed{
\sum_\ell q_L[z_\ell]
=672h^2\|\chi\nu_yu\|^2+o(h^2).
}
\tag{20}
$$

This leading energy identity does not itself require endpoint smallness. The negative-endpoint residual adds the energy relation
$\sum_\ell q_L[z_\ell]
=h\sum_\ell\langle z_\ell,Wz_\ell\rangle+O(h^2\tau)$.
It follows that

$$
\boxed{
\sum_\ell\langle v_\ell,Wv_\ell\rangle
=672\|\chi\nu_yu\|^2+o(1).
}
\tag{21}
$$

The row therefore has a specified weighted intensity, not just a positive lower bound. Dividing by its actual squared norm gives the corresponding conditional mean of $W$ when the observed mass is nonvanishing.

## Matching actual spectral observables to the variable energy

Set

$$
\mathsf A=h^{-1}L,\qquad
R=(1+\mathsf A)^{-1}.
\tag{22}
$$

Extend $W$ from the observation support to a physical scalar multiplier $\widetilde W$ on the full configuration domain, with

$$
0<w_-\le\widetilde W\le w_+,\qquad
\widetilde W=W\text{ near }\operatorname{supp}\chi,\qquad
|\nabla\widetilde W|\le Cs.
\tag{23}
$$

For example, interpolate to a fixed positive constant with an enclosing scalar cutoff. The derivative bound follows from $|\nabla W|\le C$ in (2) and the $O(s)$ cutoff derivative. All conclusions on $v_\ell$ below are independent of this extension, because $\widetilde W=W$ on its support. Let $B=(1+\widetilde W)^{-1}$.

The accepted weak descendant equation and form bound become

$$
\sum_\ell\left(\|v_\ell\|^2+q_{\mathsf A}[v_\ell]\right)\le C,
\qquad
\|((\mathsf A-\widetilde W)v_\ell)_\ell\|_{-(1+\mathsf A)}
\le C\tau.
\tag{24}
$$

The Hamiltonian and the energy multiplier almost commute at the resolvent level:

$$
\boxed{
\|[R,\widetilde W]\|+\|[R,B]\|
\le C\gamma,\qquad
\gamma=\sqrt h\,\|\nabla\widetilde W\|_\infty=O(h^{1/4}).
}
\tag{25}
$$

Indeed, the scalar charge commutator has norm at most $h\|\nabla\widetilde W\|_\infty$. The physical form identity for $L=Q_\alpha^2$ gives

$$
|\langle r,[\mathsf A,\widetilde W]t\rangle|
\le C\gamma
\|r\|_{1+\mathsf A}\|t\|_{1+\mathsf A}.
\tag{26}
$$

This is a form commutator statement and also holds for the native Dirichlet realization. Sandwiching by $R$ proves its bounded resolvent counterpart. The identity
$[R,B]=-B[R,\widetilde W]B$
gives the second estimate in (25). Neither estimate asserts smallness of an unbounded commutator in the ordinary operator norm.

For $\mathcal R_\ell=(\mathsf A-\widetilde W)v_\ell$,

$$
\bigl(I-R(1+\widetilde W)\bigr)v_\ell=R\mathcal R_\ell.
$$

Multiplying by $B$ on the left and using (25) therefore yields

$$
\boxed{
\left(\sum_\ell\|(R-B)v_\ell\|^2\right)^{1/2}
\le C(\tau+\gamma).
}
\tag{27}
$$

The resolvent converts the weak source in (24) into a bounded-vector estimate. This is the step that cannot be replaced by treating $(L-hW)z_\ell$ as an already small strong residual.

For a polynomial $p$, telescope $R^m-B^m$ and commute its rightmost powers of $B$ past $R-B$. Since $R$ and $B$ are contractions,

$$
\left(\sum_\ell\|(p(R)-p(B))v_\ell\|^2\right)^{1/2}
\le C_p(\tau+\gamma).
\tag{28}
$$

More explicitly, the degree-$m$ monomial is bounded by
$m\|(R-B)\mathbf v\|+\tfrac12m(m-1)\|[R,B]\|\|\mathbf v\|$.
Uniform polynomial approximation then proves the following actual spectral-observable identity:

$$
\boxed{
\sum_\ell\|F(L/h)v_\ell-F(W)v_\ell\|^2=o(1)
}
\tag{29}
$$

for every continuous bounded $F$ on $[0,\infty)$ with a finite limit at infinity, whenever $D=o(1)$. To see the reduction, use
$p(t)\approx F(t^{-1}-1)$ on $0\le t\le1$, with the value at zero defined by the limit of $F$. On the support of $v_\ell$, $F(\widetilde W)=F(W)$.

There is also an explicit rate for smooth observables. Duhamel's formula gives

$$
\|(e^{itR}-e^{itB})\mathbf v\|
\le |t|\|(R-B)\mathbf v\|
+\tfrac12t^2\|[R,B]\|\|\mathbf v\|.
\tag{30}
$$

Fourier integration of a smooth extension of $F(t^{-1}-1)$ consequently gives an $O_F(\tau+h^{1/4})$ row norm in (29) for fixed smooth compactly supported energy observables. This rate does not apply to a discontinuous spectral indicator without a separate margin.

The conclusion matches two possibly rank-dependent distributions: the actual $L/h$ spectral distribution of the descendant row and its spatial distribution of $W=6\nu_y/x$. No limiting distribution is assumed. In expectation form,

$$
\sum_\ell\langle v_\ell,F(L/h)v_\ell\rangle
-\sum_\ell\langle v_\ell,F(W)v_\ell\rangle=o(1).
\tag{31}
$$

If $\|\chi u\|\ge b_0>0$, the proved row-norm lower bound permits division by $\sum_\ell\|v_\ell\|^2$. Thus (31) also matches the normalized distributions.

## Sharp band capture and its limitation

Since $W\in[w_-,w_+]$ on the observation, (29) with continuous majorants shows, for every fixed $\eta>0$,

$$
\sum_\ell
\left\|\mathbf1_{[0,w_--\eta]\cup[w_++\eta,\infty)}(L/h)
v_\ell\right\|^2=o(1),
\tag{32}
$$

with the first interval omitted if its upper endpoint is negative. This is sharper than capture between an arbitrarily small and an arbitrarily large multiple of $h$. It remains an interval determined by the actual variable scalar energy.

More locally, multiplying the row by a fixed bounded continuous function of $W$ gives the corresponding joint spectral observation. The resolvent commutator (25) ensures that the same continuous-observable comparison applies after that multiplication. Therefore observations on a subinterval of the spatial $W$ range match the Hamiltonian energy range, provided continuous cutoffs or separated spectral margins are used. This assertion does not require $W$ to commute exactly with $L$.

The new form estimate, inherited constraints, intensity sum rule, and spectral matching leave a concrete negative-branch problem. The first actual descendant remains near the negative endpoint and the joint multiplier constraint, while its energy has increased from the mass scale $h^{5/3}$ to scale $h$. Reapplying a mass-scale theorem, or iterating this as an energy ladder, would require control of the new spectral source and of the constraint-image charge form for the descendant. Those inputs are not supplied merely by (12), (15), or (29).

## The spectral intensity is explicit

The weighted version of the energy sum rule determines the spatial intensity that appears in (31). Apply (21) with the scalar observation $\chi\sqrt{g(W)}$, first for a fixed smooth function $g$ bounded below by a positive constant on the observed range of $W$. Its derivative still has order at most $s$, and the endpoint and joint-constraint errors remain small on the same enclosing observations. Hence

$$
\sum_\ell\langle v_\ell,Wg(W)v_\ell\rangle
=672\langle u,\chi^2\nu_y^2g(W)u\rangle+o(1).
\tag{33}
$$

Approximation extends this identity to nonnegative continuous $g$ on the compact observed range, and linearity gives signed and complex observables. Since $W$ is bounded below, set $g=F/W$ and use $W=6\nu_y/x$. Combining with (31) proves

$$
\boxed{
\frac1h\sum_\ell
\langle z_\ell,F(L/h)z_\ell\rangle
=112\langle u,\chi^2x\nu_y
F(6\nu_y/x)u\rangle+o(1).
}
\tag{34}
$$

This holds for each fixed continuous bounded $F$ with a finite limit at infinity. It gives, in particular,

$$
\boxed{
\frac1h\sum_\ell\|z_\ell\|^2
=112\langle u,\chi^2x\nu_yu\rangle+o(1).
}
\tag{35}
$$

Thus the actual descendant spectral measure is asymptotically the pushforward under $y\mapsto6\nu_y/x$ of the original configuration measure with weight $112\chi^2x\nu_y$. Both measures may depend on rank. The error is asserted for each fixed observable, rather than uniformly for arbitrary shrinking spectral windows. A nonvanishing observed norm makes the right side of (35) bounded below and justifies the corresponding normalized pushforward statement.

## The descendant charge must leave the endpoint

The Hermitian nature of $G_\ell$ supplies a further, independent restriction on a repeated negative-endpoint argument. Define a descendant with the squared scalar cutoff,

$$
d_\ell=\chi^2G_\ell u,\qquad
\widehat v_\ell=h^{-1/2}d_\ell,
\qquad \kappa=x/\nu_y.
\tag{36}
$$

The preceding norm, form, and inherited-constraint estimates also hold for this cutoff. However, the charge image has a nonvanishing negative-endpoint defect. The quantitative identity is

$$
\boxed{
\sum_{\ell,\alpha,\beta}\ell_{\beta\alpha}
\operatorname{Re}
\langle u,\nu_y a_\beta Q_\alpha d_\ell\rangle
=2688h\|\chi\nu_yu\|^2+O(h\tau).
}
\tag{37}
$$

Thus, if the original observed norm is bounded below and $D=o(1)$, then

$$
\left(\sum_{\ell,\alpha,\beta}
\|a_\beta Q_\alpha d_\ell\|^2\right)^{1/2}
\ge c h,
\qquad
\left(\sum_{\ell,\alpha,\beta}
\|a_\beta Q_\alpha\widehat v_\ell\|^2\right)^{1/2}
\ge c\sqrt h.
\tag{38}
$$

The constants may depend on that observed-norm lower bound. This is a constraint on the actual charge image of the descendant, not a failure of the descendant's norm-level endpoint inheritance in (12).

To prove (37), use the exact negative-sign contraction from the preceding theorem,

$$
\mathcal D_{-,\ell}-R_{-,\ell}
=12G_\ell+\frac{2\kappa}{h}[G_\ell,L],
\qquad \|R_{-,\ell}\|\le Ch.
\tag{39}
$$

Pair its action on $d_\ell$ with $\kappa^{-1}u$. Moving the Hamiltonian onto the original true packet and applying scalar IMS gives the exact real-part identity

$$
\begin{aligned}
&\sum_\ell\operatorname{Re}
\langle u,\kappa^{-1}
(\mathcal D_{-,\ell}-R_{-,\ell})d_\ell\rangle\\
={}&12\sum_\ell
\langle\chi G_\ell u,\kappa^{-1}\chi G_\ell u\rangle
+\frac2h\sum_\ell q_L[\chi G_\ell u]\\
&-2h\sum_\ell\||\nabla\chi|G_\ell u\|^2
-\frac2h\operatorname{Re}
\left\langle Lu,\chi^2\sum_\ell G_\ell^2u\right\rangle.
\end{aligned}
\tag{40}
$$

The squared cutoff is what leaves $Lu$, rather than an unestimated Hamiltonian source of a cutoff packet, in the last term. The collar term is $O(h^{3/2})$ and the true spectral source is $O(\varepsilon/\sqrt h)=O(h^{7/6})$. The negative energy relation and (20) show that the first two positive terms in (40) sum to

$$
\frac4h\sum_\ell q_L[\chi G_\ell u]+O(h\tau)
=2688h\|\chi\nu_yu\|^2+O(h\tau).
\tag{41}
$$

Now expand

$$
\mathcal D_{-,\ell}d_\ell
=\sum_{\alpha,\beta}\ell_{\beta\alpha}
\left(xa_\beta Q_\alpha d_\ell
+Q_\alpha(xa_\beta d_\ell)\right).
\tag{42}
$$

The first term is exactly the left side of (37), because $x/\kappa=\nu_y$. For the second term, choose an enclosing scalar cutoff $\eta=1$ on the support of $d_\ell$ and move the charge to $\eta\kappa^{-1}u$:

$$
\left|
\sum_{\ell,\alpha,\beta}\ell_{\beta\alpha}
\langle u,\kappa^{-1}Q_\alpha(xa_\beta d_\ell)\rangle
\right|
\le C(\sqrt\varepsilon+hs)\sqrt h
=O(h^{5/4})+O(h^{4/3}).
\tag{43}
$$

Here only $\|a_\beta d_\ell\|\le C\|d_\ell\|$ is needed, together with the already proved $O(\sqrt h)$ descendant norm. Derivatives of $\eta\kappa^{-1}$ cost at most $Cs$. The remainder $R_{-,\ell}d_\ell$ contributes $O(h^{3/2})$. All these errors are absorbed by $O(h\tau)$ because $\tau$ includes $h^{1/6}$. Equations (40)--(43) prove (37) and then (38) by Cauchy--Schwarz. The calculation uses only compact physical form identities and the actual $Lu$ bound; it never calls the descendant another mass-scale packet.

If $P_-(y)$ denotes the pointwise projection onto the common kernel of the negative annihilators, then $a_\beta P_-=0$ and $\|a_\beta\|\le2$. Equation (38) consequently implies

$$
\sum_{\ell,\alpha}
\|(1-P_-)Q_\alpha\widehat v_\ell\|^2
\ge c h.
\tag{44}
$$

Only the bounded measurable projection is used here; no Hamiltonian domain property of $P_-$ is required. The total charge-row energy of $\widehat v$ is also $O(h)$, so (44) forces a nonzero fraction of that energy outside the negative endpoint. It does not identify this part with the opposite endpoint: intermediate active-fermion sectors are retained.

This is the precise obstruction to treating endpoint inheritance as another annihilation condition on every descendant charge. The term $a_\beta Q_\alpha\widehat v_\ell$ in a second anticommutator cannot be discarded. A further exclusion or closed hierarchy would have to use this forced charge leakage and its actual spectral and joint-constraint properties.

## A limited obstruction in a fixed adjoint model

A separate analytic calculation restricts one possible fixed-model construction on the negative branch. In a single $48$-dimensional real Pauli-adjoint coefficient model, there is no negative-branch common-kernel vector that is also an eigenvector of $H=\mathcal J(\widehat A)$. This statement does not assume or establish invariance of a general common kernel under $H$.

At the accepted $q=99/100$ configuration, after relabeling the two Pauli spatial directions,

$$
\widehat A
=\beta(L_1\otimes\gamma_1+L_2\otimes\gamma_2)
+\lambda L_3\otimes\gamma_9,
\qquad
\beta=\sqrt{\frac{200}{397}},
\qquad
\lambda=\frac{60\sqrt{11}}{\sqrt{397}}.
\tag{45}
$$

Here $L_j$ are the real skew color-adjoint generators normalized so that $S_j=iL_j$ are the spin-one Hermitian matrices. The sixteen-dimensional Spin(9) module restricts to four copies of each of the two oriented two-dimensional Clifford modules for these three gamma matrices. In one orientation, $i\widehat A$ becomes

$$
\beta(S_1\otimes\sigma_1+S_2\otimes\sigma_2)
+\lambda S_3\otimes\sigma_3.
\tag{46}
$$

The conserved $S_3+\sigma_3/2$ splits this matrix into two one-dimensional blocks with eigenvalue $\lambda$ and two identical blocks

$$
\begin{pmatrix}
-\lambda&\sqrt2\beta\\
\sqrt2\beta&0
\end{pmatrix}.
\tag{47}
$$

Their eigenvalues are $a$ and $-b$, where

$$
a=\frac{10\sqrt{103}-30\sqrt{11}}{\sqrt{397}},
\qquad
b=\frac{10\sqrt{103}+30\sqrt{11}}{\sqrt{397}}
=\lambda+a.
\tag{48}
$$

The other Clifford orientation gives the opposite spectrum. Thus $i\widehat A$ has frequencies $\pm\lambda,\pm a,\pm b$, each with multiplicity eight. The Fock Hamiltonian energies are $n_1\lambda+n_2a+n_3b$ with $n_j\in\{-4,-3,\ldots,4\}$. In particular every energy difference lies in

$$
\frac{10}{\sqrt{397}}
\left(\mathbb Z\sqrt{11}+\mathbb Z\sqrt{103}\right),
\tag{49}
$$

and cannot equal $3$. Otherwise $\sqrt{397}$ would belong to $\mathbb Q(\sqrt{11},\sqrt{103})$, whose three quadratic subfields have square classes $11$, $103$, and $1133$.

For this uncompressed model let $J_C=\mathcal J(I_3\otimes C)$. The negative family is

$$
K_C^-=3J_C-[H,J_C].
\tag{50}
$$

If $H\psi=E\psi$ and every $K_C^-\psi=0$, then $(H-E-3)J_C\psi=0$. The nonresonance above implies $J_C\psi=0$ for every $C$. The accepted three-form family generates $\mathfrak{so}(16)$, but the collective Clifford lift on three standard color copies has central Spin(16) element $-1$ acting as $(-1)^3=-1$. It has no invariant vector, so $\psi=0$.

This rules out the proposed construction only when its single-model vector has a definite $H$ energy. It does not rule out a common kernel that mixes different energies, does not prove an energy-constrained lower bound for the full endpoint family, and does not address invariance under the full physical stabilizer. The paired diagonal singlets from the preceding batch have $H=0$ and still do not provide a negative Yukawa band.

This fixed-model statement follows from the displayed analytic block decomposition and exact radicals. During this batch a helper also made one $64\times64$ floating-point probe of an off-diagonal model. That exploratory output is not used in this proof or in any actual-packet result, and no common-kernel exclusion is inferred from it.

For provenance, that probe ran as an inline NumPy script with `uv run --with numpy python - <<'PY'`; no script or output file was saved. It used the four-real-dimensional color module between the first two Pauli blocks at $q=99/100$, tensored with the sixteen-dimensional spin module, and thirty-two cross-pair three-form matrices $D_C=3C-i[C,\widehat A]$. Seed 5101 selected two real random linear combinations. After diagonalizing the first, the second's directed support graph was strongly connected at the three thresholds $10^{-7},10^{-9},10^{-11}$. The reported minimum eigenvalue separation was about $0.01762$ and the eigenbasis condition number about $1.689$. These are uncertified floating-point observations about two one-particle matrices, with no rigorous error bound or accepted common-kernel conclusion. The probe was not rerun during integration.

## Fifty-second-batch continuation

The [actual first-charge transfer](core-negative-charge-transfer.md) gives every charge the explicit order-$h$ spectral intensity $672\chi^2\nu_y^2$, including in the native Dirichlet realization. The row retains the joint constraint, has vanishing double endpoint annihilation, and has negligible opposite-endpoint component without a Gram-gap premise. With such a gap, the compulsory leakage here lies in the one-active-fermion sector. The symmetric second-charge source and its antisymmetric complement remain; no negative-branch exclusion follows.
