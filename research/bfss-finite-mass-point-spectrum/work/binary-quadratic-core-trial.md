# Quadratic fermion correction to the core trial

## Result

Batch 99 evaluates the next actual channel beyond the invariant origin seed $\phi$ and its first Yukawa correction. The new section

$$
P_2(X)=\left(Y(X)^2-\frac{80}{3}r^2\right)\phi
\tag{1}
$$

is a nonzero physical harmonic polynomial of degree two. Its norm, angular kinetic energy, scalar-potential matrix and Yukawa coupling can all be evaluated without constructing the full fermion matrix. With arbitrary independent radial profiles in these three channels, the actual form obeys

$$
\boxed{
q[v]\ge\frac{63}{4}\|r^{-1}v\|^2,
\qquad
|\langle G,v\rangle|^2\le\frac7{18}B_Gq[v].
}
\tag{2}
$$

Here $G$ is the complete compact amplitude source and $B_G=a^{-1}\|\rho G\|^2$ is the established continuum bound, with $a$ any valid full reduced Hardy constant. Thus this richer core family still cannot pass the positive source test. The result is a structural failure of a genuine additional fermionic channel, not an exterior estimate or a single Gaussian test. It does not imply a vanishing zero-state overlap.

## Physical channel

Use the conventions and invariant fermion seed from [the preceding core calculation](binary-coupling-trial.md):

$$
H=-\tfrac12\Delta+U+Y,
\qquad U=\sum_{i<j}|x_i\times x_j|^2,
\qquad
Y=i\sqrt2\sum_{\mathrm{cyc}(a,b,c),i}
x_i^a\theta^{bT}\gamma^i\theta^c.
\tag{3}
$$

The normalized coordinate-independent vector $\phi$ is a Spin$(9)\times SU(2)$ singlet. Its use as a trial seed does not assume that an unknown zero state is nonzero at the origin. Write $Y_A=\partial_{X_A}Y$ for the $27$ coefficient matrices and $\kappa=80/3$.

The gamma-rank decomposition used in the preceding note gives the following full fermion-space identity:

$$
\boxed{
\sum_A Y_A^2
=720I-8C_{\mathrm{Spin}(9)}-3C_{\mathrm{gauge}}.
}
\tag{4}
$$

The gauge Casimir here has value $4$ on its three-dimensional vector representation. On $\phi$ the right side is $720$, and on the span of $Y_A\phi$, of type $(9,3)$, it is $720-8\cdot8-3\cdot4=644$. Consequently

$$
\Delta P_2=2(720-27\kappa)\phi=0.
\tag{5}
$$

The construction is gauge physical and a total Spin$(9)$ singlet, since $Y(X)$ is equivariant. It adds a genuine quadratic bosonic channel with a fourth-order fermion contribution. It is not a scalar radial change of either preceding channel.

## Fourth moment

The required pointwise invariant is

$$
\boxed{
\langle\phi,Y(X)^4\phi\rangle
=\frac{48512}{33}r^4+\frac{14568}{11}U(X).
}
\tag{6}
$$

Here are finite contractions establishing both coefficients. Represent the Yukawa bilinears by real antisymmetric $48\times48$ matrices $M_{ia}=\sqrt2J_a\otimes\gamma_i$, with $J_a$ the three-dimensional rotation matrices. The identities $\sum_A M_A^2=-36I$ and $\sum_A M_AM_BM_A=14M_B$ give

$$
\sum_A[Y_A,[Y_A,Y_B]]=100Y_B.
\tag{7}
$$

Using (4), the three spherical Wick contractions are $720^2$, $644\cdot720$, and $455040$. Thus, with normalized spherical measure,

$$
\langle Y(n)^4\rangle_{S^{26}}
=\frac{720^2+644\cdot720+455040}{27\cdot29}
=\frac{159680}{87}.
\tag{8}
$$

For the independent coefficient, fix one color $a$, and let $K_{bc}$ be the combined Spin$(9)$ generator on the other two colors. The same fermion algebra gives

$$
\sum_i(Y_i^a)^2=384-8K_{bc}^2-3(G^a)^2,
\qquad
[Y_i^a,Y_j^a]=-8iK_{ij},
\qquad
\sum_i\operatorname{ad}(Y_i^a)^2Y_j^a=64Y_j^a.
\tag{9}
$$

The first operator has value $240$ on $\phi$. Its contraction between the $Y_i^a\phi$ vectors is $44544$, and the alternating contraction is $43392$. For example, the intermediate Spin contraction is $18\cdot240+8\cdot240-16\cdot18=5952$, which gives $384\cdot240-8\cdot5952=44544$. The rank-one color configuration therefore has fourth moment $(240^2+44544+43392)/(9\cdot11)=48512/33$.

Invariant quartic polynomials in a real $9\times3$ matrix are spanned by $r^4$ and $U$. The rank-one value fixes the first coefficient; (8) and $\langle U(n)\rangle=8/29$ fix the second. This proves (6).

Since $\langle\phi,Y(X)^2\phi\rangle=\kappa r^2$, equation (6) yields

