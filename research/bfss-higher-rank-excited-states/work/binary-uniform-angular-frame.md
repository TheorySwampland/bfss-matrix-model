# Binary uniform angular frame

Date: 2026-10-23. Batch: 093. Status: a uniform physical radiation and compact-source frame through scalar angular degree $2^{2000}$, at the unchanged observation radius. The resulting Hilbert–Schmidt capture grows by the full frame dimension. Every estimate below is an operator estimate on the angular coefficient space; no sum of individual packet errors is used. The reducing closure still has ordinary second row at most two, and no upper bound for the complete radiation deficit follows.

The unit [ENTRY](../ENTRY.md) was read fully. Keep the actual child preparation, scalar momentum profile and static physical reconstruction of [explicit outgoing packet](binary-explicit-outgoing-packet.md) and [static charge radiation](binary-static-charge-radiation.md). The new calculation is a uniform large-order Bessel estimate and its frame consequence; it does not repeat the earlier degree-thirteen calculation or any numerical charge coefficient.

## Angular coefficient

Retain

$$
A=H_2^{\rm phys},\qquad K=A+\tfrac12p_y^2,\qquad
S^2=K,\qquad r_0=2^{6016},\qquad a_0=r_0/16,
$$
$$
\epsilon=2^{-12},\qquad q_*=2^{-20},\qquad
R_t=r_0+t,\qquad
M=2^{2000},\qquad N=M+5<2^{2001}.
\tag{1}
$$

The fixed unit child singlet is $b=\chi(Q_2)b_0/\|\chi(Q_2)b_0\|$, with the full physical $Q_2^2=A$, the same even cutoff supported in $|q|\le q_*$, and the same compact seed supported in $|B|\le2^{123}$. In particular no child point projection is introduced. Let $\mathcal F_{\rm out}$ be the complete outer Clifford space, of dimension $256$, and let $\mathcal H_L$ be the scalar degree-$L$ harmonic space on $S^8$. Define

$$
\mathcal U_M=\bigoplus_{L=0}^M
\mathcal H_L\otimes\mathcal F_{\rm out},
\qquad
(\widehat{\Phi u})(B,k\omega)
=b(B)\rho(k)e^{-ir_0k}u(\omega).
\tag{2}
$$

The fixed $\rho$ is normalized in $k^8\,dk$, supported in $[\sqrt{3/2}-2^{-12},\sqrt{3/2}+2^{-12}]$, and has the derivative bounds stated in the earlier preparation. Consequently $\Phi$ is an isometry and

$$
\mathbf1_I(K)\Phi=\Phi,\qquad
I=[3/4-1/128,3/4+1/128],\qquad
\|S^j\Phi\|\le1\quad(0\le j\le3).
\tag{3}
$$

The physical unequal-block binary coefficient permits this whole angular and outer-Clifford space. Child gauge invariance is already imposed in $b$, and the accepted fast embedding $J$ performs the full parent gauge reconstruction.

The frame dimension is exactly

$$
D=256\left[
\binom{M+8}{8}+\binom{M+7}{8}
\right],
\qquad 2^{15992}<D<2^{16017}.
\tag{4}
$$

Here $\dim\mathcal H_L=\binom{L+8}{8}-\binom{L+6}{8}$, and summation telescopes. The lower estimate uses $8!<2^{16}$, and the upper estimate uses $M+8<2M$.

## Uniform radial estimate

The new bounds, with norms from $\mathcal U_M$ to the full coefficient Hilbert space, are

$$
\boxed{
\begin{aligned}
\|\mathbf1_{\{r<R_t/2\ {\rm or}\ r>2R_t\}}
e^{-itK}S^j\Phi\|
&\le2^{400}\bigl(R_t^{-7/2}+N^{10}R_t^{-4}\bigr),\\
\|\mathbf1_{\{r\ge4N^2,\ r<R_t/2\ {\rm or}\ r>2R_t\}}
e^{-itK}S^j\Phi\|
&\le2^{400}R_t^{-7/2},\\
\|\mathbf1_{\{|B|>\epsilon R_t/16\}}
e^{-itK}S^j\Phi\|
&\le2^{280}R_t^{-3},
\qquad 0\le j\le3.
\end{aligned}}
\tag{5}
$$

