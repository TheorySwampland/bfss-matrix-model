# Radiation Clifford action

Date: 2026-10-12. Status: exact channel algebra and its consequence for the actual amplitude intertwiner, using the physical charge transport and exterior amplitude construction of this batch. The threshold differential intertwiner below is a channel-model statement. These deductions have not been independently reviewed.

## Result

The sixteen charges act on a physical incoming or outgoing $2+1$ amplitude of internal energy $e$ and relative momentum $p=\sigma k_e\omega$ by

$$
Q_\alpha^\sigma(e,\omega)
=q_\alpha(e)\otimes1
+\sigma k_eP_2\otimes(\Gamma\cdot\omega)_{\alpha\beta}\theta_\beta,
\qquad k_e=\sqrt{2(E-e)},\quad\sigma=\pm1.
\tag{1}
$$

Here $P_2$ is internal fermion parity, $\{\theta_\alpha,\theta_\beta\}=\delta_{\alpha\beta}$, and the source normalization is $q_\alpha(e)^2=e$. Thus

$$
\{Q_\alpha^\sigma,Q_\beta^\sigma\}=2E\delta_{\alpha\beta},
\qquad c_\alpha^\sigma=E^{-1/2}Q_\alpha^\sigma.
\tag{2}
$$

The radiation map is an intertwiner for these Clifford actions. Its charge orbit is redundant: a vector has zero radiation if and only if every vector in its entire sixteen-charge orbit has zero radiation. Supersymmetry fixes a universal factor of $256$ in any invariant kernel; it does not force the reduced radiation map to be nonzero or injective.

## Convention and source

Use the actual amplitude and optical normalization in [distorted exterior matching](distorted-exterior-matching.md), the exact normalized charges in [superspin route](superspin-route.md), and the recoupling and color convention of [low-rank superspin channel](low-rank-superspin-channel.md). The signed first-order comparison, rather than only its square, is available in [normalized charge transfer](normalized-charge-transfer.md).

Write $\mathscr K_e=\ker(H_2-e)$ for a complete internal eigenspace and $F_{\rm rel}=44\oplus84\oplus128$ for the relative fermion module. An individual ordinary Spin(9) constituent of $\mathscr K_e$ need not be preserved by $q_\alpha(e)$: the whole charge multiplet must be retained. The finite high-angular channel construction selects finitely many contributing internal eigenvalues and angular components. Formula (1) is stated before such a projection, so it never replaces an internal charge by its compression to a noninvariant ordinary component.

On the graded product, the relative fermions are $\widetilde\theta_\beta=P_2\otimes\theta_\beta$. The channel differential charge is

$$
D_\alpha^{\rm ch}=q_\alpha\otimes1
-i(\Gamma^j)_{\alpha\beta}\widetilde\theta_\beta\partial_{y_j}.
\tag{3}
$$

The internal and relative terms anticommute. On an open wave $r^{-4}e^{\sigma ik_er}f^\sigma_e(\omega)$, its radial derivative gives (1); differentiation of $r^{-4}$ and of the angular amplitude gives one smaller inverse power of $r$. The same leading action holds with the centrifugal Hankel normalization used by the actual exterior construction.

For the actual physical maps, let $\mathcal A_E^\sigma\Psi$ denote the leading amplitude of a physical solution. The physical charge transport must first put $D_\alpha\Psi$ in the corresponding solution class. The signed first-order slice identity, with its vanishing far-field remainder, then gives the exact coefficient identity

$$
\boxed{\quad
\mathcal A_E^\sigma(D_\alpha\Psi)
=Q_\alpha^\sigma\mathcal A_E^\sigma\Psi.
\quad}
\tag{4}
$$

This identifies the action at infinity; the domain/solution-class assertion is supplied by physical Cauchy transport and is not inferred from the formal algebra (2). Multiplying each open amplitude by $\sqrt{k_e/2}$ to obtain the optical flux normalization leaves (4) unchanged, since the charges preserve $e$ and $k_e$.

## Incoming and outgoing action

Let $P_{\rm rel}$ be relative fermion parity. At the same position direction $\omega$,

$$
Q_\alpha^-(e,\omega)
=P_{\rm rel}Q_\alpha^+(e,\omega)P_{\rm rel}
=Q_\alpha^+(e,-\omega).
\tag{5}
$$

Both relative parity and antipodal pullback therefore identify the incoming Clifford module with the outgoing one. An actual scattering map, whenever expressed on these amplitudes, satisfies

$$
Q_\alpha^+S(E)=S(E)Q_\alpha^-.
\tag{6}
$$

