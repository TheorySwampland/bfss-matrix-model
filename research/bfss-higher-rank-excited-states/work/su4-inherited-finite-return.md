# SU(4) inherited finite return

Date: 2026-10-20. Batch: 059. Status: exact finite-column and bordered-return algebra for the actual positive recursive penalty, a conditional dressed optical kernel criterion, and an explicit obstruction to identifying a raw weighted return kernel with the physical eigenspace. A complete selected outgoing Fredholm return for the inherited interfaces is not established here. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The forum is closed and there is no partner unit. The physical reference is the one constructed in [reference current realization](su4-reference-current-realization.md). Its source-specific [radiation-free division](radiation-free-source-division.md) is used below only when the actual source has the required weight.

## Exact penalty coordinate

Factor the actual positive reference difference as

$$
K=H_4+\mathcal J\mathcal J^*.
\tag{1}
$$

All positive coefficients are absorbed into the columns of the bounded map
$\mathcal J:\mathscr X\to\mathcal H_{\rm phys}$.
Its coordinate space contains the complete spectator factors:

* A direct $211$ positive leaf column retains its two free centers.
* A $22$ leaf column retains the other complete SU(2) child and the exterior center.
* A nested $31\to211$ leaf column retains both its inner and outer centers.
* A finite $W_3$ child column retains the entire exterior $\mathbb R^9$ center.
* A finite parent $W_4$ column has a genuinely finite-dimensional coordinate.

Every cut embedding, squared cover coefficient, and physical symmetry identification stays in $\mathcal J$.

The Gram operator

$$
\Gamma=\mathcal J^*\mathcal J,\qquad
\Gamma_{ab}=\mathcal J_a^*\mathcal J_b
\tag{2}
$$

is retained in full. Neither diagonal blocks nor refinement cross blocks are replaced by identities or declared compact. Orthogonalizing finite internal columns does not orthogonalize their physical cut embeddings.

For nonreal $z$, put $R(z)=(K-z)^{-1}$ and

$$
M(z)=1-\mathcal J^*R(z)\mathcal J.
\tag{3}
$$

The exact bounded identities are

$$
\begin{aligned}
M(z)^{-1}
&=1+\mathcal J^*(H_4-z)^{-1}\mathcal J,\\
(H_4-z)^{-1}
&=R(z)+R(z)\mathcal J M(z)^{-1}\mathcal J^*R(z).
\end{aligned}
\tag{4}
$$

They follow directly by multiplying the two sides and using
$K-H_4=\mathcal J\mathcal J^*$.
They require no Gram approximation. In particular there is no nonzero Hilbert-space kernel of $M(z)$ at nonreal $z$.

At a real boundary, a weighted extension of (3) can have generalized-coordinate kernels. Their interpretation requires the selected model boundary condition, as demonstrated below.

## Dressed optical identity with the full Gram

Fix a real energy $E$ where the reference has its established weighted boundary inverse. Let $\mathcal A$ be a positive invertible coordinate normalizer, possibly unbounded, and suppose actual column maps $\mathcal P,\mathcal F$ obey

$$
(K-E)\mathcal P
=\mathcal J\mathcal A+\mathcal F.
\tag{5}
$$

All products initially act on a common coordinate core. To use a boundary inverse, (5) must arise from the corresponding nonreal identity with continuous weighted limits, so that no unexamined homogeneous reference solution is appended.

The normalized return and its reconstruction are

$$
\begin{aligned}
\mathcal L^\pm
&=\mathcal A(1-\mathcal J^*R^\pm(E)\mathcal J)\mathcal A,\\
u^\pm
&=\mathcal P x-R^\pm(E)\mathcal F x.
\end{aligned}
\tag{6}
$$

Using (5) and its reflected adjoint gives the exact factorization

