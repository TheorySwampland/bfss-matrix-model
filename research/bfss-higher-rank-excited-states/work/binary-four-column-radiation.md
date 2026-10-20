# Binary four-column radiation

Date: 2026-10-20. Batch: 065. Status: four physically independent triangle inputs, four exact static observation rows per Cartan color, a complete observation annihilating every geometric neutral vector fermion pair, and a reduction of the displayed full observation block to one unevaluated scalar. The new static block has rank four across the two colors; that rank has not been proved for the full canonical coefficient. The geometry-independent observation has an explicit two-dimensional kernel on these four inputs. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full. No forum, partner unit, or unchanged certificate was used. The original source and source-exhaustive cap are unchanged.

The new coefficient calculations, scripts, and successful run records are collected in [the four-source static block](late-triangle-four-source-static-block.md). This note supplies the physical basis and the geometric reduction needed to interpret those calculations. It continues [the two-column result](binary-two-column-radiation.md), whose rank-two conclusion remains valid.

## Physical input

Work at the symmetric late crossing

$$
r_{12}=r_{23}=\frac32s,\qquad
c_1=-\frac s2e,\quad c_2=\sqrt2s\,u,\quad c_3=\frac s2e,
\qquad
z=\frac{f_1+if_2}{\sqrt2},
\tag{1}
$$

where \(e,u,f_1,\ldots,f_7\) are orthonormal. Keep the complete Cartan module, ordinary type \(\Lambda=(6,6,6,0)\), conjugation sign \(-1\), and original canonical reconstruction convention. Put

$$
\begin{aligned}
J&=\gamma(u)\gamma(z)|_{S_-},&
L&=\gamma(z):S_+\longrightarrow S_-,\\
U_C&=J,&U_E&=L,&
T_A&=\gamma(u)U_A,\\
R_\mu^\dagger
&=F_{12,\mu}^\dagger B_{23,z}^\dagger
-B_{12,z}^\dagger F_{23,\mu}^\dagger.
\end{aligned}
\tag{2}
$$

The changed Cartan factor \(c_{A,\nu}\) means \(C_+\) for \(A=C\), and \(E_-\) for \(A=E\); the other three Cartan factors remain at their original highest vectors. The four normalized ordered columns are

$$
\begin{aligned}
S_{RA}
&=-\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
R_\mu^\dagger B_{31,z}^\dagger\Omega\otimes c_{A,\nu},\\
S_{AL}
&=\frac1{\sqrt8}\sum_{\lambda,\nu}(T_A)_{\lambda\nu}
B_{12,z}^\dagger B_{23,z}^\dagger F_{31,\lambda}^\dagger
\Omega\otimes c_{A,\nu}.
\end{aligned}
\tag{3}
$$

Thus \(S_{RC},S_{RE},S_{CL},S_{EL}\) are all included. The short-fermion factor in the first line has squared norm two, whereas the fast factors in the second line have norm one. The matrix norms \(\|J\|_{\mathrm F}^2=\|L\|_{\mathrm F}^2=8\) prove that every column in (3) has norm one.

The relative plus sign in the second line is fixed, not chosen independently after the computation. In the common Clifford-family convention, the long generator is \(\gamma(u)q_{31}\). Its internal coupling to \(E_-\) gives \(\dot x_E=x_L/\sqrt a\), \(\dot x_L=-x_E/\sqrt a\), as in the accepted four-family transport. Acting on a highest boson, the short family gives \(i\gamma(z)\), while the long family gives

$$
i\gamma(z)\gamma(u)=-i\gamma(u)\gamma(z).
$$

Hence common-family replacement \(R\mapsto L\) acts on the physical fast spinor by \(-\gamma(u)\). It converts the minus in the first line of (3) to the plus in the second.

To verify physical independence, use the full sixteen-generator Cartan colors

$$
E=\eta_{12}+\eta_{23},
\qquad
C=\frac{\eta_{12}-\eta_{23}}{\sqrt3},
\tag{4}
$$

and their fermion parities \(\epsilon_E,\epsilon_C\). Spatial rotations and physical conjugation preserve each parity. The residual transposition satisfies \(W_{13}E=-E\), \(W_{13}C=C\), so it also preserves both. Define the two color projectors

$$
P_C=\frac{1-\epsilon_C}{2}\frac{1+\epsilon_E}{2},
\qquad
P_E=\frac{1+\epsilon_C}{2}\frac{1-\epsilon_E}{2}.
\tag{5}
$$

On the known full physical transported triangle source, apply

