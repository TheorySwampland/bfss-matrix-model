# Core-gap normal response

The complete coherent slow source can be controlled without an infinite symbol expansion. On a compact physical phase observation, the actual selected charge satisfies

$$
D J_\chi-J_\chi D_s=N_{\rm e}+R_{\rm o},
\qquad \|N_{\rm e}\|\le C\sqrt h,
\qquad \|R_{\rm o}\|^2\le Ch\lambda+Ce^{-cN}.
\tag{1}
$$

The subscripts denote fast fermion parity. The slow commutator in $N_{\rm e}$ has an exact finite anti-Wick formula, and its second-order quantization term, including the stated cutoff terms, is $O(h)$ in charge norm. This integrates the late fiftieth-batch fast-column estimate into the complete charge. It does not make the remaining even source small enough for canonical mass transfer.

The new complete-complement identity below separates the actual even return into a bounded positive slow-target metric and a precise response commutator. Its frozen counterpart has an additional positive Clifford metric decomposition and a mass-compatible anisotropic remainder. These actual and frozen statements are distinguished throughout. A centered Hamiltonian-flow estimate explains the role of the original Gauss constraint in a candidate correction. A direct anti-Wick iteration of the full frozen inverse fails at the available coherent width; an explicit constant-coefficient calculation records why.

These are fifty-first-batch derivations. [Core-gap mass comparison](core-gap-mass-comparison.md) and its accepted predecessor estimates are inputs, not re-audited. The original positive point-spectrum problem and the canonical mass comparison remain open.

## Setting

Use

$$
N=k+\ell,\quad k\le K,\qquad
h=(N^2-1)^{-1},\quad s^2=(N^2-1)/N,
\quad\lambda=hs,\quad\epsilon=h/s.
\tag{2}
$$

The slow support and true component gap have fixed bounds $B,g>0$. The full physical charge on the accepted force-width tube is

$$
D=F+D_s+Z,
\qquad F=E+R_{\rm der},\qquad Z=R_{\rm curv}+h\mathcal C_v.
\tag{3}
$$

Fast parity $\Gamma$ anticommutes with $F$ and commutes with $D_s,Z$. The density correction is already included in the original cubic multiplier $\mathcal C_v$. In scaled fast coordinates, $Z=hV$ is linear in slow Clifford generators and quadratic in fast bosons or fermions. No term of (3) is discarded.

Set $\xi=sX$. For the slow canonical pairs $(b,-i\epsilon\partial_b)$, write

$$
C_s(b,\xi)=s c(b,X),\qquad
c=\theta_s\cdot\left(
\sum_i\gamma^ivX_i-\sum_{i<j}\gamma^{ij}v[b_i,b_j]\right).
\tag{4}
$$

Thus $D_s=s\operatorname{Op}^W_\epsilon(c)$. The entire selected kinetic-potential cross term is retained. At fixed phase, $C_s^2=\tau I$ and the exact derivative-coupled fast oscillator $F_\xi$ anticommutes with $C_s$.

All constants may depend on $K,g,B$ and fixed phase/cutoff bounds. The mass scale is $h^{5/3}$; the squared fast-column error $h\lambda\asymp h^{7/4}$ is below it.

## Coherent fast column

Let $W_\epsilon$ be the scalar coherent-state transform, normalized as an isometry, and let

$$
T_\epsilon(f)=W_\epsilon^*fW_\epsilon.
$$

On a fixed compact true-gap phase region with bounded $b$ and bounded $X$, take the normalized even neutral fast vacuum $j(b,X)$ of the exact unit fast symbol $\mathsf F=F_\xi/\sqrt\lambda$. Its phase is the accepted equivariant continuation. Choose an invariant smooth phase cutoff $\chi$ and put

$$
J_\chi=T_\epsilon(j\chi).
\tag{5}
$$

Insert an outer slow cutoff in a slightly larger true-gap region and a radial fast cutoff inside an enlarged force-width tube. The same notation denotes the resulting column. These operations preserve fast parity and the original residual Gauss law. Their derivative terms are included below. This is a bounded observed column, not a global isometry.

For a linear canonical coordinate, coherent quantization has the exact identities

$$
\begin{aligned}
b_aT_\epsilon(f)
&=T_\epsilon\left(b_af-\frac\epsilon2\partial_{b_a}f
+\frac{i\epsilon}2\partial_{X_a}f\right),\\
(-i\epsilon\partial_{b_a})T_\epsilon(f)
&=T_\epsilon\left(X_af-\frac\epsilon2\partial_{X_a}f
-\frac{i\epsilon}2\partial_{b_a}f\right).
\end{aligned}
\tag{6}
$$

They follow by differentiation of the Gaussian coherent kernel and hold for Hilbert-valued columns. Hence $\mathsf F j=0$ removes the principal term when the fast symbol is affine. There is no independent term $\epsilon\mathsf F\Delta j$ to estimate by its uncentered trace: differentiating $\mathsf F j=0$ twice gives

$$
\mathsf F\Delta j
=-2\sum_a(\partial_a\mathsf F)(\partial_a j)
-(\Delta\mathsf F)j.
$$

