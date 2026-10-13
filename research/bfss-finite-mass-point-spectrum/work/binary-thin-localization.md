# Unfiltered localization inside a thin binary tube

## Result

The physical low spectral subspace has exponentially small norm in an interior thin binary tube, with the entire fast fiber retained. The proof combines the principal low-occupation observation with the actual occupation form estimate, a local fast moment, and a nested scalar IMS argument at the operator-norm level. It neither compresses the Hamiltonian by a fast projection nor assumes an equation with a single spectral energy.

Write $N=n+m$, $M=nm$, $E=b/(2N)$, and $\Pi=\mathbf1_{[0,E]}(H_N)$. Work in the exact ordered binary slice, with its chart unitary $U$, and fix the small absolute operator width $a_0$ used in [the principal observation](binary-principal-observation.md). For a slow annulus $d\in[d_0,2d_0]$, let the outer slow region $\Omega$ satisfy

$$
|u_e|^2<c_e^2/16,\qquad
|b_\perp|^2<M/(4d),\qquad
\left(\sum_i\|u_i\|_{\rm op}^2\right)^{1/2}<a_0d,
\qquad c_e=\sqrt{M/N}\,d.
\tag{1}
$$

The full internal operator condition is additional to the two trace conditions. Taking the separation constant sufficiently large makes the transverse center angle small as well, since

$$
|c_\perp|/c_e\le\frac{\sqrt N}{2d^{3/2}}.
\tag{2}
$$

Let $D\Subset\Omega$ be obtained by fixed multiplicative shrinkage of all three bounds in (1) and by a fixed shrinkage of the annulus. For example, one can halve each radius and use $d\in[5d_0/4,7d_0/4]$ for the inner annulus. More generally, it suffices to have the nested cutoffs constructed below with fixed slack in each defining inequality. The ordered chart contains these cutoffs and a slightly enlarged longitudinal support; no separation between eigenvalues inside either child is required.

There are constants $C_*,c,C>0$, independent of the split and $d_0$, such that, for fixed $b>0$ and all sufficiently large $N$,

$$
\boxed{
d_0^3\ge C_*N
\quad\Longrightarrow\quad
\|\mathbf1_D U\Pi\|^2
\le C\exp\!\left[-c\min\{M,d_0^3\}\right].
}
\tag{3}
$$

The characteristic function in (3) acts only on the slow variables. There is no fast-coordinate or fast-occupation cutoff in the event. All fermionic states, rotation types, and parities remain included. Since $M\ge N-1$, the bound is at least exponentially small in rank. At balanced separation $d_0^3\asymp N$, this argument gives an exponent of order $N$, rather than order $M\asymp N^2$.

