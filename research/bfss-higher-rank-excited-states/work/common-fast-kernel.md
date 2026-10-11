# Common fast kernel

Research date: 2026-10-12. Scope: an exact obstruction to lifting an internal SU(2) state through a common supersymmetric fast vacuum. The original all-rank point-spectrum assertion remains unresolved. The algebraic deduction below is new and remains subject to review; it is not an absence theorem for the full Hamiltonian.

## Result

For the exact frozen fast charges $E_v(b)$ of the supplied threshold paper, with separated spectral windows in the slice direction $e$, one has

$$
\boxed{\quad
\bigcap_{\alpha=1}^{16}\ker_{L^2}E_{v_\alpha}(b)\ne\{0\}
\quad\Longleftrightarrow\quad
[b_i,b_j]=0\quad\text{for all }i,j.
\quad}
$$

Here the fast Hilbert space includes the off-block fermions and is restricted to the central-torus-neutral space, exactly as in the supplied paper. The common kernel in the commuting case is the usual even one-dimensional oscillator vacuum. Necessity does **not** assume that the candidate vector is Gaussian.

This distinguishes two statements in [the supplied fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), Lemma `lem:fast-line`. Each *individual* charge has an even rank-one fast kernel throughout a neighborhood of the scalar-block locus, including noncommuting blocks. Those sixteen lines have a common nonzero vector precisely on the commuting locus. Thus the one-charge kernel persistence cannot provide an exact common supersymmetric fast factor for an internal SU(2) excited state.

The source version is OpenAI/math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Its exact slice and charge formulas are used as authorized by [input/README.md](../input/README.md), without a new audit of that paper.

## Frozen operator

Use the real bracket $[X,Y]=(XY-YX)/i$ and the trace metric. For a partition with at least two blocks, let

$$
\mathfrak k_0=\left(\bigoplus_a\mathfrak u(n_a)\right)\cap\mathfrak{su}(N),
\qquad
\mathfrak n=\mathfrak k_0^\perp,
\qquad
K_i=\operatorname{ad}(b_i)|_{\mathfrak n}.
$$

Each $K_i$ is real skew. Fix $b$ in a chart where $K_e$ is invertible. The fast coordinate has $t_e=0$, and the linearized bracket is

$$
F_{ij}(t)=K_it_j-K_jt_i.
$$

The exact formula `fast:E-coordinate` can be written

$$
E_v=\sum_i\theta_f(\gamma^iv)\cdot P_i
-\sum_{i<j}\theta_f(\gamma^{ij}v)\cdot F_{ij}(t),
$$

where $P_r=p_{t_r}$ for $r\ne e$, while

$$
P_e^A=-\sum_r\langle[w_A,b_r],p_{t_r}\rangle,
\qquad
w_A=-K_e^{-1}n_A.
$$

At fixed $b$, all $P_i$ are constant-coefficient linear combinations of the fast derivatives. This includes the complete longitudinal momentum substitution; no perpendicular-slice approximation is made.

Write the operator as $E_v=\sum_a\theta_aU_a(v)$, where $a$ combines the fast color and fermion spin indices. Every $U_a(v)$ is scalar and linear in $(p_t,t)$, and the CAR give

$$
E_v^2
=\frac12\sum_aU_a(v)^2
+\frac14\sum_{a,b}[\theta_a,\theta_b][U_a(v),U_b(v)].
$$

The second term is a finite fermion matrix independent of $t$ and $p_t$, since the commutator of two linear phase-space functions is constant.

## Four-form obstruction

For four distinct spatial indices, put $\Gamma_{ijkl}=\gamma^i\gamma^j\gamma^k\gamma^l$. These real symmetric matrices, together with gamma ranks zero and one, form a basis of the symmetric spin matrices. They satisfy

$$
\operatorname{Tr}(\Gamma_I\Gamma_J)=16\delta_{IJ}
$$

for ordered increasing four-indices $I,J$. The kinetic scalar part of $E_v^2$ has only gamma rank zero. The mixed kinetic/bracket scalar part has only gamma rank one: symmetrizing the product of a rank-one and a rank-two gamma removes the rank-three term. This remains true after the exact longitudinal substitution because it changes color coefficients, not gamma ranks. Hence the four-form coefficient has no differential part.

The bracket-square contribution to that coefficient is the real homogeneous quadratic polynomial

$$
q_{ijkl}(t)=
-\left(
\langle F_{ij},F_{kl}\rangle
-\langle F_{ik},F_{jl}\rangle
+\langle F_{il},F_{jk}\rangle
\right).
$$

Let $E_\alpha=E_{v_\alpha}$ for an orthonormal real spin basis. Polarization gives the exact operator identity