The actual fast symbol is affine in the color matrices except for its one inverse $K_e^{-1}$ in the missing momentum. Write it as $\mathsf F_{\rm lin}+\Theta_eK_e^{-1}\mathsf G$, where $\mathsf G$ is affine and $\Theta_e$ is the fast Clifford row in direction $\gamma^ev$. The inverse is handled by the exact identity

$$
K_e(b)^{-1}T_\epsilon(f)-T_\epsilon(K_e^{-1}f)
=K_e(b)^{-1}\left[
T_\epsilon\bigl(K_e(K_e^{-1}f)\bigr)
-K_e(b)T_\epsilon(K_e^{-1}f)\right].
\tag{7}
$$

Apply (6) to the bracket. The resulting unit-fast residual has the finite form

$$
\mathsf F J_\chi
=\epsilon T_\epsilon(r_0)
+\epsilon\Theta_eK_e(b)^{-1}T_\epsilon(r_1).
\tag{8}
$$

Cutoff derivatives are included in $r_0,r_1$. This identity has no higher Moyal remainder.

For completeness, the dimension count is explicit. On $V=\operatorname{Hom}(\mathbb C^\ell,\mathbb C^k)$, write $d_c=k\ell$ and $T_a=i\operatorname{ad}(q_a)|_V$ for an orthonormal total-traceless slow basis. The accepted exact contractions are

$$
\sum_aT_a^2=NI_V,
\qquad
\left\|\sum_aT_a\otimes T_a\right\|_{\rm HS}^2
=\ell^2(k^2-1)+k^2(\ell^2-1)+N^2
=2d_c(d_c+1).
\tag{9}
$$

For bounded fixed background matrices, they imply bounds $CN\sqrt{d_c}$ for a contracted word $\sum_aUT_aVT_aZ$ in Hilbert–Schmidt norm, and $Cd_c$ for a two-factor tensor $\sum_a(UT_aV)\otimes(YT_aZ)$. Resolvent representations of the covariance and polar matrix derivatives preserve these estimates under their bounded coefficient integrals.

A vacuum derivative consists of a scalar phase and a two-boson or two-fermion creation term. Its pair coefficient contains one $T_a$ insertion, while its phase coefficient is a sum of traces $\operatorname{Tr}(T_aZ)$ with bounded $Z$. Direct normal ordering of $(\partial\mathsf F)(\partial j)$ gives two-particle coefficients bounded by $CN\sqrt{d_c}$ and four-particle tensors bounded by $Cd_c$. The phase contribution obeys

$$
\left\|\sum_aT_a\operatorname{Tr}(T_aZ)\right\|_{\rm HS}
\le N\|Z\|_{\rm HS}\le CN\sqrt{d_c}.
$$

The fast-odd output has no vacuum scalar. Normally ordering the row $\Theta_e$ as well gives

$$
\sup\|r_0\|+\sup\|r_1\|
+\sup\|\Theta_eK_e^{-1}r_1\|
\le CN\sqrt{d_c}.
\tag{10}
$$

This uses the fixed-degree creation tensors just described, rather than an unrestricted annihilation-row bound applied merely from low occupation.

The inverse outside $T_\epsilon(r_1)$ in (8) requires a separate estimate. Gaussian covariance and (9) give exactly

$$
\|K_e(b)W_\epsilon^*-W_\epsilon^*K_e(z)\|
\le C\sqrt{\epsilon N}.
$$

The two gap bounds and the resolvent identity then give the localized estimate

$$
\|K_e(b)^{-1}W_\epsilon^*-W_\epsilon^*K_e(z)^{-1}\|
\le C\sqrt{\epsilon N}.
\tag{11}
$$

Here the output is restricted by the outer true-gap cutoff and the phase input by the support of $r_1$, so no inverse outside those regions is needed. Move the inverse through $W_\epsilon^*$ using (11). The leading term is bounded by (10) and the contractivity of $T_\epsilon$. In the error alone, the unrestricted row bound $\|\Theta_e\|\le C\sqrt{d_c}$ adds the factor $\sqrt{\epsilon Nd_c}=O_K(s^{-1/2})$, which is absorbed. Restoring the fast factor $\sqrt\lambda$ proves

$$
\|FJ_\chi\|
\le C\sqrt\lambda\,\epsilon N\sqrt{d_c}+Ce^{-cN},
\qquad
\|FJ_\chi\|^2\le Ch\lambda+Ce^{-cN}.
\tag{12}
$$

The outer slow commutator only involves $R_{\rm der}$ and costs at most $C\sqrt\lambda\,\epsilon d_c$, below the displayed bound. The fast cutoff has exponentially small error: its $O_K(N)$ Gaussian coordinates have variance $O(h/s)$, and the accepted enlarged radius is $O(s^{-3/2})$. All fixed moments appearing in (8)–(11) retain that tail bound.

## Finite slow commutator