$$
\boxed{
\mathcal L^\pm
=\mathcal L_{\rm loc}-\mathcal F^*R^\pm(E)\mathcal F,\qquad
\mathcal L_{\rm loc}
=\mathcal A^2-\mathcal A\mathcal J^*\mathcal P
+\mathcal P^*\mathcal F.
}
\tag{7}
$$

For example,
$R^\pm\mathcal J\mathcal A=\mathcal P-R^\pm\mathcal F$
and
$\mathcal A\mathcal J^*R^\pm=\mathcal P^*-\mathcal F^*R^\pm$
give (7) by substitution. Every entry of $\mathcal J^*\mathcal P$, including persistent cross-Gram contributions, remains in its displayed slot.

Self-adjointness of $K$ gives the reflected local identity

$$
\mathcal P^*\mathcal J\mathcal A+\mathcal P^*\mathcal F
=\mathcal A\mathcal J^*\mathcal P+\mathcal F^*\mathcal P.
\tag{8}
$$

Consequently $\mathcal L_{\rm loc}$ is Hermitian as a core form. This conclusion does not require a commutation relation between a Gram operator and a massive normalizer.

The exact reconstruction identities are

$$
\begin{aligned}
(H_4-E)u^\pm
&=\mathcal J\mathcal A^{-1}\mathcal L^\pm x,\\
\mathcal J^*u^\pm
&=\mathcal A x-\mathcal A^{-1}\mathcal L^\pm x.
\end{aligned}
\tag{9}
$$

They continue to hold in any weighted form realization in which (5)--(7) have been established.

## Genuine finite parent border

Separate only the finite parent columns:

$$
\mathcal J=(J_\infty,\Psi),\qquad
\mathcal A=\operatorname{diag}(A_\infty,1),\qquad
\mathcal P=(P_\infty,0),\qquad
\mathcal F=(F_\infty,-\Psi).
\tag{10}
$$

Here $\Psi:\mathbb C^m\to\mathcal H_{\rm phys}$ contains the actual $W_4$ columns. In particular a $W_3$ column tensored with its exterior center belongs to $J_\infty$, not to $\Psi$.

Writing $x=(f,c)$, (7) becomes

$$
\mathcal L^\pm
=
\begin{pmatrix}
L_\infty^\pm&b^\pm\\
\ell^\pm&a^\pm
\end{pmatrix},
\tag{11}
$$

where

$$
\begin{aligned}
L_\infty^\pm
&=A_\infty^2-A_\infty J_\infty^*P_\infty
+P_\infty^*F_\infty-F_\infty^*R^\pm F_\infty,\\
b^\pm
&=-P_\infty^*\Psi+F_\infty^*R^\pm\Psi,\\
\ell^\pm
&=-\Psi^*P_\infty+\Psi^*R^\pm F_\infty,\\
a^\pm
&=1-\Psi^*R^\pm\Psi.
\end{aligned}
\tag{12}
$$

The regular source is

$$
\Phi=\Psi c-F_\infty f,
\qquad
u^\pm=P_\infty f+R^\pm\Phi.
\tag{13}
$$

The local off-diagonal entries are the reflected pair
$-P_\infty^*\Psi$ and $-\Psi^*P_\infty$.
Dropping either changes the optical identity. Formula (12) imposes no invertibility assumption on $a^\pm$.

If $a^\pm$ is invertible, one may set
$c=-(a^\pm)^{-1}\ell^\pm f$ and form the Schur complement

$$
S^\pm
=L_\infty^\pm-b^\pm(a^\pm)^{-1}\ell^\pm.
\tag{14}
$$

For this reconstructed $c$, the exact identity

$$
\langle f,S^\pm f\rangle
=\langle(f,c),\mathcal L^\pm(f,c)\rangle
\tag{15}
$$

preserves the optical pairing. Also $S^-=(S^+)^*$ whenever the two full boundary forms are reflected. The matrix $a^+$ itself need not be Hermitian: its inverse must not be treated as a real local coefficient.

In the actual construction, invertibility of this finite block cannot be presumed. Its singularity has a useful precise meaning. Since $\Psi c$ has every required source moment, the reference radiation-free division shows