$$
P_A\mathbf1_{\{N_{F,\mathrm{short}}=1,\ N_{F,\mathrm{long}}=0\}},
\qquad
P_A\mathbf1_{\{N_{F,\mathrm{short}}=0,\ N_{F,\mathrm{long}}=1\}}.
\tag{6}
$$

These equivariant projectors isolate respectively \(RA\) and \(AL\), with their required opposite-orientation companions. Their coefficients in the positive orientation are \(-x_Rx_A\) and \(-x_Ax_L\). In addition to the nonzero \(x_C,x_E\) already used in the two-column result,

$$
x_L=-\frac{a_0}{v^2}
\left(\frac{20}{3}-4\sqrt2\right)+O(v^{-4})
\tag{7}
$$

is nonzero for sufficiently large fixed \(v\). Thus all four physical projections are nonzero. Their normalized completions are orthogonal by color parity and rootwise fast-fermion count. No claim that these projectors commute with the Hamiltonian is needed.

The two orientations in each completion have orthogonal changed Cartan half-factors and equal norm; their normalized sum has the factor \(1/\sqrt2\). The maximal-degree coefficient is Cartan scalar, so an opposite-orientation companion with changed \(C_-\) or \(E_+\) factor cannot contribute to the displayed \(C_+\) or \(E_-\) detector. Consequently companion completion preserves the ordered matrix entries.