In the second line the set means $r\ge4N^2$ intersected with the displayed outer bad region. The advantage is that

$$
4N^2<2^{4004}<r_0/8=2a_0.
\tag{6}
$$

Thus every exterior reconstruction weight and collar lies in the second line of (5), where the constant is independent of the angular cutoff.

To prove (5), first consider a single harmonic degree $\ell\le M+1$ and a radial profile $h(k)$ of the form $k^{4+d}\rho(k)$, $0\le d\le3$. The radial Fourier half density is

$$
v_\ell(t,r)
=\sqrt r\int_0^\infty
\sqrt k\,J_{\ell+7/2}(rk)h(k)
e^{-i(r_0k+tk^2/2)}\,dk.
\tag{7}
$$

Put $n=\ell+3<N$. The exact half-integer trigonometric expansion has coefficients

$$
c_{n,j}=\frac{(n+j)!}{2^j j!(n-j)!}
=\frac1{2^j j!}
\prod_{s=0}^{j-1}(n-s)(n+s+1),
\qquad 0\le j\le n.
\tag{8}
$$

For $r\ge4N^2$,

$$
c_{n,j}r^{-j}\le\frac{x^j}{j!},
\qquad x=\frac{n(n+1)}{2r}\le\frac18.
\tag{9}
$$

The common Bessel half density in (7) cancels the factor $(rk)^{-1/2}$. The remaining amplitudes are constant multiples of $c_{n,j}r^{-j}k^{-j}h(k)$. Since $k\ge1$, each of their first four momentum derivatives costs at most a fixed profile constant times $(j+4)^4$. The elementary exponential moment bound

$$
\sum_{j=0}^{\infty}(j+4)^4\frac{x^j}{j!}<2^{12},
\qquad 0\le x\le\tfrac18,
\tag{10}
$$

makes the sum of those amplitude derivatives less than $2^{210}$, uniformly in $n$ and $r\ge4N^2$.

The phases are $\Phi_\pm(k)=\pm rk-r_0k-tk^2/2$. On the lower bad region their first derivatives have magnitude at least $R_t/2$. On the upper bad region they have magnitude at least $r/4$, and hence at least $(r+R_t)/6$. Also $t/|\Phi_\pm'|\le4$. Four integrations by parts therefore give a bound $2^{260}R_t^{-4}$ in the lower region and $2^{260}(r+R_t)^{-4}$ in the upper region. All endpoint terms vanish by the compact $C^8$ profile. Squared radial integration gives $2^{262}R_t^{-7/2}$ for each profile, independently of $\ell$.

The complementary interval $1\le r\le4N^2$ needs a different estimate. For every half-integer $\nu\ge7/2$ and $0\le m\le4$,

$$
|J_\nu^{(m)}(z)|\le2,\qquad z\ge1.
\tag{11}
$$

