# Occupation density and coherent current

Status: an exact obstruction to bounding the spectral-center current in arbitrary states by fast occupation density alone. Three macroscopic blocks admit physical, parity-preserving coherent states with only \(3/2\) expected fast fermion excitations and an \(O(N^2)\) current. The vacuum-to-three-excitation matrix element survives in the complete current, including its horizontal and moving-frame terms. The same finite-dimensional states can have vanishing conditional relative-entropy density against a fast thermal reset.

The appendix also gives a two-block vacuum-to-pair obstruction to occupation-density control. This is not a counterexample to a bound in the actual interacting Gibbs state. It shows that an occupation or reset-entropy estimate must be supplemented by control of the relevant coherent correlation or by a Gibbs-specific identity.

The [entry](../ENTRY.md) was read in full. The calculation uses the Hermitian Gauss reduction in [spectral angular cancellation](spectral-angular-cancellation.md), and retains its full angular current rather than its adjoint-Casimir projection. The AI forum is closed and no partner unit was used.

## Fast number

Freeze ordered central blocks

\[
X_1=\operatorname{diag}(c_1I_{n_1},\ldots,c_KI_{n_K}),
\qquad c_1<\cdots<c_K,
\qquad \sum_p n_p=N.
\tag{1}
\]

Let \(v=\sum_p v_pP_p\) be traceless and block central. The eventual example uses the arithmetic center field of the preceding note, so \(v_p=c_p\) at (1). Write \(P_j\) for the spectral projection onto exactly \(j\) fast quasiparticles and

\[
\mathsf n_f=\sum_{\text{cross }a<b}\sum_{\alpha=1}^{16}
d_{ab,\alpha}^{\dagger}d_{ab,\alpha}.
\tag{2}
\]

Here \(P_0\) is the balanced instantaneous fast fermion vacuum. The slow fermion module remains arbitrary. Choose a spin basis in which the polarization has eight signs \(s_\alpha=+1\) and eight signs \(s_\alpha=-1\). For each real root pair write \(x_{ab,\alpha}=\psi_{ab,+,\alpha}\), \(y_{ab,\alpha}=\psi_{ab,-,\alpha}\), with

\[
d_{ab,\alpha}=\frac{x_{ab,\alpha}+is_\alpha y_{ab,\alpha}}{\sqrt2}.
\]

Thus

\[
x_{ab,\alpha}P_0=\frac{d_{ab,\alpha}^{\dagger}}{\sqrt2}P_0,
\qquad
y_{ab,\alpha}P_0=\frac{is_\alpha d_{ab,\alpha}^{\dagger}}{\sqrt2}P_0.
\tag{3}
\]

For the ascending eigenvalue convention in (1) and the original Yukawa sign, \(s_\alpha\) is minus the corresponding eigenvalue of \(\Gamma^1\). Indeed, a root contributes \(i\Delta_{ab}\Gamma^1_{\alpha\alpha}x_{ab,\alpha}y_{ab,\alpha}\), while \(ixy=s_\alpha(d^\dagger d-1/2)\); its excitation energy is then \(|\Delta_{ab}|\). A simultaneous reversal of orientation and polarization changes conventions but not the result below. Put

\[
\zeta_\beta=v\cdot\psi_\beta^{\rm slow},
\qquad \zeta_\beta^2=\frac{\|v\|_{\rm HS}^2}{2}.
\tag{4}
\]

Let \(G_c^{ff}\) be the part of the fermionic gauge generator containing two fast fermions. The three-fast/one-slow part of the Hermitian off-block angular term is

\[
T_{ff}=\sum_{\rm cross\ a<b}
\frac{\{S_{ab,+;v},G_{ab,-}^{ff}\}
-\{S_{ab,-;v},G_{ab,+}^{ff}\}}
{16\Delta_{ab}},
\qquad \Delta_{ab}=c_{p(a)}-c_{p(b)}.
\tag{5}
\]

Every monomial in (5) contains three distinct fast root planes and one slow fermion. In particular, it has odd fast parity and even total fermion parity. There are no contractions that reduce its action on \(P_0\) to one fast excitation.

## Triangle amplitude

Fix \(a\in p,b\in q,c\in r\), with \(p<q<r\). The fast-fast gauge terms for the two adjacent roots \(ab,bc\) are number conserving in the polarization (3) and annihilate the vacuum. Their factors in \(S_{ab;v}\) or \(S_{bc;v}\) lie in a third root plane, so reordering does not change this conclusion. Only the outer root \(ac\) contributes to \(P_3T_{ff}P_0\).

