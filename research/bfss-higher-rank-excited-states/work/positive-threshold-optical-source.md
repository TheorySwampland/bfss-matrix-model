# Positive threshold optical source

Date: 2026-10-16. Batch: 052. Status: the complete bordered return has an exact optical identity with one actual physical source. Its homogeneous opening component is square integrable, and the regular source has more than three spatial weights. The actual radiation-free source division then identifies the common incoming and outgoing kernel with the physical threshold eigenspace. These deductions await independent review.

The unit [entry](../ENTRY.md) was reread in full. Use the fixed actual reference and normalization from [mixed positive threshold reference](mixed-positive-threshold-reference.md), the completed [opening elimination](smooth-opening-return-elimination.md), and the [bordered return](positive-threshold-bordered-return.md). No reference parameter or inner radius changes below.

## Complete source

Fix $H=H_3$, a positive child point energy $\tau$, and the actual reference
$$
H_{\rm r}=H+\gamma II^*+\Psi\Psi^*,
\qquad G^\pm=G_{\rm r}^\pm(\tau).
\tag{1}
$$
The columns of $\Psi$ are the finite rank reference correction with its positive coefficient square root included. They have every prescribed fixed spatial moment. Put
$$
D=T+\gamma,\qquad T=-\tfrac12\Delta_y,\qquad
I^*I=G_0,
$$
$$
P=J_d(\tau)D^{-1/2},\qquad
F=E(\tau)D^{-1/2},\qquad
C_0=D^{1/2}(1-G_0)D^{-1/2}.
\tag{2}
$$
All frame, internal, fast and inner collar terms are retained in $J_d$ and $E$. Their exact identity is
$$
(H_{\rm r}-\tau)P=I D^{1/2}+F.
\tag{3}
$$
At this real energy the fast inverse is in its gap. Consequently $P$ and $F$ are the same on both physical boundary branches; only $G^\pm$ changes.

Write a complete return coordinate as $x=(f,c)$, with the opening field $f$ and finite coordinate $c$. Define the actual regular source
$$
\boxed{\ \mathfrak F x=\Psi c-\sqrt\gamma\,Ff.\ }
\tag{4}
$$
The reconstructed physical field is
$$
\boxed{\ \mathcal U^\pm x
=\sqrt\gamma\,P f+G^\pm\mathfrak F x.\ }
\tag{5}
$$
These signs include the finite rank cross terms. Equation (5) follows from
$$
G_{\rm r}(z)I D(z)^{1/2}
=P(z)-G_{\rm r}(z)F(z),
\tag{6}
$$
initially for nonreal $z$ and then in the established weighted physical form spaces.

## Local reflection

Let $\mathcal L^\pm$ be the full return matrix conjugated on both sides by $\operatorname{diag}(D^{1/2},1)$. Its exact factorization is
$$
\boxed{\ \mathcal L^\pm
=\mathcal A_{\rm loc}-\mathfrak F^*G^\pm\mathfrak F,\ }
\tag{7}
$$
where
$$
\mathcal A_{\rm loc}
=
\begin{pmatrix}
T+\gamma(C_0+P^*F)&-\sqrt\gamma\,P^*\Psi\\
-\sqrt\gamma\,\Psi^*P&1
\end{pmatrix}.
\tag{8}
$$
The opening diagonal of the second term in (7) is $\gamma F^*G^\pm F$; its off-diagonal terms have the opposite signs. Expanding (7) therefore reproduces all four blocks of the actual bordered return.

The complete local operator in (8) is self-adjoint on $H^2_y\oplus\mathbb C^m$. To see the only nontrivial reflection, the exact Gram and source identities give
$$
D(1-G_0)+J_d^*E
=(1-G_0)D+E^*J_d.
\tag{9}
$$
After massive conjugation this becomes
$$
C_0+P^*F=C_0^*+F^*P.
\tag{10}
$$
Thus the inner collar commutator is part of the self-adjoint local term. Dropping $1-G_0$ would invalidate this argument. The order-zero estimates of the opening-elimination note make the remaining part of (8) bounded on unweighted $L^2\oplus\mathbb C^m$.

## Kernel source weight

For a concrete common choice, take
$$
s=\frac98,\qquad t=\frac34.
\tag{11}
$$
The return is Fredholm on $L^2_{-s}\oplus\mathbb C^m$. The exact smooth high kinetic elimination and the reflected three-power source estimate prove, for a homogeneous threshold coordinate,
$$
f_{\rm hi}\in H^2_{11/8},\qquad
f_{\rm lo}\in L^2_q\quad\text{for every fixed }0<q<\frac14.
\tag{12}
$$
Here $f_{\rm lo}=\chi_\Lambda(T)f$ and $f_{\rm hi}=(1-\chi_\Lambda(T))f$ are an exact smooth decomposition. No projection identity is used.