Each column is a highest vector of \(H=\operatorname{Spin}(7)\) type \(\sigma=(6,0,0)\). Its normalized angular body map is \(d_\sigma^{-1/2}jI^*\), with \(d_\sigma=714\), exactly as in [fixed-type preparation](fixed-type-crossing-packet.md#normalized-multiplicity). The Hilbert–Schmidt trace cancels \(d_\sigma\). The common odd asymmetry profile enforces the inherited disconnected condition; it introduces no norm loss. The remaining Weyl translates use disjoint designated-pair charts and the same fixed normalization. Let

$$
J_4:\mathbb C^4\longrightarrow\mathcal M_{T,\Lambda,-}
\tag{8}
$$

be the resulting physical isometry, ordered as \((RC,CL,RE,EL)\). As before, this is a coefficient statement with the compatible odd shape profile; it does not assign a nonzero value to a physical section on the fixed symmetric stratum.

## Static row

The complete static coefficient is

$$
b_3^{\rm stat}
=P\left([H_2,S_1]
+\frac12[[D,S_1],S_1]
+\frac13[[O,S_1],S_1]\right)P,
\quad H_1=D+O,\quad[H_0,S_1]=-O.
\tag{9}
$$

The new computations retain all 32 real Cartan generators, all mixed Gauss contractions, and the nonzero retained diagonal \(D\). No bosonic compression or sampled Cartan state is used.

For each color, use the unit detectors

$$
\begin{aligned}
t_{1,A}
&=\frac1{\sqrt8}\sum_{\lambda,\nu}(T_A)_{\lambda\nu}
B_{13,u}^\dagger B_{13,z}^\dagger F_{31,\lambda}^\dagger
B_{31,z}^\dagger\Omega\otimes c_{A,\nu},\\
t_{2,C}
&=\frac14\sum_{\lambda,\nu}\gamma(u)_{\lambda\nu}
(B_{13,z}^\dagger)^2F_{31,\lambda}^\dagger
B_{31,z}^\dagger\Omega\otimes c_{C_+,\nu},\\
t_{2,E}
&=\frac14\sum_{\lambda,\nu}\delta_{\lambda\nu}
(B_{13,z}^\dagger)^2F_{31,\lambda}^\dagger
B_{31,z}^\dagger\Omega\otimes c_{E_-,\nu},\\
t_{3,A}
&=\frac1{4\sqrt8}\sum_{a,b,\lambda,\nu}
J_{ab}(T_A)_{\lambda\nu}
F_{13,a}^\dagger F_{13,b}^\dagger F_{31,\lambda}^\dagger
B_{31,z}^\dagger\Omega\otimes c_{A,\nu}.
\end{aligned}
\tag{10}
$$

For \(i=3,\ldots,7\), put

$$
J_i=\gamma(u)\gamma(f_i)|_{S_-},\quad
K_i=JJ_i,\quad
V_{C,i}=\gamma(u)K_i,\quad
V_{E,i}=-\gamma(u)K_i\gamma(u).
\tag{11}
$$

The fourth unit detector is

$$
t_{4,A}
=\frac1{8\sqrt{10}}
\sum_{i=3}^7\sum_{a,b,\lambda,\nu}
(K_i)_{ab}(V_{A,i})_{\lambda\nu}
F_{13,a}^\dagger F_{13,b}^\dagger F_{31,\lambda}^\dagger
B_{31,z}^\dagger\Omega\otimes c_{A,\nu}.
\tag{12}
$$

The five \(K_i\) terms are mutually orthogonal and have raw squared norm 128. The two three-fermion detectors are orthogonal because their \(F_{13}F_{13}\) tensors lie in the distinct \(7\) and \(21\) summands of \(\Lambda^2\mathbf8\). They are orthogonal to \(t_1,t_2\) by fast-fermion count, while \(t_1,t_2\) have orthogonal boson patterns. These are four orthonormal detector rows per color.

The \(21\)-valued highest tensor in (12) can be written invariantly as
\(\sum_{i=1}^7K_{zi}\otimes K_{zi}\), where \(K_{zi}=\frac12[J,J_i]\). Its \(i=1,2\) terms cancel, leaving (12). This exhibits the highest type \((2,0,0)\) before inserting the spectator \(B_{31,z}\) and three unchanged Cartan highest vectors. Both \(t_3,t_4\) therefore have the same required total \(\sigma=(6,0,0)\). Their physical companion and angular normalization are the ones described above.

The accepted and new exact contractions give the static observation matrix

$$
\boxed{
\begin{pmatrix}
\langle t_{1,A},b_3^{\rm stat}S_{RA}\rangle&
\langle t_{1,A},b_3^{\rm stat}S_{AL}\rangle\\
\langle t_{2,A},b_3^{\rm stat}S_{RA}\rangle&
\langle t_{2,A},b_3^{\rm stat}S_{AL}\rangle\\
\langle t_{3,A},b_3^{\rm stat}S_{RA}\rangle&
\langle t_{3,A},b_3^{\rm stat}S_{AL}\rangle\\
\langle t_{4,A},b_3^{\rm stat}S_{RA}\rangle&
\langle t_{4,A},b_3^{\rm stat}S_{AL}\rangle
\end{pmatrix}
=s^{-7/2}
\begin{pmatrix}
-4/3&-4/3\\
0&0\\
2&4/3\\
-2\sqrt5/3&0
\end{pmatrix}.
}
\tag{13}
$$

The two color blocks have no cross entries. The first and third rows alone have determinant \(8/9\) and least singular value \(\sqrt{42-10\sqrt{17}}/3\), before the factor \(s^{-7/2}\). This proves physical static rank four on (8), but it does not yet prove full canonical rank four.

There is an additional simple detector with \(B_{31,u}\) in place of the \(R\)-source spectator \(B_{31,z}\):

$$
t_{\mathrm{alt},A}
=\frac14\sum_{\lambda,\nu}(T_A)_{\lambda\nu}
(B_{13,z}^\dagger)^2 B_{31,u}^\dagger F_{31,\lambda}^\dagger
\Omega\otimes c_{A,\nu}.
\tag{14}
$$

Its \(RA\) coefficient is zero because the original \(B_{31,z}\) cannot be removed and replaced at degree five. Its \(AL\) coefficient is also zero: the pure-bosonic row \(B_{12,z}B_{23,z}\to(B_{13,z}^\dagger)^2B_{31,u}^\dagger\) is exactly the already computed \(LL\) case of [late triangle transfer](binary-late-triangle-transfer.md#static-quintic-coefficient), whose contributions \(8/3-8/3\) cancel. The long spectator does not enter that quintic. That unchanged certificate was not rerun. Thus this extra long-spectator choice supplies no missing rank.

## Vector-pair kernel

Define the neutral fermion-pair annihilator with a transverse vector by

$$
Q(v)=\sum_{a,\lambda}\gamma(v)_{a\lambda}
F_{31,\lambda}F_{13,a},
\qquad v\perp e.
\tag{15}
$$

The order of the annihilators in (15) fixes the signs below. Define the unit residual vectors

$$
v_C=\frac1{\sqrt8}\sum_{b,\nu}J_{b\nu}
F_{13,b}^\dagger B_{31,z}^\dagger\Omega\otimes c_{C_+,\nu},
\qquad
v_E=\frac1{\sqrt8}\sum_{b,\nu}L_{b\nu}
F_{13,b}^\dagger B_{31,z}^\dagger\Omega\otimes c_{E_-,\nu}.
\tag{16}
$$

Direct CAR contraction gives the exact normalized identities

$$
\begin{aligned}
Q(f_i)t_{3,A}&=z_i v_A,&
Q(f_i)t_{4,A}&=-\sqrt5\,z_i v_A,
&&i=1,\ldots,7,\\
Q(u)t_{3,A}&=0,&Q(u)t_{4,A}&=0.
\end{aligned}
\tag{17}
$$

For completeness, in a common \(S_-\) frame the Clifford relations are
\(\{J_i,J_j\}=-2\delta_{ij}\), \(J^2=0\), and

$$
JJ_iJ=-2z_iJ,
\qquad
\sum_{a=3}^7 K_aJ_iK_a=10z_iJ.
\tag{18}
$$

The CAR contraction of the all-index triple-fermion tensor contributes a factor two. Inserting the prefactors \(1/(8\sqrt2)\) and \(1/(8\sqrt{10})\), together with \(\gamma(f_i)\gamma(u)=-J_i\), gives precisely (17).

The orthonormal combinations

$$
t_{H,A}=\frac{\sqrt5\,t_{3,A}+t_{4,A}}{\sqrt6},
\qquad
t_{V,A}=\frac{t_{3,A}-\sqrt5\,t_{4,A}}{\sqrt6}
\tag{19}
$$

therefore separate the common kernel of every vector-pair annihilator from its observed complementary direction:

$$
Q(v)t_{H,A}=0\quad\text{for every }v\perp e.
\tag{20}
$$

Equation (20) is stronger than the scalar condition using \(v=u\). The intersection over all transverse vectors is intrinsic: rotation, conjugation and Weyl transformation carry the entire set of annihilators to itself. Thus physical companion completion and angular projection preserve this kernel. It is not an ordered-cover cancellation that can be lost during physical projection.

## Geometric inventory

Let \(b_3^{\rm geom}=b_{3,PT}-b_3^{\rm stat}\). The occupation distance is five. Every contributing maximal-degree nonstatic term retains a long neutral quadratic pair, as in [the principal-radiation inventory](binary-principal-radiation-tensor.md#geometric-term). The following refinement identifies the fermionic pair space rather than assuming it is scalar.

At the long root \(n=e\), the physical spin-frame connection has the form

$$
\mathcal A_j=\frac14\omega_j^{ab}\gamma_a\gamma_b.
\tag{21}
$$

Its \(\operatorname{Spin}(8)\) stabilizer part preserves the two eigenspaces of \(\gamma(e)\), and hence preserves relative fermion number. Only the \(\gamma(e)\gamma(v_j)\), \(v_j\perp e\), part is chirality off diagonal. After the particle-hole identification, its neutral pair matrix is \(\gamma(v_j)\). Equivalently, for \(P_\pm(n)=(1\pm\gamma(n))/2\), the off-diagonal derivative is fixed by \(dP_\pm=\pm\gamma(dn)/2\). A single connection pair therefore lies in the \(8_v\) vector space; a \(56_v\) three-form pair cannot arise from it.

This single-pair statement applies to all remaining degree-five terms:

* In the direct \(p_1t\mathcal A\) and \(p_{\rm spin}t\mathcal A\) terms, the required occupation change leaves the extra long pair in \(\mathcal A_{13}\).
* In a quartic geometric term such as \(\mathcal A^2\) or \(p_0t\mathcal A\) bracketed with a triangular cubic, maximal degree five permits exactly one fast contraction. One rootwise quadratic factor remains uncontracted. To realize \((-1,-1,+3)\), it must create the long neutral pair. If both quadratic factors are long, the factor not hit by the contraction remains. Further contractions would lower the external degree.
* The maximal slow-Moyal term has the form \(F_3\,\partial_\xi D_2(\xi)\). It has no fast contraction at degree five and retains the same long connection pair. Covariant derivatives of the connection remain \(\mathfrak{spin}(9)\)-valued; their chirality-off-diagonal part is still vector valued.
* Repeated fast commutators containing a geometric quadratic factor lose too many fast legs to supply another degree-five term without such an uncontracted pair. Number factors coming from derivatives of \(H_f\) preserve root charge and do not change this conclusion.

The bosonic long pair is the aligned trace pair and is killed by the displayed detector traces. The fermionic contribution to these observed rows consequently lies in

$$
\sum_{v\perp e}\operatorname{Ran}Q(v)^*.
\tag{22}
$$

This does not assert that every fermionic tensor in the full Hamiltonian is scalar or vector valued. Static Clifford contractions remain in (9); (22) concerns the surviving uncontracted geometric pair at this maximal degree.

The one-fermion rows \(t_1,t_2,t_{\mathrm{alt}}\) have the complete geometric zero already used in the principal-radiation result: a bosonic trace pair is annihilated, while a neutral fermionic pair has incompatible fast-fermion content. For the \(AL\) source and either three-fermion row, the original \(F_{31}\) is a spectator. A new neutral pair would give one \(F_{13}\) and two \(F_{31}\), whereas the target has two \(F_{13}\) and one \(F_{31}\). Thus the three-fermion \(AL\) geometric coefficient also vanishes.

For the \(RA\) source, a triangular cubic can create one \(F_{13}\) and a neutral pair can create \(F_{13}F_{31}\). That geometric contribution is allowed. Equation (20) kills it only in \(t_H\), not separately in \(t_3,t_4\).

## Full known observation

Define the dimensionless, as yet unevaluated scalar at the fixed phase point

$$
g=s^{7/2}\langle t_{3,C},b_3^{\rm geom}S_{RC}\rangle.
\tag{23}
$$

It is the same for \(E\): maximal degree five has no uncontracted Cartan generator, and \(L=-J\gamma(u)\), \(T_E=-T_C\gamma(u)\) relate the source and detector by the same unitary Cartan-index change. The vanishing against \(t_H\) gives the other geometric entry \(-\sqrt5\,g\).

The displayed full canonical observation matrix is therefore exactly

$$
\boxed{
\mathcal O_A b_{3,PT}(S_{RA},S_{AL})
=s^{-7/2}
\begin{pmatrix}
-4/3&-4/3\\
0&0\\
2+g&4/3\\
-2\sqrt5/3-\sqrt5g&0
\end{pmatrix},
}
\tag{24}
$$

where \(\mathcal O_A\) takes the four physical rows \(t_{1,A},\ldots,t_{4,A}\). Across the two colors this is a block diagonal observation of the four-dimensional input isometry (8).

In particular the complete, geometry-independent rows are

$$
\boxed{
\begin{pmatrix}
\langle t_{1,A},b_{3,PT}(S_{RA},S_{AL})\rangle\\
\langle t_{H,A},b_{3,PT}(S_{RA},S_{AL})\rangle
\end{pmatrix}
=s^{-7/2}
\begin{pmatrix}
-4/3&-4/3\\
4\sqrt5/(3\sqrt6)&4\sqrt5/(3\sqrt6)
\end{pmatrix}.
}
\tag{25}
$$

Thus this specified full observation has rank one per color and exact kernel

$$
\operatorname{span}\{S_{RC}-S_{CL},\ S_{RE}-S_{EL}\}
\tag{26}
$$

on the four-input family. This is an actual kernel of the two-row observation, rather than a kernel inferred from the static coefficient alone.

The remaining observed direction is

$$
\langle t_{V,A},b_{3,PT}(S_{RA},S_{AL})\rangle
=\frac{s^{-7/2}}{3\sqrt6}(16+18g,\ 4).
\tag{27}
$$

For the normalized difference \(d_A=(S_{RA}-S_{AL})/\sqrt2\), it gives

$$
\boxed{
\langle t_{V,A},b_{3,PT}d_A\rangle
=\frac{2+3g}{\sqrt3}s^{-7/2}.
}
\tag{28}
$$

The four-row observation (24) has rank two in each color exactly when \(g\ne-2/3\). If \(g=-2/3\), its two columns agree and its kernel on the displayed input family is the line generated by \(d_A\). Even in that case, a kernel of these rows must not be promoted to a kernel of an uncomputed outgoing observation or of the entire radiation map.

## Remaining coefficient

Equation (23) is not set to zero by planarity or by the scalar-pair selection rule. The allowed slow-Moyal term can contain a transverse vector pair \(\gamma(f_i)\) contracted with the matching transverse derivative of the triangular cubic. Formula (17) removes all directions orthogonal to the complex \(z\) direction from that particular contraction, but the remaining direction need not vanish. The direct geometric quintic and quartic-geometric bracket must be included before assigning a value to \(g\).

The new exact computations have therefore resolved the \(CL/EL\) contamination in the accepted bright row, tested both allowed three-fermion covariants, and located the surviving separation of the two inputs in a single vector-pair direction. They also give the nonzero complete observation (25) and its exact restricted kernel (26). The full canonical rank of (24) still requires the remaining scalar \(g\). No arbitrary stationary matching coordinate has been shown to lie in the four-input family, and no global Hermitian matching-kernel coverage follows.