$$
\boxed{
\|P_2(X)\|^2
=\frac{75136}{99}r^4+\frac{14568}{11}U(X),
\qquad
N_2:=\int_{S^{26}}\|P_2(n)\|^2
=\frac{293440}{261}.
}
\tag{10}
$$

In particular, the additional section is nonzero.

## Exact three-channel form

Define the spherical sections

$$
\eta_0=\phi,\qquad
\eta_1(n)=\frac{Y(n)\phi}{\sqrt\kappa},\qquad
\eta_2(n)=\frac{P_2(n)}{\sqrt{N_2}}.
\tag{11}
$$

They are orthonormal in spherical $L^2$ and have harmonic degrees $0,1,2$. The first and third sections are pointwise orthogonal. The other cross terms vanish by odd invariant degree. The third section is normalized in spherical $L^2$; its pointwise norm is not replaced by one.

The exact Yukawa and quartic matrices are

$$
\mathsf T=
\begin{pmatrix}
0&\sqrt{80/3}&0\\
\sqrt{80/3}&0&\sqrt{3668/87}\\
0&\sqrt{3668/87}&0
\end{pmatrix},
\qquad
\mathsf M=
\operatorname{diag}\left(\frac8{29},\frac8{29},\frac{86638}{312697}\right).
\tag{12}
$$

For the new Yukawa entry, $\langle\eta_1,Y(n)\eta_2\rangle=\sqrt{N_2/\kappa}$. All diagonal Yukawa entries vanish because the corresponding invariant polynomials have odd degree $1,3$ or $5$. The quartic off-diagonal entries vanish by pointwise orthogonality or parity.

The last quartic entry retains the nonconstant norm in (10). Its only extra scalar input is

$$
\langle U(n)^2\rangle_{S^{26}}=\frac{208}{2697}.
\tag{13}
$$

To evaluate it, write $U$ as the sum of $108$ squared $2\times2$ minors of a standard Gaussian $9\times3$ matrix. Wick contraction gives $\mathbb E U^2=108[21\cdot3\cdot4+14(8+2\cdot6)+(24+2\cdot8)]=61776$. Division by $\mathbb E r^8=27\cdot29\cdot31\cdot33$ gives (13). Equations (10) and (13) then give the last entry in (12). In particular, $\mathsf M\ge(8/29)I$; equivalently, its last diagonal excess is the positive coefficient of $U$ in (10), times the spherical variance of $U$, divided by $N_2$.

For arbitrary independent radial profiles $h=(h_0,h_1,h_2)^T$, put $v=\sum_{j=0}^2h_j(r)\eta_j(n)$. The actual compressed form is

$$
\boxed{
q[v]=\int_0^\infty r^{26}
\left[
\frac12|h'|^2
+\frac1{r^2}h^*\operatorname{diag}(0,13,27)h
+r^4h^*\mathsf Mh+r h^*\mathsf Th
\right]dr.
}
\tag{14}
$$

The sphere-area convention is absorbed into the normalized angular sections. This formula retains the entire Hamiltonian on the stated trial family. Smooth compact radial profiles form a core, and closure extends it to the corresponding radial form domain.

## Uniform failure of the positive test

The matrix in (12) has eigenvalues $0$ and $\pm\sqrt{1996/29}$. Radial Hardy in dimension $27$, the nonnegative angular kinetic matrix and $\mathsf M\ge(8/29)I$ imply

$$
\begin{aligned}
q[v]
&\ge\int_0^\infty r^{24}|h|^2
\left[\frac{625}{8}+\frac8{29}r^6
-\sqrt{\frac{1996}{29}}r^3\right]dr\\
&\ge\left[\frac{625}{8}
-\frac{1996/29}{4(8/29)}\right]\|r^{-1}v\|^2
=\frac{63}{4}\|r^{-1}v\|^2.
\end{aligned}
\tag{15}
$$

No optimization over the three radial profiles can evade this bound. Since $\rho^{-1}\le r^{-1}$, weighted Cauchy--Schwarz and the already established $a\le49/8$ give

$$
|\langle G,v\rangle|^2
\le\|\rho G\|^2\|\rho^{-1}v\|^2
\le\frac{4a}{63}B_Gq[v]
\le\frac7{18}B_Gq[v].
\tag{16}
$$

The entire source $G$ occurs in this estimate. No projection or component of its zero-pole residue is discarded. The inequality excludes all radial cutoffs, radial polynomial factors and independent radial coefficients within this three-channel space, including the quadratic correction $(1+bY+cY^2)f(r)\phi$.

The new channel is now explicitly identified and its actual couplings are available for any later enlargement. It is insufficient on its own. A further search must change the angular content beyond these three harmonic sections, or allow dependence on additional bosonic invariants. A sharper source-specific continuum subtraction is another possibility not tested by (16). This bounded calculation supplies no nonzero amplitude or positive point-spectrum conclusion.

## Provenance

The own-unit entry was reread in full. One focused algebra helper derived the new quadratic section, fourth moments and angular matrices. The route lead developed the finite Lie contractions, evaluated the scalar Wick moment with `uv run`, and obtained the uniform three-channel bound. No broad search or additional branch was opened. Only this unit and temporary resources were used; no forum, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note was written; shared metadata and publication remain with the root. The new result awaits independent review.
