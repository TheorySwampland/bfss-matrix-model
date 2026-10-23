# Binary explicit outgoing packet

Date: 2026-10-23. Batch: 092. Status: explicit cone tails and an integrable weighted bound for the specified physical binary coefficient, retaining the complete SU(2) child. The estimate applies through three channel-charge factors and supplies the propagation input for the [static charge radiation construction](binary-static-charge-radiation.md). It does not itself construct a physical wave operator or estimate the aggregate radiation deficit.

The unit [ENTRY](../ENTRY.md) was read fully. The child propagation input is the exact charge finite-speed statement in [binary phase-space capture](binary-phase-space-capture.md). The compact child seed uses the accepted [numerical charge coefficient](su2-numerical-charge-coefficient.md), without repeating its calculation. No child scattering-position coordinate, child point projection or kinetic-energy domination by the full child energy is used.

## Fixed preparation

Use physical units and write

$$
A=H_2,\qquad K=A+\tfrac12p_y^2,\qquad
S^2=K,\qquad r=|y|,
$$
$$
r_0=2^{6016},\qquad R_t=r_0+t,\qquad
\epsilon=2^{-12},\qquad q_*=2^{-20},\qquad
a_0=r_0/16.
\tag{1}
$$

Here $S$ is one actual channel supercharge. Its child part is a physical self-adjoint $Q_2$ with $Q_2^2=A$; its center part is the usual Clifford-linear symbol in $p_y$. The two parts anticommute.

Let $b_0$ be the specified unit compact physical singlet seed with

$$
\operatorname{supp}b_0\subset\{|B|\le2^{123}\},
\qquad
\|Q_2b_0\|^2\le2^{-222}.
\tag{2}
$$

These bounds follow from the numerical child preparation at radius $2^{120}$ used in the companion construction. Keep an even real cutoff $0\le\chi\le1$, equal to one on $|q|\le q_*/2$, zero on $|q|\ge q_*$, with

$$
\|\chi^{(k)}\|_\infty\le2^{100}q_*^{-k},
\qquad 0\le k\le8.
\tag{3}
$$

A compact $C^8$ switch suffices for the bounds below. Set

$$
b=\frac{\chi(Q_2)b_0}{\|\chi(Q_2)b_0\|}.
\tag{4}
$$

The spectral theorem and (2) give

$$
\|\chi(Q_2)b_0\|^2\ge1-4q_*^{-2}2^{-222}
=1-2^{-180},
\tag{5}
$$

so the normalization factor is less than two. Because $\chi$ is even, this is a function of the full $A$ and retains the singlet.

Take the normalized highest degree-$13$ outer harmonic $Y_{13}$ and the unit highest vector $v_{44}$ in the outer Clifford $44$. The specified packet is

$$
\widehat f(B,k\omega)
=b(B)\rho(k)e^{-ir_0k}Y_{13}(\omega)v_{44},
\tag{6}
$$

where

$$
\operatorname{supp}\rho\subset
[\sqrt{3/2}-2^{-12},\sqrt{3/2}+2^{-12}]
\Subset[1,5/4],
$$
$$
\int|\rho(k)|^2k^8\,dk=1,\qquad
\max_{0\le j\le8}\|\rho^{(j)}\|_\infty\le2^{150}.
\tag{7}
$$

Its ordinary type is $(15,0,0,0)$. The energy support lies in the interval near $3/4$ used in the angular-incidence construction; in particular

$$
\|f\|=1,\qquad \mathbf1_{[0,4/5]}(K)f=f,
\qquad \|S^jf\|\le1\quad(0\le j\le3).
\tag{8}
$$

The charge factors in (8) need not preserve that ordinary type separately. They are used only in graph estimates. The initial coefficient and its scalar $K$ propagation retain their type.

## Uniform packet bound

Put $u_j(t)=e^{-itK}S^jf$. The following deliberately enlarged constants hold for $0\le j\le3$ and $t\ge0$:

$$
\boxed{
\begin{aligned}
\|\mathbf1_{\{r<R_t/2\ {\rm or}\ r>2R_t\}}u_j(t)\|
&\le2^{500}R_t^{-7/2},\\
\|\mathbf1_{\{|B|>\epsilon R_t/16\}}u_j(t)\|
&\le2^{280}R_t^{-3}.
\end{aligned}}
\tag{9}
$$

Consequently the good region

$$
\mathcal G_t=\{R_t/2\le r\le2R_t,\ |B|\le\epsilon R_t/16\}
\tag{10}
$$

lies strictly inside $|B|<\epsilon r/4$. Every loss outside it is bounded by $2^{501}R_t^{-3}$.