Use the Poisson convention $\{a,f\}=\partial_ba\cdot\partial_Xf-\partial_Xa\cdot\partial_bf$. Since $c$ is linear in $X$, quadratic in $b$, and commutes with the slow-Clifford-scalar column $f$, the Weyl commutator has no term beyond its first Poisson bracket. Also $\Delta c=0$, since each quadratic commutator uses different spatial components. The relation $T_\epsilon(f)=\operatorname{Op}^W_\epsilon(e^{\epsilon\Delta/4}f)$ gives

$$
\boxed{
[D_s,T_\epsilon(f)]
=ih\,T_\epsilon\left(
\{c,f\}-\frac\epsilon2\sum_{\alpha,\beta}
c_{b_\alpha b_\beta}\,
\partial_{b_\alpha}\partial_{X_\beta}f\right).
}
\tag{13}
$$

Indeed, for $B_c=\{c,\cdot\}$, the commutator $[\Delta,B_c]=2\sum c_{b_\alpha b_\beta}\partial_{b_\alpha}\partial_{X_\beta}$ has constant coefficients; its next commutator with $\Delta$ vanishes. Equation (13) is finite exact algebra.

The leading source satisfies

$$
\|hT_\epsilon(\{c,j\})\|
\le Ch\sqrt{Nd_c}\le C\sqrt h.
\tag{14}
$$

For its kinetic part, this is the accepted summed vacuum-derivative budget. For its potential part, $d_bc$ is bounded by the fixed slow operator bound and the same budget applies to $d_Xj$. The slow Clifford contraction introduces no extra dimension factor. To see this, write a column as $\sum_I\theta_Iu_I$ and decompose its positive Gram matrix $\langle u_I,u_J\rangle$. For a complex vector $z$, the Clifford relation bounds $\|\sum_Iz_I\theta_I\|^2\le C\|z\|^2$; the column square is therefore bounded by the Gram trace.

The second term in (13) has the color contraction

$$
\sum_{i,j,a,b,c}f_{ab}{}^c\,
\theta_c(\gamma^{ij}v)\,
\partial_{b_i^a}\partial_{X_j^b}j.
\tag{15}
$$

Second vacuum derivatives contain only zero-, two- and four-creation terms, with one or two $T_a$ insertions and phase traces. The complete orthonormal matrix-basis identity on the large block is, up to the convention for $if_{ab}{}^c$,

$$
\sum_{a,b}f_{ab}{}^c q_aAq_b
=i\left(\operatorname{Tr}(q_cA)I-\operatorname{Tr}(A)q_c\right).
\tag{16}
$$

It applies entrywise to the bounded number of left-block and spin entries. Summing over $c$, its quadratic coefficient has Hilbert–Schmidt size at most $C_KN^2$. The four-creation color tensor has square bounded by $C_K\sum_{abc}|f_{ab}{}^c|^2=O_K(N^3)$. Phase-trace products are at most $C_KN^2$: on the large block their Lie contraction is a matrix commutator, while the small block has only $O_K(1)$ directions and traces of size $O_K(N)$. The relative center contributes no Lie bracket. Thus

$$
\left\|\sum_{\alpha,\beta}c_{b_\alpha b_\beta}
\partial_{b_\alpha}\partial_{X_\beta}j\right\|
\le C_KN^2,
\qquad h\epsilon N^2\le Ch/s.
\tag{17}
$$

For $f=j\chi$, assume dimension-independent first derivative bounds on $\chi$ and second derivative Hilbert–Schmidt bound $O(N)$. Product-rule terms have the conservative color bound $C_KN^{5/2}$, hence charge norm $Ch\epsilon N^{5/2}\le Ch$. Consequently the cutoff version of (13) consists of a leading even source of size $C\sqrt h$ and a finite remainder of size $Ch$. The sharper $Ch/s$ remainder in (17) is not asserted for an arbitrary cutoff.

Finally, the original cubic bound gives $\|h\mathcal C_vJ_\chi\|\le C\sqrt h$, and the Gaussian quadratic moment gives $\|R_{\rm curv}J_\chi\|\le Chd_c\le C\sqrt h$. Together with (12)–(17), this proves the actual complete-column identity (1). Outer cutoff commutators are retained. All columns are equivariant, so no new or approximate Gauss condition enters.

A conditional polar normalization is useful but does not change this scope. If a global column $J$ has these bounds and $G_J=J^*J\ge cI$, then $[D_s,G_J]$ is bounded by $2\|J\|\|[D_s,J]\|$. The resolvent formula for $G_J^{-1/2}$ shows that $JG_J^{-1/2}$ retains an $O(\sqrt h)$ slow commutator. The observed column (5) alone does not provide the global lower Gram bound or a new complementary gap.

## Actual complete-complement return

Return to the accepted original cut section $J=J_R$, with $P=JJ^*$, $Q=1-P$, and the closed minimal physical charge on the buffered tube. Its domain is the Dirichlet form domain $\mathcal F$. Write

$$
A=J^*DJ=D_s+W,
\quad B=QDJ,\quad R=J^*D|_{\mathcal F_Q},
\quad C=QD|_{\mathcal F_Q},
\quad\mathcal F_Q=\mathcal F\cap Q\mathcal H.
$$

The accepted actual singular gap and exact Schur construction give