After either identification in (5), this is an ordinary Clifford commutation relation. It says nothing about a possible additional radiation-free point-spectrum module.

For $e>0$ and $t=E-e>0$, set $a_\alpha=q_\alpha/\sqrt e$ and $b_\alpha^\sigma=\sigma\sqrt2(\Gamma\cdot\omega)_{\alpha\beta}\widetilde\theta_\beta$. Then

$$
c_\alpha^\sigma=\sqrt{e/E}\,a_\alpha+\sqrt{t/E}\,b_\alpha^\sigma.
\tag{7}
$$

The two Clifford families anticommute. With $K_\sigma=\frac12\sum_\alpha a_\alpha b_\alpha^\sigma$ and $\cos\phi=\sqrt{t/E}$, $\sin\phi=\sqrt{e/E}$,

$$
e^{\phi K_\sigma}b_\alpha^\sigma e^{-\phi K_\sigma}=c_\alpha^\sigma,
\qquad
e^{\phi K_\sigma}a_\alpha e^{-\phi K_\sigma}
=\sqrt{t/E}\,a_\alpha-\sqrt{e/E}\,b_\alpha^\sigma.
\tag{8}
$$

This is the exact active/spectator recoupling. There is no energy correction. For $e=0$, the internal charges vanish and the relative factor alone supplies the active Clifford module.

## Ordinary and superspin support

Before recoupling, the ordinary amplitude representation is

$$
\mathscr R_E^\sigma
=\bigoplus_{e<E}\mathscr K_e\widehat\otimes F_{\rm rel}\otimes L^2(S^8).
\tag{9}
$$

Its unweighted and flux-weighted versions have the same representation. A charge transforms as the Spin(9) spinor, so a single ordinary type is generally not charge invariant. In contrast an exact superspin type is charge invariant; its ordinary support is the finite representation $F\otimes V_\lambda$, with $F=44\oplus84\oplus128$. This explains why a full charge orbit can be kept inside the exterior theorem's ordinary support when $\lambda_3>6$.

In the free-active frame of the low-rank note, removal of the total active Clifford module gives the channel multiplicity representation

$$
\mathscr N_E\simeq\bigoplus_{e<E}\mathscr K_e^{\rm ordinary}\otimes L^2(S^8).
\tag{10}
$$

If $m_e(\mu)$ is the multiplicity of $V_\mu$ in $\mathscr K_e^{\rm ordinary}$, the open reduced multiplicity in superspin $\lambda$ and conjugation sign $\chi$ is exactly

$$
n_{\lambda,\chi}(E)
=\sum_{e<E}\
\sum_{\substack{\mu,\ell\ge0\\\eta(-1)^\ell=\chi}}
m_e(\mu)\,
\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
\bigl(V_\lambda,V_\mu\otimes V_{(\ell,0,0,0)}\bigr).
\tag{11}
$$

Here $\eta$ is the fixed fast-line sign convention. The sum is finite in the fixed high-angular setting. Every summand obeys $\mu_2\ge\lambda_3$. Threshold energies $e=E$ and closed energies $e>E$ contribute nothing to (11) or to the positive radiation Gram matrix.

## Threshold action

At $p=0$ and fixed $E=e>0$, the symbol is $Q_\alpha(0)=q_\alpha(e)\otimes1$. A threshold multipole has a nonzero derivative term, but that term lowers its radial order and does not make it radiative.

Write a decaying harmonic multipole in nine relative dimensions as

$$
h_\ell(y)=r^{-2\ell-7}H_\ell(y)=r^{-\ell-7}Y_\ell(\omega),
$$

where $H_\ell$ is homogeneous and harmonic. The polynomial

$$
H_{\ell+1,j}=y_jH_\ell-\frac{r^2}{2\ell+7}\partial_jH_\ell
$$

is homogeneous harmonic of degree $\ell+1$, and

$$
\partial_jh_\ell=-(2\ell+7)r^{-2\ell-9}H_{\ell+1,j}.
\tag{12}
$$

Thus $D_\alpha^{\rm ch}(h_\ell v)$ has leading term $\sqrt e\,h_\ell a_\alpha v$ and only degree-$\ell+1$ relative-derivative descendants, one inverse power smaller. Since $a_\alpha$ is invertible, a nonzero leading coefficient stays nonzero. The norm is

$$
\|h_\ell v\|_{r>R}^2
=\frac{R^{-2\ell-5}}{2\ell+5}\|Y_\ell\|^2\|v\|^2.
\tag{13}
$$

All these tails and their charge descendants are square-integrable. A finite sum of decaying harmonic multipoles has exactly zero integrated radial Schrödinger flux: different degrees are orthogonal on $S^8$, and each same-degree radial logarithmic derivative is real.

