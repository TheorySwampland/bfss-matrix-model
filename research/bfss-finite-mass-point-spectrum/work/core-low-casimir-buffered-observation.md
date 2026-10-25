# Buffered observation of the actual low color-Casimir source

**Batch 89 continuation.** Retaining the right action of the physical low-window Hamiltonian in a [spectral Sylvester equation](core-fixed-window-color-deletion.md) makes the whole fixed-window forbidden-band mass and form norm exponentially small. The resulting eigenvalue and source comparison improves the residual-energy estimates below without changing the original positive buffer or physical domain.

**Batch 87 continuation.** The [low-energy spectral deletion](core-low-casimir-spectral-deletion.md) observes both the removed band and its adjacent interaction shell. It compares the ordinary compressed eigenvalues with error $O(E^2)+O(e^{-cN})$, gives a native low-window heat comparison, and preserves the original form-only source with relative energy error tending to zero after an actual physical spectral observation. It does not estimate the surviving compressed heat.

## Result and scope

A fixed sufficiently small color-Casimir band has negligible actual low-energy source mass and form energy on a bounded native cap. The estimate retains the original energy scale: its error is the source energy plus a term exponentially small in rank. It does not replace that error by an additive term of order $h$.

The mechanism is exact finite propagation in the square root of the fermion color Casimir. Each Yukawa insertion changes that variable by at most one adjoint unit. A larger low-Casimir band has a positive compressed Hamiltonian. Its Neumann inverse therefore transmits an exterior source to a strictly smaller band only after order-$N$ insertions. The original low-energy residual is paid in the positive physical form, without requiring a strong Hamiltonian bound on the source.

This gives an actual observation and a form-preserving deletion, rather than only a necessary bound on the mean Casimir. It also permits an exact positive Schur reduction with its nonlocal correction confined to one narrow Casimir shell. The surviving finite-Casimir region remains large, and neither its heat capacity nor the original massive point spectrum is settled. These batch-86 derivations await independent review.

## Native operator and scalar gap

Let $d=N^2-1$, $h=d^{-1}$, and let $D_N$ be a bounded gauge-invariant native domain with

$$
|y|\le R,\qquad U(y)\ge u_\star\ge0,
\qquad \sum_i y_i^2\le\frac{M^2}{N}I_N.
\tag{1}
$$

The constants $R,M,u_\star$ are independent of $N$. On the full physical Dirichlet form domain, retain

$$
L=-h^2\Delta_D+2U+2\Phi\ge0,
\qquad H_0=-h^2\Delta_D+2U,
\qquad \gamma_N=\frac{(9-2h)^2}{4}.
\tag{2}
$$

Nonnegativity here is the original physical supersymmetric form statement. It is not asserted on the entire ungauged ambient space. Scalar Hardy and (1) give, for any fixed starting rank $N_0\ge2$,

$$
H_0\ge a_0 I,\qquad
a_0:=\inf_{N\ge N_0}\frac{\gamma_N}{R^2}+2u_\star>0.
\tag{3}
$$

Every fermion-only color-Casimir spectral projection commutes with $H_0$, preserves the physical space and preserves the Dirichlet form domain. No derivative of that projection occurs.

Use the full color generators $G_a$, the actual Casimir $C_G=\sum_aG_a^2$, and the real orbit inertia $\Lambda_y$. The accepted full-column identities in [the gauge-density calculation](core-gauge-orbit-fisher.md) give

$$
\begin{gathered}
\sum_a[G_a,[G_a,\Phi]]=2N\Phi,\qquad
\sum_a[G_a,\Phi]^*[G_a,\Phi]\le240\|\Lambda_y\|I,\\
\mathfrak a_y=\frac dN\|\Lambda_y\|\le a_\star,
\qquad a_\star=4M^2.
\end{gathered}
\tag{4}
$$

The final cap bound is conservative; the sharper factor $d/N^2$ may be retained. All $16d$ Majoranas, physical rotation types and fermion parities remain.

## Exact Casimir propagation

Define the dimensionless square-root Casimir and its spectral cuts by

