# SU(4) complete low-energy frame

Date: 2026-10-23. Batch: 080. Status: an actual weighted full-coverage frame is constructed from the original physical partition and a fixed physical low-energy filter. Its normalization preserves every child mode and the unchanged source Gram. An exact global Schur pullback has a three-power fast-square correction. A high-energy completion gives a closed retained pencil with one holomorphic eliminated block; the corresponding strict physical reference has an actual selected inverse. This construction does not replace the covariant retained kinetic operator by independent products or prove the remaining unmodified source-return Fredholm statement. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Physical input and fixed filter

Keep the original operators of [physical partition Feshbach assembly](su4-physical-partition-feshbach.md):
\[
H=H_4=Q_4^2,\qquad U=\mathsf U_\chi,\qquad U^*U=1,
\qquad P=\mathsf P,\quad Q=1-P.
\]
The projection \(P\) retains the entire physical child through each genuine fast vacuum. Its core siblings are the identity. No child point projection enters this definition.

Fix the compact parent interval \(\mathcal I\subset(0,M)\). Choose constants \(M_2>M_1>M\), and fixed real smooth functions of the physical energy satisfying

$$
0\le\psi,\theta\le1,\qquad
\psi^2+\theta^2=1\quad\text{on }[0,\infty),
\qquad
\psi=1\text{ on }[0,M_1],\qquad
\psi=0\text{ above }M_2.
\tag{1}
$$

One may take \(\psi=\cos\vartheta\), \(\theta=\sin\vartheta\) for a smooth flat angle transition. The low plateau contains all energies below the parent window, not merely a narrow band around that window. This choice is needed for the positive high block below. Every physical ground and positive atom in the plateau is retained.

These filters require no threshold inverse. Indeed \(\psi(H)=\phi(Q_4)\) with even \(\phi\in C_c^\infty(\mathbb R)\). The physical supercharge has bounded Clifford principal coefficients, so its wave group has finite propagation. Fourier decay of \(\phi\) gives the fixed polynomially weighted bounds for \(\psi(H)\) and each of its finite energy multiples. The same statement applies to larger filters equal to one on its support. The original charge product rule and local elliptic regularity give their weighted form bounds.

For later use, the actual off-energy identity is also valid before square integrability. For \(z\) near \(\mathcal I\), set

$$
r_z(s)=\frac{1-\psi(s^2)}{s^2-z}.
\tag{2}
$$

This is a uniformly smooth order-minus-two symbol with a fixed spectral gap in its numerator. Its Fourier transform has every required polynomially weighted \(L^1\) norm, by the finite Sobolev norms of the symbol and Cauchy–Schwarz. Finite propagation therefore gives all fixed weighted Hilbert bounds for \(r_z(Q_4)\). The same argument applies to \(s r_z(s)\); also \(s^2r_z(s)=1+O(s^{-2})\). Equivalently, factor \(r_z(Q_4)\) through \((1+H)^{-1}\) to obtain the weighted form-dual-to-form map. Closure and duality extend the core identity to the admitted weighted distributions:

$$
\boxed{
(1-\psi(H))u=r_z(Q_4)(H-z)u.
}
\tag{3}
$$

In particular a homogeneous physical kernel in such a class satisfies \(\psi(H)u=u\). For a physical compact border, the right side is the literal \(r_z(Q_4)Zc\), not zero.

## Actual fast analysis and full coverage

Subdivide the original physical partition outside a radius \(R_0\), keeping every core sibling, as in the global fast construction. Then every nonzero \(Q\) row lies outside that radius. Define

$$
s=PU\psi(H),\qquad t=QU\psi(H),\qquad E=t^*t.
\tag{4}
$$

The accepted arbitrary-vector estimate (2) of [resolvent current compression](su4-resolvent-current-compression.md) applies to \(\psi(H)=(H+1)^{-1}(H+1)\psi(H)\). Multiply its annular inequalities by the actual scalar weights. The larger-annulus terms have bounded overlap; fixed weighted physical calculus bounds the two filtered physical inputs. This gives, for every required fixed weight \(b\),

$$
\boxed{
t:\mathcal H_b\longrightarrow
\mathscr H_{b+1}\cap\mathscr V_{b+1/2},
\qquad
\|t\|_{\mathcal H_b\to\mathscr H_b}\le C_bR_0^{-1}.
}
\tag{5}
$$

Here \(\mathscr H_b\) is the actual fast row Hilbert space with its admitted slow radial weights; these are equivalent to physical weights on the original padded supports. The bound is uniform in the exterior subdivision. It uses complete \(31\), \(22\), \(211\), regular and coercive rows. It is not an estimate on a finite-leaf complement.