$$
\|Cw\|^2\ge c\lambda\|w\|^2,
\quad C^\dagger C=I\text{ on }\mathcal F_Q,
\quad CC^\dagger=\Pi,
\quad T=RC^\dagger,\quad\|T\|\le Cs^{-1/2},
\quad S=A-TB.
\tag{18}
$$

Here $\Pi$ projects onto the closed range of $C$. Neither $C$ nor $C^\dagger$ is assumed self-adjoint or onto. The actual charge bound is $\|S\eta\|^2\le(1+O(s^{-1}))q[u]$ for $\eta=J^*u$.

Put $G=D_s+Z$, $G_Q=QGQ$, and $\pi_{\rm e,o}=(1\pm\Gamma)/2$. Fast parity preserves the original physical space and inherited domain. Split the actual column as

$$
B=B_{\rm e}+B_{\rm o},
\qquad B_{\rm e}=QGJ,\quad B_{\rm o}=QFJ,
\qquad\|B_{\rm e}\|\le C\sqrt h.
\tag{19}
$$

The last bound is the accepted normal/static Gaussian column bound. The old-section odd column $B_{\rm o}$ contains a slow derivative. It is not bounded by (12), which concerns the different observed column $J_\chi$.

Define the complete even-source response

$$
U=C^\dagger B_{\rm e},\qquad
d_{\rm e}=(1-\Pi)B_{\rm e},\qquad
K_{{\rm ee}}=B_{\rm e}^*U.
\tag{20}
$$

Then $CU=B_{\rm e}-d_{\rm e}$, $U$ takes values in $\mathcal F_Q$, and $\|U\|\le Cs^{-1/2}$. For fixed $N$, the separate differential pieces are bounded for the inherited graph norm; this is sufficient for the following identities on the inherited slow core.

Since $\Gamma U$ also takes values in $\mathcal F_Q$, symmetry of the minimal charge gives

$$
\begin{aligned}
2U^*G_Q\Gamma U
&=U^*(C\Gamma+\Gamma C)U\\
&=K_{{\rm ee}}+K_{{\rm ee}}^*
-d_{\rm e}^*\Gamma U-U^*\Gamma d_{\rm e}.
\end{aligned}
$$

Symmetry in $U^*CU$ also gives $K_{{\rm ee}}-K_{{\rm ee}}^*=d_{\rm e}^*U-U^*d_{\rm e}$. Combining these equations proves

$$
\boxed{
K_{{\rm ee}}=U^*G_Q\Gamma U+\Delta,
\qquad
\Delta=d_{\rm e}^*\pi_{\rm e}U-U^*\pi_{\rm o}d_{\rm e}.
}
\tag{21}
$$

This identity uses the full physical complementary response. It displays the terms that would be lost by treating $C^\dagger$ as self-adjoint. For the actual interior source, the accepted buffered-domain theorem gives $\|d_{\rm e}\eta\|\le Ce^{-cs}\|B_{\rm e}\eta\|$; hence its contribution is below every polynomial scale on the corresponding localized coefficient domain. It remains present in the exact formula.

## Actual metric and response commutator

Define

$$
M=U^*\Gamma U,
\qquad
\mathcal R_U=G_QU-UD_s.
\tag{22}
$$

The bounded operator $M$ is self-adjoint, with $\|M\|\le C/s$. Thus

$$
I-M\ge(1-C/s)I>0.
\tag{23}
$$

On the inherited canonical slow domain, (21) gives exactly

$$
K_{{\rm ee}}=MD_s+U^*\Gamma\mathcal R_U+\Delta.
\tag{24}
$$

Every term here has its inherited-domain meaning: $U\eta$ is in $\mathcal F_Q$, while $UD_s\eta$ is defined whenever $D_s\eta\in L^2$. A uniform bound on $\mathcal R_U$ is not inferred merely from this fixed-$N$ domain statement.

For the full actual Schur charge, retain

$$
K_{\rm rest}=R_{\rm e}C^\dagger B_{\rm o}
+R_{\rm o}C^\dagger B_{\rm e}
+R_{\rm o}C^\dagger B_{\rm o},
\quad
R_{\rm e}=B_{\rm e}^*|_{\mathcal F_Q},\quad
R_{\rm o}=J^*F|_{\mathcal F_Q}.
$$

Consequently the precise remaining actual comparison is

$$
\boxed{
S=(I-M)D_s+W-U^*\Gamma\mathcal R_U-\Delta-K_{\rm rest}.
}
\tag{25}
$$

The metric in (25) is an actual bounded positive operator. It has not been obtained by quantizing a principal symbol. The unresolved response commutator $\mathcal R_U$ compares the even part of the full charge on the response with the canonical charge on its input. The old odd and mixed response has not been erased.

The estimates required of this remainder are concrete. A bound $\|\mathcal R_U\|\le C\sqrt h/s$ would give returned charge $C\sqrt h/s^{3/2}$, whose square is comparable to $h\lambda$. The stronger bound $\|\mathcal R_U\|\le C\sqrt{h\lambda}$ would give returned charge $Ch$. Neither is proved here. Likewise, the unrestricted tube estimate alone gives only

