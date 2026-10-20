# Spectator tetrahedral quantum section

Date: 2026-10-20. Batch: 064. Status: an exact minimal-domain bounded flux identity, the full section space and its positive microlocal flux normalization, and the finite-return loss decomposition; new derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted [full quartic operator and inherited domain](weighted-quartic-core-operator.md) and [tetrahedral scalar return](spectator-tetrahedral-channel-return.md) supply the operator and the returning reference trajectory. No coefficient certificate or earlier proof is rechecked.

## Operator and section

Write the semiclassical full operator, at a real spectral parameter, as

$$
P_{h,\zeta}
=-\frac{h^2}{2}\operatorname{div}(G\nabla)
+V_4(q)+hF(q)-\zeta,
\qquad
F(q)=\mathcal F_1(s)+\mathcal F_r(b),
\qquad \zeta\in\mathbb R.
\tag{1}
$$

Here \(G\) is the constant real symmetric indefinite kinetic matrix. Both fermion terms are Hermitian on the complete Clifford module. There is no \(c\) or \(a\) fermion term. The actual finite fiber is \(\mathscr E=\operatorname{Hom}(V_{\lambda_0},\mathscr F)\), with its Hilbert–Schmidt inner product and all inherited covariance and half-return identifications. Let \(P_{\min}\) denote the minimal graph closure in one fixed inherited sector. We use an inner product linear in the second argument.

Let \(e\) be the unit tetrahedral tensor and put

$$
c=\sqrt\mu\,v e+c_\perp,\qquad c_\perp\perp e.
\tag{2}
$$

The associated canonical momentum is \(p_v=\sqrt\mu\,p_{c,\parallel}\). After the constant unitary change of configuration density, the \(v\) kinetic term is \(h^2\partial_v^2/2\), so

$$
P_{h,\zeta}=\frac{h^2}{2}\partial_v^2+R_h(v,y,hD_y),
\qquad
y=(s,c_\perp,a,b)\in
\mathbb R^5\oplus\mathbb R^6\oplus\mathbb R^3\oplus\mathbb R^{30}.
\tag{3}
$$

Thus the section has **44 configuration trace variables**, and its characteristic phase space has dimension 88. Neither the scalar four-coordinate invariant subsystem nor a Clifford eigenspace replaces this space.

Write \(p_\zeta\) for the scalar principal symbol in (1), and set

$$
r_\zeta(y,\xi_y)=p_\zeta(0,y,0,\xi_y).
$$

The positive \(v\)-crossing branch is

$$
\Sigma^+
=\{v=0,\ p_\zeta=0,\ p_v<0\},
\qquad
p_v=-\sqrt{2r_\zeta(y,\xi_y)},
\qquad H_{p_\zeta}v=-p_v>0.
\tag{4}
$$

Choose a compact patch with \(-p_v\ge c_0>0\), and a compactly contained patch whose reference trajectories return in finite time to another positive-crossing patch. Every specified tetrahedral finite return has such an ambient extension: transversality and the implicit function theorem continue its hitting time in all section directions. This statement concerns one specified finite branch. It does not assert a uniform branch over all scalar-channel initial data.

## Exact bounded flux

For smooth full-fiber functions on a compact configuration domain \(\Omega\), define the oriented Green flux by

$$
\mathcal J_{\partial\Omega}(u_1,u_2)
=\frac{h}{2i}\int_{\partial\Omega}
\left[
u_1^\dagger(Gn\cdot\nabla u_2)
-(Gn\cdot\nabla u_1)^\dagger u_2
\right]\,d\sigma.
\tag{5}
$$

Direct integration by parts gives

$$
\langle P_{h,\zeta}u_1,u_2\rangle_\Omega
-\langle u_1,P_{h,\zeta}u_2\rangle_\Omega
=ih\,\mathcal J_{\partial\Omega}(u_1,u_2).
\tag{6}
$$

The full \(V_4+hF-\zeta\) cancels pointwise. In particular, with the normal pointing toward increasing \(v\),