$$
\mathsf K=\sqrt{C_G/(2N)},\qquad
P_K=\mathbf1_{[0,K]}(\mathsf K),\qquad Q_K=I-P_K.
\tag{5}
$$

The complete coefficient row of $\Phi$ transforms in the color adjoint representation. Consequently, if a fermion color irreducible representation $\lambda$ occurs in an input, each output representation $\nu$ is contained in $\mathrm{adj}\otimes\lambda$. The tensor-product Casimir obeys

$$
\sqrt{C(\nu)}\le\sqrt{C(\lambda)}+\sqrt{2N}.
\tag{6}
$$

For a direct proof, apply the triangle inequality to the Hilbert-space row of generators $G_a^{\rm adj}\otimes I+I\otimes G_a^\lambda$. Their separate squared row norms are $2N$ and $C(\lambda)$. Restriction to any constituent proves (6). Applying the same argument to the adjoint coefficient, or using self-adjointness of $\Phi$, gives the reversed inequality. Thus the exact Yukawa support statement is

$$
\boxed{
\mathbf1_I(\mathsf K)\Phi\mathbf1_J(\mathsf K)=0
\quad\text{whenever }\operatorname{dist}(I,J)>1.
}
\tag{7}
$$

This is a representation statement on the actual finite Fock module. It includes arbitrary multiplicities and degeneracies. It is not a differentiability assertion about a Casimir cutoff.

## Compressed field and outgoing column

For every unit fermion vector $v$, the double-commutator identity in (4) and Cauchy--Schwarz imply

$$
\begin{aligned}
2N\langle v,\Phi v\rangle
&=2\operatorname{Re}\sum_a
\langle G_av,[G_a,\Phi]v\rangle,\\
|\langle v,\Phi v\rangle|
&\le\frac{\sqrt{240\|\Lambda_y\|}}{N}
\langle v,C_Gv\rangle^{1/2}.
\end{aligned}
\tag{8}
$$

For $c\ge0$, write

$$
K_N(c)=\sqrt{cd/2},\qquad
P(c)=P_{K_N(c)}=\mathbf1_{\{C_G\le cNd\}},
\qquad b(c)=\sqrt{240a_\star c}.
\tag{9}
$$

Equation (8) bounds the whole compressed self-adjoint matrix. Applying it also on the one-step larger range supplied by (7) gives

$$
\boxed{
\begin{aligned}
\|P(c)\Phi P(c)\|&\le b(c),\\
\|\Phi P(c)\|&\le
\sqrt{240a_\star}
\left(\sqrt c+\sqrt{2/d}\right).
\end{aligned}
}
\tag{10}
$$

Indeed $\Phi P(c)$ is contained in $P_{K_N(c)+1}$, and $P(c)$ is a subprojection of that larger cut. Its full outgoing norm is therefore bounded by the compression norm on the larger cut. This step is what permits a column estimate rather than just a diagonal expectation bound. Constants are uniform over the actual native cap.

At $c=0$, the first line is zero and the second is $O(d^{-1/2})$. The [singlet depletion calculation](core-component-singlet-depletion.md) gives a sharper numerical constant for that endpoint and its exact adjoint-range self-energy. The buffered argument below treats a fixed positive band instead of only the singlet.

## Positive outer block and exact source residual

Choose fixed constants

$$
0<c_1<c_2<\frac{a_0^2}{960a_\star},
\qquad t=\frac{2b(c_2)}{a_0}<1,
\qquad a=a_0(1-t)>0.
\tag{11}
$$

Put $P=P(c_2)$ and $Q=I-P$. On the physical $P$ space let

$$
A=PLP=PH_0P+2P\Phi P,
\qquad B=QLP=2Q\Phi P.
\tag{12}
$$

The compressed form satisfies $A\ge(1-t)PH_0P\ge aP$. Also

$$
\|B\|\le\epsilon_N,
\qquad
\epsilon_N=2\sqrt{240a_\star}
\left(\sqrt{c_2}+\sqrt{2/d}\right).
\tag{13}
$$

