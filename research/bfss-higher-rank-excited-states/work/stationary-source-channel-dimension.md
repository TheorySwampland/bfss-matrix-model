# Stationary source channel dimension

Date: 2026-10-16. Batch: 047. Status: an upper bound for the published local source rank and a lower bound for the actual open-channel count in its fixed physical sector. They rule out a proposed dimension shortage at small $h$, but do not evaluate the exact extension defect on a specified nonzero source. The unit [ENTRY](../ENTRY.md) was reread in full.

Keep the ordinary type $\Lambda=(6,6,6,0)$, physical conjugation sign $-1$, fixed scaled energy $E>0$, and the particular preparation $U_h=\widehat{\mathcal P}_{5,h}$ selected in [the connected source realization](stationary-connected-source-realization.md). Let $n_h=\dim\mathscr B_h$ be the exact coefficient-space rank, $m_h$ the number of actual open amplitudes, and $k_h$ the actual eigenfield multiplicity at that energy. The new bounds are

$$
\boxed{n_h\le C_Eh^{-2},\qquad m_h\ge c_Eh^{-3}}
\tag{1}
$$

for sufficiently small $h$. The open-channel count uses the physical energy $\mathcal E_h=h^{-2/3}E$. Consequently $m_h>n_h$ for all sufficiently small $h$, before the nonnegative number $k_h$ is added. The proof uses a trial-box lower count, not a Weyl asymptotic for the full noncompact BFSS configuration space.

## Physical energy

For $X=Lx$, dividing the dilated physical Hamiltonian by $L$ gives

$$
L^{-1}H_3
\simeq -\frac{L^{-3}}2\Delta_x+L^3V_4(x)+V_F(x)
=\mathbb H_h,
\qquad L=h^{-2/3}.
\tag{2}
$$

Thus fixed $E$ for $\mathbb H_h$ corresponds to physical energy $\mathcal E_h=LE$. Counting physical open channels at a fixed physical energy while sending $h$ to zero would compare different problems.

Use the actual $2+1$ channel coefficient space in this fixed ordinary type and sign. After removing only the center radius, its threshold operator $A_{\Lambda,-}$ is the physical internal $H_2$, including the center Clifford and angular coupling multiplicities. Its spectral levels are exactly the internal thresholds used by [the global exterior construction](global-exterior-feshbach.md). Therefore, with the consistent fixed representation multiplicity convention,

$$
m(\mathcal E)=\operatorname{rank}\mathbf1_{[0,\mathcal E)}(A_{\Lambda,-}),
\qquad m_h=m(\mathcal E_h).
\tag{3}
$$

A convention retaining the entire $V_\Lambda$ instead of its multiplicity space multiplies both channel and source ranks by the same fixed factor. It changes none of the exponents or conclusions.

