# Spectator planar bidirectional endpoint form

Date: 2026-10-23. Batch: 082. Status: an actual incoming oscillatory class, its complete cross Green matrix with the existing outgoing class, and a quantitative obstruction to minimal-domain matching by reflection. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted [infinite physical aperture](spectator-planar-infinite-physical-aperture.md), [nonlinear attracting tube](spectator-planar-nonlinear-attracting-tube.md), and [Cartesian source operator](spectator-planar-cartesian-matching-source.md) are inputs. The new [reversed phase separation](spectator-planar-reversed-phase-separation.md) supplies the geometric and physical-seed facts needed for the incoming branch. No completed tube, aperture, or interval certificate is rerun.

Adding an actual incoming oscillatory class can cancel the outgoing class's signed self current. It cannot cancel its complete minimal-domain boundary functional. The outgoing and incoming phase tubes are uniformly separated, so their cross Green entries vanish. On the two constructed coefficient classes the full endpoint matrix is consequently \(ih\operatorname{diag}(G_+,-G_-)\), with both \(G_\pm\) positive definite. Testing against the outgoing and incoming classes separately forces both coefficients to vanish for a vector in the original minimal domain.

This is a statement about the original homogeneous quartic normal operator and its minimal closure. It does not select a reflecting selfadjoint extension at infinity. It retains the full Clifford coefficient, all forty-four trace pairs, every residual moment, and the physical \(h\sqrt R\) source scale.

## Actual incoming branch

Let

$$
P_{h,z}=-\frac{h^2}{2}\operatorname{div}(G\nabla)
+V_4(q)+hF(q)-z h^{4/3},
\qquad |z|\le Z,
\tag{1}
$$

be the same complete operator as in batch 081. Its scalar Hamiltonian is even in momentum. Put

$$
\mathcal R(q,p)=(q,-p).
\tag{2}
$$

The map \(\mathcal R\) is anti-symplectic and reverses the scalar Hamilton flow. It is not asserted to implement a quantum symmetry of the full matrix operator (1).

Let \(\kappa_j^+\) be the outgoing actual four-port map from central scale \(R_j\) to \(R_{j+1}\), with

$$
R_{j+1}=B_jR_j,
\qquad 9<B_j<16,
\qquad \epsilon_j=h/R_j^3.
\tag{3}
$$

On the reversed tube, follow the incoming characteristic toward infinity, against its Hamilton orientation. Its geometric map is

$$
\kappa_j^- =\mathcal R\kappa_j^+\mathcal R.
\tag{4}
$$

Two anti-symplectic reversals make (4) symplectic. It has the same finite-flight duration, compact support bounds, amplitude multiplier, and outward normalized contraction as \(\kappa_j^+\). Its Hamilton current through an outward-oriented section has the opposite sign.

The separation note proves that the compact normalized outgoing and incoming cycles remain a positive distance apart after saturation by the actual physical canonical symmetry and finite identification group. Its proof uses maximal flow lifetimes: the fixed outgoing orbit has finite forward blowup and extends backward to infinite time with phase tending to zero; its momentum reversal has global forward existence with phase tending to zero. An intersection after a physical symmetry and positive quartic dilation would identify their incompatible forward futures by uniqueness. The full nonlinear tubes can therefore be chosen disjoint in normalized phase space. Their small scalar-energy continuations retain that separation.

The same note constructs a nonzero incoming inherited physical seed directly. Reversing the scalar phase of the initial phase-orbit Fourier integral operator and retaining the same nonzero coefficient intertwiner gives the required seed at the reversed covector. The full Clifford coefficient is not conjugated. Physical covariance follows from the real cotangent action on the scalar kernel and the unchanged intertwiner. Zero classical moment is preserved by (2); the exact quantum residual-moment covariance is imposed by that same physical seed construction.

Along an outgoing scalar ray parametrized toward infinity by \(s\), the leading complete Clifford transport is

$$
\frac{d\Gamma_+}{ds}=-iF(q(s))\Gamma_+.
\tag{5}
$$

Along its momentum reversal, with the same outward parameter, the actual equation is instead

$$
\frac{d\Gamma_-}{ds}=+iF(q(s))\Gamma_-.
\tag{6}
$$

