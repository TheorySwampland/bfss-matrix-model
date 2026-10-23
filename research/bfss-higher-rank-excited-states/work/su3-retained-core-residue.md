# SU(3) retained core residue

Date: 2026-10-23. Batch: 088. The compact core that remains in the actual joined retained operator has an unbounded family of Dirichlet poles with quantitatively nonzero conormal residues. On a fixed unit physical ball, the squared conormal of a normalized Dirichlet eigenvector at energy \(\lambda\) lies between \(\lambda-45\) and \(\lambda+42\). The corresponding core Dirichlet-to-Neumann response at height \(\zeta>0\) has norm at least \(1/(16\zeta)\) in its natural trace space when \(\lambda\ge90\). These are properties of the actual physical subcore, on which every completed fast and coherence return vanishes exactly. They obstruct a uniformly small compact-core elimination; they do not imply poles of the matched physical resolvent.

The research [entry](../ENTRY.md) was read fully. The global retained operator and its completed charge estimate are those of [global charge return](su3-global-charge-return.md). The companion [retained core conormal](su3-retained-core-conormal.md) establishes the exact interior annihilation and the matching signs. This note computes the residue strength and a response lower bound, without repeating any fast-kernel estimate. The deductions await independent review.

## Fixed physical subcore

Use the original gauge-singlet SU(3) Hilbert space, including every fermion parity and Spin(9) type. Its bosonic coordinate dimension is \(d=72\). Write

\[
H_3=-\tfrac12\Delta+V+F,
\qquad V\ge0,
\qquad \|F(X)\|\le28\rho,
\qquad \rho=|X|.
\tag{1}
\]

The Yukawa bound in (1) is the accepted numerical physical bound. The elementary Frobenius inequality \(\|[A,B]\|\le2\|A\|\|B\|\) and the normalization of the physical quartic potential give

\[
V(X)\le\rho^4.
\tag{2}
\]

Fix the physical ball and its boundary

\[
\Omega=\{\rho<1\},\qquad \Sigma=\partial\Omega.
\tag{3}
\]

They lie strictly inside the flat physical core of every currently admitted cover, since \(R_0\ge2^{800}(1+M)\). On a neighborhood of their closure, \(\chi_c=1\), the other row weights vanish, the connection vanishes, and \(P_c=1\). All quantities below use this fixed ball; its radius does not grow with the spectral energy.

Let \(H_\Omega^D\) be the physical Dirichlet operator associated with the restriction of the physical charge form to \(H_0^1(\Omega;F_3)^{SU(3)}\). On this bounded domain it is the uniformly elliptic matrix Schrödinger operator (1), with smooth bounded coefficients. It has compact resolvent. The physical subspace is infinite dimensional: one may multiply a nonzero invariant smooth section by arbitrarily many independent radial functions. Thus its distinct eigenvalues form an unbounded sequence, each with finite multiplicity. No assertion about the point spectrum of the full operator is used here.

Let \(\mathcal E_\lambda=\ker(H_\Omega^D-\lambda)\). For \(\phi\in\mathcal E_\lambda\), define its outward conormal by

\[
B_\lambda\phi=\nu_\phi
=\left.\tfrac12\partial_n\phi\right|_\Sigma.
\tag{4}
\]

Dirichlet elliptic regularity and smooth coefficients make these finite-dimensional conormal fields smooth. All operators and boundary spaces in this note carry the physical gauge action. Dilation, radial extension and the integrations below preserve that action.

The exact core identity from the companion note is useful to keep in view. With \(I_\Omega\phi=e_c\phi\) extended by zero and with the actual retained Schur form \(\mathcal S(z)\),

\[
G I_\Omega\phi=I_\Omega\phi,
\qquad E_\chi I_\Omega\phi=0,
\qquad b_\chi I_\Omega\phi=0,
\tag{5}
\]

and

\[
\mathcal S(z)I_\Omega\phi
=(\lambda-z)I_\Omega\phi+\operatorname{tr}_\Sigma^*\nu_\phi.
\tag{6}
\]

Equation (5) holds on the entire interior Dirichlet form space, not only on eigenvectors. In (6) the conormal is a genuine retained boundary source. Its removal would be an additional boundary condition, not a consequence of any fast gap.

## Rellich identity

Let \(A=X\cdot\nabla+d/2\). In the interior, the homogeneities of the literal physical coefficients give

\[
[H_3,A]=2T-4V-F,
\qquad T=-\tfrac12\Delta.
\tag{7}
\]