There is an exact finite intertwiner on this harmonic channel-model space. Put $d_\alpha=-i\Gamma^j_{\alpha\beta}\widetilde\theta_\beta\partial_j$ and $B=\sum_\alpha a_\alpha d_\alpha$. On harmonic functions,

$$
[B,a_\beta]=-2d_\beta,\qquad [B,d_\beta]=0,\qquad B^{17}=0.
$$

Consequently

$$
\mathcal T_0=e^{-B/(2\sqrt e)}
=\sum_{j=0}^{16}\frac{(-B/(2\sqrt e))^j}{j!},
\qquad
D_\alpha^{\rm ch}\mathcal T_0
=\mathcal T_0\sqrt e\,a_\alpha.
\tag{14}
$$

It dresses a harmonic tail by finitely many more rapidly decaying harmonic descendants and preserves its leading coefficient. This supplies a concrete full Clifford multiplet of radiation-free model tails. It is not an exact intertwiner for the interacting BFSS exterior.

For an internal superspin $\kappa$, the internal-active frame at $p=0$ has spectator representation $V_\kappa\otimes F_{\rm rel}\otimes V_{(\ell,0,0,0)}$. Its physical product-convention color sign is $\eta\epsilon(-1)^\ell$, where $\epsilon$ is relative fermion parity. The relative derivative flips both $\epsilon$ and the harmonic parity, preserving the sign. The direction-dependent free-active frame in (10) must not be identified with this threshold multipole frame degree by degree; in particular its plain orbital parity rule cannot be copied to an untransformed threshold coefficient.

## Charge-orbit redundancy and reduced rank

Let $\mathscr S_E$ be a physical solution or Cauchy-data space invariant under all normalized charges and the exact symmetries, and let $T:\mathscr S_E\to\mathscr R_E^+$ be the flux-normalized radiation map. The domain metric must make the transported charges self-adjoint; for reconstructed eigenvectors it is the physical reconstruction Gram metric. The intertwining identity is

$$
Tc_\alpha=c_\alpha^+T.
\tag{15}
$$

For every Clifford word $c_I$,

$$
Tc_I=c_I^+T,\qquad
\|Tc_Ix\|^2=\|Tx\|^2.
\tag{16}
$$

Thus even summing all $2^{16}$ word tests gives only $2^{16}\|Tx\|^2$. If $Tx=0$, the whole charge orbit is dark. Repeating the test on all sixteen charges supplies no independent positivity.

Since $\mathrm{Cl}_{16}(\mathbb C)=M_{256}(\mathbb C)$, invariant spaces factor as $\mathscr S_E=F\otimes\mathscr K_E$ and $\mathscr R_E^+=F\otimes\mathscr N_E$, with

$$
T=I_F\otimes t_E.
\tag{17}
$$

After fixing superspin and conjugation, Schur's lemma further gives

$$
\mathscr S_{E,\lambda,\chi}=F\otimes V_\lambda\otimes K_{E,\lambda,\chi},
\qquad
T_{\lambda,\chi}=I_F\otimes I_{V_\lambda}\otimes t_{E,\lambda,\chi}.
\tag{18}
$$

The precise reduced exclusion condition is

$$
\ker t_{E,\lambda,\chi}=0,
\quad\text{equivalently}\quad
\operatorname{rank}t_{E,\lambda,\chi}=\dim K_{E,\lambda,\chi}
\tag{19}
$$

when this invariant source space is finite-dimensional. A necessary condition is $\dim K_{E,\lambda,\chi}\le n_{\lambda,\chi}(E)$. The kernel and rank of $T$ multiply those of $t$ by $256\dim V_\lambda$. Symmetry allows any reduced rank, including zero. For example $t=(I_r\ \ 0)$ on $\mathbb C^r\oplus\mathbb C^b$ obeys every intertwining requirement and has a dark multiplicity space of dimension $b$.

For the concrete finite core matrices, the known exact condition remains $T_E|_{\ker A_E}$ injective, as stated in [finite core radiation matrix](finite-core-radiation-matrix.md). An arbitrary compact-boundary Schur coordinate space and its Hermitian kernel $\ker A_E$ are not automatically invariant Clifford modules. Equations (17)–(19) apply only after physical charge transport establishes such a structure on the relevant space; one cannot impose them on raw Schur coordinates by counting channel labels. The actual joint matching kernel does inherit the full charge action through reconstruction, and every nonzero exact superspin-$\lambda$ eigenkernel therefore contains a complete $256\dim V_\lambda$ multiplet. That multiplicity statement leaves its existence and the reduced radiation rank undetermined.