Reflection gives \(t^*:\mathscr H_b\to\mathcal H_{b+1}\). A larger fixed physical filter on its left upgrades its output to the corresponding physical form graph. Consequently

$$
\boxed{
E:\mathcal H_b\longrightarrow\mathcal D_{b+2},
\qquad
\|E\|_{\mathcal H_b\to\mathcal H_b}
\le C_bR_0^{-2}.
}
\tag{6}
$$

The small norm uses (5) at both reflected weights. After choosing one \(R_0\) for the finite collection of weights needed here, define by its convergent binomial series

$$
N=(1-E)^{-1/2},\qquad
F=\binom{s}{\theta(H)},\qquad
W=FN.
\tag{7}
$$

Since \(U^*U=1\),

$$
\boxed{
F^*F=1-E,\qquad W^*W=1.
}
\tag{8}
$$

Thus the physical analysis has closed range and complete coverage. There is no inverse of \(PCP\), no inverse vanishing cutoff, and no finite positive-source Gram. The second coordinate is the retained high-energy completion, rather than an omitted field.

The same series proves boundedness of \(N^{\pm1}\) on the fixed weighted Hilbert, form and dual spaces. Moreover
\[
N-1:\mathcal H_b\longrightarrow\mathcal D_{b+2}.
\]
There is a larger fixed physical filter \(\psi_1\) with
\(N-1=\psi_1(H)(N-1)\psi_1(H)\). Hence both \(H(N-1)\) and the bounded extension of \((N-1)H\) have the same two-power gain. The latter statement follows from the fixed right filter, not by applying the unbounded Hamiltonian to an arbitrary weighted form vector. No commutation of \(H\) and \(N\) is asserted.

The range projection \(\Pi_W=WW^*\) preserves the specified weighted form scales. The full physical retained extraction is recovered through \(u=W^*Wu\); every inner ground and continuous coefficient is obtained from this same physical field. This constructs a common frame, not independent selections of the old deep product responses.

## Exact global Schur pullback

Write the unchanged unpenalized global lift as
\[
\mathbb H_\chi-z=
\begin{pmatrix}A_0(z)&B\\B^*&D_{\mathrm f}-z\end{pmatrix},
\quad R_{\mathrm f}(z)=(D_{\mathrm f}-z)^{-1},
\quad \mathcal S(z)=A_0(z)-BR_{\mathrm f}(z)B^*.
\]
Let \(h_z=H-z\). The exact physical intertwining of the original connection gives
\[
(\mathbb H_\chi-z)U\psi(H)=U\psi(H)h_z.
\]
Its fast row is

$$
t+R_{\mathrm f}B^*s=R_{\mathrm f}t h_z.
\tag{9}
$$

Complete the actual fast square before estimating it. With reflected adjoints understood, the result is

$$
\boxed{
s^\sharp\mathcal S(z)s
=\psi(H)^2h_z-h_z t^*R_{\mathrm f}(z)t h_z.
}
\tag{10}
$$

Indeed the full lifted form on \(U\psi(H)\) is \(\psi(H)^2h_z\), while its completed fast square is exactly the second term in (10), by (9). This retains the entire kinetic connection, physical Gram and global fast feedback inside \(\mathcal S\). It avoids estimating a raw fast energy square as if it were a three-power error.

Adding the literal high coordinate and then normalizing gives

$$
\boxed{
W^\sharp
\operatorname{diag}(\mathcal S(z),h_z)W
=Nh_zN-Nh_z\mathcal K_{\mathrm f}(z)h_zN,
\qquad
\mathcal K_{\mathrm f}(z)=t^*R_{\mathrm f}(z)t.
}
\tag{11}
$$

Each \(t\) endpoint has one Hilbert weight, and the true fast inverse has one between Hilbert endpoints. Thus \(\mathcal K_{\mathrm f}\) gains three powers. The displayed factors \(h_z\) are harmless in their exact order: \(t h_z\) is the same actual filtered fast map with filter \((\lambda-z)\psi(\lambda)\). Therefore \(h_z\mathcal K_{\mathrm f}h_z\) also has a three-power weighted Hilbert extension.

The normalization difference \(Nh_zN-h_z\) has two powers by (6) and the fixed energy factors. Consequently both differences in (11) are compact \(\mathcal D_{-\sigma}\to\mathcal Y_\sigma\) for \(1/2<\sigma<1\). The three-power fast term is also compact at weight one. No compactness of the saturated two-power normalization term at weight one is claimed. Truncation gives the respective power tails; local compactness follows from the fixed physical energy factors and local elliptic regularity.

