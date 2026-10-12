# Radial transport of the Clifford trial

Status: an exact conditional Dirichlet trial construction with an orthonormal moving frame, together with a positive trace obstruction to removing its radial cost by coefficient transport. The construction removes explicit scalar-density weights and internal frame rotation from the trial formula. It retains the motion of the Clifford orbit subspace and an angular charge term. A low full-frame trace implies the original radial derivative criterion after scalar reweighting, so this transport does not weaken that criterion at the level of rank scaling. Neither remaining term has a rank-uniform bound at the natural radius. Written 2026-10-12. This derivation has not received a separate independent review.

## Result

Use the physical zero state, charges, and normalized Clifford multipliers of [the radial Clifford trial](radial-clifford-trial.md). Write $D=9(N^2-1)$ and use the unitary polar half-density transformation

$$
(\mathcal U\psi)(r,\omega)=r^{(D-1)/2}\psi(r\omega),
\qquad
\mathcal K_N=[L^2(S^{D-1})\otimes F_N]^{SU(N)}.
\tag{1}
$$

The physical Hilbert space becomes $L^2((0,\infty),dr;\mathcal K_N)$. The operators $C_\alpha$ act on $\mathcal K_N$ and are independent of $r$. Put $\Phi=\mathcal U\Omega$. On an open interval $J\Subset(0,R)$ suppose the nonzero slice orbit

$$
E(r)=\operatorname{span}_{\mathbb C}\{C_I\Phi(r):I\subset\{1,\ldots,16\}\}
\tag{2}
$$

has constant dimension $k$. This is a local regularity hypothesis; no interval of rank-uniform length is asserted. Let $P(r)$ be its orthogonal projection. There is a smooth isometric frame

$$
U(r):\mathbb C^k\longrightarrow\mathcal K_N,
\qquad U^*U=I,
\qquad UU^*=P,
\qquad U^*U'=0,
\tag{3}
$$

which intertwines every $C_\alpha$ with a constant Clifford matrix $c_\alpha$ on $\mathbb C^k$. Define the normal derivative $K=(1-P)U'=U'$ and the angular charge operator $A_\alpha(r)$ by

$$
\widetilde Q_\alpha:=\mathcal UQ_\alpha\mathcal U^{-1}
=-\frac{i}{\sqrt2}C_\alpha\partial_r+A_\alpha(r).
\tag{4}
$$

For any $h\in C_c^\infty(J)$ with $\int_J|h|^2\,dr=1$, the $k$ vectors $\mathcal U^{-1}(hUe_a)$ are orthonormal and belong to the physical Dirichlet form domain in $B_R$. Their energy trace is exactly

$$
\boxed{
\sum_{a=1}^k q_H[\mathcal U^{-1}(hUe_a)]
=\frac{k}{2}\int_J|h'|^2\,dr
+\int_J|h|^2
\left(\frac12\|K\|_{\mathrm{HS}}^2
+\|A_\alpha U\|_{\mathrm{HS}}^2\right)dr.
}
\tag{5}
$$

The right side is independent of the charge label, although its two angular charge descriptions need not be identical term by term before taking the trace. Set

$$
\mathcal V_E(r)
=\frac1k\left(\frac12\|K(r)\|_{\mathrm{HS}}^2
+\|A_\alpha(r)U(r)\|_{\mathrm{HS}}^2\right)\geq0.
\tag{6}
$$

It is independent of the parallel frame choice and of $\alpha$. The same Spin(9) branching argument as in the original Clifford trial gives $k\geq11264$ on $J$. Dirichlet min--max therefore gives

$$
\boxed{
\lambda_{256}^D(R)
\leq\frac{k}{k-255}
\left(\frac12\int_J|h'|^2\,dr
+\int_J|h|^2\mathcal V_E\,dr\right).
}
\tag{7}
$$

One may optimize the right side over $h$. This is a one-dimensional scalar Dirichlet variational problem with the actual positive potential $\mathcal V_E$. Equation (7) assumes no small radial derivative of the seed $\Phi$, but it does not bound $\mathcal V_E$. In particular, normalizing the orbit frame does not prove that radial profile energy has become small: the angular term $A_\alpha U$ can retain information about that energy.