The contribution of this triangle to its two real gauge generators is

\[
\begin{aligned}
G_{ac,-}^{ff}
&=-\frac{i}{\sqrt2}\sum_\gamma
(x_{ab,\gamma}x_{bc,\gamma}
-y_{ab,\gamma}y_{bc,\gamma}),\\
G_{ac,+}^{ff}
&=\frac{i}{\sqrt2}\sum_\gamma
(x_{ab,\gamma}y_{bc,\gamma}
+y_{ab,\gamma}x_{bc,\gamma}).
\end{aligned}
\tag{6}
\]

These follow directly from \(G^{\rm F}(t)=-\sum_\gamma\operatorname{Tr}(t\psi_\gamma^2)\), with the color normalization of the unit. Also \(S_{ac,+;v}=-i\sum_\beta x_{ac,\beta}\zeta_\beta\), and similarly for the minus component. The factors in each product in (5) commute because their four Majoranas are in distinct fast/slow directions. Substituting (3) and (6) therefore gives

\[
\boxed{
P_3T_{ff}P_0
=-\sum_{p<q<r}\sum_{\substack{a\in p,b\in q,c\in r}}
\frac1{16\Delta_{ac}}
\sum_{\beta,\gamma}(1-s_\beta s_\gamma)
d_{ab,\gamma}^{\dagger}
d_{bc,\gamma}^{\dagger}
d_{ac,\beta}^{\dagger}\zeta_\beta P_0.
}
\tag{7}
\]

Equal polarization signs give zero. Each opposite-sign pair gives coefficient \(-\zeta_\beta/(8\Delta_{ac})\). There is no cancellation between the three choices of outer observable: the other two have zero vacuum-to-three-particle matrix element.

Distinct color triangles and ordered spin pairs in (7) give orthogonal fast occupation vectors. The occupied outer root determines \(\beta\), while the two occupied short roots determine \(\gamma\), so no two displayed channels describe the same vector. There are \(8\cdot8+8\cdot8=128\) opposite-sign spin pairs. Equation (4) gives the exact identity

\[
\boxed{
(P_3T_{ff}P_0)^\dagger(P_3T_{ff}P_0)
=\|v\|_{\rm HS}^2
\sum_{p<q<r}\frac{n_pn_qn_r}{(c_r-c_p)^2}\,P_0.
}
\tag{8}
\]

It is scalar on the entire slow fermion module. With noncentral separated eigenvalues, the same proof replaces the scalar sum by

\[
\sum_{p<q<r}\sum_{\substack{a\in p,b\in q,c\in r}}
\frac1{(\lambda_c-\lambda_a)^2}.
\tag{9}
\]

Thus the matrix element is continuous on an open spectral chart; it is not confined to a measure-zero repeated-eigenvalue configuration.

## Complete current

The matrix element (7) is also the vacuum-to-three-excitation matrix element of the complete spinor-averaged current \(\overline J_v\), on physical vectors in this chart:

\[
\boxed{P_3\overline J_vP_0=P_3T_{ff}P_0.}
\tag{10}
\]

Here the projections act on sections of the moving fast/slow fermion decomposition. The reasons for (10) include the derivative terms:

* The contact is scalar. The fast-slow part of \(G^{\rm F}\) in the Gauss formula contributes at most two fast fermions, and its orbital \(G^{\rm tr}\) part contributes at most one. The latter differentiates only \(X_{i>1}\), whereas \(P_0\) depends only on \(X_1\).
* In the horizontal operator \(T_{\mathfrak h}=-\sum_a\{(P_{\mathfrak h}L)_a,p_1^a\}/16\), the coefficient has two slow fermions. A horizontal \(X_1\) variation is block diagonal and keeps all block projectors fixed. It therefore keeps the balanced fast vacuum fixed: its polarization depends on the signs of cross gaps, not their magnitudes or the eigenvectors chosen inside a block. The divergence correction is \(2S_{B,v}\), also a two-slow-fermion operator. Neither the derivative part nor the frame part produces three fast excitations.
* The transverse kinetic term has the slow factor \(v\cdot\psi\) and one other fermion. Its \(p_i\), \(i>1\), does not differentiate \(P_0\). The complete potential current has the same fermion count and no momentum. Each consequently creates at most one fast excitation from \(P_0\).