$$
\|U^*\Gamma ZU\|\le C\frac{\sqrt h}{s},
\qquad
\|U^*\Gamma ZU\|^2\le C\frac h{s^2},
\tag{26}
$$

which exceeds the mass scale. The static response must be combined with derivative transport; it cannot be discarded by this norm bound.

## Intertwining interface on the original domain

A candidate corrected column can be compared with the original complement without first proving a new projection gap. Let $I$ be a physical equivariant column and write

$$
a=J^*I,\qquad x=QI,\qquad I=Ja+x.
$$

On a common slow core, assume that $I,x$ take values in the inherited domains, $a$ maps into the inherited slow domain, and

$$
DI-ID_s=\mathcal R.
\tag{27}
$$

Its exact block equations are $Aa+Rx-aD_s=J^*\mathcal R$ and $Ba+Cx-xD_s=Q\mathcal R$. Applying $C^\dagger$ to the second uses only $C^\dagger Cx=x$, and gives

$$
\boxed{
Sa=(a-Tx)D_s+(J^*-TQ)\mathcal R.
}
\tag{28}
$$

The range condition is still

$$
(1-\Pi)Ba=(1-\Pi)(xD_s+Q\mathcal R).
\tag{29}
$$

If $a$ and $a-Tx$ have bounded inverses on the relevant coefficient domain, (28) would transfer the actual Schur bound to the canonical coefficient $a^{-1}\eta$. In particular, an actual residual of norm $C\sqrt{h\lambda}$ would give canonical energy $O(q[u]+h\lambda\|u\|^2)$. No inverse of a compactly phase-cut Gram operator is asserted.

For $a=I$ and $\|x\|\le Cs^{-1/2}$, the target multiplier is $I-Tx=I+O(s^{-1})$. If the row residuals in (27) have the stronger separate bounds

$$
\|J^*\mathcal R\|\le Ch,
\qquad \|Q\mathcal R\|\le C\sqrt{h\lambda},
\tag{30}
$$

then $\|TQ\mathcal R\|\le Ch$, and (28) would yield the desired $h^2$ canonical remainder. The local coherent result (1) does not establish (27)–(30) for a fully corrected column.

## Centered frozen transport

At a fixed phase point, let $P_\xi=|j\rangle\langle j|$, $Q_\xi=1-P_\xi$, and define the centered leading even source

$$
N_0=Q_\xi\left(ih\{c,j\}_{\rm Poisson}+hVj\right).
\tag{31}
$$

For slow colors, use the exact anisotropic norm

$$
|q|_{\rm an}^2=\ell|q_k^0|^2+k|q_\ell^0|^2+N|q_c|^2,
\qquad
\varepsilon_{\rm off}^2=\ell\delta_k^2+k\delta_\ell^2.
$$

The accepted directional projector estimate controls $Q_\xi dj$ by the Hilbert–Schmidt variation of the coefficient matrix. It proves the finite-symbol bound

$$
\boxed{
\|\{C_s,N_0\}_{\rm Clifford}\|
\le C\left(h|\xi|_{\rm an}+\lambda\varepsilon_{\rm off}\right).
}
\tag{32}
$$

The use of the centered column in (31) is essential. Here is the complete mechanism. The Poisson contribution has the exact Clifford identity

$$
\{C_s,ih\{c,j\}_{\rm Poisson}\}_{\rm Clifford}
=i\frac hs\{\tau,j\}_{\rm Poisson},
\qquad\tau=C_s^2.
\tag{33}
$$

For $n_i=v^t\gamma_i v$ and $b_n=\sum_i n_i b_i$, the Clifford bilinear in $\tau$ consists of the kinetic quadratic form, the quartic commutator potential and the selected gauge cross term proportional to $\langle\sum_i[b_i,\xi_i],b_n\rangle$. The possible four-form contraction vanishes after the color trace by Jacobi. The three-gamma contribution to the kinetic-potential contraction vanishes for the real spinor; the remaining contractions are $\delta_{ki}n_j-\delta_{kj}n_i$. The gauge term is retained rather than set to zero by a classical constraint.

In $(b,X)$ coordinates, the Hamiltonian field in (33) is therefore a sum of the kinetic direction, the quartic-force direction, and the field of that gauge cross term. The weighted quartic force satisfies

$$
\left|\left(\sum_j[b_j,[b_j,b_i]]\right)_i\right|_{\rm an}
\le C_B\varepsilon_{\rm off}.
\tag{34}
$$

The gauge field splits into simultaneous conjugation by $b_n$ and the term obtained by differentiating this parameter. The latter is bounded by $C_B|X|_{\rm an}$. Equivariance turns the orbit derivative of $j$ into its fast gauge generator. After $Q_\xi$ removes the scalar Berry expectation, the directional projector estimate bounds that generator by the variation of the actual coefficient matrix, namely $C(\varepsilon_{\rm off}+|X|_{\rm an})$. Multiplication by $hs=\lambda$ gives $C(\lambda\varepsilon_{\rm off}+h|\xi|_{\rm an})$ for the centered Poisson contribution.