Indeed, the [Bessel derivative recurrence](https://dlmf.nist.gov/10.6.E1) expresses $J_\nu^{(m)}$ as $2^{-m}$ times a binomial sum of Bessel functions of orders $\nu-m,\nu-m+2,\ldots,\nu+m$. These orders are half-integers at least $-1/2$. For order $\alpha\ge1/2$, the real [Schläfli representation](https://dlmf.nist.gov/10.9.E6) gives

$$
|J_\alpha(z)|
\le1+\frac1\pi\int_0^\infty e^{-\alpha s-z\sinh s}\,ds
\le1+\frac1{\pi\alpha}<2.
\tag{12}
$$

For the only remaining order, $J_{-1/2}(z)=\sqrt{2/(\pi z)}\cos z$, the same bound holds on $z\ge1$. Taking the binomial sum proves (11).

Using (11) directly in (7), the first four momentum derivatives of its whole Bessel amplitude are bounded by $2^{180}r^{9/2}$ for $r\ge1$. Integrate four times against the single phase $-r_0k-tk^2/2$, whose derivative has magnitude at least $R_t$. This gives

$$
|v_\ell(t,r)|\le2^{210}r^{9/2}R_t^{-4},
\qquad
\|v_\ell(t,\cdot)\|_{L^2(1,4N^2)}
\le2^{220}N^{10}R_t^{-4}.
\tag{13}
$$

For $0<r<1$, use the convergent Bessel series. Its first four momentum derivatives, after the half-density and fixed profile factors, are bounded by $2^{190}r^{\ell+4}$ uniformly in $\ell\ge0$. This follows directly from the factorial denominator $\Gamma(\ell+9/2+q)q!$: it absorbs the four powers of $\ell+2q$ produced by differentiation, while $rk\le5/4$. The same integration by parts gives a radial $L^2$ bound below $2^{220}R_t^{-4}$. No singular large-$r$ trigonometric estimate is used at the origin.

These scalar estimates extend to the whole angular direct sum by orthogonality. In particular, for a fixed radial profile the restricted radial operator is diagonal in $\ell$ and is the identity on each harmonic multiplicity space. Its norm is the supremum of the radial bounds, not their sum.

The factors $S^j$ do not invalidate this observation. Write $S=Q_2+C(p_y)$ with the actual graded anticommutation and $C(p_y)^2=|p_y|^2/2$. Multiplication by $C(\omega)$ has angular operator norm $1/\sqrt2$ and takes degrees at most $M$ to degrees at most $M+1$. The formulas $S^2=K$ and $S^3=KS$ contain at most four separated child/radial terms, with bounded powers of $k$ and $Q_2$. Apply the diagonal radial estimate after this bounded angular multiplication, and sum only those four terms. The margin up to $2^{400}$ covers them. No projection back into $\mathcal U_M$ is applied after a charge.

The complete-child finite-speed proof from the earlier packet estimate is unchanged: it is a scalar multiplier estimate for $Q_2^m\chi(Q_2)e^{-itQ_2^2}b_0$, $m\le3$, tensored with a bounded angular map. It therefore gives the third line of (5) in operator norm, with the same $2^{280}$ coefficient and no angular multiplicity factor.

## Weighted propagation

Keep the literal reconstruction weight and both collars

$$
w_{a_0}=\mathbf1_{\{r\ge2a_0\}}r^{-3/2},
\qquad
\mathcal E_{a_0}
=\{5a_0/2\le r\le3a_0\}
\cup
\{r\ge5a_0/2,\ \epsilon/4\le|B|/r\le\epsilon/2\}.
\tag{14}
$$

By (6), only the uniform large-radius line of (5) is needed on these supports. On the good outer region $r^{-3/2}\le3R_t^{-3/2}$. On its complement the weight is at most $2^5r_0^{-3/2}$. Thus

$$
\|w_{a_0}e^{-itK}S^j\Phi\|
\le3R_t^{-3/2}
+2^{405}r_0^{-3/2}R_t^{-7/2}.
\tag{15}
$$

The radial collar lies in the outer bad region. On the good outer region the conic collar implies $|B|\ge\epsilon R_t/8$ and $r^{-1}\le2/R_t$. Consequently

$$
\|\mathbf1_{\mathcal E_{a_0}}r^{-1}e^{-itK}S^j\Phi\|
\le2^{404}r_0^{-1}R_t^{-7/2}
+2^{281}R_t^{-4}.
\tag{16}
$$

Integrating these operator norms proves, with the earlier convenient envelopes,

$$
\boxed{
\begin{aligned}
\int_0^\infty\|w_{a_0}e^{-itK}S^j\Phi\|\,dt
&\le2^{510}r_0^{-1/2},\\
\int_0^\infty
\|\mathbf1_{\mathcal E_{a_0}}r^{-1}e^{-itK}S^j\Phi\|\,dt
&\le2^{515}r_0^{-3},
\qquad 0\le j\le3.
\end{aligned}}
\tag{17}
$$

These are integrals of operator norms. They are stronger than separate uniform bounds on the integral for individual columns.

## Compact source isometry

Use the invariant scalar cutoff $\eta$ equal to one on $3r_0/4\le r\le3r_0/2$, $|B|\le\epsilon r/8$, supported in $r_0/2<r<2r_0$, $|B|<\epsilon r/4$, with $|\nabla\eta|\le2^{24}/r_0$. At time zero the smaller outer plateau margins change only fixed integration-by-parts constants. Equations (5) and (13) therefore give

$$
\|(1-\eta)S^j\Phi\|
\le2^{500}\bigl(r_0^{-3}+N^{10}r_0^{-4}\bigr)
<\tau:=2^{-3500},
\qquad 0\le j\le3.
\tag{18}
$$

For example, the second term is less than $2^{500+20010-24064}=2^{-3554}$, and the first is smaller still.

Set

$$
C=\eta\Phi,\qquad T=C^*C,\qquad
\Phi_c=CT^{-1/2},\qquad G=J\Phi_c.
\tag{19}
$$

Since $\|C-\Phi\|<\tau$, one has $(1-\tau)^2I\le T\le I$. The polar normalization is well defined on all of $\mathcal U_M$, and

$$
\Phi_c^*\Phi_c=G^*G=I,\qquad
\|\Phi_c-\Phi\|\le2\tau.
\tag{20}
$$

For the second estimate, $\|C(T^{-1/2}-I)\|=\|I-T^{1/2}\|\le\tau$. This is the step that avoids a dimension-dependent normalization error.

The charge product rule gives

$$
\|S\Phi_c\|
\le\frac{\sqrt{4/5}+2^{24}r_0^{-1}}{1-\tau}
<\sqrt{7/8}.
\tag{21}
$$

Every source $Gu$ is supported in $B_{3r_0}\Subset B_{2^{6019}}$. The accepted physical retained-graph estimate, with annular lower radius $r_0/2$, applies to the entire compact coefficient range and gives

$$
\|QG\|
\le\sqrt{7/8}+2^{15}r_0^{-1}\sqrt{15/8}<1.
\tag{22}
$$

Thus $G$ is an actual compact physical source isometry, with $\sup_{\|u\|=1}q_H[Gu]<1$. The polar normalization preserves support and covariance because it only combines vectors in the already compact, invariant coefficient space.

## Radiation comparison

Let $\mathcal W=W\Phi$ for the accepted actual binary wave operator. The static charge reconstruction has defect $\mathcal R=QD-DS$, with the numerical weighted estimate and the physical spectral cutoff identity of the companion note. Insert (17) directly into those operator estimates. The Hamiltonian Cook integral is bounded by

$$
\int_0^\infty
\bigl(2\|\mathcal R e^{-itK}\Phi\|
+\|\mathcal R e^{-itK}S\Phi\|\bigr)\,dt
\le2^{600}r_0^{-1/2}.
\tag{23}
$$

In particular the comparison converges in operator norm on $\mathcal U_M$. The same static leading identification identifies its limit with $W\Phi$. The accepted wave operator is isometric and covariant, and its output is absolutely continuous with energy support in $I$. Combining the global physical spectral-cutoff error, the static correction and (20) gives

$$
\boxed{
\mathcal W^*\mathcal W=I,\qquad
\|\mathcal W-G\|
\le2^{600}r_0^{-1/2}
+2^{70}a_0^{-1}
+2^{40}a_0^{-3/2}
+2\tau
<2^{-1808}.
}
\tag{24}
$$

The ordinary rotation decomposition is used only for the original coefficient and the covariant wave operator. The intermediate individual charge need not preserve it.

## Complete observation capture

Keep the unchanged complete physical Dirichlet observation and filter

$$
R=2^{6019},\qquad S_{\rm obs}=R+2^{14},\qquad
P=e_{B_{S_{\rm obs}}}
\mathbf1_{[0,4]}(H_{B_{S_{\rm obs}}}^{\rm phys})
r_{B_{S_{\rm obs}}},
\qquad F(E)=E e^{-(E-3/4)^2}.
\tag{25}
$$

Equation (22) and the compact support of $G$ imply

$$
G^*(1-P)G<\tfrac14 I.
\tag{26}
$$

For each unit $u\in\mathcal U_M$, put $g=Gu$ and $w=\mathcal Wu$. Then (24), (26), and $|F(E)-3/4|<1/32$ on $I$ give

$$
\operatorname{Re}\langle w,Pg\rangle
>\tfrac34-\tfrac1{16}=\tfrac{11}{16},
$$
$$
\boxed{
\operatorname{Re}
\langle u,\mathcal W^*F(H)PG\,u\rangle
>\tfrac34\cdot\tfrac{11}{16}-\tfrac1{32}
=\tfrac{31}{64}.
}
\tag{27}
$$

Thus the whole $D$-dimensional compression has positive real part bounded below by $31/64$, and all its singular values exceed $31/64$. With the finite frame projection $Q_M=\mathcal W\mathcal W^*$,

$$
\boxed{
\|Q_MF(H)P\|_{\rm HS}^2
\ge\|\mathcal W^*F(H)PG\|_{\rm HS}^2
>D\left(\frac{31}{64}\right)^2.
}
\tag{28}
$$

The orthonormal compact source map $G$, rather than independently normalized columns, justifies the Hilbert–Schmidt restriction in this inequality.

## Angular scope

The complete angular family still has a strict representation-theoretic limitation:

$$
\boxed{\lambda_2\le2}
\tag{29}
$$

for every ordinary $\operatorname{Spin}(9)$ type in its range, even if the scalar harmonic cutoff is removed. To see this, the diagonal representation on $L^2(S^8)\otimes\mathcal F_{\rm out}$ is the induced representation from $\mathcal F_{\rm out}|_{\operatorname{Spin}(8)}$, where $\operatorname{Spin}(8)$ fixes one direction. Frobenius reciprocity and the branching interlacing require a common stabilizer type $\tau$ with $\lambda_1\ge\tau_1\ge\lambda_2$. The outer Clifford representation is

$$
\mathcal F_{\rm out}=44\oplus84\oplus128,
$$

whose respective highest first coordinates are $2,1,3/2$. Its stabilizer types therefore all have $\tau_1\le2$, proving (29). The child is a singlet throughout, including under spectral functions of $K$.

Let $P_{\rm band}$ be the minimal reducing physical radiation projection containing $\operatorname{Ran}\mathcal W$. It lies in the absolutely continuous subspace, has energy in $I$, and retains (29). It may have infinite rank; it is not identified with the finite frame projection $Q_M$. Both projections are orthogonal to the old contact sector $(6,6,6,0)$. Hence for an old radiation projection $P_{\rm old}\le\Pi_{(6,6,6,0)}$, the actual reducing enlargement satisfies

$$
\boxed{
\begin{aligned}
&\|(1-P_{\rm old})F(H)P\|_{\rm HS}^2
-\|(1-P_{\rm old}-P_{\rm band})F(H)P\|_{\rm HS}^2\\
&\hspace{25mm}
=\|P_{\rm band}F(H)P\|_{\rm HS}^2
>D\left(\frac{31}{64}\right)^2.
\end{aligned}}
\tag{30}
$$

This is a dimension-sized aggregate improvement at the original observation, with the full gauge and outer Clifford spaces retained. It supplies no upper deficit bound. In fact the independent [filtered observation width](su3-filtered-observation-width.md) gives $2^{108018}$ singular values of $F(H)P$ above $1/4$, so the finite frame here satisfies

$$
\|(1-Q_M)F(H)P\|_{\rm HS}^2
>\frac{2^{108018}-D}{16}.
\tag{31}
$$

This finite-rank obstruction applies to $Q_M$ and does not apply to the potentially infinite-rank $P_{\rm band}$. That reducing closure still misses every ordinary type with $\lambda_2>2$, but no quantitative mass of the complete filtered observation in those missing types is asserted here. The higher-rank positive-point-spectrum question remains unresolved.
