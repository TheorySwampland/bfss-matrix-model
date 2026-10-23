# Coherent fermion excitation along the survivor

Date: 2026-10-23. Batch: 081. The [entry](../ENTRY.md) was read fully. The accepted [odd-resonance transport](anisotropic-survivor-fast-polarization.md) and [full fermion comparison](anisotropic-survivor-full-fermion-transport.md) are inputs. No frozen width or trajectory certificate is repeated.

Every sufficiently late odd crossing forces a uniform amount of fast excitation at one of its two endpoints, for every incoming fermion state, including mixed states and states entangled with arbitrary spectator degrees of freedom. The excitation energy at those endpoints grows at least linearly with the separation. A positive lower bound also holds for the occupation averaged over each crossing window. This improves the prepared-vacuum statement without assuming incoherent successive crossings or determining their infinite product.

The result concerns the exact full fermion equation on the prescribed classical survivor. A final source estimate specifies how much additional fermion–boson coupling is necessary to evade it. No global BFSS energy comparison or spectral exclusion is inferred.

## Accepted crossing

Use the actual survivor functions and the notation of the two inputs:

$$
M=mQ+wA+uV,
\qquad M_0=mQ+wA,
\qquad m=\sqrt3e,
\qquad k=\frac{m}{2a}.
\tag{1}
$$

On one complex cross-block orientation, $M_0$ has eight coupled two-level copies $m\sigma_3+2w\sigma_1$, and eight uncoupled copies with eigenvalues $\pm m$. This orientation has 32 complex fermion modes; its conjugate orientation is their Majorana conjugate, not an additional independent Fock factor. The full Fock space also retains the 64 neutral real Majorana components.

At the $n$th odd crossing let $\gamma_n$ be its width and $v_n=k_\theta$ at its center. The accepted theorem gives

$$
\gamma_n\asymp e^{-\pi n},
\qquad \Lambda_n=\frac{\gamma_n^2}{v_n}
\in[\Lambda_-,\Lambda_+]\Subset(0,\infty),
\qquad m\asymp n.
\tag{2}
$$

Fix a sufficiently large finite $M$ and define $t_{n,-},t_{n,+}$ by $k(t_{n,\pm})=k_n\pm M\gamma_n$. In the physical instantaneous negative polarization, the one-copy survival probability $p_n$ obeys

$$
p_n=e^{-\pi\Lambda_n}+O(M^{-1})+o_n(1).
\tag{3}
$$

Choose $M$ once and then the starting index so that

$$
0<p_*\le p_n\le p^*<1.
\tag{4}
$$

Only the strict upper bound will be needed. Every crossing uses the same $M,p^*$; no convergence of $\Lambda_n$ or of an interference phase is assumed. Let $U_n$ be the one-copy propagator with the instantaneous polarization frames inserted at its endpoints, and put $r_n=\sqrt{p_n}$.

## Exact two-time Fock inequality

For one two-mode copy, let $c_+,c_-$ denote the positive and negative instantaneous annihilation operators. Define its dimensionless excitation number

$$
D=c_+^*c_++1-c_-^*c_-.
\tag{5}
$$

It has eigenvalues $1,0,2,1$ on the empty, negative-filled, positive-filled and doubly filled states. On the one-particle subspace it is $I+\sigma_3$; on the zero- and two-particle subspaces it is the identity. Let $\widehat U_n$ be the number-preserving Fock lift of $U_n$ in this copy. Direct two-dimensional diagonalization gives

$$
\operatorname{spec}_{N=1}
\left(D+\widehat U_n^*D\widehat U_n\right)
=\{2-2r_n,2+2r_n\}.
\tag{6}
$$

Indeed the sum of the two negative rank-one projectors has eigenvalues $1\pm|\langle -|U_n|-\rangle|=1\pm r_n$. The other two Fock sectors give eigenvalue two. Consequently (6) is a full-Fock operator inequality, with no fixed-particle-number hypothesis:

$$
D+\widehat U_n^*D\widehat U_n\ge2(1-r_n)I.
\tag{7}
$$

Let $D_c(t)$ sum (5) over all eight coupled copies, using their physical instantaneous frames. Its norm is 16. The eight even operators act on separate factors, so (7) adds, including an identity on the uncoupled and neutral factors:

$$
\boxed{
D_c(t_{n,-})+
\mathcal U_{0,n}^*D_c(t_{n,+})\mathcal U_{0,n}
\ge16(1-\sqrt{p_n})I.
}
\tag{8}
$$

Here $\mathcal U_{0,n}$ is the complete reference Fock evolution, including the exact neutral child transport. No reference phase or unobserved neutral coefficient has been discarded. The bound holds on the whole Fock space and therefore on any subspace to which the observables and dynamics consistently restrict. Its minimizing reference vector can have one fermion in every coupled copy and the eight negative uncoupled modes filled, so the bound is compatible with the binary residual U(1) charge $N_F-16=0$.

For any density matrix, (8) implies that the sum of its incoming and outgoing expected $D_c$ is at least $16(1-\sqrt{p_n})$. The incoming density may depend arbitrarily on all preceding crossings. Taking a partial trace proves the same statement for an entangled spectator system whenever its evolution factors from the central fermion evolution on this window. Coherence does not alter an operator lower bound.

There is also a vacuum-only version. If $P_v(t)$ is the reference charged fast-vacuum projection, tensored with the neutral identity, the norm of the product of its incoming and transported outgoing projections is $p_n^4$. The elementary two-projection inequality gives

$$
(1-P_v(t_{n,-}))+
\mathcal U_{0,n}^*(1-P_v(t_{n,+}))\mathcal U_{0,n}
\ge(1-p_n^4)I.
\tag{9}
$$

The factor is $p_n^4$ because the modulus of the eight-copy vacuum amplitude is $(\sqrt{p_n})^8$; its squared modulus is $p_n^8$. Equation (8) additionally measures the number of particle and hole excitations.

## Exact full fermion evolution

The accepted complete-flight bounds give $|u|\le CS_n/\sqrt n$, $S_n\asymp\gamma_n^2$, and crossing duration $O_M(\gamma_n/S_n)$. On the finite-dimensional full Fock space, the norm of the quadratic lift of $uV$ is at most $C|u|$. Unitary Duhamel comparison therefore gives, uniformly at every prefix of the window,

$$
\sup_{t\in[t_{n,-},t_{n,+}]}
\|\mathcal U(t,t_{n,-})-\mathcal U_0(t,t_{n,-})\|
\le C_M\frac{\gamma_n}{\sqrt n}=:\delta_n\longrightarrow0.
\tag{10}
$$

This is a local bound for the actual $uV$ coupling. It requires neither an absolute integral over the entire escaping end nor an assumed preservation of the charged factor. It is compatible with the stronger accepted all-orders relative transport theorem.

Since $\|D_c\|=16$, replacement of the transported term in (8) costs at most $32\delta_n$. Define $c_0=16(1-\sqrt{p^*})>0$. For all sufficiently large $n$,

$$
\boxed{
D_c(t_{n,-})+
\mathcal U_n^*D_c(t_{n,+})\mathcal U_n
\ge\frac{c_0}{2}I.
}
\tag{11}
$$

Thus every normalized exact full-fermion solution, pure or mixed, obeys

$$
\max_{\epsilon\in\{-,+\}}
\langle D_c(t_{n,\epsilon})\rangle\ge\frac{c_0}{4}.
\tag{12}
$$

These are the reference instantaneous coupled occupations observed in the actual evolution. They are legitimate bounded observables even though the actual evolution mixes the reference factors.