This twenty-eighth-batch derivation is pending independent review. It closes the slow IMS and form-domain step left open in [the principal observation](binary-principal-observation.md#localization-interface). It concerns a specified thin tube and does not provide a cover of wider child backgrounds or resolve the original point-spectrum question.

## Local form input

All constants below may depend on the fixed tube width and collar fractions, but not on $n,m,d_0$. Set

$$
\lambda=N/d_0^3,\qquad
\delta^2=2e^{-c_bN^2}+2e^{-M/50}.
\tag{4}
$$

The actual annihilation factorization and child-curvature absorption in [the binary background calculation](binary-background-band.md#absolute-width-complement) retain the nonnegative bosonic excitation form. On the slow Dirichlet core in $\Omega$ they give

$$
q_H[w]\ge a H_B^{\rm pr}[w]-C\lambda Md_0\|w\|^2,
\qquad a>0.
\tag{5}
$$

Here the center kinetic form, the child Hamiltonians with positive coefficients, the fast fermion excitation, and the quartic potential have been dropped. All fast occupations and all slow derivatives are still allowed. The principal Gaussian precision obeys $R_b\asymp d_0I$, and consequently

$$
H_B^{\rm pr}\ge c d_0\mathcal N_{R_b},\qquad
|t|^2\le C d_0^{-2}H_B^{\rm pr}+CM/d_0.
\tag{6}
$$

The second inequality is a fiberwise quadratic-form inequality. It follows either directly from $\mathcal N_{R_b}$ or by bounding its coordinate part. No finite-occupation assumption enters it.

For $P_b=\mathbf1_{[0,\lfloor M/1000\rfloor]}(\mathcal N_{R_b})$, the principal observation proves

$$
\|P_b\chi U\Pi\|^2\le\delta^2
\tag{7}
$$

for every slow multiplier $0\le\chi\le1$ supported in $\Omega$. Choose $C_*$ so large that the scalar error in (5) is a small fixed fraction of the occupation threshold. Combining (5)--(7) gives

$$
q_H[\chi U\psi]\ge
\Lambda\|\chi U\psi\|^2-C\Lambda\delta^2\|\psi\|^2,
\qquad \Lambda=c_*Md_0,
\tag{8}
$$

for $\psi\in\operatorname{Ran}\Pi$, once local form membership is established. The positive constant $c_*$ is fixed and may be small. This is a coercive inequality on localized physical low-band vectors, not a whole-chart Dirichlet gap: the error estimate (7) uses the parent spectral projection.

## Physical cutoff metric

For a slow real multiplier $\chi(b)$, the exact missing-momentum square gives

$$
|\nabla_{\rm phys}\chi|^2
=|\partial_b\chi|^2+|B\partial_{b_\perp}\chi|^2,
\qquad B=\mathcal L_t.
\tag{9}
$$

The inverse longitudinal cross operator has norm $O(d_0^{-1})$. The trace-metric commutator inequality therefore gives

$$
\|B\|\le C|t|/d_0,\qquad
|\nabla_{\rm phys}\chi|^2
\le C|\partial_b\chi|^2(1+|t|^2/d_0^2).
\tag{10}
$$

The constant does not acquire a factor of the number of matrix entries: the bound is an operator norm of the commutator map, rather than a sum over its columns. Purely longitudinal multipliers have exactly their Euclidean gradient.

Suppose $|\partial_b\chi|\le L$ and a slow multiplier $\widehat\chi$ equals one on the derivative support of $\chi$, with both supports inside $\Omega$. Equations (5), (6), and (10) imply the collar estimate

$$
\frac12\int |\nabla_{\rm phys}\chi|^2|f|^2
\le L^2\left(A\|\widehat\chi f\|^2+B_0q_H[\widehat\chi f]\right),
\tag{11}
$$

where one can take

$$
A=C(1+M/d_0^3),\qquad B_0=C d_0^{-4}.
\tag{12}
$$

Indeed, (5) bounds $H_B^{\rm pr}$ by $Cq_H+C\lambda Md_0\|\cdot\|^2$. Substituting this in (6), and then dividing the moment by $d_0^2$, yields the $d_0^{-4}$ form coefficient and the $M/d_0^3$ norm coefficient. The factor $\lambda$ is bounded by the fixed small separation choice. In (11), $q_H$ is the original nonnegative physical form, expressed in the exact slice.

## Local moment and domain

The following auxiliary construction makes (11) applicable without a global fast moment assumption. Choose a longitudinal multiplier $\eta_e(b_e)$ that is one on the longitudinal projection of $\overline\Omega$ and supported in a slightly larger longitudinal region with

$$
g\ge cd_0,\qquad |b_e|\le C\sqrt N\,d_0,
\qquad |\partial_{b_e}\eta_e|\le C/d_0.
\tag{13}
$$

Such a multiplier can be built from the center annulus and the longitudinal operator-width gate. The child operator norms are Lipschitz in the trace metric, with constants independent of matrix dimension. The normalized center-separation gradient is $\sqrt{N/M}$, which is bounded because $M\ge N-1$. Thus smoothing with fixed slack gives (13). Averaging over the residual compact gauge group preserves its bounds. This construction controls only the cross-block gap; repeated eigenvalues inside a child are permitted.

Put $W=C\sqrt{M/d_0}$, with the fixed constant large enough to contain the transverse slow projection of $\Omega$, and set

$$
\eta(b,t)=\eta_e(b_e)\,
g_0\!\left(\frac{|b_\perp|}{\sqrt{W^2+|t|^2}}\right),
\tag{14}
$$

where $g_0=1$ on $[0,1]$, vanishes on $[2,\infty)$, and has bounded derivative. Then $\eta=1$ on the full fast fiber over $\Omega$. On its support,

$$
|b_\perp|\le2W+2|t|,\qquad
r\le C\sqrt N\,d_0+CW+C|t|.
\tag{15}
$$

For a general multiplier depending on both $b_\perp$ and $t$, the reconstructed gradient is $A_b\partial_t\eta+B\partial_{b_\perp}\eta$, with $\|A_b\|\le C|b_\perp|/d_0$ and $\|B\|\le C|t|/d_0$. Differentiating (14), using $|b_\perp|\asymp\sqrt{W^2+|t|^2}$ on the derivative support, gives

$$
|\nabla_{\rm phys}\eta|^2
\le C(W^{-2}+d_0^{-2})
\le CS,\qquad S=d_0/M+d_0^{-2}.
\tag{16}
$$

For example, $|\partial_t g_0|\le C|t|/(W^2+|t|^2)$ and $|\partial_{b_\perp}g_0|\le C/(W^2+|t|^2)^{1/2}$. Each reconstructed term is therefore bounded by $C/d_0$. This estimate uses no small transverse operator width on the enlarged wedge.

The $e$-transverse curvature squares have orthogonal block-diagonal and off-block parts. Hence the actual quartic potential satisfies

$$
V\ge\frac12g^2|t|^2\ge cd_0^2|t|^2
\tag{17}
$$

on the enlarged longitudinal support, regardless of the other slow variables. Use the established full Yukawa bound $\|F(X)\|\le CN^{3/2}r$ from [the interior estimate](interior-escape.md). Equations (15), (17), and scalar square completion give on the wedge

$$
H_N\ge cd_0^2|t|^2
-C\left(N^2d_0+N^{3/2}W+N^3/d_0^2\right)
\ge cd_0^2|t|^2-CN^2d_0.
\tag{18}
$$

For the last inequality, $M\le N^2/4$ and $d_0^3\ge C_*N$ imply both $N^{3/2}W\le CN^2d_0$ and $N^3/d_0^2\le CN^2d_0$.

Apply scalar IMS to $\eta\tau_R(t)U\psi$, where $\tau_R$ is a smooth radial fast cutoff, equal to one for $|t|\le R$ and zero for $|t|\ge2R$. These are compactly supported slice multipliers. On the wedge, $|b_\perp|\le C(W+R)$ on the derivative support of $\tau_R$, so its physical gradient is uniformly bounded as $R\to\infty$. Its IMS contribution tends to zero by the $L^2$ tail. The bounded derivative (16), $\|H\psi\|\le E\|\psi\|$, and (18) give, by Fatou and closedness of the physical form,

$$
\boxed{
\||t|\eta U\psi\|^2
\le C d_0^{-2}(E+S+N^2d_0)\|\psi\|^2.
}
\tag{19}
$$

This also establishes $\eta U\psi$ in the physical form domain. Any smooth slow cutoff compactly supported in $\Omega$ has physical gradient controlled by $C(1+|t|^2/d_0^2)$, so (19) proves its form-domain membership by another radial approximation. The oscillator moment and collar inequalities therefore apply to the actual localized spectral vectors. No global radius, kinetic, or fast-occupation moment is assumed.

## Spectral IMS at operator norm

Let $\chi$ be one of these slow cutoffs, regarded through $U$ as a physical scalar multiplier, and define

$$
m_\chi=\|\chi U\Pi\|,\qquad
Q_\chi=\|H_N^{1/2}U^*\chi U\Pi\|^2.
\tag{20}
$$

The form is nonnegative and (19) makes these quantities finite. For every normalized $\psi\in\operatorname{Ran}\Pi$, exact scalar IMS gives

$$
q_H[\chi U\psi]
=\operatorname{Re}\langle\chi^2U\psi,UH\psi\rangle
+\frac12\int|\nabla_{\rm phys}\chi|^2|U\psi|^2.
\tag{21}
$$

The local spectral term need not be bounded by $E\|\chi U\psi\|^2$ for that particular vector. Instead define the positive bounded operator $A_\chi=\Pi U^*\chi^2U\Pi$ on the low spectral space. Since $\|A_\chi\|=m_\chi^2$ and $\|H\Pi\|\le E$,

$$
\left|\langle\chi^2U\psi,UH\psi\rangle\right|
=|\langle\psi,A_\chi H\Pi\psi\rangle|
\le E m_\chi^2\|\psi\|^2.
\tag{22}
$$

This uses a product of operator norms and does not require $A_\chi$ to commute with $H\Pi$. It is the reason an operator-norm recurrence can handle the full spectral window directly.

Choose nested slow cutoffs $\chi_0,\ldots,\chi_J$ in $\Omega$ with $\chi_0=1$ on $D$, $0\le\chi_j\le1$, and $\chi_{j+1}=1$ on $\operatorname{supp}\chi_j$. Write $m_j=m_{\chi_j}$ and $Q_j=Q_{\chi_j}$. Equations (8), (11), and (22) give

$$
\begin{aligned}
m_j^2&\le Q_j/\Lambda+C\delta^2,\\
Q_j&\le E m_j^2+L^2(A m_{j+1}^2+B_0Q_{j+1}),\qquad j<J,
\end{aligned}
\tag{23}
$$

where $L$ bounds all Euclidean slow derivatives. Taking the supremum over spectral vectors separately in the nonnegative terms is legitimate; no common maximizing vector is required.

Put $R_j=Q_j/\Lambda$. Substitution yields

$$
(1-E/\Lambda)R_j
\le L^2(A/\Lambda+B_0)R_{j+1}
+C(E/\Lambda+L^2A/\Lambda)\delta^2.
\tag{24}
$$

For $E/\Lambda\le1/4$ and $L^2(A/\Lambda+B_0)$ a sufficiently small fixed constant, this becomes

$$
R_j\le\tfrac14R_{j+1}+C\delta^2,
\qquad
m_0^2\le4^{-J}R_J+C\delta^2.
\tag{25}
$$

The gap in (8) is used only where its spectral premise is satisfied. A whole-chart Dirichlet gap, a hard occupation restriction, and a replacement of $H\psi$ by $E\psi$ are absent from the argument.

## Collar count and outer energy

Fixed slack between $D$ and $\partial\Omega$ supplies the nested family with

$$
L^2\le C(J+1)^2 S,\qquad S=d_0/M+d_0^{-2}.
\tag{26}
$$

The transverse trace radius has size $\sqrt{M/d_0}$ and contributes $d_0/M$. The absolute operator-width gate has size $d_0$ and contributes $d_0^{-2}$. The center annulus and longitudinal trace gate contribute at most $CN/(Md_0^2)\le C d_0^{-2}$. Differentiating the factors $d$ appearing in these normalized gates has the same longitudinal cost. Products and smoothing with fixed slack preserve these bounds. Thus (26) holds uniformly even when $M\gg d_0^3$.

From (12) and $\Lambda=c_*Md_0$,

$$
A/\Lambda+B_0
\le C\left((Md_0)^{-1}+d_0^{-4}\right),
\tag{27}
$$

and the product of the two relevant scales is

$$
S\left((Md_0)^{-1}+d_0^{-4}\right)
=\left(M^{-1}+d_0^{-3}\right)^2.
\tag{28}
$$

One can therefore choose

$$
J=\left\lfloor\frac{c}{M^{-1}+d_0^{-3}}\right\rfloor-1
\asymp\min\{M,d_0^3\},
\tag{29}
$$

with a sufficiently small fixed $c>0$, so that (25) holds. For fixed $b$ and sufficiently large $N$, $E/\Lambda\le1/4$ as required. The operator-width gate is essential to this count: ignoring it would incorrectly suggest $J\asymp M$ at every separation.

For the last cutoff, use (21) with the crude spectral bound $E$, the metric bound (10), and the local moment (19). They give

$$
Q_J\le E+CL^2\left[1+\frac{E+S+N^2d_0}{d_0^4}\right].
\tag{30}
$$

Equations (26), (29), $M\ge N-1$, and $d_0^3\ge C_*N$ imply

$$
\frac{L^2}{Md_0}\le C,
\qquad
R_J\le C\left(1+\frac{N^2}{d_0^3}\right).
\tag{31}
$$

For example, the first bound is proportional to
$J^2(M^{-2}+(Md_0^3)^{-1})$, which is bounded by (29). The remaining terms $E/d_0^4$ and $S/d_0^4$ are bounded in the stated regime. Thus no positive power of an unbounded separation survives in the normalized outer energy.

Combining (25) and (31) gives the more explicit bound

$$
\boxed{
\|\mathbf1_DU\Pi\|^2
\le C\left(1+\frac{N^2}{d_0^3}\right)
e^{-c\min\{M,d_0^3\}}
+C e^{-c_bN^2}+C e^{-M/50}.
}
\tag{32}
$$

Since the prefactor is $O(N)$ and $\min\{M,d_0^3\}\ge cN$, it can be absorbed into a smaller exponential rate. Also $\min\{M,d_0^3\}\le M\le N^2/4$, so both observation errors are bounded by the rate in (3). This proves the asserted uniform full-fast-fiber localization.

The conclusion excludes actual low-band norm from the stated interior thin binary geometry. It leaves broad transverse child configurations, other collision geometries, and the possible exact massive spectral atom untreated.