For a normalized \(\phi\in\mathcal E_\lambda\), Green's identity with \(A\phi\) gives

\[
\begin{aligned}
\langle\phi,[H_3,A]\phi\rangle
&=\tfrac12\int_\Sigma
\langle\partial_n\phi,A\phi\rangle\,d\sigma\\
&=\tfrac12\|\partial_n\phi\|_{L^2(\Sigma)}^2.
\end{aligned}
\tag{8}
\]

Here \(\phi|_\Sigma=0\) removes its tangential derivative and \(X\cdot n=1\) on the unit sphere. The inner product is linear in its second entry. The operator \(A\phi\) need not satisfy the Dirichlet boundary condition; its boundary value is exactly the term retained in (8).

Since \(\langle T\rangle=\lambda-\langle V\rangle-\langle F\rangle\), (4), (7) and (8) prove

\[
\boxed{
\|\nu_\phi\|_{L^2(\Sigma)}^2
=\lambda-3\langle\phi,V\phi\rangle
-\tfrac32\langle\phi,F\phi\rangle.
}
\tag{9}
\]

Using \(0\le V\le1\) and \(\|F\|\le28\) on the unit ball yields

\[
\boxed{
\lambda-45
\le\|\nu_\phi\|_{L^2(\Sigma)}^2
\le\lambda+42,
\qquad \|\phi\|=1.
}
\tag{10}
\]

In particular, for \(\lambda\ge90\), the squared conormal lies between \(\lambda/2\) and \(3\lambda/2\). Polarization on the whole eigenspace gives the exact matrix identity

\[
\boxed{
B_\lambda^*B_\lambda
=\lambda I_{\mathcal E_\lambda}
-3P_\lambda V P_\lambda
-\tfrac32P_\lambda F P_\lambda.
}
\tag{11}
\]

Thus every high-energy eigenspace has a conormal map bounded below by \(\sqrt{\lambda/2}\) in the boundary \(L^2\) norm. There is no cancellation of the full conormal within a degenerate eigenspace. This does not assert a lower bound for its projection onto open outgoing channels.

## Natural trace norm

To avoid using an energy-dependent boundary convention, equip the physical trace space with the fixed norm

\[
\|g\|_{\mathcal T}
=\inf_{\operatorname{tr}v=g}
\left(\|v\|_{L^2(\Omega)}^2
+\|\nabla v\|_{L^2(\Omega)}^2\right)^{1/2},
\tag{12}
\]

where the infimum is over physical \(H^1\) extensions. This is the usual \(H^{1/2}(\Sigma)\) trace space with its quotient norm. Its dual \(\mathcal T^*\) uses the boundary \(L^2\) pairing.

There is an elementary uniform estimate for the conormal in this norm. The eigenvalue equation gives

\[
\|\nabla\phi\|^2\le2(\lambda+28),
\qquad
\|\Delta\phi\|\le2(\lambda+29).
\tag{13}
\]

For a smooth vector-valued Dirichlet function on the unit ball, two integrations by parts give

\[
\|\Delta\phi\|^2-\|D^2\phi\|^2
=(d-1)\|\partial_n\phi\|_{L^2(\Sigma)}^2\ge0.
\tag{14}
\]

This identity is summed over the finite Clifford components; no sign of the matrix potential is required. The function \(v=\tfrac12X\cdot\nabla\phi\) has trace \(\nu_\phi\). By (12)--(14),

\[
\begin{aligned}
\|\nu_\phi\|_{\mathcal T}
&\le\|v\|_{H^1(\Omega)}\\
&\le\|\nabla\phi\|+\tfrac12\|D^2\phi\|\\
&\le\sqrt{2(\lambda+28)}+\lambda+29
\le2\lambda,
\qquad\lambda\ge90.
\end{aligned}
\tag{15}
\]

Testing the dual norm on \(\nu_\phi\) itself, (10) and (15) therefore give

\[
\boxed{
\|\nu_\phi\|_{\mathcal T^*}
\ge\frac{\|\nu_\phi\|_{L^2(\Sigma)}^2}
{\|\nu_\phi\|_{\mathcal T}}
\ge\tfrac14,
\qquad \lambda\ge90,\quad\|\phi\|=1.
}
\tag{16}
\]

The constants are independent of the eigenspace, its multiplicity, the parent window and the exterior onset. The bound concerns the full physical boundary trace, not a finite channel truncation.

## Actual core response