$$
\mathcal J_{\Sigma}(u_1,u_2)
=-\frac12\int
\left[
u_1^\dagger hD_vu_2+(hD_vu_1)^\dagger u_2
\right]\,dy.
\tag{7}
$$

On the branch (4), its principal diagonal density is \((-p_v)|u|^2=|p_v||u|^2\). The sign of the kinetic term is already included in this formula.

An ordinary unregularized boundary trace is not assumed for an arbitrary member of \(D(P_{\min})\). The following bounded observable is the domain-safe replacement. Let \(C_h=C_h^*\) have a smooth compactly supported kernel, or be a compact full-phase pseudodifferential cutoff with proper compact configuration support. Require it to preserve the inherited sector. Then \(C_h\) maps \(L^2\) into the compact smooth core; \(P_{h,\zeta}C_h\), \(C_hP_{h,\zeta}\), and their commutator extend to bounded operators for each fixed \(h>0\). For all \(u_1,u_2\in D(P_{\min})\),

$$
\begin{aligned}
\mathfrak J_{C_h}(u_1,u_2)
&:=\frac{i}{h}
\left(
\langle P_{\min}u_1,C_hu_2\rangle
-\langle C_hu_1,P_{\min}u_2\rangle
\right)\\
&=\left\langle u_1,\frac{i}{h}[P_{h,\zeta},C_h]u_2\right\rangle.
\end{aligned}
\tag{8}
$$

To prove (8), first use the compact smooth core, then approximate both arguments in the minimal graph norm. No self-adjoint extension of \(P_{\min}\) is chosen. In particular,

$$
|\mathfrak J_{C_h}(u,u)|
\le \frac{2}{h}\|C_h\|\,\|P_{\min}u\|\,\|u\|.
\tag{9}
$$

For a flow-adapted scalar cutoff with a rise near the initial section and a fall near the final section, (8) is the exact total incoming-minus-outgoing flux identity. A transverse cutoff produces an additional side contribution where that cutoff varies. It may be omitted only when the microlocal solution stays inside the transported plateau; otherwise it is retained as part of the commutator. A compact equivariant saturation is obtained by averaging the cutoff over the inherited compact action, including the finite identifications. This preserves the bounded identity.

## Positive trace

Positivity belongs to one characteristic branch and its local solution space. On a fixed compact branch (4), microlocal self-adjoint factorization has the form

$$
P_{h,\zeta}
=B_h^*(hD_v+A_h(v))B_h+O(h^\infty),
\qquad A_h(v)=A_h(v)^*,
\tag{10}
$$

where the operators are understood between nested compact microlocal cutoffs. At the chosen root,

$$
\sigma(B_h)|_{\Sigma^+}
=|p_v|^{1/2}.
\tag{11}
$$

Indeed, at principal level

$$
-\frac12p_v^2+r_\zeta
=\frac{\sqrt{2r_\zeta}-p_v}{2}
\left(p_v+\sqrt{2r_\zeta}\right),
$$

and the first factor equals \(|p_v|\) on the negative root. The lower-order congruence can be symmetrized recursively because this factor is positive and elliptic. The self-adjoint tangential normal form retains the complete matrix subprincipal symbol.

The corresponding flux-normalized trace is

$$
T_\Sigma u=(B_hu)|_{v=0},
\qquad
\sigma(T_\Sigma)=|p_v|^{1/2}\operatorname{tr}_{v=0}.
\tag{12}
$$

For a homogeneous microlocal solution \(u=K_\Sigma f\), normalize the Poisson operator \(K_\Sigma\) so that

$$
K_\Sigma^*\frac{i}{h}[P_{h,\zeta},\chi]_{\Sigma^+}K_\Sigma
=I+O(h^\infty).
\tag{13}
$$

Here \(\chi\) rises from zero to one along the flow near the chosen crossing, and the subscript takes only this component of its commutator. Consequently the quantum flux is

$$
\mathcal Q_\Sigma(K_\Sigma f,K_\Sigma g)
=\langle f,g\rangle+O(h^\infty)\|f\|\|g\|.
\tag{14}
$$

