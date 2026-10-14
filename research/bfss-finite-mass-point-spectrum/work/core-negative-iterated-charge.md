# A finite hierarchy of actual negative-descendant charges

## Result

The first charge row from [the preceding batch](core-negative-charge-transfer.md) extends to every fixed finite number of actual, spectrally regularized charge operations. The construction retains the native Dirichlet Hamiltonian, every antisymmetric charge word, the variable energy $W=6\nu_y/x$, and the joint constraint. After normalization by $W^{-1/2}$, the resulting finite family carries an approximate Clifford action.

The endpoint occupation bound also propagates. A word of length $k$ is annihilated asymptotically by every product of $k+1$ negative-endpoint annihilators. This suppresses its opposite endpoint through $k=7$ without a Gram gap, and through $k=15$ with a uniform Gram gap. It does not force the top occupation at the next step.

The hierarchy consists of explicit filtered physical vectors. Starting at the second step, it is not identified with an unregularized charge word on the original descendant. These results do not exclude the negative branch or give original mass-window membership.

Use the accepted balanced interior setting

$$
\begin{gathered}
h=d^{-1},\qquad s=\sqrt{d/N},\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|\le1,\quad \varepsilon\le C_0h^{5/3},\\
0<x_-\le x\le x_+,\qquad
\nu_y\ge\nu_0>0,\qquad s\|A(y)\|\le K,\\
\mathsf A=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,\qquad
W=6\nu_y/x,\qquad
a_\beta=x^{-1}C_\beta-i\nu_y^{-1}T_\beta .
\end{gathered}
\tag{1}
$$

Let $\chi_0$ be the original scalar observation. The initial eighty-four-component row is

$$
t_{\varnothing,\ell}=v_\ell
=h^{-1/2}\chi_0G_\ell u,\qquad
G_\ell=hJ_\ell-8sI_\ell,\qquad
\ell=\gamma^{pqr},\quad p<q<r.
\tag{2}
$$

The accepted hypotheses give