The unfiltered source has gain $5/2$, whereas its product with any fixed smooth compact kinetic factor has gain three:
$$
F:L^2_a\longrightarrow\mathcal Y_{a+5/2},
\qquad
F\chi_\Lambda(T):L^2_a\longrightarrow\mathcal Y_{a+3}.
\tag{13}
$$
Insert a broader kinetic factor equal to one on the support of $\chi_\Lambda$ to apply the second estimate to $f_{\rm lo}$. Equations (12)--(13) give
$$
F f_{\rm hi}\in\mathcal Y_{31/8},\qquad
F f_{\rm lo}\in\mathcal Y_{3+q}.
$$
As the finite columns have the required moments,
$$
\boxed{\ \mathfrak F x\in\mathcal Y_{3+q},
\qquad 0<q<\frac14.\ }
\tag{14}
$$
This is a physical form-dual source statement. It does not replace the source by an $L^2$ vector or remove its differentiated terms.

The threshold equation also has $Tf\in L^2_s$. Together with $f\in L^2$ from (12), global ellipticity gives $f\in H^2_y$. Hence every term in the scalar pairing of (7) with $x$ is legitimate.

## Exact optical zero

Suppose $\mathcal L^+x=0$. Self-adjointness of (8) and (7) give
$$
\boxed{\ \operatorname{Im}
\langle\mathfrak F x,G^+\mathfrak F x\rangle=0.\ }
\tag{15}
$$
No regular $L^2$ assumption enters this identity. The physical reference boundary is a bounded map $\mathcal Y_t\to\mathcal D_{-t}$, and (14) supplies its source domain.

The jump
$$
B=\frac{G^+-G^-}{2i}
\tag{16}
$$
is a positive form on $\mathcal Y_t$. This follows by taking the weighted boundary limit of the positive imaginary part of the upper half-plane resolvent. Cauchy--Schwarz for this positive form shows that
$$
\langle\mathfrak F x,B\mathfrak F x\rangle=0
\quad\Longrightarrow\quad
B\mathfrak F x=0
\quad\text{in }\mathcal D_{-t}.
\tag{17}
$$
It follows that
$$
\boxed{
\ker\mathcal L^+=\ker\mathcal L^-,
\qquad
G^+\mathfrak F x=G^-\mathfrak F x,
\qquad
\mathcal U^+x=\mathcal U^-x
}
\tag{18}
$$
on that common kernel. The reverse inclusion is proved with the lower branch. Equality of the boundary responses alone is not an unweighted norm estimate.

## Physical domain

For general weighted return coordinates, reconstruction lies in the actual weighted physical charge graph. Its distributional identity is
$$
(H-\tau)\mathcal U^\pm x
=\mathcal I\,\mathcal A^{-1}\mathcal L^\pm x,
\qquad
\mathcal I=(\sqrt\gamma I,\Psi),\quad
\mathcal A=\operatorname{diag}(D^{1/2},1).
\tag{19}
$$
All maps in (19) retain their original cutoffs and physical symmetry. For a kernel coordinate the right side vanishes. Moreover
$$
\mathcal I^*\mathcal U^\pm x=\mathcal A x,
\tag{20}
$$
so the reconstruction is injective on the kernel.

The direct part $\sqrt\gamma Pf$ in (5) is in the unweighted physical charge domain because $f\in L^2$. The [radiation-free source division](radiation-free-source-division.md) applies directly to (14)--(15): a physical form source with at least two spatial weights and zero imaginary reference pairing has its boundary response in $D(Q)$. Consequently $G^\pm\mathfrak F x\in D(Q)$, and the complete field (5) is square integrable. This invokes a source-specific division theorem, not differentiability of the operator-valued reference inverse.

With that regular response in $L^2$, (19) implies the full field is in $D(H)$. Indeed, compact physical cutoffs applied to the homogeneous equation give
$$
\|Q(\xi_R u)\|^2
=\tau\|\xi_Ru\|^2
+\tfrac12\|\,|d\xi_R|u\|^2,
\tag{21}
$$
with the conventional kinetic normalization. Local charge regularity justifies the identity, and $u\in L^2$ makes its right side uniformly bounded. Thus $u\in D(Q)$ by closure. The homogeneous form equation then gives $u\in D(H)$ and $Hu=\tau u$.

Conversely, every actual threshold eigenvector has the established physical moments below $5/2$. Its extraction defines $x=\mathcal A^{-1}\mathcal I^*u$ in the return space. The reference has no eigenvalue at $\tau$, so its spectral resolvent limit on $(H_{\rm r}-\tau)u=\mathcal I\mathcal I^*u$ reconstructs $u$; the exact return equation follows. Consequently (5) is a bijection from the common finite-dimensional return kernel onto the actual threshold eigenspace. This kernel identification uses the source-division theorem in addition to compact Fredholm theory; the [positive threshold continuous resolvent](su3-positive-threshold-continuous-resolvent.md) supplies the further projected-response argument needed for a bounded pole-subtracted inverse.