For the exact exterior weight and collar required by the static reconstruction, define

$$
w_{a_0}(r)=\mathbf1_{\{r\ge2a_0\}}r^{-3/2},
$$
$$
\mathcal E_{a_0}
=\{5a_0/2\le r\le3a_0\}
\cup
\{r\ge5a_0/2,\ \epsilon/4\le|B|/r\le\epsilon/2\}.
\tag{11}
$$

Then

$$
\boxed{
\begin{aligned}
\int_0^\infty\|w_{a_0}u_j(t)\|\,dt
&\le2^{510}r_0^{-1/2},&&0\le j\le3,\\
\int_0^\infty
\|\mathbf1_{\mathcal E_{a_0}}r^{-1}u_j(t)\|\,dt
&\le2^{515}r_0^{-3},&&0\le j\le3.
\end{aligned}}
\tag{12}
$$

Both are smaller than $2^{1000}r_0^{-1/2}$. All constants refer to the specified cutoff, profile, child seed and fixed angular degree.

## Complete child tail

The exact child wave group $e^{isQ_2}$ has propagation distance at most $|s|/\sqrt2$, hence at most $|s|$, in the physical child radius. For $m\le3$, the child factors in $S^jf$ have the form $Q_2^m\chi(Q_2)b_0$ up to the normalization in (5). Its Schrödinger propagation is obtained from the scalar multiplier

$$
m_{t,m}(q)=q^m\chi(q)e^{-itq^2}.
\tag{13}
$$

Let $\rho_B=\epsilon R_t/16=2^{-16}R_t$ and $D=\rho_B-2^{123}$. The chosen $r_0$ implies

$$
D\ge2^{-17}R_t,\qquad 2tq_*\le D/4.
\tag{14}
$$

Only Fourier times $|s|>D$ can contribute outside $|B|>\rho_B$. Write $q=q_*x$. On this Fourier tail the phase is $sq_*x-tq_*^2x^2$ and

$$
|\partial_x\Phi|\ge\tfrac34q_*|s|,
\qquad
|\partial_x^2\Phi|=2tq_*^2\le\tfrac14q_*|s|.
\tag{15}
$$

The derivatives through order four of $q_*^mx^m\chi(q_*x)$ are bounded by $2^{110}$ on $|x|\le1$. Four integrations by parts, with the endpoint terms zero because of compact $C^8$ support, give the safe bound

$$
|\widehat m_{t,m}(s)|\le2^{120}q_*^{-3}|s|^{-4},
\qquad |s|>D.
\tag{16}
$$

For an explicit accounting, the fourth adjoint integration-by-parts operator for a quadratic phase has coefficient magnitudes $1,10,45,105,105$ multiplying the successive amplitude derivatives and powers of $\Phi''/\Phi'$. Equations (15) and the support length two leave far less than the factor $2^{120}$ in (16).

Integrating (16) over $|s|>D$, using the Fourier normalization, (5), $q_*^{-3}=2^{60}$ and $D^{-3}\le2^{51}R_t^{-3}$, gives a bound below $2^{240}R_t^{-3}$ for each child term. The finite channel-charge expansion through $S^3=KS$, including bounded center momentum factors on (7), is covered by $2^{280}R_t^{-3}$. This proves the second line of (9).

This is a bound from the actual compact seed through the full child charge functional calculus. It neither replaces $A$ by a free child Hamiltonian nor uses a child eigenfunction.

## Outer radial tail

In nine dimensions, the unitary radial Fourier transform in harmonic degree $L$ has half-density formula

$$
v_L(t,r)=\sqrt r\int_0^\infty
\sqrt k\,J_{L+7/2}(rk)\,h_L(k)
e^{-i(r_0k+tk^2/2)}\,dk,
\tag{17}
$$

with $h_{13}=k^4\rho(k)$ for the initial packet. The angular norm is one. Applying $S$ introduces only degrees $12,13,14$ and bounded powers of $k$ and $Q_2$; $S^2=K$ and $S^3=KS$ introduce no additional angular degrees. There are fewer than $2^{10}$ terms after using the Clifford norm bounds.

For $L\in\{12,13,14\}$, put $n=L+3\le17$. The half-integer Bessel formula is a finite sum of sine and cosine terms with coefficients

$$
c_{n,j}=\frac{(n+j)!}{2^j j!(n-j)!},\qquad 0\le j\le n.
\tag{18}
$$

The common factor is $\sqrt{2/(\pi rk)}$. The sum of coefficient magnitudes is less than $2^{180}$, using $(n+j)!\le34^{34}<2^{174}$ and at most eighteen terms. For $r\ge1$, each resulting integral has amplitude $k^{-j}h_L(k)$, whose first four derivatives are bounded by $2^{210}$ after including every charge term.