## Polar charge and paired identity

The diagonal anticommutator proved in [the radial Clifford trial, equation (18)](radial-clifford-trial.md) becomes

$$
\{\widetilde Q_\alpha,C_\alpha\}=-i\sqrt2\,\partial_r.
\tag{8}
$$

The radial principal symbol is $C_\alpha/\sqrt2$, so the remainder in (4) differentiates only angular variables. It commutes with radial scalar multipliers and satisfies

$$
\{A_\alpha,C_\alpha\}=0.
\tag{9}
$$

On smooth physical angular vectors $A_\alpha(r)$ is symmetric. This follows either from the polar expression or from symmetry of the charge and of $-iC_\alpha\partial_r/\sqrt2$. A separate self-adjoint angular realization or an evolution theorem is not needed here.

For a smooth compactly supported physical half-density $v$, (8) gives

$$
\widetilde Q_\alpha(C_\alpha v)
=-C_\alpha\widetilde Q_\alpha v-i\sqrt2\,v'.
\tag{10}
$$

Equivalently, after multiplying the second charge image by the unitary $C_\alpha$, the two images are $-iC_\alpha v'/\sqrt2+A_\alpha v$ and $-iC_\alpha v'/\sqrt2-A_\alpha v$. The parallelogram identity gives

$$
\boxed{
q_H[\mathcal U^{-1}v]
+q_H[\mathcal U^{-1}(C_\alpha v)]
=\|v'\|^2+2\|A_\alpha v\|^2.
}
\tag{11}
$$

This identity holds for complex amplitudes. It also extends by approximation to annular form-domain vectors for which the displayed derivative and angular terms are square-integrable.

There is an immediate obstruction for the original full-word trace. Left multiplication by $C_\alpha$ permutes the $65536$ increasing Clifford words up to signs, while $(C_Iv)'=C_Iv'$. Summing (11) gives

$$
\boxed{
\sum_I q_H[\mathcal U^{-1}(C_Iv)]
=32768\|v'\|^2+\sum_I\|A_\alpha C_Iv\|^2
\geq32768\|v'\|^2.
}
\tag{12}
$$

Thus a full-orbit trace estimate cannot discard the radial derivative by cancellations among the word energies. Equation (12) is not a lower bound for the 256th Dirichlet eigenvalue: a selected low-energy subspace of a much larger orbit need not contain its Clifford partners.

## Frame and physical domain

Each slice $\Phi(r)$ is a Spin(9) singlet. The bounded angular Clifford representation has the same factorization as the whole-space representation,

$$
\mathcal K_N\cong S_{256}\otimes\mathcal M_N,
\qquad C_\alpha=\Gamma_\alpha\otimes I.
\tag{13}
$$

Under Spin(9), the first factor is $44\oplus84\oplus128$. The reduced density of a nonzero singlet slice therefore has the form

$$
a_{44}(r)I_{44}\oplus a_{84}(r)I_{84}\oplus a_{128}(r)I_{128},
\qquad a_j(r)\geq0.
\tag{14}
$$

Its rank is at least $44$. The orbit in (2) has dimension $256$ times that rank, proving $k\geq11264$. This uses the branching identity already sourced in the original trial note, without a new representation assumption.

The finitely many smooth angular vectors $C_I\Phi(r)$ give a smooth finite-rank projection wherever their rank is constant. On compact subintervals one can select local independent columns and invert their Gram matrix; this gives smoothness in the angular Sobolev norms needed below. No rank-uniform lower bound on the Gram eigenvalues follows. The orbit is invariant under all $C_\alpha$, so

$$
[P,C_\alpha]=[P',C_\alpha]=0.
\tag{15}
$$

Starting with an orthonormal frame at one radius, solve the bounded finite-rank transport equation

$$
U'=[P',P]U=P'U.
\tag{16}
$$