For the static contribution, $\{C_s,hV\}$ is scalar in the slow Clifford algebra and quadratic in fast bosons or fermions. The projection $Q_\xi$ removes its vacuum expectation. Gaussian/Wick contraction then uses only the Hilbert–Schmidt norm of its matrix coefficient. The kinetic contraction inserts $\operatorname{ad}(\xi)$, giving $Ch|\xi|_{\rm an}$; the potential contraction inserts $s\operatorname{ad}([b_i,b_j])$, giving $C\lambda\varepsilon_{\rm off}$. Bounded $K_e^{-1}$ factors preserve these estimates. There is no uncentered trace factor $\sqrt{d_c}$. This proves (32), including the original static and Gauss contributions.

## Exact frozen Sylvester correction

Let $F=F_\xi$ at a fixed phase point and $A_\xi=F+C_s$. On the complete fast complement, $A_\xi^2=F^2+\tau$ and $C_s^2=\tau I$. For any complementary even source $N$, the frozen equation

$$
A_\xi\mathscr X-\mathscr X C_s=-N
$$

has the exact solution

$$
\boxed{
\mathscr X=-F^{-2}(A_\xi N+NC_s)
=-F^{-1}N-F^{-2}\{C_s,N\}_{\rm Clifford}.
}
\tag{35}
$$

Indeed multiplication by $A_\xi$ on the left and by $C_s$ on the right reduces the difference to $-F^{-2}(A_\xi^2N-NC_s^2)=-N$. The entire slow symbol has been kept; no smallness of $C_s$ is assumed.

For $N=N_0$, the first term is fast odd and has norm $O(s^{-1/2})$. The second term is fast even. Equations (32) and the full fast gap give

$$
\|\mathscr X_{\rm even}\|
\le C\left(|\xi|_{\rm an}/s+\varepsilon_{\rm off}\right).
\tag{36}
$$

Omitting this even Hamiltonian-transport term would not solve the frozen intertwining equation. Equations (32), (35) and (36) are complete-fast-space finite-symbol statements. The inverse $F^{-2}$ is justified there by its exact oscillator gap; it has not replaced the actual Dirichlet $C^\dagger$. A domain-controlled quantization of $\mathscr X$ with the residual bounds in (30) remains to be constructed.

## Frozen original-complement gap

One can classify the frozen normal return while keeping the original Gaussian line. At a fixed phase point set $P_0=|\phi_0\rangle\langle\phi_0|$ and $Q_0=1-P_0$. On

$$
|\xi|_{\rm an}\le\delta s
\tag{37}
$$

with sufficiently small fixed $\delta$, the accepted overlap estimate gives $c_0'=|\langle\phi_0,\phi_\xi\rangle|^2\ge1-C\delta^2$. For $w\perp\phi_0$, one has $\|Q_\xi w\|^2\ge c_0'\|w\|^2$, so