$$
\boxed{\quad
\frac1{32}\sum_{\alpha,\beta}
(\Gamma_I)_{\alpha\beta}\{E_\alpha,E_\beta\}
=q_I(t)\mathbf1+M_I(b),
\quad}
$$

where $M_I(b)$ is a constant Hermitian matrix on the finite fast Clifford module. Its explicit entries are unnecessary for the obstruction. The coefficient $1/32$ follows from $E_v^2=\frac12\sum_{\alpha,\beta}v_\alpha v_\beta\{E_\alpha,E_\beta\}$ and the displayed trace normalization.

Suppose $\psi$ is a common $L^2$ kernel vector. Applying the differential identity distributionally gives

$$
(q_I(t)\mathbf1+M_I(b))\psi(t)=0.
$$

There is no need to assume a product form or membership in an a priori squared-operator domain: $E_\beta\psi=0$ distributionally, so applying any $E_\alpha$ still gives zero. Diagonalize the finite matrix $M_I$. Each component of $\psi$ must be supported on a level set $q_I(t)=-m$ of a matrix eigenvalue $m$. A nonconstant real polynomial has level sets of Lebesgue measure zero. Therefore a nonzero $L^2$ common kernel vector forces every $q_I$ to be constant. Homogeneity then forces $q_I\equiv0$.

Fix any distinct $i,j$. There are two distinct transverse spatial indices $k,l$, different from $i,j$ and $e$, because there are nine spatial directions. Set only $t_k=u$ and $t_l=w$ nonzero. Up to the harmless sign used to order $i,j,k,l$, the preceding polynomial becomes

$$
q_{ijkl}(t)=-\langle u,[K_i,K_j]w\rangle.
$$

This also holds if $i=e$ or $j=e$: one still has $t_e=0$. Consequently

$$
[K_i,K_j]=0\quad\text{for every }i,j.
$$

Since $\mathfrak k_0$ preserves $\mathfrak n$, the representation identity gives

$$
[K_i,K_j]=\operatorname{ad}([b_i,b_j])|_{\mathfrak n}.
$$

The complete off-block representation detects every block commutator. Indeed, if a block-diagonal matrix $C$ acts trivially on every $\operatorname{Hom}(\mathbb C^{n_b},\mathbb C^{n_a})$, then $C_aT=TC_b$ for every rectangular matrix $T$. Every $C_a$ is the same scalar matrix. When $C=[b_i,b_j]$, each block has trace zero, so that scalar vanishes. This proves necessity.

## Commuting converse

If all $b_i$ commute, diagonalize them simultaneously inside each block. Every real two-dimensional off-block root plane then has a joint separation vector $\lambda\in\mathbb R^9$, with $\lambda_e\ne0$ by spectral-window separation. Apply the constant linear change from the $e$-slice to the slice perpendicular to $\lambda$ on that plane, including its constant positive measure factor.

The resulting plane has the standard sixteen-real-coordinate oscillator and thirty-two real fermions described in the supplied proof of `lem:fast-line`. Its positive Gaussian times filled-eight/empty-eight fermion vacuum has zero central color charge and is annihilated by every $E_v$. Tensoring over all cross-block root planes produces a common neutral even vector. The spin-basis average $\frac1{16}\sum_\alpha E_\alpha^2$ is the sum of these supersymmetric oscillator Hamiltonians: the angular terms proportional to $v_\alpha^t\gamma^jv_\alpha$ average to zero because $\operatorname{Tr}\gamma^j=0$. That average has a unique zero vector. Hence the common kernel is one-dimensional.

Within the local neighborhood used by the supplied paper, uniqueness also follows immediately because the common kernel is contained in the individual rank-one kernel of any fixed $E_v$.

## Quantitative compatibility criterion

The individual gaps provide a finite-dimensional criterion for a strictly positive frozen fast energy. On a compact subchart of the supplied neighborhood, choose normalized sections $\chi_\alpha(b)$ of the sixteen individual kernel lines and a common constant $g>0$ such that

$$
E_\alpha(b)^2\ge g\bigl(1-P_\alpha(b)\bigr),
\qquad
P_\alpha=|\chi_\alpha\rangle\langle\chi_\alpha|.
$$

Set $G_{\alpha\beta}(b)=\langle\chi_\alpha(b),\chi_\beta(b)\rangle$. Its eigenvalues are independent of the phase choices. Since the nonzero spectra of $\sum_\alpha P_\alpha$ and the $16$-by-$16$ Gram matrix $G$ agree,

$$
\frac1{16}\sum_\alpha E_\alpha(b)^2
\ge g\left(1-\frac{\lambda_{\max}(G(b))}{16}\right)\mathbf1.
$$

The Gram matrix has trace $16$, and $\lambda_{\max}(G)=16$ precisely when all sixteen lines coincide. The common-kernel theorem therefore makes the displayed lower bound strictly positive at every noncommuting $b$. This quantifies an exact failure of simultaneous fast supersymmetry using only the individual vacua and their spectral gaps. It need not stay uniformly positive when $b$ approaches the commuting locus, and it is not a lower bound for the full Hamiltonian after slow-fast cross terms are restored.