The first generator in (16) is skew-adjoint. Differentiating $P^2=P$ shows $PP'P=0$, so this transport preserves $PU=U$, $U^*U=I$, and $U^*U'=0$. Equation (15) shows that it also preserves $C_\alpha U=Uc_\alpha$ with constant $c_\alpha$. This proves (3).

The derivative $K=P'U$ is intrinsic up to a unitary change of frame, and

$$
\|P'\|_{\mathrm{HS}}^2=2\|K\|_{\mathrm{HS}}^2.
\tag{17}
$$

Thus the first term in (6) can also be written $\|P'\|_{\mathrm{HS}}^2/(4k)$. No derivative of the normalization of the seed appears in this expression.

On the compact support of $h$, the frame vectors are smooth physical angular spinors and are smooth in $r$. Their inverse polar images belong to $H^1_c(B_R;F_N)$. Gauge averaging smooth approximants, as in the original trial note, proves membership in the physical Dirichlet form domain. This is a compact-annulus argument; it does not assert global domain membership of an uncut transported frame.

At every radius, $U^*U=I$, so the Gram matrix of $hUe_a$ is exactly $I$ after the stated normalization of $h$. Applying (11) to all frame vectors and using the constant unitary matrix $c_\alpha$ yields

$$
2\sum_a q_H[\mathcal U^{-1}(hUe_a)]
=\|(hU)'\|_{\mathrm{HS},L^2}^2
+2\|hA_\alpha U\|_{\mathrm{HS},L^2}^2.
\tag{18}
$$

Since $U^*U'=0$,

$$
\|(hU)'\|_{\mathrm{HS}}^2=k|h'|^2+|h|^2\|K\|_{\mathrm{HS}}^2.
\tag{19}
$$

Equations (18)--(19) prove (5), including for complex $h$. The finite-dimensional compression of the nonnegative Dirichlet form to these $k$ orthonormal vectors has increasing eigenvalues $\nu_j\geq0$. Its trace bounds $(k-255)\nu_{256}$, and min--max gives (7).

## General coefficient transport

The positive cost left by (5) can also be seen directly before taking a trace. Let $U$ be any smooth orthonormal frame of the same orbit, without requiring the parallel condition. Define

$$
\Gamma=U^*U',\qquad K=(1-P)U',\qquad c_\alpha=U^*C_\alpha U.
\tag{20}
$$

Then $\Gamma^*=-\Gamma$, and for $f\in C_c^\infty(J;\mathbb C^k)$,

$$
\|(Uf)'\|^2=\|f'+\Gamma f\|^2+\|Kf\|^2.
\tag{21}
$$

A change of coefficients can cancel the tangential derivative, but the second term records actual motion of the subspace. For the charge form itself, an angular term can cancel this normal derivative on a particular vector, so (21) alone is not a lower bound for the full Hamiltonian energy.

To retain that possible cancellation exactly, put

$$
\begin{aligned}
a_\alpha&=U^*A_\alpha U,&
D_\alpha&=(1-P)A_\alpha U,\\
S_\alpha&=i\sqrt2\,c_\alpha a_\alpha,&
Z_\alpha&=-\frac{i}{\sqrt2}C_\alpha K+D_\alpha,\\
R_\alpha&=Z_\alpha^*Z_\alpha.&
\end{aligned}
\tag{22}
$$

Here $a_\alpha$ and $S_\alpha$ are Hermitian: the latter assertion uses $\{a_\alpha,c_\alpha\}=0$. Orthogonal projection of the charge onto $E$ and $E^\perp$ gives the exact positive completion

$$
\boxed{
q_H[\mathcal U^{-1}(Uf)]
=\int_J\left[
\frac12\|f'+\Gamma f+S_\alpha f\|^2
+\langle f,R_\alpha f\rangle
\right]dr.
}
\tag{23}
$$

Under a unitary frame change $U\mapsto UV(r)$, the connection transforms as $\Gamma\mapsto V^*\Gamma V+V^*V'$, while $S_\alpha\mapsto V^*S_\alpha V$ and $R_\alpha\mapsto V^*R_\alpha V$. Unitary transport can remove $\Gamma$ along an interval. It cannot in general remove the Hermitian matrix $S_\alpha$.