$$
\|(F_\xi+C_s)w\|^2\ge(c_0'c_f\lambda+\tau)\|w\|^2.
$$

The removed row contains only $F_\xi$, because $C_s$ preserves $P_0$. Its norm obeys

$$
\|P_0(F_\xi+C_s)w\|^2
\le\|F_\xi\phi_0\|^2\|w\|^2
\le C\frac hs|\xi|_{\rm an}^2\|w\|^2
\le C\delta^2\lambda\|w\|^2.
$$

Subtracting this row proves the uniform full-occupation gap

$$
\|C_{\rm fr}w\|^2\ge(c_0\lambda+\tau)\|w\|^2,
\qquad C_{\rm fr}=Q_0(F_\xi+C_s)Q_0.
\tag{38}
$$

This frozen compression is self-adjoint: the removed off-diagonal part is bounded finite rank and $P_0$ lies in the oscillator domain. Hence it is onto and $\|C_{\rm fr}^{-1}\|\le(c_0\lambda+\tau)^{-1/2}$, including $\tau=0$. This does not assert self-adjointness of the actual Dirichlet compression.

Put $\bar F=Q_0F_\xi Q_0$. Since $P_0$ is even and commutes with the slow Clifford algebra,

$$
\{\bar F,C_s\}=0,\qquad
\bar F^2\ge c_0\lambda,\qquad
C_{\rm fr}^{-1}=(\bar F+C_s)(\bar F^2+\tau)^{-1}.
\tag{39}
$$

The inverse in (39) is the exact frozen original-complement inverse.

## Frozen positive Clifford metric

Use a real slow Clifford basis with $\{\theta_a,\theta_b\}=\delta_{ab}$, write $C_s=c(v)$, and express the original even normal source as

$$
N=h\sum_a\theta_a n_a,
\qquad Q_0n_a=n_a,\qquad\Gamma n_a=n_a.
$$

Each $n_a$ is a normal vacuum derivative or a centered fast quadratic boson/fermion column. The projection $Q_0$ removes its phase and scalar expectation. The covariance derivative and centered Wick formulas give

$$
\left\|\sum_a z_an_a\right\|^2\le C|z|_{\rm an}^2.
\tag{40}
$$

This is a directional bound: the remaining pair-creation coefficient is controlled by the rectangular adjoint Hilbert–Schmidt norm of the chosen color direction, without a sum over every slow color.

Let $W_{\rm an}$ be the weight matrix with entries $\ell,k,N$ on the two traceless blocks and the relative center, repeated over the fixed spin multiplicity. Its largest eigenvalue is at most $N$. Per spin direction,

$$
\operatorname{Tr}W_{\rm an}
=\ell(k^2-1)+k(\ell^2-1)+N=Nk\ell=Nd_c.
$$

Define

$$
R_\tau=(\bar F^2+\tau)^{-1},
\qquad \mathsf G_{ab}=h^2\langle n_a,R_\tau n_b\rangle,
\qquad L=\sum_{a,b}\mathsf G_{ab}\theta_a\theta_b=N^*R_\tau N.
\tag{41}
$$

The Gram matrix is complex Hermitian and nonnegative. Equations (38)–(40) imply

$$
0\le\mathsf G\le C\frac{h^2}{\lambda+\tau}W_{\rm an}
\le C\frac hs W_{\rm an},
\qquad L\ge0,
\qquad\|L\|\le C\operatorname{Tr}\mathsf G\le C/s.
\tag{42}
$$

The norm estimate follows by decomposing the positive Gram matrix into rank-one terms and applying the complex Clifford bound. Fast parity removes the odd numerator of (39). The complete frozen even return is therefore

$$
K_{{\rm ee},{\rm fr}}
=N^*C_{\rm fr}^{-1}N
=\sum_{a,b}\mathsf G_{ab}\theta_a C_s\theta_b.
$$

Using $\{C_s,\theta_b\}=v_b$ gives two exact ordered forms:

$$
\boxed{
K_{{\rm ee},{\rm fr}}
=c(\mathsf Gv)-LC_s
=c(\mathsf G^Tv)-C_sL.
}
\tag{43}
$$

Consequently

$$
\boxed{
C_s-K_{{\rm ee},{\rm fr}}=(I+L)C_s-c(\mathsf Gv).
}
\tag{44}
$$

When $\mathsf G$ is complex, $c(\mathsf Gv)$ alone need not be self-adjoint. The two expressions in (43) are adjoints of one another. Equivalently $K_{{\rm ee},{\rm fr}}=c((\operatorname{Re}\mathsf G)v)-\tfrac12\{C_s,L\}$. The imaginary antisymmetric part remains in the positive slow-spin metric $L$.

The non-metric term has the sharper bound

$$
\|\mathsf Gv\|^2
\le\|\mathsf G\|\langle v,\mathsf Gv\rangle
\le C\frac{h^2N}{s^2}|v|_{\rm an}^2,
\qquad
|v|_{\rm an}^2\le C\left(|\xi|_{\rm an}^2+s^2\varepsilon_{\rm off}^2\right).
\tag{45}
$$

The accepted weighted kinetic and block-potential estimates would make the corresponding operator square at most $Ch^2Nq_s+Ch^2\|\eta\|^2$ if an actual ordering preserved (45). The positivity of $I+L$ permits left inversion at the frozen point without commuting it through $C_s$. Quantizing $LC_s$ produces an additional composition term, and replacing the full actual response by (41) also requires an estimate. Neither step follows from the frozen identity. In particular (44) is not a second proof of the actual metric identity (25); their metrics are defined by different constructions.

## Exact control of an actual column residual

A finite column construction, if obtained, can be compared with the actual Moore–Penrose response without expanding the entire inverse. Let $V$ be a physical column taking its domain into $\mathcal F_Q$, and suppose its actual residual is $CV-B_{\rm e}=\mathcal E$. Then

$$
U-V=-C^\dagger\mathcal E,
\qquad
K_{{\rm ee}}-B_{\rm e}^*V=-B_{\rm e}^*C^\dagger\mathcal E,
\tag{46}
$$

because $C^\dagger CV=V$. In particular

$$
\|K_{{\rm ee}}-B_{\rm e}^*V\|
\le Cs^{-1/2}\|\mathcal E\|.
\tag{47}
$$

No source range assumption has entered; $(1-\Pi)B_{\rm e}=-(1-\Pi)\mathcal E$ follows automatically.

For a two-column construction $V=V_0+V_1$, a sufficient proposed budget is

$$
\begin{array}{c|c}
\text{quantity}&\text{required bound}\\\hline
\|V_0\|&Cs^{-1/2}\\
\|CV_0-B_{\rm e}\|&C\sqrt h/\sqrt s\\
\|V_1\|&Cs^{-1}\\
\|C(V_0+V_1)-B_{\rm e}\|&C\sqrt h/s
\end{array}
\tag{48}
$$

If established for the actual operator, the final returned error in (47) would have square $O(h/s^3)=O(h\lambda)$, below the mass scale. Table (48) is a target, not a constructed parametrix. Moreover its first corrected return would still require classification:

$$
\|B_{\rm e}^*V_1\|\le C\sqrt h/s,
\qquad
\|B_{\rm e}^*V_1\|^2\le Ch/s^2.
\tag{49}
$$

This exceeds the mass scale. The static, transport and Clifford-ordering terms of $V_1$ must combine into the slow metric or a smaller remainder. Equation (43) classifies the leading frozen return only.

## Failure of the direct coherent inverse

The coherent width used for the vacuum column does not give a generic small remainder for the full frozen inverse $(F+C_s)^{-1}$. This can already be seen in a constant-coefficient complementary model

$$
F=m\sigma_x,\qquad C_s=\xi\sigma_z,
\qquad m^2=\lambda,
\qquad
r(\xi)=(F+C_s)^{-1}
=\frac{m\sigma_x+\xi\sigma_z}{m^2+\xi^2}.
\tag{50}
$$

This tests a proposed quantization lemma, not the BFSS point spectrum. A coherent cell for $(b,X=\xi/s)$ has physical covector spread $s\sqrt\epsilon=\sqrt\lambda=m$. For a momentum-only symbol, anti-Wick quantization is Gaussian convolution of its multiplier. At output momentum zero,

$$
F\,T_\epsilon(r)(0)
=\mathbb E\frac{m^2}{m^2+Z^2}\,I
=\alpha I,
\qquad Z\sim N(0,m^2/2).
\tag{51}
$$

The exact constant is

$$
\alpha=\frac1{\sqrt\pi}\int_{\mathbb R}
\frac{e^{-y^2}}{1+y^2}\,dy
=\sqrt\pi\,e\,\operatorname{erfc}(1)
\approx0.7578721561.
\tag{52}
$$

For example, insert $1/(1+y^2)=\int_0^\infty e^{-t(1+y^2)}dt$ and integrate the Gaussian to obtain the last expression. Thus the residual is $(\alpha-1)I\approx-0.2421278439I$, independent of $s$. Multiplication by a constant finite-degree source does not turn it into an $s^{-1/2}$ relative error.

The complete frozen inverse varies on the same covector scale that coherent quantization smooths. Preservation of fast occupation does not address this slow-momentum obstruction. Consequently the middle rows of (48) cannot be justified by directly quantizing the full inverse with the preceding vacuum-column width. The actual $D_s$ must remain in an operator construction, a different controlled quantization must be supplied, or a further special cancellation must be proved.

## Remaining comparison

The actual new conclusions are the full observed-column identity (1), its finite exact slow commutator, the complete even-response identity (21), the actual metric and response commutator in (25), and the original-domain interfaces (28) and (46). The frozen conclusions are the centered Hamiltonian-flow estimate (32), the exact Sylvester correction, the uniform original-complement gap, and the positive Clifford metric (43)–(45).

The missing estimate is the actual combined normal response. In (25), it is $U^*\Gamma[(D_s+Z)_QU-UD_s]$ together with the retained odd/mixed branch. Equivalently, an actual corrected column satisfying (27) with the residual and domain bounds in (30) would suffice. The local coherent source, a frozen positive metric, or parity by itself proves neither statement. The norm estimates (26) and (49) explain why the static and first-correction terms cannot be set aside. The counterexample (50)–(52) excludes the simplest proposed full-inverse coherent iteration.

No canonical energy bound of order $q[u]+h^2\|u\|^2$ or $q[u]+h\lambda\|u\|^2$ is claimed here. The result retains the original Gauss constraint, density, force-width geometry, complete fast space and actual Dirichlet range defect. It supplies neither positive observed mass nor a canonical child spectral atom.

## Source and computation record

The accepted inputs are this unit's [capture estimate](core-gap-capture.md), [effective-charge construction](core-gap-effective-charge.md), and [mass-comparison construction](core-gap-mass-comparison.md). The late fiftieth-batch coherent fast-column calculation, previously recorded only in `/tmp/bfss-batch50-principal-metric.md`, is incorporated with its proof in (5)–(12). The finite slow commutator, centered transport, actual graded response, actual metric, frozen Clifford rearrangement and failure calculation are new fifty-first-batch derivations by this task and its two complementary helpers.

No external literature, external unit file or forum exchange was used in this batch. Every research-file read was explicitly scoped to `research/bfss-finite-mass-point-spectrum/` or `/tmp`; the unit ENTRY was reread in full. The only numerical research calculation was a standard-library Python evaluation, run with `uv`, of the explicit constant $\sqrt\pi e\operatorname{erfc}(1)$ and its difference from one in (52). Its output confirmed $0.757872156141312$ and $-0.242127843858688$. That arithmetic check is not a premise of the exact Gaussian integral or of any comparison bound. No repository-wide test, independent audit of accepted batches, or numerical spectral inference was performed.

## Fifty-second-batch continuation

The [covariant-response theorem](core-gap-covariant-response.md) extracts an actual positive metric using $C^*C$, retains its mixed-square parity correction, and writes the complete odd/mixed response as an actual normal Hamiltonian column. Two centered source returns have norm $O(h)$. A convergent low-canonical-window Sylvester column cancels the full complementary source, including the odd derivative and slow-cutoff terms, up to an exponentially small boundary residual. Its returned slow row remains above mass order. Exact operator models distinguish harmless metric return from a false unrestricted Sylvester target.