For an intrinsic energy statement, isolate the positive and negative eigenvalues of the actual $M(t)$ with $|\lambda|>m(t)/2$. For large $n$ this selects exactly its fast rank-64 real Majorana cluster, separated from the bounded neutral spectrum. Let $\Delta_F(t)\ge0$ be the normal-ordered quadratic fast energy above its instantaneous ground, with all neutral modes left unrestricted. Its reference counterpart is

$$
\Delta_{F,0}(t)=m(t)D_u(t)+\sqrt{m(t)^2+4w(t)^2}\,D_c(t),
\tag{13}
$$

where $D_u\ge0$ sums the eight uncoupled copies. The spectral gap of order $m$ and $\|M-M_0\|\le C|u|$ give, by a finite-dimensional spectral projection and its near-identity rotation,

$$
\left\|\frac{\Delta_F-\Delta_{F,0}}{m}\right\|
\le C\frac{|u|}{m}.
\tag{14}
$$

One way to see the normalization is to rotate the separated fast subspace by $I+O(|u|/m)$, then compare its restricted matrix and its ground energy, each of which changes by $O(|u|)$. The same estimates pass to the fixed finite Clifford representation. Internal positive-fast degeneracy does not require diagonalizing individual modes.

Equations (11), (13), and (14) imply, after increasing the starting index,

$$
\boxed{
\frac{\langle\Delta_F(t_{n,-})\rangle}{m(t_{n,-})}
+\frac{\langle\Delta_F(t_{n,+})\rangle}{m(t_{n,+})}
\ge\frac{c_0}{3}.
}
\tag{15}
$$

In particular some endpoint of every late crossing has $\langle\Delta_F\rangle\ge c n$. Since the accepted survivor clock gives $m(t)\asymp\log(2+t)$, every exact full-fermion state satisfies a positive lower bound for $\limsup_{t\to\infty}\langle\Delta_F(t)\rangle/\log(2+t)$. Constants depend on the chosen survivor and fixed crossing window, not on its incoming fermion state. These observations transform covariantly with a common color gauge frame.

## Occupation throughout a crossing

The endpoint inequality has a positive-duration version. In $z=(k-k_n)/\gamma_n\in[-M,M]$, the accepted physical Floquet frames convert each coupled reference equation to

$$
i\partial_z\chi=
\bigl[\Lambda_n(z\sigma_3+\sigma_1)+R_{n,M}(z)\bigr]\chi,
\qquad \sup\|R_{n,M}\|=o_n(1).
\tag{16}
$$

In these frames the physical instantaneous $D_c$ differs in norm by $O(n^{-1})$ from the constant sum $D$ of eight copies of (5). A potentially rapid diagonal micromotion commutes with $D$ and does not affect this estimate. For a density transported by (16), let $f_n(z)=\langle D\rangle$. The diagonal $z\sigma_3$ term commutes with $D$, whereas each transverse commutator has norm at most $2\Lambda_+$. Therefore

$$
|f_n'(z)|\le16\Lambda_++o_n(1)\le L,
\qquad L:=16\Lambda_++1,
\tag{17}
$$

after increasing the starting index. This bound holds for arbitrary incoming density and correlations between copies. From (8) and the frame error, $f_n(-M)+f_n(M)\ge c_0/2$ for large $n$. At one endpoint $f_n\ge c_0/4$. With

$$
\ell=\min\left(M,\frac{c_0}{8L}\right)>0,
\tag{18}
$$

it follows from (17) that $f_n\ge c_0/8$ on the adjacent inward interval of length $\ell$. The physical-frame error and the uniform actual comparison (10) cost $o_n(1)$ in the integral. Hence

$$
\int_{-M}^M\langle D_c(t_n(z))\rangle\,dz
\ge\frac{c_0\ell}{16}>0
\tag{19}
$$

for the exact full fermion equation, for every sufficiently late crossing. The clock is uniformly linear on this fixed window:

$$
\frac{dt}{dz}
=\frac{\gamma_n}{\dot k}
=\frac{\Lambda_n}{2a_H\gamma_n}[1+o_n(1)].
\tag{20}
$$