Both are unitary because the complete coefficient is Hermitian. In general \(\Gamma_-\) is not obtained by conjugating an already computed \(\Gamma_+\): the matrices at different times need not commute. The incoming finite construction solves (6), with its actual matrix order, representation connection, and higher amplitude equations. It uses the full operator (1), not an operator with \(F\) replaced by its complex conjugate.

## Two actual aperture classes

The accepted aperture argument uses only the full finite factorization, compact normalized derivative bounds, the invariant amplitude padding, a nonzero physical seed, and Hermitian finite matrix transport. These inputs hold for (4)–(6) with the outward current sign reversed. Thus the same construction gives linear maps

$$
U_\pm:\mathscr C_\pm\longrightarrow D(P_{\max}),
\qquad u_\pm(v)=U_\pm v,
\tag{7}
$$

from nonzero finite-dimensional physical coefficient classes. They may be chosen of the same dimension, or both one-dimensional. They have the same fixed initial scale \(R_0\). No incoming state is prepared independently at each later port.

For each sign, every discarded output and every true collar source remains in the proper reconstruction. At any prescribed fixed \(k>1/3\), after choosing a sufficiently high fixed finite construction order,

$$
\begin{aligned}
cR_0^{-1/2}\|v\|
&\le\|U_\pm v\|\le CR_0^{-1/2}\|v\|,\\
P_{\max}U_\pm v
&=S_{{\rm in},\pm}v+f_{{\rm int},\pm}v,\\
\|S_{{\rm in},\pm}v\|
&\le Ch\sqrt{R_0}\|v\|,\\
\|f_{{\rm int},\pm}v\|
&\le Ch\sqrt{R_0}\epsilon_0^k\|v\|.
\end{aligned}
\tag{8}
$$

Here the name \(S_{{\rm in},-}\) refers to the finite-radius cutoff of the incoming class, not to a positive outward current. The complete physical trace amplitudes \(a_{j,\pm}(v)\) have limiting Gram matrices

$$
\langle a_{j,\pm}(v),a_{j,\pm}(w)\rangle
\longrightarrow\langle v,G_\pm w\rangle,
\qquad
\|G_\pm-I\|\le C\epsilon_0^k.
\tag{9}
$$

For sufficiently small \(\epsilon_0\), both Grams are positive definite. No identity \(G_+=G_-\) is required. Matrix transport, finite-order corrections, and discarded-output errors can differ between the two branches.

The original finite differential source identity is unchanged in magnitude: a mismatch \(d_j\) on either root costs \(h\sqrt{R_j}\) times its full flux amplitude. The sign of the Green current does not change this positive source norm.

## Complete cross Green calculation

Use the convention that inner products are conjugate linear in their first argument, and write

$$
\mathfrak B(u,v)
=\langle P_{\max}u,v\rangle
-\langle u,P_{\max}v\rangle.
\tag{10}
$$

This is the Green form of the actual maximal operator. The outgoing calculation gives
\(\mathfrak B(U_+v,U_+w)=ih\langle v,G_+w\rangle\).
The same finite symmetric factorization on the reversed root gives

$$
\mathfrak B(U_-v,U_-w)
=-ih\langle v,G_-w\rangle.
\tag{11}
$$

For the cross terms, choose one selfadjoint proper cutoff \(C_n\) that exhausts both reconstructed tails. In the disjoint phase tubes its two late transition symbols are placed using the respective smooth remaining clocks. They can be patched because their normalized phase supports have a fixed positive gap. Away from those tubes use a compact configuration cutoff. As in the accepted endpoint calculation, \(C_n\) converges strongly to the identity on both fields and both actual sources.

The matrix coefficient and differential symbols of the local commutator do not bridge the separated phase supports. Proper separated-support composition on the late scale therefore gives

$$
\left|
\langle U_+v,[P_{h,z},C_n]U_-w\rangle
\right|
\le C h\epsilon_n^{\rho}\|v\|\|w\|
\longrightarrow0
\tag{12}
$$