$$
\ker(1-\Psi^*R^\pm(E)\Psi)
\simeq
\ker(K-\Psi\Psi^*-E).
\tag{16}
$$

Indeed $a^\pm c=0$ makes
$\langle\Psi c,R^\pm\Psi c\rangle=\|c\|^2$ real; division yields
$v=R^\pm\Psi c$ in the physical form domain, and
$(K-\Psi\Psi^*-E)v=0$.
Conversely a physical eigenvector gives $c=\Psi^*v$ and the vertical resolvent identity below. Injectivity follows because $K$ has no atom at $E$. Thus a finite probe used to remove an auxiliary atom can produce exactly a singular finite return block. Keeping the complete border is the appropriate exact formulation in that case.

## Non-eigenvector child column

Let the independent $W_3$ columns be $\Phi_0$, with internal Gram matrix
$g=\Phi_0^*\Phi_0>0$.
After setting $\Phi=\Phi_0g^{-1/2}$ and changing the positive coefficient matrix, write

$$
W_3=\Phi C\Phi^*,\qquad
\Phi^*\Phi=1,\qquad C\ge0.
\tag{17}
$$

This is only an internal basis change. The actual lifted Gram
$(I_{31}(\Phi\otimes1))^*I_{31}(\Phi\otimes1)$
and all its cross entries with other physical columns remain unchanged operators in the return.

Let $B$ denote the child operator before this finite probe; for the actual reference one may take $B=h_{3,0}$. The same algebra applies to $H_3$ if its other inherited penalties are retained separately. The columns belong to $D(B)$. Define

$$
P=\Phi\Phi^*,\qquad Q=1-P,\qquad
A_{\rm int}=\Phi^*B\Phi,\qquad Z=QB\Phi.
\tag{18}
$$

The matrix $A_{\rm int}$ is Hermitian, but the residual $Z$ generally does not vanish. Both $B\Phi$ and $Z$ have the prescribed localized child moments in the present construction. This does not produce decay in the exterior center.

The off-diagonal operator $Z\Phi^*+\Phi Z^*$ is bounded finite rank. Subtracting it makes $P$ reducing, so
$B_Q=QBQ|_{Q\mathcal H_3}$
is self-adjoint on $QD(B)$.
For the exterior kinetic energy $T=-\Delta_y/2$, the exact complete product block is

$$
B+\Phi C\Phi^*+T-z
=
\begin{pmatrix}
T+A_{\rm int}+C-z&Z^*\otimes1\\
Z\otimes1&B_Q+T-z
\end{pmatrix}.
\tag{19}
$$

For nonreal $z$, put $R_Q(z)=(B_Q+T-z)^{-1}$. Its exact Schur complement is

$$
\boxed{
\mathfrak S(z)
=T+A_{\rm int}+C-z
-(Z^*\otimes1)R_Q(z)(Z\otimes1).
}
\tag{20}
$$

The corresponding column is
$\mathfrak P(z)f=(\Phi\otimes1)f-R_Q(z)(Z\otimes1)f$,
where the second term lies in the complementary child space. Direct block multiplication gives

$$
(B+\Phi C\Phi^*+T-z)\mathfrak P(z)f
=(\Phi\otimes1)\mathfrak S(z)f.
\tag{21}
$$

The optical identity is equally exact:

$$
\operatorname{Im}\langle f,\mathfrak S(z)f\rangle
=-(\operatorname{Im}z)
\left(\|f\|^2+\|R_Q(z)(Z\otimes1)f\|^2\right).
\tag{22}
$$

At a boundary where the complementary inverse exists, its self-energy retains the full complementary radiation. Replacing (20) by the constant Hermitian matrix model
$T+A_{\rm int}+C-z$
would discard this term. Eigenvalues of $A_{\rm int}$ alone are consequently not established child thresholds.

There is also a finite-column Hermitian border for the same algebra. Set