For any actual physical form column $\Psi=x+y$, with $x=P\Psi$, $y=Q\Psi$, set $e=q_L[\Psi]$. Boundedness of $B$ and positivity of $A$ give the exact completion

$$
\begin{aligned}
q_L[\Psi]
&=q_A[x+A^{-1}B^*y]+q_{L_{\rm eff}}[y],\\
L_{\rm eff}&=QLQ-BA^{-1}B^*\ge0.
\end{aligned}
\tag{14}
$$

The Schur form has the original $Q$ Dirichlet form domain. Its nonlocal correction is bounded. Positivity follows by testing the nonnegative physical form with $x=-A^{-1}B^*y$ and then closing the form. Thus the actual residual

$$
r:=x+A^{-1}B^*y
\quad\text{satisfies}\quad
\|H_0^{1/2}r\|\le\sqrt{e/(1-t)}.
\tag{15}
$$

Equation (15) uses only the actual form energy. It does not assume $L\Psi\in L^2$, a charge graph for a projected source, or invariance of a native spectral interval under a charge.

## Buffered inverse estimate

On the $P$ space the exact convergent inverse is

$$
\begin{gathered}
T=2H_0^{-1/2}P\Phi PH_0^{-1/2},
\qquad \|T\|\le t<1,\\
A^{-1}=H_0^{-1/2}
\sum_{n=0}^\infty(-T)^nH_0^{-1/2}.
\end{gathered}
\tag{16}
$$

Every $H_0$ spectral function commutes with $\mathsf K$, so $T$ has propagation at most one in (7). The vector $B^*y$ lies in the shell $K_N(c_2)-1<\mathsf K\le K_N(c_2)$. Let

$$
m_N=\max\{0,\lfloor K_N(c_2)-K_N(c_1)\rfloor-1\},
\qquad
\zeta_N=\frac{\epsilon_N}{\sqrt{a_0}(1-t)}t^{m_N}.
\tag{17}
$$

For $n<m_N$, propagation gives $P(c_1)T^nH_0^{-1/2}B^*=0$. Since $P(c_1)$ also commutes with $H_0$, summing the remaining geometric series proves

$$
\boxed{
\|H_0^{1/2}P(c_1)A^{-1}B^*y\|
\le\zeta_N\|y\|.
}
\tag{18}
$$

The constants in (11) are fixed, so $m_N$ grows linearly in $N$ and $\zeta_N\le C e^{-\eta N}$ for some $C,\eta>0$. No exponentially small spectral gap is inserted: the compressed gap $a$ is fixed, and the exponential comes from the number of allowed Yukawa transitions across a fixed normalized Casimir buffer.

## Actual mass and form observation

Apply $P(c_1)$ to $x=r-A^{-1}B^*y$ and combine (15) and (18). The main actual-source estimate is

$$
\boxed{
\|H_0^{1/2}P(c_1)\Psi\|
\le\sqrt{e/(1-t)}+\zeta_N\|\Psi\|.
}
\tag{19}
$$

It holds also for a Hilbert--Schmidt source column, with the corresponding row form energy and norm, because all operators act on the original physical factor. Define the right side as $s_N(\Psi)$. Then

$$
\boxed{
\|P(c_1)\Psi\|^2\le a_0^{-1}s_N(\Psi)^2,
\qquad
q_L[P(c_1)\Psi]\le(1+t)s_N(\Psi)^2.
}
\tag{20}
$$

The second inequality uses the first line of (10), and the domination of $2b(c_1)\|P(c_1)\Psi\|^2$ by $t\|H_0^{1/2}P(c_1)\Psi\|^2$. It does not infer form energy from norm smallness.

The positive physical form obeys the triangle inequality for its square-root seminorm. Hence, with $Q_1=I-P(c_1)$,

$$
\boxed{
\begin{aligned}
\|Q_1\Psi\|^2&=\|\Psi\|^2-\|P(c_1)\Psi\|^2,\\
q_L[Q_1\Psi]^{1/2}
&\le\sqrt e+\sqrt{1+t}\,s_N(\Psi).
\end{aligned}
}
\tag{21}
$$