$$
\begin{aligned}
\sum_\ell\|v_\ell\|_{\mathcal H}^2&\le C,\\
r_{\varnothing,\ell}:=(\mathsf A-W)v_\ell,\qquad
\|(r_{\varnothing,\ell})_\ell\|_{\mathcal H'}&\le C\tau,\qquad
\tau=\sqrt D+h^{1/6}=o(1),\\
\sum_\ell\|\mathscr Cv_\ell\|^2&\le Ch,\qquad
\sum_{\ell,\beta}\|a_\beta v_\ell\|^2=o(1),
\end{aligned}
\tag{3}
$$

where $\|t\|_{\mathcal H}^2=\|t\|^2+q_L[t]/h$ and $D$ is the negative-endpoint defect on the enclosing observation. Both the global and native full Dirichlet realizations are included.

All statements below concern fixed word length as $N\to\infty$. Constants may depend on that length. These are fifty-third-batch direct analytic derivations from accepted inputs, pending independent review. No external reference or numerical computation is used.

## The actual regularization

Fix an integer $m$; take $m\ge18$ for the complete sixteen-generator closure below. Choose finitely many nested physical scalar cutoffs $\chi_1,\ldots,\chi_{m+2}$ in the same balanced region, with $\chi_{j+1}=1$ near $\operatorname{supp}\chi_j$ and first derivatives $O(s)$. The original support lies where $\chi_1=1$. Extend $W$ to a bounded positive scalar multiplier with bounded range
$[w_-,w_+]\subset(0,\infty)$ and $|\nabla W|\le Cs$.

Choose a fixed real $F\in C_c^\infty([0,\infty))$ equal to one on a neighborhood of $[w_-,w_+]$. Every spectral operator below uses the actual Hamiltonian $\mathsf A$. Define

$$
\begin{aligned}
T_{\alpha,j}&=\chi_jS_\alpha F(\mathsf A),\\
t_{(\alpha_k,\ldots,\alpha_1),\ell}
&=T_{\alpha_k,k}\cdots T_{\alpha_1,1}v_\ell,
\qquad 1\le k\le m,\\
\gamma_h&=\sqrt h\left(
\|\nabla W\|_\infty+\max_j\|\nabla\chi_j\|_\infty
\right)=O(h^{1/4}).
\end{aligned}
\tag{4}
$$

For every fixed word $I$, these vectors satisfy

$$
\boxed{
\begin{aligned}
\sum_\ell\|t_{I,\ell}\|_{\mathcal H}^2&\le C_m,\\
\|((\mathsf A-W)t_{I,\ell})_\ell\|_{\mathcal H'}
&\le C_m(\tau+\gamma_h),\\
\sum_\ell\|\mathscr Ct_{I,\ell}\|^2&=o(1).
\end{aligned}
}
\tag{5}
$$

In particular every constructed row has actual form energy $O(h)$ and compact interior support. These properties were not asserted for the unregularized first charge in the preceding batch.

## Smoothing a weak variable-energy equation

Put $R=(1+\mathsf A)^{-1}$ and $B=(1+W)^{-1}$. For a compact row $t$ with bounded $\mathcal H$ norm and
$r=(\mathsf A-W)t=o(1)$ in $\mathcal H'$, the accepted form-resolvent argument gives

$$
\begin{gathered}
\|[R,W]\|_{L^2\to\mathcal H}\le C\gamma_h,\\
(R-B)t=-B[R,W]t-BRr,\qquad
\|(R-B)t\|_{\mathcal H}=o(1).
\end{gathered}
\tag{6}
$$

For the fixed smooth spectral cutoff,

$$
\boxed{
\|[F(\mathsf A),W]\|_{L^2\to\mathcal H}\le C_F\gamma_h,
\qquad
F(\mathsf A):\mathcal H'\longrightarrow\mathcal H
\ \text{is bounded}.
}
\tag{7}
$$

One direct proof writes $F(\mathsf A)=g(R)$, where
$g(r)=F(r^{-1}-1)$ is smoothly extended by zero near $r=0$. Fourier calculus for $g$ and the Duhamel formula bound the commutator by that of $R$. The unitary functions of $R$ preserve $\mathcal H$, and the Fourier transform has all required finite moments. The second assertion follows from
$\sup_{\lambda\ge0}(1+\lambda)|F(\lambda)|<\infty$.

Moreover,

$$
\boxed{\|(F(\mathsf A)-1)t\|_{\mathcal H}=o(1).}
\tag{8}
$$

To see this without applying a charge to the weak residual, first compare $p(R)t$ and $p(B)t$ for a polynomial $p$. Telescoping uses (6) and $[R,B]:L^2\to\mathcal H=O(\gamma_h)$. Then approximate $g$ in $C^1([0,1])$. Spectral calculus controls the error for $g(R)$ in $\mathcal H$; the scalar charge product rule controls $g(B)$ by its value and first derivative. Finally $g(B)=F(W)=1$.

The stronger smoothed equation is an $L^2$ statement:

$$
(\mathsf A-W)F(\mathsf A)t
=F(\mathsf A)r+[F(\mathsf A),W]t=o(1).
\tag{9}
$$

The filter in (9) stays in its displayed position. No charge-filter commutation is used.

## The native induction

Let $f=F(\mathsf A)t$. Since $f\in\operatorname{Dom}\mathsf A$, the true interior identity for the same charge gives

$$
S_\alpha(\chi_jS_\alpha f)
=\chi_j\mathsf Af+[S_\alpha,\chi_j]S_\alpha f.
\tag{10}
$$

Both terms are in $L^2$, and
$\|[S_\alpha,\chi_j]\|\le\sqrt h\,\|\nabla\chi_j\|_\infty$. Thus

$$
\|\chi_jS_\alpha F(\mathsf A)t\|_{\mathcal H}
\le C_F\|t\|.
\tag{11}
$$

Compact interior approximation justifies (10) in the native Dirichlet form space. There is no assertion that $S_\alpha$ is a self-adjoint Dirichlet charge.

The exact interior residual of the next row is

$$
\begin{aligned}
(\mathsf A-W)\chi_jS_\alpha F(\mathsf A)t
={}&\chi_jS_\alpha F(\mathsf A)r\\
&+\chi_jS_\alpha[F(\mathsf A),W]t\\
&+\chi_j[S_\alpha,W]F(\mathsf A)t\\
&+[\mathsf A,\chi_j]S_\alpha F(\mathsf A)t .
\end{aligned}
\tag{12}
$$

The first three terms are $L^2$ vectors bounded by
$C_F(\|r\|_{\mathcal H'}+\gamma_h\|t\|)$. In particular, the first term differentiates the smoothed residual $F(\mathsf A)r$, not $r$ itself.

For the last term, insert a slightly larger interior cutoff equal to one near the derivative support of $\chi_j$. Equation (10) bounds the resulting local charge image in $\mathcal H$. The scalar charge-form commutator then gives

$$
\|[\mathsf A,\chi_j]S_\alpha F(\mathsf A)t\|_{\mathcal H'}
\le C_F\gamma_h\|t\|.
\tag{13}
$$

This proves the first two assertions of (5) inductively. It also gives

$$
t_{(\alpha,I),\ell}=S_\alpha t_{I,\ell}+o_{L^2}(1)
\tag{14}
$$

at each admissible next step, by (8) and the fact that the next cutoff equals one near the preceding support. Although the left side is a form vector, (14) alone does not make the unregularized right side a form vector.

## The joint constraint at every level

On the balanced support, the preceding batch established

$$
\mathscr C:\mathcal H\to\mathcal H\ \text{bounded},\qquad
[S_\alpha,\mathscr C]:\mathcal H\to L^2=O(\sqrt h).
\tag{15}
$$

For a compact row $t$ in the residual class, test its equation against $\mathscr C^2t$. With
$E_\alpha=[S_\alpha,\mathscr C]$, the exact real identity is

$$
\begin{aligned}
\|\mathscr CS_\alpha t\|^2
={}&\langle\mathscr Ct,W\mathscr Ct\rangle
+\operatorname{Re}\langle\mathscr C^2t,r\rangle\\
&-\operatorname{Re}
\langle\mathscr CE_\alpha t+E_\alpha\mathscr Ct,S_\alpha t\rangle .
\end{aligned}
\tag{16}
$$

Hence $\mathscr Ct=o(1)$ implies $\mathscr CS_\alpha t=o(1)$. Equation (14), boundedness of $\mathscr C$ on the enlarged balanced support, and the cutoff construction give the last assertion of (5) by induction.

## Exact intensity at every fixed word length

The residual class in (5) has the same actual spectral comparison as the original descendant:

$$
\|(F_0(\mathsf A)-F_0(W))t_I\|=o(1)
\tag{17}
$$

for every fixed bounded continuous $F_0$. This follows from (6) by polynomial approximation; positive bounded $W$ controls the high-energy tail.

For a smooth real scalar $b(W)$, the charge product rule gives

$$
\langle S_\alpha t,b(W)S_\alpha t\rangle
=\langle t,Wb(W)t\rangle+o(1).
\tag{18}
$$

The error consists of the weak residual paired with $b(W)t$ and the scalar commutator $[S_\alpha,b(W)]$. The norm estimate (14) transfers (18) to the filtered row. Approximation extends it to continuous $b$ on the range of $W$.

Combining (17), (18), and the initial intensity from the [negative-descendant theorem](core-negative-descendant.md), every word $I$ of length $k$, including repeated indices, satisfies

$$
\boxed{
\sum_\ell
\langle t_{I,\ell},F_0(L/h)t_{I,\ell}\rangle
=112\langle u,\chi_0^2x\nu_y
W^kF_0(W)u\rangle+o(1).
}
\tag{19}
$$

Consequently each fixed word row has a nonvanishing norm when the original observed mass stays bounded below. This is not an orthogonality assertion for different words.

## The symmetric and antisymmetric charge relation

Let $t$ be any hierarchy input. At the next two levels, (8) applied to $t_\beta=T_{\beta,j+1}t$ gives

$$
\begin{aligned}
t_{\alpha\beta}
&=\chi_{j+2}S_\alpha t_\beta+o_{L^2}(1)\\
&=\chi_{j+1}S_\alpha S_\beta F(\mathsf A)t
+[S_\alpha,\chi_{j+1}]S_\beta F(\mathsf A)t
+o_{L^2}(1).
\end{aligned}
\tag{20}
$$

The actual interior superalgebra, the retained scalar commutator, and (9) imply

$$
\boxed{
t_{\alpha\beta}+t_{\beta\alpha}
=2\delta_{\alpha\beta}Wt+o_{L^2}(1).
}
\tag{21}
$$

This improves the preceding form-dual symmetric source equation to a strong relation on the constructed regularized family. No antisymmetric component has been set to zero.

Scalar coefficients can pass through a filtered step with controlled error. For every fixed bounded scalar $b$ with $\sqrt h\|\nabla b\|_\infty=o(1)$,

$$
\begin{aligned}
[T_{\alpha,j},b]
&=\chi_jS_\alpha[F(\mathsf A),b]
+\chi_j[S_\alpha,b]F(\mathsf A),\\
\|[T_{\alpha,j},b]\|_{L^2\to L^2}
&\le C_F\sqrt h\,\|\nabla b\|_\infty .
\end{aligned}
\tag{22}
$$

In particular $W$ is asymptotically central in every fixed word. Choosing a different admissible larger cutoff changes a fixed word by $o(L^2)$: each step approximates the same interior charge on the preceding compact residual-class vector, while the later filtered steps are uniformly bounded on $L^2$. This also permits unused cutoff levels in a shorter word.

Therefore (21) holds at any adjacent pair in a fixed longer word:

$$
t_{\ldots,\alpha\beta,\ldots}
+t_{\ldots,\beta\alpha,\ldots}
=2\delta_{\alpha\beta}W\,t_{\rm shortened}+o_{L^2}(1).
\tag{23}
$$

For distinct indices, the fully antisymmetrized word equals an ordered word with its permutation sign, modulo $o(L^2)$. Its intensity is the nonzero quantity in (19). For repeated indices, (23) reduces the word by two and retains the scalar factor $W$.

## A finite normalized Clifford family

Normalize each step by the positive multiplier:

$$
\Gamma_{\alpha,j}=W^{-1/2}T_{\alpha,j}.
\tag{24}
$$

The scalar commutator $[\mathsf A,W^{-1/2}]:\mathcal H\to\mathcal H'$ is $O(\gamma_h)$, so this normalization preserves the residual class and all conclusions in (5). Equations (22) and (23) give

$$
\boxed{
\Gamma_\alpha\Gamma_\beta t+
\Gamma_\beta\Gamma_\alpha t
=2\delta_{\alpha\beta}t+o_{L^2}(1)
}
\tag{25}
$$

on each member of the finite constructed family, with admissible cutoff levels understood.

These normalized operations are also asymptotically symmetric in matrix elements on the family. Replace a filtered step by $W^{-1/2}S_\alpha$ using (14), integrate the actual interior charge by parts, and retain
$[S_\alpha,W^{-1/2}]=O(\gamma_h)$. Each fixed normalized word consequently preserves the original norm and scalar spectral intensity asymptotically.

There are at most $2^{16}$ canonical distinct-index words. Multiplication by any of the sixteen normalized charges permutes these words up to the Clifford sign and an $o(L^2)$ error. Thus the whole symmetric and antisymmetric hierarchy closes as a finite approximate Clifford action on this constructed family. The unreduced imaginary and antisymmetric Gram entries become entries of this finite family; they have not been discarded or assumed to vanish.

This is not an operator identity on the full physical Hilbert space. Different canonical words need not be linearly independent. In particular, the top distinct-index charge word has nonzero norm by (19), but no argument identifies it with the fully occupied active endpoint.

## A local annihilator form lemma

The balanced endpoint commutator from [endpoint stability](core-endpoint-stability.md), rescaled and homogenized, gives

$$
[\mathsf A,a_\beta],\ [\mathsf A,a_\beta^*]:
\mathcal H\longrightarrow L^2
\quad\text{with uniform local bounds}.
\tag{26}
$$

For completeness, the bound for inputs of arbitrary form norm follows by dividing the input by its $\mathcal H$ norm in the accepted estimate for norm at most one and $q_L\le Ch$.

Since $\{a_\beta,a_\beta^*\}=4I$, compact approximation gives

$$
\begin{aligned}
q_{\mathsf A}[a_\beta z]+q_{\mathsf A}[a_\beta^*z]
={}&4q_{\mathsf A}[z]\\
&+\operatorname{Re}\langle a_\beta z,[\mathsf A,a_\beta]z\rangle
+\operatorname{Re}\langle a_\beta^*z,[\mathsf A,a_\beta^*]z\rangle\\
\le{}&C\|z\|_{\mathcal H}^2.
\end{aligned}
\tag{27}
$$

Thus $a_\beta$, its adjoint, and every fixed product $M$ of them preserve the local form space uniformly. Leibniz's rule then gives
$[\mathsf A,M]:\mathcal H\to L^2$ uniformly for fixed product length.

Let $f=F(\mathsf A)t$ and $z=\chi_jf$. If $Mz=o(1)$, then

$$
\begin{aligned}
q_{\mathsf A}[Mz]
={}&\operatorname{Re}\langle M^*Mz,\chi_j\mathsf Af\rangle\\
&+\operatorname{Re}\langle M^*Mz,[\mathsf A,\chi_j]f\rangle\\
&+\operatorname{Re}\langle Mz,[\mathsf A,M]z\rangle\\
\le{}&C_M\bigl(\|Mz\|+\gamma_h\bigr)=o(1).
\end{aligned}
\tag{28}
$$

The first and third terms use $L^2$ bounds. The middle term uses the scalar form commutator and bounded form norms. Neither $\Delta\chi_j$ nor $\mathsf Az\in L^2$ is needed. Hence an annihilator defect that is small in norm after filtering is small in the full form norm.

## The occupation induction

For a fixed charge, set $K_\beta=\{a_\beta,S_\alpha\}$. Equation (27) shows that $K_\beta:\mathcal H\to L^2$ is bounded. The endpoint vectors $U_\beta$ have a bounded directional derivative on the balanced positive-potential annulus. The exact Clifford computation from the preceding batch gives

$$
[a_\gamma,K_\beta]
=-2i\sqrt h\,c\left(
dU_\beta[X_\gamma]-dU_\gamma[X_\beta]
-\sum_j\langle U_\gamma,\partial_jU_\beta\rangle E_je_\alpha
\right),
\qquad
\|[a_\gamma,K_\beta]\|\le C\sqrt h,
\tag{29}
$$

where $(X_\beta)_j=\langle U_\beta,E_je_\alpha\rangle$ and the coefficient pairing is complex bilinear.

Suppose every annihilator product of length $k+1$ kills $t_I$ asymptotically, with $|I|=k$. For $z=\chi_{k+1}F(\mathsf A)t_I$, equations (8) and (28) make all these defects small in $\mathcal H$. Move $k+2$ annihilators through $S_\alpha z$. The resulting terms contain either $S_\alpha$ applied to a product of $k+2$ annihilators, $K_\beta$ applied to a product of $k+1$, or the $O(\sqrt h)$ commutator in (29) times bounded products. All tend to zero.

Finally
$t_{(\alpha,I)}=S_\alpha z-[S_\alpha,\chi_{k+1}]F(\mathsf A)t_I$,
and the last term is $O(\gamma_h)$. Starting from (3), induction proves

$$
\boxed{
\sum_{\ell,\beta_1,\ldots,\beta_{k+1}}
\|a_{\beta_{k+1}}\cdots a_{\beta_1}t_{I,\ell}\|^2=o(1),
\qquad |I|=k.
}
\tag{30}
$$

The same holds for normalized words, since scalar $W^{-1/2}$ commutes with the annihilators.

## The endpoint threshold

Let $H=I+iM$ be the negative-endpoint Gram matrix, with eigenvalues
$0\le\lambda_j\le2$, $\sum_j\lambda_j=16$. In canonical nonzero modes, $a=2\sqrt H\,b$. The exact summed length-$r$ annihilator square is

$$
R_r
:=
\sum_{\beta_1,\ldots,\beta_r}
(a_{\beta_r}\cdots a_{\beta_1})^*
(a_{\beta_r}\cdots a_{\beta_1})
=4^r r!\,e_r(\lambda_1n_1,\ldots,\lambda_{16}n_{16}).
\tag{31}
$$

On the opposite endpoint $P_+$, all nonzero modes are occupied. For $1\le r\le8$,

$$
e_r(\lambda_1,\ldots,\lambda_{16})
\ge2^r\binom8r,\qquad
R_r\ge8^r(8)_rP_+.
\tag{32}
$$

To prove the bound, fix all but two entries $x,y$ and keep $x+y$ fixed. The relevant elementary symmetric function is
$xy\,e_{r-2}+(x+y)e_{r-1}+e_r$ of the remaining entries. Moving $x,y$ toward the endpoints $0,2$ decreases their product and cannot increase the expression. Repeating reaches eight entries equal to two and eight equal to zero.

Equations (30)--(32) yield the uniform statement

$$
\boxed{
\sum_\ell\|P_+t_{I,\ell}\|^2=o(1),
\qquad |I|\le7.
}
\tag{33}
$$

For $r=2$, the lower constant is $8^2(8)_2=3584$, recovering the first-charge bound.

If $H\ge\gamma_0I$, then

$$
R_r\ge4^r r!\gamma_0^rP_{\ge r},\qquad
R_r\ge(4\gamma_0)^r(16)_rP_+,\qquad r\le16.
\tag{34}
$$

Thus a length-$k$ word has active occupation at most $k$, modulo $o(1)$, and its opposite endpoint is suppressed through $k=15$. No uniform conclusion beyond the stated threshold follows when the Gram matrix degenerates. Even with a Gram gap, the length-sixteen charge word need not have a nonzero fully occupied component.

The new finite hierarchy retains the source, energy, joint constraint, antisymmetric words, and occupation filtration simultaneously. The remaining negative-branch problem is whether additional BFSS structure constrains this finite action or its unresolved Gram data strongly enough to produce an incompatibility.

## Fifty-fourth-batch continuation

The fifty-fourth-batch [actual Clifford response](core-negative-clifford-response.md) adds a physical dilation seed and coordinate companions. They determine the aggregate complex first-charge Gram, retain an explicit fermion-spin angular response, and generate a conditional native 256-vector multiplet. The finite-family and order-$h$ scopes remain; no negative-endpoint exclusion or original mass-window multiplicity follows.