The residual has an exact Clifford-pair identity. Differentiating $C_\alpha U=Uc_\alpha$ and taking normal components gives $C_\alpha K=Kc_\alpha$; (9) gives $C_\alpha D_\alpha=-D_\alpha c_\alpha$. Therefore

$$
Z_\alpha c_\alpha+C_\alpha Z_\alpha=-i\sqrt2 K,
\tag{24}
$$

and the parallelogram identity yields

$$
\boxed{
R_\alpha+c_\alpha R_\alpha c_\alpha
=K^*K+2D_\alpha^*D_\alpha.
}
\tag{25}
$$

Taking traces gives

$$
\boxed{
\operatorname{Tr}R_\alpha
=\frac12\|K\|_{\mathrm{HS}}^2+\|D_\alpha\|_{\mathrm{HS}}^2.
}
\tag{26}
$$

Thus cancellation of normal motion for a seed vector does not imply its cancellation for an entire Clifford-invariant block. The zero-state seed itself can satisfy $Z_\alpha f=0$ with $Kf\ne0$; (25) then forces cost in its Clifford partner. No claim that $R_\alpha$ is uniformly positive is needed or justified.

## Seed constraint

The angular term in (6) cannot be assumed small merely because the frame no longer follows the scalar normalization of the zero state. There is an exact quantitative constraint. Set $p(r)=\|\Phi(r)\|^2>0$ and $u=\Phi/\sqrt p$. The zero-charge equation gives

$$
A_\alpha\Phi=\frac{i}{\sqrt2}C_\alpha\Phi'.
$$

Since $\Phi$ belongs to the range of the isometry $U$, the Hilbert--Schmidt norm bounds its action on this one unit vector. Consequently