The [channel branching bound](channel-analysis.md#su3-channel-threshold) gives $\mu_2\ge\Lambda_3-2=4$ for every contributing internal ordinary type. These lie in the compact-resolvent internal sum used in the exterior construction. Hence (3) is finite at each fixed energy. The count below gives a lower bound within this same compact channel operator; it does not introduce new closed-channel data or independently growing exterior modes.

## Local source rank

The retained slow configuration consists of two Cartan vectors. On its regular part, fixing the ordinary rotation type leaves three scalar shape coordinates. On a noncharacteristic incoming section only two remain, represented by $(R,C)$ in [the stationary source family](stationary-contact-source-family.md). The angular and Clifford multiplicity is finite because the ordinary type and retained fast occupation range are fixed. In particular the fixed-type source does not contain arbitrary independent angular profiles with angular momentum of size $h^{-1}$.

After the bounded scalar transport to a fixed shape chart, the exact source projector of [incoming coefficient normalization](incoming-coefficient-schur-normalization.md#hilbert-source) has the form

$$
B_h=\chi_x\chi_\xi(hD)\chi_x,
\quad T_h=B_h^*B_h,
\quad
\mathscr B_h=\operatorname{Ran}\mathbf1_{[c,1]}(T_h),
\qquad 0<c<1,
\tag{4}
$$

on a two-dimensional shape chart with a fixed finite-dimensional fiber. The cutoffs have fixed compact support in the safe shape phase box. A finite equivariant atlas, the reflected source lobe and the fixed type multiplicity change only constants. The incoming section's $h$-dependent location does not add a coordinate: its scalar/flux identification with the fixed chart preserves rank.

The elementary Hilbert--Schmidt kernel estimate in dimension two gives

$$
\operatorname{Tr}T_h=\|B_h\|_{\rm HS}^2\le C h^{-2}.
\tag{5}
$$

For example its kernel is $\chi_x(y)\chi_x(z)(2\pi h)^{-2}\widehat{\chi_\xi}((y-z)/h)$ in a consistent Fourier convention; Plancherel and boundedness of one spatial factor prove (5). Smooth densities and bundle factors on the compact chart preserve the bound. Since every retained eigenvalue of $T_h$ is at least $c$,

$$
\boxed{n_h\le c^{-1}\operatorname{Tr}T_h\le C h^{-2}.}
\tag{6}
$$

This upper bound suffices. No source Weyl lower law and no differentiability of the exact spectral projector in $h$ are needed. The exact corrected target field has all its high-fast components; those target components do not enlarge the coefficient space in (4).

## Channel shape chart

The channel has more internal shape coordinates than the local two-Cartan source. Fix a unit center direction $e$. Write the physical SU(2) triple as

$$
B^a=b_ae+Z^a,
\quad Z^a\perp e,
\quad b\in\mathbb R^3,
\quad Z\in\mathbb R^{8\times3}.
\tag{7}
$$

The center-direction stabilizer is $\operatorname{Spin}(8)$, and the residual internal gauge group is $\operatorname{SO}(3)$. On the regular set where $Z$ has rank three, the $\operatorname{Spin}(8)$ stabilizer is $\operatorname{Spin}(5)$ and its orbit dimension is $28-10=18$. For generic $b$ and $Z^TZ$, there is no nontrivial compensating continuous color action. The combined orbit dimension in the 27 internal coordinates is $18+3=21$, leaving

$$
27-21=6
\tag{8}
$$

shape coordinates. Equivalently, before the color quotient, $(b,Z^TZ)$ has $3+6=9$ scalar coordinates; quotienting by its free generic $\operatorname{SO}(3)$ action leaves six. Locally one may use the three distinct eigenvalues of $Z^TZ$ and the three components of $b$ in an oriented eigenframe.

The fixed ordinary type has a nonzero coefficient bundle on such a regular chart. The generic stabilizer and physical equivariant section are the ones constructed in [channel analysis](channel-analysis.md#every-rotation-type-occurs-in-the-su3-channel). Concretely $V_{(6,6,6,0)}$ contains a $\operatorname{Spin}(5)$ scalar by the interlacing chain

$$
(6,6,6,0)_{B_4}\downarrow
(6,6,0,0)_{D_4}\downarrow
(6,0,0)_{B_3}\downarrow
(0,0,0)_{D_3}\downarrow(0,0)_{B_2}.
\tag{9}
$$

The complete slow Clifford fiber also contains such a scalar. The SU(2) center acts trivially as in that construction. A nonzero equivariant section therefore extends over a small regular six-dimensional shape box. Multiplying it by scalar functions of those six coordinates preserves the exact ordinary type and gauge condition.

The required physical sign does not remove this box. Let $M=B^TB$ and consider the scalar shape invariant

$$
\mathcal I(B,e)=\det\bigl[b,Mb,M^2b\bigr].
\tag{10}
$$

It is invariant under proper color rotation and simultaneous spatial rotation. It is nonzero on an open generic set. Physical conjugation acts on the internal SU(2) coordinate by an inner gauge action and on the center by the antipodal action; hence it sends $\mathcal I$ to $-\mathcal I$. Choose the shape box inside $\mathcal I>0$. Its conjugate box is disjoint. Antisymmetrizing a section between the two boxes gives sign $-1$ without loss of dimension or cancellation. The full finite Clifford action of conjugation is included in this operation. Its unitarity and commutation with $H_2$ preserve the norm and Rayleigh estimates.

The six-dimensional count is not obtained by fixing one internal Spin(9) label. At fixed total $\Lambda$, internal first rows and the compensating center orbital degrees remain unbounded. Freezing both would delete actual channel multiplicities and can give an incorrect smaller exponent.

## Trial-box count

Let $\mathcal E$ be a large physical energy and set $R=\mathcal E^{1/4}$. The exact internal dilation $B=R\beta$ commutes with the rotation type, the gauge condition and conjugation. Since $H_2=T+V_4+V_F$, it gives

$$
\mathcal E^{-1}H_2
\simeq\varepsilon^2T+V_4+\varepsilon V_F,
\qquad
\varepsilon=\mathcal E^{-3/4}.
\tag{11}
$$

All operators on the right act in the same physical channel coefficient space. Choose the regular sign-paired shape box above small enough that $V_4\le1/4$ on it. It may be scaled toward the origin by a fixed positive factor while keeping its closure inside the regular set. Every metric, density, section derivative and Clifford coefficient on the chosen compact box is then bounded, with constants independent of $\varepsilon$.

Choose one smooth nonvanishing local equivariant coefficient section and normalize its scalar density. For scalar $f$ supported in the six-dimensional box, its physical section $Jf$ satisfies

$$
\|Jf\|=\|f\|,
\qquad
q_{\varepsilon}[Jf]
\le C\varepsilon^2\|\nabla f\|^2
+\left(\frac14+C\varepsilon+C\varepsilon^2\right)\|f\|^2.
\tag{12}
$$

Here $q_\varepsilon$ is the actual form on the right of (11). The bound includes derivatives along the compact group orbit, the connection and the matrix Yukawa term. The group representation is fixed, so those orbit derivatives contribute only bounded zeroth-order terms in this chart. Antisymmetrization on the disjoint pair of boxes preserves (12).

Take the span of the Dirichlet sine modes on a smaller coordinate rectangle with each of its six mode indices between $1$ and $\lfloor a/\varepsilon\rfloor$. Choosing the fixed $a>0$ sufficiently small gives

$$
C\varepsilon^2\|\nabla f\|^2\le\frac14\|f\|^2
\tag{13}
$$

on that whole span. Its dimension is at least $c\varepsilon^{-6}$. These are legitimate physical form-domain functions; smooth compact approximations give the same finite-dimensional min--max estimate if desired. Equations (12)--(13) put their Rayleigh quotients below $3/4$ for small $\varepsilon$. The compact internal channel operator and min--max principle therefore imply

$$
\boxed{
m(\mathcal E)
\ge c\varepsilon^{-6}
=c\mathcal E^{9/2}.
}
\tag{14}
$$

The strict energy margin counts open channels, even if some other channels happen to be exactly at threshold. In particular,

$$
\boxed{m_h\ge c( h^{-2/3}E)^{9/2}=c_Eh^{-3}.}
\tag{15}
$$

This proof does not require a matching upper count, asymptotic spectral density, or control of a global eigenvalue multiplicity. It is a lower count inside an actual regular part of the complete physical channel coefficient space.

## Consequence for the published defect

Keep the full closed trace $S_h=\mathcal C_\Gamma U_h$ and the exact global-germ projector from [the global handoff](stationary-global-cauchy-handoff.md). They include both Cauchy rows, all caps and the complete scattering and eigenfield columns. The published preparation's unresolved matrix is

$$
D_{0,h}=S_h^*(I-\Pi_{\rm gl})S_h,
\qquad
\operatorname{rank}\Pi_{\rm gl}=m_h+k_h.
\tag{16}
$$

Since $S_h$ is injective, the elementary rank bound is

$$
\operatorname{rank}D_{0,h}\ge
\max\{0,n_h-m_h-k_h\}.
\tag{17}
$$

The actual counts (6), (15) make the right side zero for all sufficiently small $h$. Thus a source-dimension surplus cannot force any nonextendible direction in this preparation. A bound for $k_h$ is unnecessary for this conclusion: $k_h\ge0$ can only increase the global range dimension. No uniform estimate for $k_h$ is inferred from an arbitrarily enlargeable finite matching coordinate space.

The opposite dimension inequality also forces no extendible direction. The two subspaces in (16) sit in an infinite-dimensional complete Cauchy space; a larger finite-dimensional global range need not intersect the selected source range. More precisely, normalize $S_h$ to a Hilbert isometry $\widetilde S_h=S_h(S_h^*S_h)^{-1/2}$ and the global column to an isometry $\widetilde L_h$. Then the exact test is

$$
(S_h^*S_h)^{-1/2}D_{0,h}(S_h^*S_h)^{-1/2}
=I-C_h^*C_h,
\qquad C_h=\widetilde L_h^*\widetilde S_h.
\tag{18}
$$

Reach requires a singular value exactly equal to one, not merely enough rows in $C_h$. The count determines no such singular value and no value of $D_{0,h}a$ for a specified nonzero $a$.

Likewise, the weaker original-coefficient map $A_{\rm in,h}=\Gamma_{2,h}\mathcal C_-(\Psi_{\rm sc},\Psi_K)$ has at least as many columns as rows at small $h$, but (1) supplies no nonzero entry or rank lower bound for it. Even a coefficient realization would still differ from equality of the published full local field unless its complete Cauchy defect vanished. The new conclusion is the actual dimensional comparison (1), which closes this proposed rank route without replacing the published preparation or omitting any part of its boundary data.
