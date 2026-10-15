# Quartic compact weight domain

Date: 2026-10-16. Batch: 048. Status: an exact finite-cutoff obstruction for smooth compact phase-space escape conjugation, including preservation of the boundary quotient and an exponential lower bound for the condition number of an expanding quartic cutoff in the actual inherited sector. No outgoing physical domain is selected. The unit [ENTRY](../ENTRY.md) was read in full.

The input is the complete [weighted quartic operator](weighted-quartic-core-operator.md), its inherited [minimal domain](quartic-minimal-domain.md), the exact scalar escape in [domain conjugation and escape](quartic-domain-conjugation-and-escape.md#full-scalar-escape), and the unresolved physical-boundary question in the [compact deformation obstruction](quartic-compact-deformation-obstruction.md#consequence-for-physical-boundary-selection). The argument retains all 45 normal coordinates and the complete finite-dimensional Clifford and source fiber. It chooses no self-adjoint extension of the normal expression.

## Schwartz correction

Let

$$
K=\frac12D^TGD+V_4(y)I+F(y)
\tag{1}
$$

be the actual formally symmetric normal expression in the specified equivariant Hom-valued sector. Write $S_{\min}$ for the closure of its inherited compact smooth domain and $S_{\max}=S_{\min}^*$. Let $\mathscr S_{\rm sec}$ denote the Schwartz functions satisfying those sector conditions. Then

$$
\mathscr S_{\rm sec}\subset D(S_{\min}).
\tag{2}
$$

Indeed, multiply a Schwartz function by radial compact cutoffs tending to one. The cutoff preserves the sector, and polynomial coefficients together with Schwartz decay give convergence both in $L^2$ and after applying $K$. This proves (2) in the graph norm without an essential-self-adjointness assertion.

Take a real scalar symbol $g\in C_c^\infty(T^*\mathbb R^{45})$ and let $A=\operatorname{Op}^w(g)$ at normal Planck constant one. Assume that $A$ preserves the inherited sector. One can also start with a matrix symbol satisfying the Hermitian and sector-preservation conditions below. Compact averaging over the orthogonal sector actions preserves the property used in this argument.

The Weyl kernel

$$
a(x,y)=(2\pi)^{-45}\int e^{i(x-y)\cdot\xi}
g\!\left(\frac{x+y}{2},\xi\right)\,d\xi
\tag{3}
$$

is Schwartz in $(x,y)$. Its midpoint variable is confined to a compact set, and integration by parts in $\xi$ gives arbitrary decay in $x-y$, including after all derivatives. Thus $A$ is bounded self-adjoint on the sector and

$$
A:L^2_{\rm sec}\longrightarrow\mathscr S_{\rm sec}
\tag{4}
$$

continuously for every Schwartz seminorm. The operator is also compact, although compactness is not needed for domain preservation.

For any finite complex $t$, set $B_t=e^{tA}$. The entire function

$$
f_t(\lambda)=\begin{cases}
(e^{t\lambda}-1)/\lambda,&\lambda\ne0,\\
t,&\lambda=0
\end{cases}
$$

is bounded on the bounded spectrum of $A$. Consequently

$$
\boxed{B_t-I=A f_t(A):L^2_{\rm sec}\longrightarrow\mathscr S_{\rm sec}
\subset D(S_{\min}).}
\tag{5}
$$

The constants in (5) need not be uniform in the cutoff or $t$. The assertion is exact for each finite choice.

## Boundary quotient

Let $T$ be any closed realization satisfying

$$
S_{\min}\subset T\subset S_{\max}.
\tag{6}
$$

This is a universal statement about a realization supplied by another argument; it does not select one. Equation (5) gives, for $u\in D(T)$,

$$
B_tu=u+(B_t-I)u\in D(T).
$$

Applying the same argument to $B_{-t}$ proves

$$
\boxed{B_tD(T)=D(T).}
\tag{7}
$$

In particular, $B_t$ preserves both the minimal and maximal domains and induces the identity map

$$
\boxed{
[B_tu]=[u]\quad\hbox{in }D(S_{\max})/D(S_{\min}).
}
\tag{8}
$$

Thus every boundary functional that vanishes on the minimal domain is unchanged. If incoming and outgoing trace maps are eventually constructed on this quotient, both traces are unchanged by this finite-cutoff conjugation. No existence or completeness of such trace maps is assumed in (8).

There is also an operator-level statement. Both $KA$ and the distributional composition $AK$ have Schwartz kernels, because applying the polynomial differential expression to either variable of (3) preserves the Schwartz class. For $u\in D(T)$ the latter composition agrees with $ATu$ by the definition of the maximal distributional domain. Hence $[A,T]$ extends to a bounded map from $L^2$ to $\mathscr S_{\rm sec}$. Integration of the conjugation derivative gives

$$
B_tTB_t^{-1}=T+C_t,
\qquad
C_t=\int_0^t B_s[A,T]B_s^{-1}\,ds,
\tag{9}
$$

on the same domain $D(T)$, where $C_t:L^2\to\mathscr S_{\rm sec}$ is bounded for every Schwartz seminorm. A local imaginary commutator therefore does not replace the inherited boundary class. It changes the operator by a smoothing term while (8) remains exact.

## Physical similarity

The same elementary argument applies before taking the normal limit. Let $H_h$ be the inherited physical self-adjoint BFSS operator in the required sector, and let $A_h$ be the Weyl quantization of a real smooth symbol with compact physical phase-space support. Assume the quantization preserves the sector. Its kernel is Schwartz for each fixed $h>0$, and its range lies in the physical domain because physical Schwartz vectors lie in that domain.

The real-parameter unitary family and its entire continuation are

$$
U_h(w)=\exp(iwA_h/h),
\qquad
H_h(w)=U_h(w)H_hU_h(w)^{-1}.
\tag{10}
$$

For real $w$, (10) is unitary conjugation. For $w=i\theta$, it is the bounded invertible similarity

$$
B_{h,\theta}=e^{-\theta A_h/h},
\qquad
H_{h,\theta}=B_{h,\theta}H_hB_{h,\theta}^{-1},
\qquad
D(H_{h,\theta})=D(H_h).
\tag{11}
$$

The last equality uses smoothing; for an arbitrary bounded generator one still has the transported domain $B_{h,\theta}D(H_h)$. In either case, bounded invertibility gives the exact identities

$$
\boxed{
\sigma(H_{h,\theta})=\sigma(H_h),
\qquad
(H_{h,\theta}-z)^{-1}
=B_{h,\theta}(H_h-z)^{-1}B_{h,\theta}^{-1}.
}
\tag{12}
$$

These identities remain true after any real affine spectral rescaling. In particular, the complex continuation of this compact-generator family does not uncover a different spectrum by changing its domain. For nonreal $z$,

$$
\|(H_{h,\theta}-z)^{-1}\|
\le\frac{\kappa(B_{h,\theta})}{|\operatorname{Im}z|},
\qquad
\kappa(B)=\|B\|\|B^{-1}\|.
\tag{13}
$$

It is self-adjoint in the equivalent metric $M=B_{h,\theta}^{-2}$:

$$
H_{h,\theta}^*M=MH_{h,\theta}.
\tag{14}
$$

This is a statement about transported physical norm and domain. It does not forbid local negative imaginary terms in the ordinary norm, or a useful estimate with appropriately chosen source and target spaces.

## Source identity

Let $J$ be a bounded source injection into the physical Hilbert space. If the generator vanishes on the source as an operator,

$$
A_hJ=0,
\tag{15}
$$

then $B_{h,\theta}^{\pm1}J=J$ and, by self-adjointness, $J^*B_{h,\theta}^{\pm1}=J^*$. Equation (12) implies

$$
\boxed{
J^*(H_{h,\theta}-z)^{-1}J
=J^*(H_h-z)^{-1}J.
}
\tag{16}
$$

Thus a finite compact escape conjugation fixing the source transports the original physical source response exactly. It does not independently determine that response's incoming coefficient.

Approximate source preservation requires quantitative control. For an orthogonal source projection $Q$, put $\epsilon=\|A_hQ\|$, $\beta=|\theta|/h$, and $a=\beta\|A_h\|$. The integral formula for an exponential gives

$$
\|(B_{h,\theta}^{\pm1}-I)Q\|
\le\beta e^a\epsilon.
$$

Expanding the difference in (16), with $J=Q$, consequently gives

$$
\|Q(H_{h,\theta}-z)^{-1}Q-Q(H_h-z)^{-1}Q\|
\le\frac{\beta\epsilon e^a(e^a+1)}{|\operatorname{Im}z|}.
\tag{17}
$$

Classical vanishing of the symbol near a source phase set is not the exact operator condition (15). A compact phase-space Weyl operator is generally nonlocal. In the weighted normal scaling $Q_{\rm n}=h^{1/3}y$, $P_{\rm n}=h^{2/3}\xi$, the effective normal Planck constant is one. Separation by a fixed normal radius therefore does not, by itself, provide an $O(h^\infty)$ source-annihilation estimate. Such an estimate needs an actual quantization or separation argument, followed by control of its amplification in (17).

## Growing cutoff

The quartic scaling supplies a quantitative reason that the finite-cutoff theorem does not settle a singular limit. Fix a nonconstant real $g\in C_c^\infty(T^*\mathbb R^{45})$ and set

$$
g_R(y,\xi)=R^3g(y/R,\xi/R^2),
\qquad A_R=\operatorname{Op}_1^w(g_R),
\qquad B_{R,\theta}=e^{-\theta A_R}.
\tag{18}
$$

The unitary change $y=RY$ gives

$$
A_R\simeq R^3\operatorname{Op}_{R^{-3}}^w(g).
\tag{19}
$$

The $R^3$ factor is the normal action scale: a signed dilation generator $d(y,\xi)=y_+\cdot\xi_+-y_-\cdot\xi_-$ has this degree under $(y,\xi)\mapsto(Ry,R^2\xi)$.

For completeness, normalized Gaussian coherent states at fixed phase points satisfy

$$
\langle\psi_{z_0,\nu},\operatorname{Op}_{\nu}^w(g)\psi_{z_0,\nu}\rangle
=g(z_0)+O(\nu).
\tag{20}
$$

This follows directly by integrating $g$ against the centered Gaussian Wigner function and using Taylor's formula; the linear term integrates to zero and the quadratic remainder is $O(\nu)$. Evaluate (20) at a maximum and a minimum of $g$, with $\nu=R^{-3}$. If $M_R=\sup\sigma(A_R)$ and $m_R=\inf\sigma(A_R)$ on the full normal coefficient space, then

$$
M_R-m_R\ge R^3\operatorname{osc}(g)-C.
\tag{21}
$$

The exact spectral formula for a bounded self-adjoint generator now yields

$$
\boxed{
\kappa(B_{R,\theta})
=\exp\!\left(|\theta|(M_R-m_R)\right)
\ge\exp\!\left(|\theta|R^3\operatorname{osc}(g)-C|\theta|\right).
}
\tag{22}
$$

Also $\|A_R\|\le C_gR^3$: the Fourier transform of $g$ in momentum has integrable uniform rapid decay, so the Schur bound for $\operatorname{Op}_{\nu}^w(g)$ is uniform for $0<\nu\le1$. Thus the exponential action scale in (22) also gives the corresponding upper growth scale for the condition number.

Equation (21) is a full-space estimate. Its application for a general $g$ after restriction to a specified equivariant sector requires witnesses in that sector; this is not automatic at a singular orbit where the sector vanishes. The next section supplies actual witnesses for the signed-dilation cutoff using the existing full outgoing packet. The exact domain and similarity results (5)–(17) already hold within the inherited sector without a witness construction.

The relevant action is nonzero on the actual full-symbol escape. Along the ray from the input note,

$$
y=re,\qquad \xi=\frac{2r^2}{\sqrt{21}}e,
\qquad d(y,\xi)=\frac{2r^3}{\sqrt{21}},
\tag{23}
$$

where $e$ lies in the positive-kinetic perpendicular block. If $g$ agrees with $d$ near both fixed normalized phase points $(r_0e,\pm2r_0^2e/\sqrt{21})$, then

$$
\operatorname{osc}(g)\ge\frac{4r_0^3}{\sqrt{21}}.
\tag{24}
$$

If only the outgoing point is included, the zero value outside the compact support still gives $\operatorname{osc}(g)\ge2r_0^3/\sqrt{21}$. For the weighted physical generator, dividing its quantization by $h$ reduces to (18); hence these are also the relevant physical similarity constants when that scaling is implemented exactly. The physical canonical-chart remainder requires its own estimate.

## Sector witness

The [maximal-domain construction](quartic-escape-maximal-domain.md#equivariant-initial-section) supplies a nonzero outgoing packet $u$ in the actual $\Lambda=(10,10,10,0)$ sector, with canonical-conjugation sign minus and either prescribed half-return character. Its [uniform amplitude bounds](quartic-growing-probe-seminorm.md#uniform-amplitude) hold at every fixed derivative and moment order. Choose a real nonzero $\chi\in C_c^\infty((a,b))$, with $0<a<b<\infty$, and put

$$
v_R=\frac{\chi(r/R)u}{\|\chi(r/R)u\|},
\qquad I_j=\int_a^b\chi(s)^2s^j\,ds.
\tag{25}
$$

These are actual compact smooth vectors in the inherited sector. The product-space norm of the transported transverse amplitude is constant, say $c_u>0$, and the tube-cutoff error decays faster than every fixed inverse power of $r$. The slice measure $r^{-2}dr$ therefore gives

$$
\|\chi(r/R)u\|^2=c_uR^{-1}I_{-2}+O(R^{-N})
\tag{26}
$$

for every fixed $N$, with the corresponding bound after taking any prescribed finite number of amplitude derivatives.

Let $D_J=\operatorname{Op}_1^w(d)$ be the full symmetric signed dilation. In the exact tube coordinates it is $rD_r$ plus linear dilation fields in $w,c$ and the half-density terms. The outgoing phase is $\varphi(r)=2r^3/(3\sqrt{21})$, so its radial contribution is $r\varphi'=2r^3/\sqrt{21}$. All other contributions are bounded on the normalized shell: logarithmic-radial derivatives, the $w,c$ dilation fields, and their moments have uniform amplitude bounds, while $r\partial_r\chi(r/R)$ is uniformly bounded relative to the shell norm. The tube-cutoff contributions are negligible to arbitrary order. Thus

$$
\left\|\left(D_J-\frac{2r^3}{\sqrt{21}}\right)v_R\right\|=O(1),
\qquad
\boxed{
\langle v_R,D_Jv_R\rangle
=\frac{2}{\sqrt{21}}\frac{I_1}{I_{-2}}R^3+O(1).
}
\tag{27}
$$

This argument retains the transverse fourth-order jet that makes the actual high-angular packet nonzero. It does not replace the packet by a ray-supported function.

Here the compact momentum cutoff can be controlled at the required scale, rather than assumed. Set $\nu=R^{-3}$ and apply the unitary coordinate scaling $y=RY$. The scaled packet has the form

$$
\widetilde v_R(Y)=e^{i\Phi(Y)/\nu}a_R(Y),
\qquad
\Phi(Y)=\frac{2r(Y)^3}{3\sqrt{21}},
\qquad
\|a_R\|=1,
$$

$$
\|\partial_Y^\alpha a_R\|\le C_\alpha\nu^{-|\alpha|/2}.
\tag{28}
$$

The support is contained in one fixed compact cone annulus. Equation (28) follows from the existing phase-stripped amplitude bounds: a massive derivative costs $R^{1/2}$ in the original variables and hence $R^{3/2}=\nu^{-1/2}$ after scaling; a free $c$ derivative costs only $R$, and the remaining derivatives cost no more. The smooth tube phase $r(Y)$ is homogeneous of degree one and has bounded derivatives on a neighborhood of this compact support.

Choose a real radial momentum cutoff $\psi\in C_c^\infty$ equal to one on a ball whose radius strictly exceeds $\sup_{\operatorname{supp}a_R}|\nabla\Phi|$, uniformly in $R$. The Fourier integral for $\widetilde v_R$ is nonstationary outside that ball. Each integration by parts contributes a factor $\nu$, while amplitude differentiation costs at most $\nu^{-1/2}$. Starting from the Fourier normalization $\nu^{-45/2}$, arbitrarily many integrations give

$$
(\psi(\nu D_Y)-I)\widetilde v_R=O(\nu^N)
\tag{29}
$$

for every fixed $N$, in any fixed weighted semiclassical Sobolev norm. The same estimate holds with $\operatorname{Op}_{\nu}^w(d)\widetilde v_R$ in place of $\widetilde v_R$: after removing the phase, its amplitude has the same derivative bounds. The factors introduced by momentum derivatives or position weights are absorbed by taking more integrations by parts.

Now choose a real invariant position cutoff $\kappa\in C_c^\infty$ equal to one on a neighborhood of the whole scaled packet support, even under $Y\mapsto-Y$. Take

$$
g(Y,\Xi)=\kappa(Y)\psi(\Xi)d(Y,\Xi),
\qquad A_R=R^3\operatorname{Op}_{\nu}^w(g)
\tag{30}
$$

in the scaled representation. This is a real compact phase-space symbol preserving the actual sector. The elementary Weyl product estimate gives

$$
\operatorname{Op}_{\nu}^w(\kappa\psi d)
=\kappa(Y)\operatorname{Op}_{\nu}^w(\psi d)+O_{L^2\to L^2}(\nu),
$$

and, exactly because $d$ is linear in position,

$$
\operatorname{Op}_{\nu}^w(\psi d)
=\frac12\left[
\operatorname{Op}_{\nu}^w(d)\psi(\nu D_Y)
+\psi(\nu D_Y)\operatorname{Op}_{\nu}^w(d)
\right].
$$

For the first estimate one may Taylor-expand the midpoint position cutoff in the Weyl kernel: the difference has a factor $|Y-Y'|$, and rapid decay of the momentum Fourier transform gives an $O(\nu)$ Schur bound. Applying (29), using $\kappa=1$ on the packet and its differential image, and multiplying by $R^3=\nu^{-1}$ therefore gives

$$
\|(A_R-D_J)v_R\|=O(1).
\tag{31}
$$

Finally, the established [sector-preserving antiunitary](quartic-domain-conjugation-and-escape.md#physical-lift-and-half-return) $\mathfrak J$ sends a real scalar Weyl symbol $g(y,\xi)$ to $g(-y,\xi)$. The symbol in (30) is odd in position, so

$$
\mathfrak J A_R\mathfrak J^{-1}=-A_R.
\tag{32}
$$

The incoming partner $\mathfrak Jv_R$ lies in the same inherited sector and has exactly the negative expectation of $v_R$. Combining (27), (31), and the variational bounds for the spectral extrema proves, now on that sector,

$$
\boxed{
\operatorname{diam}\sigma(A_R|_{\rm sec})
\ge\frac4{\sqrt{21}}\frac{I_1}{I_{-2}}R^3-C,
\qquad
\kappa(e^{-\theta A_R}|_{\rm sec})
\ge\exp\!\left[
\frac{4|\theta|}{\sqrt{21}}\frac{I_1}{I_{-2}}R^3-C|\theta|
\right].
}
\tag{33}
$$

This closes the sector-witness gap for a signed-dilation cutoff with a plateau containing the shell and its outgoing and incoming momentum graphs. It does not assert the same constant for an arbitrary compact escape symbol.

## Singular limit

Every finite smooth compact cutoff preserves the boundary class by (8). The expanding family can nevertheless lose bounded invertibility or equivalence of its norms in the limit, as (22) makes explicit in the full normal space and (33) in the actual inherited sector. The finite-cutoff theorem therefore does not rule out a singular FBI or complex canonical construction that produces an outgoing limiting space. It shows what such a construction must additionally establish: the limiting space and inherited domain, quantitative source control, and an actual resolvent or boundary estimate surviving the growing weight.

Growth of the condition number alone does not prove growth of a particular resolvent norm; (13) is an upper bound. Nor does it determine the reflection coefficient. Conversely, for a fixed underlying operator and an exactly fixed source, the source matrix in (16) is independent of the cutoff. Any limit of those source matrices is the original source matrix. A different outgoing source response cannot be generated solely by applying bounded similarities to that fixed operator. In the physical problem, the operator and its scaled source vary with $h$, so the missing information remains the physical-to-normal boundary limit, not an independently chosen normal extension.