This uses the Hermitian moving-projector decomposition and Gauss identity already established in the preceding note. Omitting the frame term and using a bare radial derivative would not justify (10).

## Coherent state

Take three equal blocks, \(n_1=n_2=n_3=n\), \(N=3n\), and choose

\[
(c_1,c_2,c_3)=(-R,0,R),\qquad v_p=c_p,\qquad R>0.
\tag{11}
\]

Their minimum gap is \(R\), all cross weights \(\omega_{pq}\) equal one, and

\[
\frac{\|v\|_{\rm HS}}{\sqrt N R}=\sqrt{\frac23}.
\tag{12}
\]

These normalized geometric data are independent of rank. From (8),

\[
A:=\|P_3T_{ff}P_0u\|
=\frac{n^2}{\sqrt2}
=\frac{N^2}{9\sqrt2}
\tag{13}
\]

for every normalized \(u=|0\rangle_f\otimes\chi\). Define

\[
w=A^{-1}P_3T_{ff}P_0u,\qquad
\Psi_\pm=\frac{u\pm w}{\sqrt2}.
\tag{14}
\]

Both states satisfy

\[
\langle\mathsf n_f\rangle_{\Psi_\pm}=\frac32,
\qquad
\langle T_{ff}\rangle_{\Psi_\pm}=\pm A.
\tag{15}
\]

The second equality uses odd fast parity, which removes both diagonal matrix elements. For either the complete cross-angular combination \(\mathcal E_{\mathfrak m}\) or the complete current, diagonal terms need not vanish. Equation (10) instead gives the phase comparison

\[
\langle\overline J_v\rangle_{\Psi_+}
-\langle\overline J_v\rangle_{\Psi_-}=2A.
\tag{16}
\]

At least one of the two absolute expectations is therefore at least \(A\). For the differential current, (16) is interpreted on the physical sections constructed below: \(A\) is then replaced by the positive wavepacket average \(A_{\rm wp}\), which can be made arbitrarily close to (13). The frozen fermionic Gauss-reduced expression has the displayed finite-dimensional matrix element exactly. This avoids assuming a sign or size for any remaining diagonal current.

In particular, no estimate of the form

\[
\frac{|\langle\overline J_v\rangle|}{N^2}
\le C_{\rm geom}
\left[
\sqrt{\frac{\langle\mathsf n_f\rangle}{N^2}}
+\frac{\langle\mathsf n_f\rangle}{N^2}
\right]
\tag{17}
\]

can hold for all states with a rank-independent \(C_{\rm geom}\) determined by the bounded geometric data (12), the gap ratios, and the cross weights. The frozen left side for one phase is at least \(1/(9\sqrt2)\), and physical wavepackets can approach this lower bound; the right side tends to zero. The same conclusion holds with \(T_{ff}\) or \(\mathcal E_{\mathfrak m}\) on the left.

## Physical realization

The example respects both residual gauge invariance and total fermion parity. Let \(H=S(U(n_1)\times U(n_2)\times U(n_3))\) be the block stabilizer. The balanced fast vacuum is \(H\)-invariant: the determinant characters of its eight occupied and eight unoccupied polarization sectors cancel. Choose a slow \(H\)-invariant vector \(\chi\) of definite parity, for example the vacuum obtained by pairing the sixteen slow Majoranas into eight complex adjoint species.

The observable \(T_{ff}\) and the number projections are \(H\)-equivariant. More concretely, each spin channel in (7) is the complete contraction of a closed block triangle, and \(\zeta_\beta\) is a block-center Majorana, hence \(H\)-neutral. Consequently \(u,w,\Psi_\pm\) are stabilizer singlets. Three created fast fermions and the one slow Majorana change fast and slow parity together, so \(u\) and \(w\) have the same total parity.

These fibers extend to physical wavefunctions. On a small block-diagonal spectral slice around (11), \(P_0\) is fixed in the block frame; take a smooth \(H\)-invariant bump and extend it equivariantly along the compact gauge orbit. Applying \(P_3T_{ff}P_0\) gives a smooth equivariant three-excitation section. Choose the other eight bosonic coordinates in a real gauge-invariant bump, so their orbital gauge charge annihilates that factor. The resulting compactly supported sections are physical. By (9), their support can be chosen so that the normalized matrix element in (13) differs by an arbitrarily small prescribed factor, while all cross gaps remain at least \(R/2\) and the geometry remains uniformly bounded. The phase comparison (16) survives integration. Thus imposing Gauss' law does not repair (17).