$$
B_{\rm d}=B-Z\Phi^*-\Phi Z^*,\qquad
\mathcal B=(\Phi,Z),\qquad
\Sigma=
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{23}
$$

Then $B+\Phi C\Phi^*=B_{\rm d}+\Phi C\Phi^*+\mathcal B\Sigma\mathcal B^*$.
The nonreal Woodbury matrix, after tensoring with the exterior identity, is

$$
\Sigma+\mathcal B^*(B_{\rm d}+\Phi C\Phi^*+T-z)^{-1}\mathcal B
=
\begin{pmatrix}
(T+A_{\rm int}+C-z)^{-1}&1\\
1&(Z^*\otimes1)R_Q(z)(Z\otimes1)
\end{pmatrix}.
\tag{24}
$$

Its imaginary part is the compression of the imaginary part of that reference inverse. Thus this border preserves Hermitian reflection and optical positivity. Its coordinate space is nevertheless
$L^2(\mathbb R^9;\mathbb C^{2m})$,
and its lower block still contains the complete complementary child inverse. Equation (24) is an algebraic representation, not a replacement of the actual positive physical reference.

The persistent residual in (20) is substantive. If $Z\ne0$, normalized translated exterior packets have a fixed nonzero image norm under $Z\otimes1$. Therefore this operator is not compact and gains no positive exterior spatial weight, including after a fixed kinetic filter. Arbitrarily many internal moments of its columns do not change this fact. A purely finite constant Hermitian realization of the displayed self-energy requires the relevant matrix spectral measure
$Z^*E_{B_Q}(\cdot)Z$
to have finite support; such a condition is not supplied by smooth localized columns.

A complete product inverse can retain (20) implicitly and exactly. For a model pair $K_1=K_0+CC^*$, the identity

$$
(1-C^*(K_1-z)^{-1}C)^{-1}
=1+C^*(K_0-z)^{-1}C
\tag{25}
$$

already includes this self-energy. This is the appropriate algebraic alternative to treating the $W_3$ residual as a decaying source. Existence and compatibility of its selected weighted boundary realization remain analytic inputs.

## Conditional optical kernel criterion

Suppose a selected weighted coordinate realization of (6) has been constructed and $x$ is in its homogeneous kernel. To use (7) before $x$ is square integrable, the following two assertions must be proved for that realization:

1. The local quadratic pairing $\langle x,\mathcal L_{\rm loc}x\rangle$ exists as the limit of the actual core pairings and is real.
2. The dressed source $\mathcal F x$ belongs to $\mathcal Y_a$ for some $a\ge2$.

Then (7) gives

$$
\operatorname{Im}
\langle\mathcal F x,R^\pm(E)\mathcal F x\rangle=0.
\tag{26}
$$

Reference radiation-free division yields

$$
v^\pm=R^\pm(E)\mathcal F x\in D(Q_4),
\qquad v^+=v^-.
\tag{27}
$$

This proves square integrability of the regular part. To identify the reconstructed field with a physical eigenvector one still needs

$$
\mathcal P x\in D(Q_4).
\tag{28}
$$

It may follow from a selected model inverse and a post-division coordinate bootstrap, as in [threshold optical-first kernel](threshold-optical-first-kernel.md). It does not follow from (26)--(27) alone. Once (28) holds, (9) proves
$u=\mathcal P x-v\in\ker(H_4-E)$.
The extraction identity $\mathcal J^*u=\mathcal A x$ proves injectivity. No parent eigenvector moment enters this forward implication.

The eigenvector converse also has a moment-free starting point. If $u\in\ker(H_4-E)$, set $y=\mathcal J^*u$ and $x=\mathcal A^{-1}y$. The boundedness of $\mathcal J$ and of $\mathcal A^{-1}$ puts these coordinates in their unweighted Hilbert spaces. For nonreal $z$,

$$
R(z)\mathcal J y
=R(z)(K-E)u
=u+(z-E)R(z)u.
\tag{29}
$$