## Consequence for an internal excited state

Consider a cluster partition containing a block of size at least two. The pairwise commuting locus in its internal nine-matrix coordinate space is a proper real algebraic subset and has Lebesgue measure zero. Therefore the direct-integral condition

$$
E_{v_\alpha}(b)\Psi(b,\cdot)=0
\quad\text{for every }\alpha\text{ and almost every }b
$$

forces $\Psi=0$ in the full slice $L^2$ space. Tensoring an arbitrary slow Clifford module does not change this conclusion. In particular, a nonzero internal SU(2) wavefunction cannot be lifted into an exact simultaneous fast-vacuum subbundle over its ordinary coordinate support.

The relevant obstruction is explicitly quadratic in the internal noncommutativity. At scalar centers write $b_i=c_i+\delta B_i$, with block-traceless $B_i$. Then

$$
[K_i,K_j]=\delta^2\operatorname{ad}([B_i,B_j])|_{\mathfrak n},
$$

and on the two-coordinate test above,

$$
q_{ijkl}(t)=-\delta^2\langle u,
\operatorname{ad}([B_i,B_j])w\rangle.
$$

This is an exact nonzero charge-algebra coefficient at finite separation; it is not an estimated decay width. The fact that it vanishes in the infinite-separation limit explains why asymptotic channel constructions can use the scalar-center vacuum without producing an exact invariant factor. No lower bound on radiation of a full eigenstate follows from this coefficient alone.

## Radial failure of a vacuum bundle

There is a second obstruction even when all frozen blocks are scalar and a common fast vacuum exists. The bundle of these vacua is generally not a reducing subspace for the full Hamiltonian.

For two scalar clusters of sizes $n_1,n_2$, fix their relative direction and write $r>0$ for their separation. In flat slice measure the bosonic fast vacuum is

$$
\phi_r(q)=\left(\frac r\pi\right)^{d/4}e^{-r|q|^2/2},
\qquad d=16n_1n_2.
$$

The fast fermion vacuum is independent of $r$ at this fixed direction. For the normalized product $\chi_r$ one has

$$
\partial_r\chi_r=
\left(\frac{d}{4r}-\frac{|q|^2}{2}\right)\chi_r,
\qquad
\langle\chi_r,\partial_r\chi_r\rangle=0,
\qquad
\|\partial_r\chi_r\|^2=\frac{d}{8r^2}
=\frac{2n_1n_2}{r^2}.
$$

The trace-metric reduced mass is $\mu=n_1n_2/(n_1+n_2)$. The radial principal part of the kinetic energy is $-\frac1{2\mu}\partial_r^2$. Its action on a section $\chi_rf(r)$ has the off-vacuum term

$$
-\frac1\mu(\partial_r\chi_r)f'(r).
$$

This coefficient cannot vanish for all smooth radial amplitudes. In the exact $e$-slice the eliminated longitudinal momentum contains transverse slow derivatives but no derivative of the center coordinate $b_e$; hence there is no mixed second-order term that cancels this coefficient. Density conjugation contributes scalar radial terms, which likewise do not remove it. Thus the fiberwise vacuum projection $P(r)=|\chi_r\rangle\langle\chi_r|$ fails the necessary first-order commutator condition $[h_N,P]=0$.

The calculation rules out the *whole uncorrected vacuum bundle* as an exact reducing subspace. It does not rule out special amplitudes with coupled excited-fast components, corrected nonlocal projections, or embedded eigenvectors of the full operator. The displayed norm is also not claimed to be the full effective inverse-square potential; other compressed terms and virtual excitations contribute to that separate quantity.

## Scope for the next route

The regular block SU(2) lift fails as an exact common-fast-kernel construction. The principal SU(2) embedding is not a separated-block chart of this type; the supplied slice formula does not justify silently transplanting the theorem to that different decomposition. The algebra nevertheless identifies a concrete condition any proposed transverse supersymmetric reduction must confront: off-block curvature generates a four-form multiplication obstruction in the frozen charge anticommutator.

An actual positive-energy eigenvector satisfies no condition requiring every fast charge to vanish separately. Slow and fast terms of the full charge can cancel, and the full sixteen-charge algebra restores the contributions omitted by freezing the slow variables. Accordingly this note neither proves absence of an exact higher-rank lift with infinitely many transverse components nor excludes embedded point spectrum.

The remaining viable target is an exact intertwiner or nonlocal reducing projection that includes those components and controls every open channel. The individual rank-one projections $P_v(b)$ from the threshold paper, or their finite-order reduced-inverse corrections, do not already supply such an object.