## Conditional reset entropy

The finite-dimensional states (14) also show why relative-entropy density alone is insufficient for this current. Let the ground-energy-subtracted fast reference Hamiltonian and thermal state be

\[
H_f=\sum_{\rm cross\ a<b,\alpha}
|\Delta_{ab}|d_{ab,\alpha}^{\dagger}d_{ab,\alpha},
\qquad
\gamma_{f,\beta}=Z_f^{-1}e^{-\beta H_f}.
\tag{18}
\]

For (11), every three-particle channel in (7) has energy \(R+R+2R=4R\), so \(\langle H_f\rangle_{\Psi_\pm}=2R\). Put \(\rho_\pm=|\Psi_\pm\rangle\langle\Psi_\pm|\), and let \(\sigma_s\) be their common slow marginal. The slow vectors in (14) lie in the span of \(\chi,\zeta_1\chi,\ldots,\zeta_{16}\chi\), so

\[
S(\sigma_s)\le\log17.
\]

The reference uses this same slow marginal. Since \(\rho_\pm\) is pure, the exact relative entropy is

\[
D(\rho_\pm\|\gamma_{f,\beta}\otimes\sigma_s)
=\log Z_f+2\beta R+S(\sigma_s).
\tag{19}
\]

There are \(16n^2\) complex fast modes for each block pair. Hence

\[
\begin{aligned}
\log Z_f
&=16n^2\left[2\log(1+e^{-\beta R})
+\log(1+e^{-2\beta R})\right]\\
&\le\frac{16}{3}N^2e^{-\beta R},
\end{aligned}
\]

and therefore

\[
\boxed{
\frac1{N^2}D(\rho_\pm\|\gamma_{f,\beta}\otimes\sigma_s)
\le\frac{16}{3}e^{-\beta R}
+\frac{2\beta R+\log17}{N^2}.
}
\tag{20}
\]

The obstruction also holds with rank taken first. At every fixed \(\beta,R>0\), the exact partition expression and the bounded slow entropy give

\[
\lim_{\substack{N\to\infty\\3\mid N}}
\frac{D(\rho_\pm\|\gamma_{f,\beta}\otimes\sigma_s)}{N^2}
=\frac{32}{9}\log(1+e^{-\beta R})
+\frac{16}{9}\log(1+e^{-2\beta R}).
\tag{21}
\]

Sending \(R\to\infty\) afterwards makes (21) vanish, while the normalized current matrix element (13) is independent of \(R\). One can also take \(\beta R=\log N\) for a simultaneous example. Projection of the fast reference onto its \(H\)-singlet subspace can only decrease the displayed relative entropy, since the constructed fast support is already in that subspace.

Equation (20) is a conditional fermion statement; it is not a relative-entropy estimate against the full BFSS Gibbs density. The vectors are coherent nonthermal states. The obstruction identifies a specific mixed fast/center correlation, with an \(N^2\) vacuum-to-three-particle matrix element, that any successful actual-state transfer argument must control. No conclusion about the planar low-temperature coefficient follows from this example.

## Two-block pair appendix

The occupation-density obstruction is already present with two blocks. Thus replacing a multiblock cover by binary clustering does not remove it. The relevant coherence now connects zero and two fast excitations.

Let the block ranks be \(a,b\), with \(a+b=N\), put \(m=ab\), and take a constant cross gap \(g>0\). An orthonormal center generator and a block-central probe of jump \(q\) are

\[
H_0=\operatorname{diag}
\left(\sqrt{\frac b{aN}}I_a,-\sqrt{\frac a{bN}}I_b\right),
\qquad
v=q\sqrt{\frac mN}\,H_0,
\qquad
\|v\|_{\rm HS}^2=\frac{q^2m}{N}.
\tag{A1}
\]

Write \(\mathcal E_{\mathfrak m}^{F}\) for the cross contact plus the fermionic part of the complete Hermitian cross-angular term. The orbital-charge part is excluded from this notation only; it is restored when comparing to the complete current below. Let
\[
V_2=P_2\mathcal E_{\mathfrak m}^{F}P_0.
\]