Its phase is

$$
\Phi_\pm(k)=\pm rk-r_0k-tk^2/2.
\tag{19}
$$

For $r<R_t/2$, $|\Phi_\pm'|\ge R_t/2$. For $r>2R_t$, the positive phase has $|\Phi_+'|\ge r/4$, and the negative phase has a larger derivative. In each case $t/|\Phi_\pm'|\le4$. The same four integrations by parts as above therefore bound the integrals by $2^{240}R_t^{-4}$ in the lower tail and by $2^{240}(r+R_t)^{-4}$ in the upper tail. Multiplying by (18) and integrating the squared radial half density gives a norm smaller than $2^{490}R_t^{-7/2}$.

For $0<r<1$, use the convergent Bessel series instead of the singular-looking finite trigonometric expression. On $k\in[1,5/4]$, its first four $k$ derivatives, including the half-density factors, are bounded by $2^{80}r^{L+4}$. Integration by parts only against $-r_0k-tk^2/2$ gives an integrable lower-tail bound with the same enlarged constant. Adding all terms proves the first line of (9). No stationary-phase asymptotic with an unspecified remainder is used.

## Integrated weight and collar

On the good outer region, $r^{-3/2}\le2^{3/2}R_t^{-3/2}$ and $\|u_j(t)\|\le1$. On its complement with $r\ge2a_0=r_0/8$, the weight is at most $(r_0/8)^{-3/2}$. Thus (9) yields

$$
\|w_{a_0}u_j(t)\|
\le3R_t^{-3/2}
+2^{505}r_0^{-3/2}R_t^{-7/2}.
\tag{20}
$$

Integration proves the first line of (12), with room to spare.

The radial collar in (11) is contained in $r<R_t/2$. On every part of the collar, $r^{-1}\le(2a_0)^{-1}=8/r_0$. On the good outer region, the conic collar additionally implies

$$
|B|\ge\epsilon r/4\ge\epsilon R_t/8,
\qquad r^{-1}\le2/R_t.
$$

Consequently

$$
\|\mathbf1_{\mathcal E_{a_0}}r^{-1}u_j(t)\|
\le2^{504}r_0^{-1}R_t^{-7/2}
+2^{281}R_t^{-4}.
\tag{21}
$$

Integrating the two explicit powers proves the second line of (12). The estimate retains both the radial and conic transition, including their intersection.

## Compact initial coefficient

Choose an invariant scalar cutoff $\eta$ equal to one on

$$
3r_0/4\le r\le3r_0/2,\qquad |B|\le\epsilon r/8,
$$

and supported in

$$
r_0/2<r<2r_0,\qquad |B|<\epsilon r/4.
\tag{22}
$$

It may be chosen with $|\nabla\eta|\le2^{24}/r_0$. The same estimates at $t=0$, with the smaller plateau margins, give

$$
\|(1-\eta)S^jf\|\le2^{600}r_0^{-3},
\qquad 0\le j\le3.
\tag{23}
$$

The exact first-order charge commutator is bounded by the cutoff gradient and is supported in those tails. Hence

$$
\|[S,\eta]f\|\le2^{624}r_0^{-4}.
\tag{24}
$$

For the normalized compact coefficient $f_c=\eta f/\|\eta f\|$, equations (8), (23) and (24) imply

$$
\boxed{
\|f-f_c\|\le2^{602}r_0^{-3},\qquad
q_K[f_c]=\|Sf_c\|^2<7/8.
}
\tag{25}
$$

For example $\|\eta f\|>0.99$ and $\|S\eta f\|<0.901$, which already suffice. This uses $S^2=K$ rather than a false separate child kinetic estimate.

The coefficient cutoff is rotation invariant and preserves the initial type $(15,0,0,0)$. Under the accepted compact-fast binary isometry with $|Y|\le1$ and trace-orthogonal coordinates, its physical support is contained in $B_{3r_0}\Subset B_{2^{6019}}$, by (22) and $|X|^2=|B|^2+|y|^2+|Y|^2$. The physical Hamiltonian form comparison, the static filtered reconstruction and its Cook estimate belong to the companion construction. Equation (25) does not replace those steps.

## Scope

The new bound is a finite-radius propagation estimate for the specified complete-child coefficient and its first three charge graphs. It controls the actual exterior weight and every collar of the static reconstruction at the unchanged physical radius. No half-wave invariance principle or ordinary-type projection through a fixed individual charge is needed. The construction of the physical radiation vector and its overlap with the complete Dirichlet observation still uses the separate filtered intertwiner and physical form estimate.