For \(\operatorname{Im}z>0\), let \(u=\mathcal P_\Omega(z)g\) solve

\[
(H_3-z)u=0\text{ in }\Omega,
\qquad u|_\Sigma=g,
\qquad
\Lambda_\Omega(z)g=\left.\tfrac12\partial_nu\right|_\Sigma.
\tag{17}
\]

The core Dirichlet-to-Neumann map \(\Lambda_\Omega(z):\mathcal T\to\mathcal T^*\) has, near a Dirichlet eigenvalue, the exact pole

\[
\Lambda_\Omega(z)
=\frac{B_\lambda B_\lambda^*}{z-\lambda}
+\Lambda_{\Omega,\mathrm{reg}}(z).
\tag{18}
\]

This is the actual subcore response in the joined retained problem because (5) makes its interior equation exactly (17). The exterior still includes all binary children, regular rows, connections and coherence terms.

The lower bound on the response does not rely on estimating the regular part of (18). Green's identity gives

\[
-\operatorname{Im}\langle g,\Lambda_\Omega(z)g\rangle
=(\operatorname{Im}z)\|\mathcal P_\Omega(z)g\|^2.
\tag{19}
\]

For \(\phi\in\mathcal E_\lambda\), a second Green identity gives

\[
(z-\lambda)\langle\phi,\mathcal P_\Omega(z)g\rangle
=\langle\nu_\phi,g\rangle_{L^2(\Sigma)}.
\tag{20}
\]

Set \(z=\lambda+i\zeta\), \(\zeta>0\). Equations (19)--(20) imply the positive quadratic-form bound

\[
-\operatorname{Im}\langle g,\Lambda_\Omega(\lambda+i\zeta)g\rangle
\ge\zeta^{-1}|\langle\nu_\phi,g\rangle|^2.
\tag{21}
\]

For a normalized boundary \(L^2\) input \(g=\nu_\phi/\|\nu_\phi\|_{L^2}\), its right side is at least \(\lambda/(2\zeta)\) when \(\lambda\ge90\). Using instead \(g=\nu_\phi/\|\nu_\phi\|_\mathcal T\), (10) and (15) prove the fixed trace-space estimate

\[
\boxed{
\|-\operatorname{Im}\Lambda_\Omega(\lambda+i\zeta)\|_{\mathcal T\to\mathcal T^*}
\ge\frac1{16\zeta},
\qquad \lambda\ge90.
}
\tag{22}
\]

Since the negative imaginary part is a positive form, other Dirichlet modes cannot cancel this lower bound. The real pole residue in (18) is positive, and its sign changes across \(\lambda\). Equations (11) and (16) quantify the nonzero residue on every high-energy eigenspace.

For comparison with the current high-energy observation, take the unbounded sequence of core Dirichlet energies as parent values \(M=\lambda\), put \(p=1+M\), and use the active physical height

\[
\zeta=2^{-19500}\sqrt M\,p^{-5}.
\tag{23}
\]

Then (22) reads

\[
\boxed{
\|-\operatorname{Im}\Lambda_\Omega(M+i\zeta)\|_{\mathcal T\to\mathcal T^*}
\ge2^{19496}M^{-1/2}p^5.
}
\tag{24}
\]

Even the energy-normalized map \(p^{-1}\Lambda_\Omega\) has the corresponding lower bound \(2^{19496}M^{-1/2}p^4\). This comparison is along the actual unbounded Dirichlet sequence; it is not a claim that every real parent energy is a Dirichlet eigenvalue.

## Consequence for propagation

The completed fast return and the small global charge return do not act on the interior form space (5). Consequently they cannot, by themselves, turn the literal compact-core response into a uniformly small operator. Equations (18) and (22) identify the actual obstruction and its scale, with no model replacement or wavepacket construction.

The artificial Dirichlet boundary is only a device for decomposing the actual retained equation. Its poles can disappear after the exterior conormal is matched: the sum of the interior and exterior boundary maps, with their outward normal conventions, is the physical matching operator. A pole of (18) is therefore not a physical eigenvalue, resonance or lower bound for the full resolvent. The numerical lower bound in (24) must not be transferred to the observed physical resolvent.

What this forces is nonperturbative control of that boundary matching, or a source-specific estimate that retains its pole cancellation. The full conormal bound (11) alone does not control the projection onto the radiating child channels. No exterior outgoing inverse or compact-core radiation lower bound is established in this batch, and the positive-point-spectrum question remains open.