$$
\boxed{
\mathcal V_E(r)
\geq\frac{\|A_\alpha\Phi\|^2}{kp}
=\frac{\|\Phi'\|^2}{2kp}
=\frac1{2k}\left(\frac{|p'|^2}{4p^2}+\|u'\|^2\right).
}
\tag{26a}
$$

This proves that the complete normalized orbit still pays for the full seed derivative, including internal angular and fermionic profile changes that do not move the orbit subspace.

There is a direct implication back to the original trial criterion. Take $h$ real, as one may when minimizing the scalar form in (7), and put $\chi=h/\sqrt p$. The nonvanishing of $p$ and the compact support of $h$ make $\chi$ an admissible smooth real radial cutoff on $J$. Its truncated norm is $m_\chi=1$. Writing $g=p'/(2p)$, the original quantities obey exactly

$$
\begin{aligned}
b_\chi^2&=\int_J(h'-gh)^2\,dr,\\
s_\chi^2&=\frac12\int_J(h'+gh)^2\,dr
+2\int_Jh^2\|u'\|^2\,dr.
\end{aligned}
\tag{26b}
$$

The cross term with $u'$ vanishes because $\operatorname{Re}\langle u,u'\rangle=0$. The elementary inequality $\tfrac12(a+b)^2+(a-b)^2\leq2a^2+2b^2$, followed by (26a), gives

$$
\boxed{
s_\chi^2+b_\chi^2
\leq2\|h'\|^2+4k\int_Jh^2\mathcal V_E\,dr
\leq4k\left(\frac12\|h'\|^2+\int_Jh^2\mathcal V_E\,dr\right).
}
\tag{26c}
$$

The orbit dimension satisfies $11264\leq k\leq65536$, independently of $N$. Thus proving an $O(N^{-1})$ full-frame trace per vector in (7) already proves the original $O(N^{-1})$ radial derivative and cutoff criterion for this reweighted $\chi$. The same implication holds with little-$o$. Frame normalization and parallelization can change the presentation and constants, but cannot evade that radial premise in a full-orbit trace argument. Equation (26c) does not exclude a better construction from a smaller selected subspace that does not contain the zero-state seed and its whole Clifford orbit.

## Nonunitary transport

In a parallel frame, the projected equation making the first term in (23) vanish is

$$
f'=-S_\alpha f.
\tag{27}
$$

The fundamental matrix $F$ of this finite-dimensional equation obeys

$$
(F^*F)'=-2F^*S_\alpha F.
\tag{28}
$$

It is generally nonunitary. Even if $\sup_J\|S_\alpha\|\leq M$, the elementary available bound on its condition number is exponential in $M|J|$. Neither $M$ nor a better conditioning estimate follows from the Clifford Gram theorem.

More explicitly, for a compact scalar cutoff $h$, the columns of $hUF$ have Gram and charge-form matrices

$$
G_h=\int_J|h|^2F^*F\,dr,
\qquad
\mathsf A_h=\int_J\left(
\frac{|h'|^2}{2}F^*F+|h|^2F^*R_\alpha F
\right)dr.
\tag{29}
$$

Equation (29) follows directly from (23) and (27). The cancellation has therefore replaced $S_\alpha$ by a matrix-weighted cutoff ratio and the unchanged residual. These matrices must be compared as quadratic forms; a lower norm bound at a single radius does not control their generalized Rayleigh quotient.

The corresponding formal full angular equation is $v'=B_\alpha(r)v$, with

$$
B_\alpha=-i\sqrt2\,C_\alpha A_\alpha,
\qquad B_\alpha^*=B_\alpha,
\qquad C_\alpha B_\alpha C_\alpha=-B_\alpha
\tag{30}
$$

on smooth angular vectors. The symmetry in (30) explains the same growth mechanism. Since this is an unbounded angular Cauchy problem, no well-posed full evolution is asserted. If a smooth frame with constant Clifford matrices were to satisfy $\widetilde Q_\alpha U=0$ columnwise, then $\widetilde Q_\alpha(C_\alpha U)=0$ as well; (8) would force $U'=0$. A nonconstant full Clifford frame cannot consist of charge-zero transported columns while keeping that intertwinement.

## Natural scale and limitation

Suppose, as additional input, that for an unbounded rank sequence there are regular intervals $J_N\subset(0,R_N)$ of length comparable to

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
\qquad R_N=C_0\mathfrak s_N,
\tag{31}
$$

and normalized cutoffs obtained by rescaling one fixed compactly supported profile. Then

$$
\int|h_N'|^2=O(\mathfrak s_N^{-2})=O(N^{-5/3}).
\tag{32}
$$

There is no ground-state probability ratio in (32). A sufficient remaining estimate for the transported construction is

$$
\int_{J_N}|h_N|^2\mathcal V_{E_N}\,dr=O(N^{-1}),
\tag{33}
$$

which by (7) gives $\lambda_{256}^D(R_N)=O(N^{-1})$. The little-$o$ version gives $2N\lambda_{256}^D(R_N)\to0$. The existence of such intervals and estimate (33) are both unproved. Equations (26a)--(26c) show exactly how this angular contribution retains the original derivative requirement even when $P'$ is small.

The progress is a change in the exact trial problem: normalize the slice orbit, remove its internal connection, and estimate the two intrinsic positive terms in (6), or solve the matrix-weighted problem (29). The paired identity and seed constraint prevent dropping the radial cost across the complete orbit. They leave open the possibility that a smaller selected subspace, not preserved by the Clifford action, has lower energy than the full trace suggests.

Every spectral conclusion here is an upper Dirichlet count at a chosen finite radius. No exact positive full-space eigenvector, nonzero limiting mass, or massive-window exclusion follows. Physics Atlas #70 remains unresolved.

The fifteenth batch constructs the smaller [selected irreducible trial](selected-clifford-trial.md). It has dimension 450, 1980, or 3900 and scalar transport conditioning, with an explicit nonnegative residual. A second construction uses the actual $43/r$ second commutator and needs no regular slice interval: Clifford averaging cancels the chirality term for selected even trials and isolates a $2752/r$ remainder. The surviving combined commutant cancellation norm remains unbounded at the target scale; the complete-orbit limitation above does not decide it.