This is the usual positive quantum-flux normalization. A primary reference for the local construction and its cutoff independence is [Sjöstrand–Zworski, *Quantum monodromy and semi-classical trace formulæ*, Section 4](https://math.berkeley.edu/~zworski/sz8.pdf). The same construction applies here because the principal symbol is scalar and the entire matrix subprincipal symbol is Hermitian; it does not require diagonalizing that matrix.

For clarity, the underlying first-order identity is elementary. After a compact tangential extension, \(Q_h=hD_t+A_h(t)\) has a bounded self-adjoint \(A_h(t)\). If \(Q_hw=f\), its exact homogeneous propagator satisfies

$$
\partial_tU_h(t,s)=-\frac{i}{h}A_h(t)U_h(t,s),
\qquad U_h(t,s)^*U_h(t,s)=I,
$$

$$
w(t_1)=U_h(t_1,t_0)w(t_0)
+\frac{i}{h}\int_{t_0}^{t_1}U_h(t_1,t)f(t)\,dt.
\tag{15}
$$

Thus

$$
\big|\|w(t_1)\|-\|w(t_0)\|\big|
\le \frac{\sqrt{t_1-t_0}}{h}\|f\|_{L^2_tL^2_y}.
\tag{16}
$$

This also defines a graph-continuous trace after compact microlocalization. The localization commutator and normal-form remainder are included in \(f\). Equation (16) does not identify the raw trace of every unlocalized \(D(P_{\min})\) vector, and (14) does not claim positivity of an arbitrary signed Green form away from the chosen branch.

## Full return and Clifford transport

Let \(\mathcal R\) be one actual full 88-dimensional canonical return branch between the two patches in (4). Continuing the Poisson solution along this finite branch defines its full-fiber return operator \(M_h\). With the normalization (13),

$$
M_h^*M_h=I+O(h^\infty)
\tag{17}
$$

microlocally on a compactly contained input patch; the analogous reverse identity holds on the corresponding output patch. This follows by applying (8) to the flow tube and using (13) at its two ends. The side contribution vanishes microlocally only for data supported in the transported inner patch. Spatial stretching of the canonical map is compensated by the transported half-density.

Along the exact tetrahedral trajectory, \(b=0\), so the leading Clifford transport in Hamiltonian time is

$$
\dot U_F(t)
=-i\mathcal F_1(s(t))U_F(t),
\qquad U_F(0)=I,
\qquad U_F(t)^*U_F(t)=I.
\tag{18}
$$

No commutativity of \(\mathcal F_1(s(t))\) at different times is required. Along a nearby full trajectory, replace the generator in (18) by \(\mathcal F_1(s(t))+\mathcal F_r(b(t))\). It remains Hermitian. The return symbol therefore contains a unitary Clifford holonomy, together with the canonical half-density and scalar phase. It supplies no dissipative factor at real \(\zeta\).

The section itself is not invariant under every compact symmetry. The physical trace space is the image of actual equivariant local solutions on the compactly saturated section family, with their transition identifications. Conservation restricts to this image because the full equation and its continuation commute with the inherited actions. This formulation does not assume that an arbitrary Clifford vector is allowed at the tetrahedral ray, whose stabilizer is large. A nonzero packet in a specified sector at that ray requires the appropriate stabilizer compatibility; alternatively one can use a returning principal-stratum patch once its nonemptiness in the sector has been established.

## Shrinking section box

Suppose the returning scalar branch has

$$
v_\eta(t)=\eta y(t)+O(\eta^3),
\qquad
-p_v(0)\asymp\eta,\qquad
-p_v(T_\eta)\asymp\eta,
\qquad T_\eta\longrightarrow T_0<\infty,
\tag{19}
$$

with simple limiting initial and final crossings. At \(v=0\), the root condition requires

$$
c\eta^2\le r_\zeta(y,\xi_y)\le C\eta^2.
\tag{20}
$$

An arbitrary radius-\(\eta\) ball in all tangential coordinates generally changes \(r_\zeta\) by \(O(\eta)\) and does not satisfy (20). The energy strip is essential.

For example, at a point where \(p_w\ne0\), \(dr_\zeta\ne0\). Choose tangential Darboux coordinates

$$
(\sigma,J,z),\qquad J=r_\zeta,\qquad
\omega_\Sigma=dJ\wedge d\sigma+\omega_z,
\tag{21}
$$

where \(z\) consists of the other 43 canonical pairs. A concrete full-dimensional shrinking box is

$$
J=\eta^2\mathsf J,\qquad
\mathsf J\in[c,C],\qquad
\sigma\in I,\qquad
z=z_0+\eta Z,\qquad Z\in K,
\tag{22}
$$

with fixed compact \(I,K\), chosen small enough for the branch. Its symplectic form has the common factor \(\eta^2\):

$$
\omega_\Sigma
=\eta^2(d\mathsf J\wedge d\sigma+\omega_Z).
\tag{23}
$$

Additional occupied angle-action pairs can instead use fixed angle width and action width \(\eta^2\), provided the same uniform branch conditions hold. The rescaled semiclassical parameter is therefore

$$
\theta=\frac{h}{\eta^2}.
\tag{24}
$$

On (22), write \(p_v=\eta\pi_v\). After unitary density rescaling of the tangential variables, the principal flux normalizer is

$$
|p_v|^{1/2}
=\eta^{1/2}|\pi_v|^{1/2}.
\tag{25}
$$

The factor \(\eta^{1/2}\) cannot be discarded when comparing physical section norms. The rescaled root is uniformly non-glancing. In particular, \(\eta=h^{1/6}\) gives \(\theta=h^{2/3}\to0\).

Equations (20)–(25) identify the required section scale and normalization. The companion [thin-section quantum return](spectator-thin-section-quantum-return.md) supplies the uniform shrinking-return construction: its adapted scaling gives one parameter \(\theta=h/r^2\), a uniform full symbol, and a full-fiber return that is microlocally unitary modulo \(O(\theta^\infty)\). That note also extracts an actual outgoing/incoming radial return from the certified normalized flight gain. Those radial sections depend on momentum and use the phase-space commutator flux (8) in a canonical flow chart, rather than the configuration Green form (7). This does not assert return across an arbitrarily large radial ratio.

## Exact compression loss

In the exact unitary first-order model, let \(U\) denote the transfer, and let \(E_{\rm in},E_{\rm out}\) be arbitrary contractions representing the selected input and output channels. They may include phase cutoffs or allowed polarization projections. Put \(C=E_{\rm out}UE_{\rm in}\). Then the exact identity is

$$
\begin{aligned}
I-C^*C
={}&I-E_{\rm in}^*E_{\rm in}\\
&+E_{\rm in}^*U^*
(I-E_{\rm out}^*E_{\rm out})
UE_{\rm in}.
\end{aligned}
\tag{26}
$$

The two nonnegative terms are precisely input discard and loss outside the selected output channel. For orthogonal projections \(\Pi_{\rm in},\Pi_{\rm out}\), restricted to \(\operatorname{Ran}\Pi_{\rm in}\),

$$
\|f\|^2-\|\Pi_{\rm out}U f\|^2
=\|(I-\Pi_{\rm out})Uf\|^2.
\tag{27}
$$

For the actual microlocal return \(M_h\), the same algebra gives (26) with the controlled unitarity remainder from (17). Its full Clifford holonomy is part of \(U\), not an additional loss. If the retained input and output patches contain the complete branch of a localized datum and no polarization is discarded, its leading loss is zero. A strict contraction would therefore require a separate uniform lower bound for one of the discarded terms. Neither the indefinite kinetic sign nor noncommuting Hermitian Clifford transport provides that bound.

This section construction identifies the conserved full quantum flux and exactly where a chosen compression can lose it. It does not match arbitrary exterior collar mass to these returning data, prove a global inverse estimate, or settle the real approximate-point spectrum of the minimal operator.