Since $K$ has no atom at $E$, the vertical limit of the last term is zero strongly in $L^2$. Thus every physical eigenvector gives a source-specific strong vertical return relation without any preliminary spatial moment.

To identify this relation with a particular selected weighted return, one must additionally use its nonreal dressed identities, its continuity, and a bound placing the corresponding dressed source in the reference boundary-source space. For example, $\mathcal F(z)\mathcal A(z)^{-1}y\to\mathcal F x$ in $\mathcal Y_t$ suffices together with continuity of $\mathcal P(z)\mathcal A(z)^{-1}y$. These are source and realization statements, not consequences of the mere boundedness of $\mathcal J$.

## Raw weighted kernel obstruction

There is no general implication from a raw weighted return kernel, even with a perfectly localized dressed source, to a physical $L^2$ eigenvector.

For an explicit nine-dimensional example take

$$
H=T=-\Delta_{\mathbb R^9},\qquad
\mathcal J=\sqrt\gamma\,1,\qquad
K=T+\gamma,\qquad
0<E<\gamma.
\tag{30}
$$

The reference energy lies below the spectrum of $K$. Its inverse is regular, and radiation-free division holds trivially for every source in the unweighted form dual. Set

$$
D=T+\gamma-E,\qquad
\mathcal A=D^{1/2},\qquad
\mathcal P=\sqrt\gamma D^{-1/2},\qquad
\mathcal F=0.
\tag{31}
$$

Equation (5) holds exactly, with a strictly positive massive normalizer. Yet the normalized return is

$$
\mathcal L
=D-\gamma=T-E.
\tag{32}
$$

Let
$f(x)=\int_{S^8}e^{i\sqrt E\,\omega\cdot x}\,d\omega$.
This smooth nonzero spherical wave solves $(T-E)f=0$. Its radial oscillatory decay is $r^{-4}$, so

$$
f\in L^2_{-s}\quad(s>1/2),\qquad f\notin L^2.
\tag{33}
$$

For example the angular integral is a constant times
$r^{-7/2}J_{7/2}(\sqrt E\,r)$,
which gives both assertions directly.
The massive multiplier in (31) equals one on this generalized shell after multiplication by $\sqrt\gamma$, hence $\mathcal P f=f$.
The dressed source vanishes, satisfies every weight requirement, and has zero optical pairing, while the reconstruction is still not square integrable.

The example also has a real cutoff local pairing. The identity
$\langle\chi_R f,(T-E)\chi_R f\rangle
=\||\nabla\chi_R|f\|^2$
has a right side of order $R^{-1}$ and tends to zero. Thus merely requiring a real cutoff pairing does not repair the missing channel selection.

A selected outgoing model equation would instead impose
$f=-(T-E-i0)^{-1}0=0$,
and exclude this spherical wave. The raw real-energy equation (32) does not impose that condition. Equivalently, the boundary of
$M(z)=(T-z)(T+\gamma-z)^{-1}$
has a characteristic shell and is not an identity-plus-compact Fredholm return on the stated weighted space.

This is an abstract counterexample, not an assertion about a BFSS return kernel. It identifies the precise extra obligation for the persistent inherited coordinate: a complete selected model inverse and its global compatibility must be established before applying an optical kernel theorem.

## Scope

Equations (7)--(16) keep the finite parent border and the full Gram in the exact Hermitian optical identity. Equations (18)--(25) explain how non-eigenvector finite child columns can be treated exactly while retaining their complementary continuum. Equations (26)--(29) isolate a kernel identification route that requires no parent moment, once its dressed-source and selected-model estimates are supplied.

The full inherited source and interface estimates, the global selected Fredholm realization, and the post-division channel reconstruction remain separate requirements. In particular, this note neither declares a $W_3$ spectator column globally finite rank nor infers physical square integrability from the bare kernel of $1-\mathcal J^*R_K^\pm\mathcal J$.