Combining (13)–(14) and (19)–(20) gives uniform positive constants $c,C$ such that

$$
\begin{aligned}
c\gamma_n^{-1}
&\le t_{n,+}-t_{n,-}\le C\gamma_n^{-1},\\
\int_{t_{n,-}}^{t_{n,+}}\langle D_c(t)\rangle\,dt
&\ge c\gamma_n^{-1},\\
\int_{t_{n,-}}^{t_{n,+}}\langle\Delta_F(t)\rangle\,dt
&\ge c n\gamma_n^{-1}.
\end{aligned}
\tag{21}
$$

Thus the average occupation on each crossing window is bounded below. The windows occupy only an $O(\gamma_n)$ fraction of a complete flight of duration $\asymp\gamma_n^{-2}$. Equation (21) consequently does not prove a positive occupation averaged over the whole escaping time axis, convergence of occupation, or monotone production.

## Necessary coupling to an additional system

The operator inequality makes the missing nonlinear comparison quantitative. Let $\mathcal K$ be an arbitrary additional Hilbert space and suppose a normalized state on $\mathcal K\otimes F$ satisfies, on one crossing window,

$$
i\partial_t\Psi=
\bigl(H_{\mathcal K}(t)\otimes I+I\otimes H_F(t)\bigr)\Psi
+\mathcal R(t)\Psi.
\tag{22}
$$

The central $H_F$ is the exact actual full fermion Hamiltonian used in (10)–(15); $H_{\mathcal K}$ may be any self-adjoint dynamics admitting unitary propagation. Assume only that the displayed defect is norm-integrable on this window. Duhamel gives a comparison state $\Psi_0$, with the same incoming value, such that

$$
\sup_t\|\Psi(t)-\Psi_0(t)\|
\le\eta_n,
\qquad
\eta_n:=\int_{t_{n,-}}^{t_{n,+}}
\|\mathcal R(t)\Psi(t)\|\,dt.
\tag{23}
$$

The outgoing expectation of $I\otimes D_c$, whose norm is 16, differs by at most $32\eta_n$. Equation (11) therefore implies

$$
\langle D_c(t_{n,-})\rangle_\Psi+
\langle D_c(t_{n,+})\rangle_\Psi
\ge\frac{c_0}{2}-32\eta_n.
\tag{24}
$$

If a proposed state has both endpoint occupations tending to zero, then necessarily

$$
\liminf_{n\to\infty}\eta_n\ge\frac{c_0}{64}>0.
\tag{25}
$$

The same conclusion follows if its actual fast energies stay uniformly bounded, by (13)–(14) and $m\to\infty$. For a physical Schrödinger equation with $\hbar$ restored, the definition in (23) is $\eta_n=\hbar^{-1}\int\|\mathcal R\Psi\|dt$.

This is a necessary cost for the normal Yukawa variation and every other interaction placed in $\mathcal R$. It allows entanglement and arbitrary additional bosonic evolution from the outset. It rules out an approximation that keeps the fast energy bounded while making the cumulative noncentral fermion coupling vanish on every late crossing. A merely small instantaneous coefficient is insufficient because the crossing duration diverges.

## Spectral scope

The new result is a uniform coherent-state excitation inequality for the actual prescribed-background fermion dynamics, with a local nonlinear defect threshold. It neither replaces the exact moving reference by a diagonal phase nor needs to determine all inter-crossing phases. The existing bosonic hyperbolicity and local-decay result remain independent constraints.

To turn (25) into an obstruction for an actual finite-energy BFSS state, one would still have to realize a physical quantum tube on this survivor, prove that its total energy controls the chosen fast excitation, and estimate its complete $\mathcal R$ in the state-dependent norm (23). The normal Yukawa variation, higher bosonic terms and gauge-slice corrections are not bounded here by a summable error. The original higher-rank positive-point-spectrum assertion remains unresolved.