Choose a \(\Gamma^1\) eigenbasis with eight unoccupied fast polarization labels \(\mu\) and eight occupied labels \(\nu\). For each slow color generator \(u\), let
\[
T_u Z=u_AZ-Zu_B
\]
act on the \(m\)-dimensional complex root space
\(\operatorname{Hom}(\mathbb C^b,\mathbb C^a)\).
With \(c_{\alpha k}\) the corresponding complex root fermions, define the particle-hole creator
\[
Q_{\mu\nu}^{\dagger}(T_u)
=\sum_{k,l}(T_u)_{kl}c_{\mu k}^{\dagger}c_{\nu l}.
\]
The \(c_{\nu l}\) create holes in the filled polarization. Directly normal ordering the Hermitian Gauss expression gives, up to a common orientation sign,

\[
\boxed{
V_2
=-\frac1{8g}\sum_{\mu,\nu,u}
Q_{\mu\nu}^{\dagger}(T_u)
\bigl(\zeta_\mu\psi_{\nu u}-\zeta_\nu\psi_{\mu u}\bigr)P_0,
\qquad
\zeta_\alpha=\|v\|_{\rm HS}\psi_{\alpha0}.
}
\tag{A2}
\]

This retains the two-fast/two-slow correlation; it is not obtained by replacing a four-point function with a two-point function.

Take a slow Fock vacuum \(\xi\) formed by pairing the Majoranas within each eight-dimensional polarization space. The pairing is the same in every slow color, so \(\xi\) is residual-block-gauge invariant. The \(64\) fast spin channels in (A2) are orthogonal. For an internal slow generator, the squared norm of the slow factor in parentheses is \(\|v\|^2/2\); for \(u=0\) it is \(\|v\|^2\). Cross terms between different slow colors vanish in this chosen state. The representation traces are

\[
\sum_{u\ {\rm internal}}\operatorname{tr}T_u^2
=b(a^2-1)+a(b^2-1)=N(m-1),
\qquad
\operatorname{tr}T_0^2=N.
\]

The CAR therefore give the exact norm on
\(A=\Omega_f\otimes\xi\):

\[
\boxed{
r^2:=\|V_2A\|^2
=\frac{\|v\|_{\rm HS}^2N(m+1)}{2g^2}.
}
\tag{A3}
\]

The scalar contact cancels the vacuum compression, and the two-block fermionic expression has no other outgoing fast-number sector, so
\(\mathcal E_{\mathfrak m}^{F}A=V_2A\).
Put \(B=V_2A/r\) and \(\Psi_\pm=(A\pm B)/\sqrt2\).
Then \(\langle\mathsf n_f\rangle_{\Psi_\pm}=1\), while their expectations of \(\mathcal E_{\mathfrak m}^{F}\) differ by \(2r\).

The same off-diagonal amplitude survives in the complete current for the arithmetic center field:

\[
\boxed{
P_2\overline J_vP_0=V_2.
}
\tag{A4}
\]

Indeed, the horizontal current and its frame correction contain only slow fermions and do not differentiate the balanced vacuum along horizontal block variations. The transverse kinetic and potential currents create at most one fast fermion, as in the proof of (10). The orbital-charge part of the cross-angular term also contains only one fast fermion. None contributes to the vacuum-to-two-excitation matrix element. Thus diagonal contributions from those operators do not affect the phase comparison, and at least one complete-current expectation has absolute value at least \(r\).

For balanced blocks and probe jump \(q=g\), (A1)–(A3) give

\[
\boxed{
\frac r{N^2}
=\frac{\sqrt{m(m+1)/2}}{N^2}
\longrightarrow\frac1{4\sqrt2},
\qquad
\frac{\langle\mathsf n_f\rangle_{\Psi_\pm}}{N^2}
=\frac1{N^2}\longrightarrow0.
}
\tag{A5}
\]

The geometric ratio \(\|v\|/(\sqrt N g)=\sqrt m/N\) is bounded by \(1/2\), and all cross divided differences equal one.

Both vectors are physical stabilizer singlets. In (A2), the root representation matrix and the internal slow fermion are contracted over the same adjoint color index; the center factor is neutral. The pair creator and the slow quadratic factor are both even, so total parity is preserved. As for the three-block construction, smooth invariant slice wavepackets extend these fibers to physical singlet sections, and their complete-current phase difference can approach \(2r\) while retaining uniformly separated gaps.

This appendix strengthens the statewise occupation obstruction without asserting that the actual Gibbs state selects either coherent phase. In the internal-generator channels the fast and slow factors carry compensating residual representations; no independent projection of the fast factor onto its singlet subspace is assumed. The charge-compatible entropy example remains the three-block construction above.