Equation (11) compares the actual global Schur operator, not a diagonal array of complete product Hamiltonians. Replacing \(\mathcal S\) by such an array would introduce its full kinetic-connection difference in the left side; (11) does not estimate or discard that difference.

## Gapped high-energy completion

The frame gives a concrete closed retained operator. On
\[
\widehat{\mathcal H}=P\mathscr H\oplus\mathcal H_4
\]
choose \(\gamma>M_2+1\) and define

$$
\boxed{
\mathbb T=WHW^*+\gamma(1-\Pi_W).
}
\tag{12}
$$

Its domain is \(W D(H)\oplus(1-\Pi_W)\widehat{\mathcal H}\). It is self-adjoint and exactly equivalent to \(H\) plus a constant auxiliary block. The natural first coordinate is energy normalized: it is a retained Hilbert coordinate. It must not be identified with an unrestricted product differential graph on auxiliary directions.

For an explicit block realization put
\[
K_H=N(H-\gamma)N-(H-\gamma).
\]
This is a bounded operator with two-power gain and weighted norm \(O(R_0^{-2})\). The blocks of (12) are

$$
\begin{aligned}
A_W&=\gamma+sN(H-\gamma)Ns^*,\\
B_W&=sN(H-\gamma)N\theta(H),\\
D_W&=\gamma+\theta(H)N(H-\gamma)N\theta(H)\\
&=D_0+\theta(H)K_H\theta(H),\qquad
D_0=\theta(H)^2H+\gamma\psi(H)^2.
\end{aligned}
\tag{13}
$$

The first two blocks are bounded on the fixed weighted Hilbert spaces because the \(s\) endpoint contains the fixed compact physical energy factor. The second diagonal has domain \(D(H)\). Thus (12) is also an ordinary self-adjoint two-block operator on
\(P\mathscr H\oplus D(H)\), with bounded off-diagonal entries.

The low-pass choice in (1) is decisive. On the spectrum of \(H\ge0\),
\[
D_0\ge\min\{M_1,\gamma\}>M.
\]
Increase \(R_0\) so the bounded perturbation in (13) is smaller than half this fixed margin. Then

$$
\boxed{
R_W(z)=(D_W-z)^{-1}
\text{ is holomorphic near }\mathcal I,
\qquad
\mathcal P(z)=A_W-z-B_WR_W(z)B_W^*
}
\tag{14}
$$

is a closed bounded retained pencil. The weighted inverse follows directly from the gapped functional calculus for \(D_0\) and a small weighted Neumann correction. Its form-dual-to-form placement follows from the same gapped form inverse. Every factor stays in the order of (13).

A narrow band filter with a lower energy transition would not give the displayed lower bound: the interpolation between a low physical energy and the auxiliary mass could cross the target interval. The all-low-energy plateau in (1) avoids that additional spectrum.

Schur reconstruction is exact. For a homogeneous retained field \(a_W\), put
\[
\widehat V=\binom{a_W}{-R_WB_W^*a_W},\qquad
u=W^*\widehat V.
\]
At a real parameter in \(\mathcal I\), the auxiliary component of a weighted homogeneous solution vanishes because \(\gamma-z\ne0\). Thus the kernel of \(\mathcal P\) is exactly the physical weighted kernel through this reconstruction. A physical form-dual forcing or physical border is lifted by \(W\), and its high forcing is retained in the inhomogeneous second row. It is not discarded when forming (14).

## Unchanged source and selected reference

Lift the original complete source only by the isometry just constructed:

$$
\widehat A=WA=\binom{a_W^{\mathrm s}}{d_W^{\mathrm s}}
=\binom{sNA}{\theta(H)NA}.
\tag{15}
$$

In particular
\[
\widehat A^*\widehat A=A^*A.
\]
All proper rows, probes, full \(22\) spectators, true double counts and finite physical border companions retain their original source coordinate and every cross Gram. No source factor has been moved through \(N\), \(\psi(H)\), or \(\theta(H)\).

The corresponding actual reference is

$$
\mathbb T_A=\mathbb T+\widehat A\widehat A^*
=W K_AW^*+\gamma(1-\Pi_W),\qquad K_A=H_4+AA^*.
\tag{16}
$$

Unlike a conjectural independent-product network, this reference has the admitted selected inverse furnished by the strict physical reference:
\[
(\mathbb T_A-z)^{-1}
=W(K_A-z)^{-1}W^*
+(\gamma-z)^{-1}(1-\Pi_W).
\]
After eliminating its still-gapped high block, the first diagonal of this inverse is the inverse of the actual retained reference pencil \(\mathcal P_A\). Explicitly,