for some fixed \(\rho>0\); any prescribed positive power can be obtained by increasing the finite symbolic order. The factor \(h\) is the physical commutator paired with the two unit-flux bulk factors. Actual rest terms and local differential remainders contribute the same vanishing bound by (8). Fixed earlier collars lie in the cutoff plateau. Complete physical symmetry copies are already included in the phase-gap statement, so no hidden copy creates a nonzero cross entry.

Integration by parts with the proper compact cutoff and passage to the limit give

$$
\boxed{
\mathfrak B(U_+v,U_-w)=0,
\qquad
\mathfrak B(U_-v,U_+w)=0.
}
\tag{13}
$$

These are exact endpoint identities. The finite cross terms need not vanish identically; their positive power of the native Planck parameter makes their endpoint limit zero.

For

$$
U(v_+,v_-)=U_+v_++U_-v_-,
\tag{14}
$$

the full sesquilinear matrix is consequently

$$
\boxed{
\mathfrak B(U(v_+,v_-),U(w_+,w_-))
=ih\left(
\langle v_+,G_+w_+\rangle
-\langle v_-,G_-w_-\rangle
\right).
}
\tag{15}
$$

All complete Clifford factors have entered the actual transfers and Grams. Phase separation, rather than Clifford orthogonality or an assumed time-reversal antiunitary, is what forces the cross entries to vanish.

## Minimal domain and observed boundary trace

By the adjoint definition of the maximal realization, every minimal-domain vector satisfies

$$
\mathfrak B(w,u)=0
\qquad
\text{for all }w\in D(P_{\max}),
\quad u\in D(P_{\min}).
\tag{16}
$$

Suppose \(U(v_+,v_-)\) were in the minimal domain. Testing (16) first against every \(U_+w\), then against every \(U_-w\), and using (15), gives

$$
G_+v_+=0,
\qquad G_-v_-=0.
\tag{17}
$$

Both Grams are invertible. Therefore

$$
\boxed{
\bigl(\operatorname{Ran}U_++\operatorname{Ran}U_-\bigr)
\cap D(P_{\min})=\{0\}.
}
\tag{18}
$$

The same statement holds modulo any added minimal-domain correction, compact or noncompact: \(U(v_+,v_-)+w\in D(P_{\min})\), with \(w\in D(P_{\min})\), forces both coefficients to vanish.

The two test families also define concrete graph-continuous observed boundary traces on every maximal-domain vector, without assuming that vector belongs to a Poisson class. Define \(\Gamma_\pm u\in\mathscr C_\pm\) by

$$
\langle w,\Gamma_\pm u\rangle
=\frac1{\pm ih}\mathfrak B(U_\pm w,u).
\tag{19}
$$

Finite-dimensional Riesz representation and (8) give

$$
\boxed{
\|\Gamma_+u\|+\|\Gamma_-u\|
\le C\left(
\sqrt{R_0}\|u\|
+\frac1{h\sqrt{R_0}}\|P_{\max}u\|
\right).
}
\tag{20}
$$

These traces vanish on \(D(P_{\min})\). On the constructed sum,

$$
\Gamma_\pm U(v_+,v_-)=G_\pm v_\pm.
\tag{21}
$$

Thus the finite pair of channels embeds nondegenerately in the actual quotient \(D(P_{\max})/D(P_{\min})\). This is an observed finite boundary block; it is not a claim that all endpoint data of the full operator have been classified.

Let

$$
\|u\|_{g,R_0}
=\sqrt{R_0}\|u\|
+\frac1{h\sqrt{R_0}}\|P_{\max}u\|.
\tag{22}
$$

The lower Gram bound, (20), and vanishing on the minimal domain prove

$$
\boxed{
\inf_{w\in D(P_{\min})}
\|U(v_+,v_-)-w\|_{g,R_0}
\ge c\bigl(\|v_+\|^2+\|v_-\|^2\bigr)^{1/2}.
}
\tag{23}
$$

The constants are uniform in the small native Planck parameter and the fixed real energy window. In particular, no graph approximation using unrelated compact fields can evade the two observed boundary functionals.

For an arbitrary additional maximal-domain continuation \(r\), minimal-domain membership of \(U(v_+,v_-)+r\) requires the two separate actual conditions