Thus for bounded normalized sources, the removed mass and removed form energy are $O(e)+O(e^{-2\eta N})$, and the retained source has energy on that same scale. In particular $e=o(h)$ remains $o(h)$ after this deletion. The same statement holds at any prescribed polynomially small energy scale. No derivative cost or additive $O(h)$ term is needed.

For an actual source map $\mathcal T_N$ whose form bound $q_L[\mathcal T_Nu]\le e_N\|u\|^2$ holds uniformly, (20) is an operator Gram estimate:

$$
\boxed{
\mathcal T_N^*P(c_1)\mathcal T_N
\le C\bigl(e_N+e^{-2\eta N}\|\mathcal T_N\|^2\bigr)I.
}
\tag{22}
$$

Thus the original source covariance and all its cross columns are retained by the same actual observation. A normalized source with retained norm bounded below loses only the displayed amount. This is not merely a trace bound for a chosen density.

## Exact Schur support and sharper spectral input

An exact reduction may be used instead of the constant-factor form estimate (21). Apply the Schur construction to $P(c_1)$ itself, writing its scalar-positive block as $A_1$, off-diagonal as $B_1$, and complement as $Q_1$. Then

$$
q_{L_{{\rm eff},1}}[Q_1\Psi]\le q_L[\Psi],
\qquad
L_{{\rm eff},1}=Q_1LQ_1-B_1A_1^{-1}B_1^*\ge0.
\tag{23}
$$

This preserves the exact energy inequality, with the norm loss already controlled by the larger buffer. Its correction keeps the full scalar Dirichlet resolvent and all intermediate matrix interactions in $A_1^{-1}$. In particular it is not a local multiplication potential.

Let $\Sigma_1=\mathbf1_{(K_N(c_1),K_N(c_1)+1]}(\mathsf K)$. Equation (7) gives

$$
\boxed{
B_1A_1^{-1}B_1^*
=\Sigma_1B_1A_1^{-1}B_1^*\Sigma_1,
\qquad
0\le B_1A_1^{-1}B_1^*\le\frac{\|B_1\|^2}{a_1}\Sigma_1,
}
\tag{24}
$$

where $a_1=a_0-2b(c_1)>0$. The shell has normalized Casimir width $2\sqrt{2c_1/d}+2/d=O(N^{-1})$. Replacing the correction by a scalar on the whole surviving space would lose this exact support. Its small support alone does not prove a useful heat-capacity bound, since its actual representation multiplicity and source occupation still matter.

For a genuine native spectral vector with $\|L\Psi\|\le E\|\Psi\|$, there is an additional norm improvement. The block equation gives $r=A^{-1}PL\Psi$, so

$$
\boxed{
\|P(c_1)\Psi\|
\le\left(\frac E a+\frac{\zeta_N}{\sqrt{a_0}}\right)\|\Psi\|.
}
\tag{25}
$$

This stronger bound is restricted to actual strong spectral input. The form-only source theorem is (19)--(22), and does not silently inherit (25).

## Remaining region and provenance

The eliminated interval has fixed positive normalized width, but the present coefficient condition (11) is small. For the limiting scalar-well values $r^2=3$, $U=4$, the scalar lower coefficient approaches $59/4$; using only $a_\star=4M^2$ permits $c_2<3481/(61440M^2)$, with strict buffers in the actual domain. This does not reach the previously surviving finite-Casimir region near the tracial scale. The result supplies actual low-band depletion and an energy-preserving nonlocal comparison, not full well avoidance.

The unit entry was reread in full for this continuation. Accepted inputs are the full physical native form, scalar Hardy bound and the color double-commutator/force-column algebra in the preceding gauge-density note. The adjoint tensor propagation, outgoing low-band column, buffered Neumann inverse and source-form observation are derived here. The simultaneous [singlet Schur construction](core-component-singlet-depletion.md) motivated using a positive block residual; its sharper singlet constants and exact component return are separate. The Markdown style skill is applied. No external theorem, numerical certificate, other-unit research, forum, AGENTS2.md, old-proof edit, shared metadata or commit is part of this note. The original increasing-rank finite-mass point-spectrum question remains unresolved.