$$
\boxed{
\mathcal P_A(z)^{-1}
=sN(K_A-z)^{-1}Ns^*
+(\gamma-z)^{-1}(1-sN^2s^*).
}
\tag{17}
$$

For each admitted \(\sigma>1/2\), the established strict reference bound therefore gives norm-continuous selected maps
\[
\mathcal P_A(z)^{-1}:P\mathscr H_\sigma\longrightarrow P\mathscr H_{-\sigma}.
\]
This is a weighted Hilbert statement for the energy-normalized coordinate. An arbitrary auxiliary Hilbert source is not asserted to gain the unfiltered row differential graph. For a positive physical form source or a compact physical border, the full forcing is \(W\Phi\); it is coherent, and the exact solution is \(W(K_A-z)^{-1}\Phi\). Its first coordinate has the full actual retained graph by the original extraction estimates. This supplies the physical source domain needed for the claimed regular reference realization.

For completeness keep the source metric of the high elimination:
\[
M_W=1+(d_W^{\mathrm s})^*R_Wd_W^{\mathrm s},\qquad
j_W=a_W^{\mathrm s}-B_WR_Wd_W^{\mathrm s}.
\]
The exact Schur and return identities are

$$
\boxed{
\begin{aligned}
\mathcal P_A&=\mathcal P+j_WM_W^{-1}j_W^\sharp,\\
1-A^*(K_A-z)^{-1}A
&=M_W^{-1}
-M_W^{-1}j_W^\sharp\mathcal P_A^{-1}j_WM_W^{-1}.
\end{aligned}
}
\tag{18}
$$

The same physical return still has its original global-fast representation with the unchanged \(M_d\) from [global incidence residual](su4-global-incidence-residual.md). Formula (18) is another exact elimination order for that full operator; it does not identify the two individual metrics or replace either by a diagonal. Their whole return expressions agree on their original nonreal domains and on any admitted selected source domain.

In particular (17) does not authorize applying a boundary inverse to an arbitrary negatively weighted \(j_WM_W^{-1}\xi\). The original source constraint and its two residual legs remain required. The unmodified physical return has not been proved Fredholm merely because the strict reference in (17) is selected.

## Complete child coefficient

This construction bypasses the need to declare independently propagated \(31\), \(22\) and fine fields equal. A retained kernel reconstructs one physical \(u\), and its original coefficients are exactly
\[
f=PUu,\qquad
v=(1-P_+)J_{\mathrm{in}}^*\tau J_{31}^*f_{31},
\]
with the original padding, frame maps and kinetic incidence. The source normalization uses the physical isometry (8), so the infinite-dimensional unpenalized sector is not forced into the positive-source Gram. Its complete common fine product has the actual regular selected bound in [unpenalized fine product](su4-unpenalized-fine-product.md), whenever the comparison supplies its stated positive source.

The relation between the new first coordinate and the original extraction is also exact. For the physical field represented by \(W u\),

$$
\boxed{
sNu-PUu
=PU\psi(H)(N-1)u
-PU r_z(Q_4)(H-z)u.
}
\tag{19}
$$

The first term has two powers. The second is the literal gapped response of the physical residual; it vanishes for a homogeneous kernel and remains for a bordered family. Equation (3) proves (19) in the admitted weighted distribution class, so square integrability of the limiting kernel has not been assumed.

The original overlap relation, its induced connection, differentiated Gram and full source constraint are those of the global-incidence note applied to this one reconstructed physical field. Ground, continuous and off-band child components remain visible. Fixed scalar-weight boundedness of the frame does not relabel a model momentum cap or commute a point projection through an original cutoff.

## Remaining selected comparison

The completed construction is an actual full-coverage weighted frame, a closed high-eliminated retained pencil, and a selected realization of its strict physical reference with the unchanged complete source. The exact Schur pullback (11) supplies a three-power fast correction and an explicitly retained two-power normalization correction. No independent product response is used to establish those statements.

To obtain the unmodified selected threshold inverse one must still control the original source return in (18), or compare \(\mathcal P\) with an actual connection-preserving selected model. A product replacement \(\mathcal S_{\mathrm{mod}}\) in (11) leaves precisely
\[
Ns^\sharp(\mathcal S_{\mathrm{mod}}-\mathcal S)sN.
\]
The physical kinetic connection and source cross terms inside this difference are not removed by the frame normalization. They require the actual complete-child comparison and selected source placement. The new full retained charge lift and the regular unpenalized product can be used in that comparison, but no global glue or Fredholm conclusion is assumed here.