$$
\Gamma_+r=-G_+v_+,
\qquad
\Gamma_-r=-G_-v_-.
\tag{24}
$$

Equation (20) then gives \(\|r\|_{g,R_0}\ge c(\|v_+\|^2+\|v_-\|^2)^{1/2}\). This is a necessary cost for the complete continuation, not a source-only bound obtained by dropping its bulk term. A phase-separated incoming branch has zero outgoing trace by (13), so it cannot supply the first cancellation in (24).

## Why zero signed current is insufficient

The diagonal self form in (15) vanishes whenever

$$
\|G_+^{1/2}v_+\|^2
=\|G_-^{1/2}v_-\|^2.
\tag{25}
$$

That scalar equality does not imply either condition in (17). More generally, if the two coefficient dimensions agree, a linear reflection rule \(v_-=Sv_+\) has zero Green pairing between all vectors obeying that rule precisely when

$$
S^*G_-S=G_+.
\tag{26}
$$

Such a graph is isotropic for the observed indefinite boundary form. It remains nonzero against test vectors in the full maximal domain, for example the outgoing class alone. It is therefore not contained in the original minimal domain. Equation (26) describes the finite-block algebra of a possible extension boundary coupling, not an allowed replacement of the problem's domain. No global selfadjoint extension is constructed or selected here.

## Bidirectional terminal source

The failure is also visible before taking an endpoint limit. Truncate the two actual Poisson tails at compatible late Cartesian collars of scale \(R_n\), and retain their true terminal currents. Let \(\mathcal J_{n,\pm}\) be the corresponding normalized source maps from their complete trace plateaus. The accepted current estimate gives

$$
cI\le\mathcal J_{n,\pm}^*\mathcal J_{n,\pm}\le CI.
\tag{27}
$$

The normalized phase separation of the two source images gives, by the same proper composition argument,

$$
\|\mathcal J_{n,+}^*\mathcal J_{n,-}\|
\le C_M\epsilon_n^M.
\tag{28}
$$

Thus the complete two-source Gram is uniformly positive for small \(\epsilon_n\). Its leading terminal source obeys

$$
\boxed{
\left\|
h\sqrt{R_n}\bigl(
\mathcal J_{n,+}a_{n,+}
+\mathcal J_{n,-}a_{n,-}
\bigr)\right\|
\ge c h\sqrt{R_n}
\bigl(\|a_{n,+}\|^2+\|a_{n,-}\|^2\bigr)^{1/2}.
}
\tag{29}
$$

Every finite-order and discarded-rest correction in that collar is retained and bounded by \(Ch\sqrt{R_n}\epsilon_n^k\|(v_+,v_-)\|\). The positive retained Grams in (9) therefore preserve the lower bound after those errors are included. Earlier entrance sources are outside the late collar; other internal sources there have the same small bound.

The proper truncated bulk has norm comparable to \(R_0^{-1/2}\|(v_+,v_-)\|\). The upper bound follows from finite overlap, and the lower bound follows from the two separated initial phase extractors. After unit bulk normalization, its terminal residual is consequently at least

$$
c h\sqrt{R_0R_n},
\tag{30}
$$

up to the displayed vanishing relative correction. This applies in particular to every nonzero standing combination satisfying (25) or (26). Cancellation of signed current does not cancel the positive norm of the two actual terminal differential sources.

## Scope

The new result identifies a nondegenerate outgoing and incoming boundary block of the full physical homogeneous normal operator. It closes the proposed repair by simply adjoining a time-reversed oscillatory class: neither a scalar current cancellation nor a complete unitary reflection rule places that class in the original minimal domain. The same tests provide the quantitative graph bound (23) and the necessary continuation conditions (24) for an arbitrary additional maximal-domain field.

A remaining global construction would have to cancel each observed boundary functional through an actual continuation and also control all unobserved boundary components. That is stronger than selecting a zero-net-flux combination. No boundary extension is substituted for the original minimal domain, and no full endpoint classification is inferred from the finite observed block.

All statements concern the homogeneous quartic normal model. They do not establish its uniform validity at unbounded BFSS normal scales or resolve the higher-rank positive-point-spectrum assertion. The new deductions await independent review.
