# Positive threshold weighted bootstrap

Date: 2026-10-16. Batch: 046. Status: the actual smoothly reduced exterior equation has a uniformly bounded inverse of its integral equation on $X_{-s}$ for $1<s<2$, with physical-side Hölder modulus $|z-w|^{s-1}$. The extension uses the previously established inverse at one smaller weight and the actual four-weight interaction; it requires no new smallness estimate, compactness argument, or uniform four-power bound at a moving inner boundary. These deductions await independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. The actual effective interaction and exact reconstruction are those of [smooth energy elimination](positive-threshold-smooth-energy-elimination.md), using the global estimate in [filtered tail](positive-threshold-filtered-tail.md). The finite child window and ordinary sector remain fixed, with all admitted multiplicities and all lower open channels retained.

## Setting and result

Let

$$
F_{{\rm eff},z}=K_0-z+V_z,
\qquad K_0=A-\frac12\partial_r^2+\frac{D}{2r^2},
\qquad V_z=V_{{\rm eff},z}
\tag{1}
$$

be the exact effective equation from smooth elimination, on its fixed Dirichlet exterior. In this note $V_z$ denotes that effective interaction, not the earlier unnormalized interaction. It obeys

$$
V_z:X_q\longrightarrow Y_{q+4},
\qquad X_q=\{u:r^qu\in H^1_0\},
\qquad Y_q=(X_{-q})^*.
\tag{2}
$$

Its strong four-weight norm is locally bounded and holomorphic in the fixed complex energy neighborhood below the eliminated complementary gap. Indeed the filtered estimates are uniform on a slightly larger complex neighborhood, while compactly supported form pairings are holomorphic. The operator-valued Cauchy formula therefore gives holomorphy and a local Lipschitz bound in the stronger norm in (2).

Fix a positive threshold $\tau$. Work separately on a closed outgoing or incoming half-neighborhood $U_\pm$ of $\tau$. Let $G_0^\pm(z)$ be the corresponding free family, including its real boundary values. For each

$$
1<s<2
\tag{3}
$$

the operator

$$
\mathcal L_s^\pm(z)=I+G_0^\pm(z)V_z:X_{-s}\longrightarrow X_{-s}
\tag{4}
$$

has a uniformly bounded two-sided inverse $\mathcal C_s^\pm(z)$. Moreover, for $z,w$ on the same physical side,

$$
\boxed{\begin{aligned}
\|\mathcal C_s^\pm(z)-\mathcal C_s^\pm(w)\|_{X_{-s}\to X_{-s}}
&\le C_s|z-w|^{s-1},\\
\|F_{{\rm eff},z}^{-1}-F_{{\rm eff},w}^{-1}\|_{Y_s\to X_{-s}}
&\le C_s|z-w|^{s-1}.
\end{aligned}}
\tag{5}
$$

The second line uses the same choice of boundary family at both energies. Constants belong to the fixed exterior and may depend on $s$, the finite channel window, and the energy neighborhood. They need not be small. At an internal threshold the two limiting inverses can differ because lower channels are open.

The norm boundedness of the resolvent itself at a larger $s$ already follows by source and output inclusions from a smaller weight. The additional statement here is invertibility of (4) on its entire larger solution space and the stronger modulus in (5). That modulus does not follow merely from the old weighted inclusion.

## Exact extension from a smaller weight

Choose

$$
1<b<\min(s,5/4).
\tag{6}
$$

The existing physical construction gives a uniform inverse

$$
\mathcal C_b(z)=[I+G_{0,b}(z)V_z]^{-1}
\quad\text{on }X_{-b}
\tag{7}
$$

through the threshold on each physical side. It was obtained using the original $5/2$ gain, so it does not require a radius-uniform four-weight constant. Suppress the side sign temporarily. Let

$$
J:X_{-b}\hookrightarrow X_{-s},
\qquad
\mathcal B_s(z)=G_{0,b}(z)V_z:X_{-s}\longrightarrow X_{-b}.
\tag{8}
$$

The latter is bounded because $V_zX_{-s}\subset Y_{4-s}\subset Y_b$, and $4-s>b$ in the stated range. Free Green operators constructed at different weights agree on their common source space, by their common kernel or by density from compact sources. Therefore

$$
\mathcal B_s(z)J=G_{0,b}(z)V_z,
\qquad
J\mathcal B_s(z)=G_{0,s}(z)V_z.
\tag{9}
$$

The bounded product inverse identity now gives the exact formula

$$
\boxed{
\mathcal C_s(z)
=I-J\mathcal C_b(z)\mathcal B_s(z).
}
\tag{10}
$$

For example, multiplying $I+J\mathcal B_s$ by the right side leaves the bracket $I-\mathcal C_b-(\mathcal B_sJ)\mathcal C_b=0$. Multiplication in the opposite order uses $I-\mathcal C_b-\mathcal C_b(\mathcal B_sJ)=0$. This proves both inverses and the uniform bound

$$
\|\mathcal C_s(z)\|
\le1+\|J\|\,\|\mathcal C_b(z)\|\,\|\mathcal B_s(z)\|.
\tag{11}
$$

No compactness or new Neumann-series convergence on $X_{-s}$ is required. In particular, a large fixed-exterior constant in (2) causes no logical problem.

The homogeneous bootstrap is contained in the same identity. If $u\in X_{-s}$ and $u=-G_0(z)V_zu$, then $V_zu\in Y_b$, so $u\in X_{-b}$ and old uniqueness forces $u=0$. Formula (10) adds the necessary surjectivity statement for arbitrary inhomogeneous input in $X_{-s}$.

One also has

$$
\mathcal C_s(z)J=J\mathcal C_b(z),
\qquad
F_{{\rm eff},z}^{-1}|_{Y_s}
=J\mathcal C_b(z)G_{0,b}(z)|_{Y_s}.
\tag{12}
$$

Thus the new inverse agrees with the actual previously constructed physical inverse on every overlapping source domain. It is not a different choice of radiation condition.

## Free kernel modulus

The free radial input is the uniform physical-side estimate proved from the exact half-integer Dirichlet kernel in [free radial energy regularity](free-radial-energy-regularity.md). Write $r_<=\min(r,t)$ and $r_>=\max(r,t)$. Since the nine-dimensional radial index is $\nu=\ell+7/2\ge7/2$, the Green kernel and its energy derivative satisfy, on the fixed half-neighborhood,

$$
|G_0(z;r,t)|\le C r_<,
\qquad
|\partial_zG_0(z;r,t)|\le C r_<^2r_>.
\tag{13}
$$

The estimate includes the finite boundary denominator and remains valid at a retained threshold. Lower open channels have wave numbers bounded away from zero on a sufficiently small neighborhood of $\tau$; their finite outgoing Bessel-polynomial kernels satisfy the same bounds. Closed channels have an analytic exponentially decaying kernel. Thus the finite complete direct sum has the same estimate with one constant. The incoming family is obtained by reflection.

Let $\delta=|z-w|\le1$ for two points on the same physical side. Integrating the derivative along the same-side segment and using the first bound in (13) gives

$$
|G_0(z;r,t)-G_0(w;r,t)|
\le C r_<\min(1,\delta r_<r_>).
\tag{14}
$$

The same formula at real boundary points follows by approaching that segment from the appropriate half-plane. Retaining the minimum gives a sharper result than interpolating it pointwise by an arbitrary power.

On $r<t$, the square of the weighted Hilbert–Schmidt kernel is bounded by

$$
C r^{2-2s}t^{-2s}\min(1,\delta rt)^2.
$$

Scale $r=\delta^{-1/2}x$, $t=\delta^{-1/2}y$, and enlarge the lower limit to zero. Its integral is at most

$$
C\delta^{2s-2}
\int_{0<x<y<\infty}
x^{2-2s}y^{-2s}\min(1,xy)^2\,dx\,dy.
\tag{15}
$$

The dimensionless integral is finite precisely in the range needed here. For $x\ge1$, integration in $y$ leaves $x^{3-4s}$, integrable when $s>1$. For $0<x<1$, split the $y$ integral at $1/x$. If $s<3/2$, its contribution after the outer weight is $O(x)$; at $s=3/2$ it is $O(x|\log x|)$; for $s>3/2$ the possibly larger term is $O(x^{7-4s})$, integrable when $s<2$. The other half-plane $t<r$ gives the same bound. Thus

$$
\boxed{
\|G_0(z)-G_0(w)\|_{L^2_s\to L^2_{-s}}
\le C_s\delta^{s-1},
\qquad 1<s<2.
}
\tag{16}
$$

This calculation accounts for the full far radial region; a compact-source estimate alone would not give (16).

## Form-domain upgrade

There is no need to differentiate the kernel in (13) with respect to its spatial variables. Choose a fixed $c>0$ with $K_0+c\ge1$ and set $T=(K_0+c)^{-1}$. Weighted massive elliptic estimates give

$$
T:Y_s\longrightarrow L^2_s,
\qquad T:L^2_{-s}\longrightarrow X_{-s}.
\tag{17}
$$

The spectral scalar identity yields the exact operator formula

$$
G_0(z)=T+(z+c)T^2+(z+c)^2T G_0(z)T.
\tag{18}
$$

Subtract the same identity at $w$. The difference on the last line can be written

$$
\begin{aligned}
G_0(z)-G_0(w)
={}&(z-w)T^2\\
&+[(z+c)^2-(w+c)^2]T G_0(w)T\\
&+(z+c)^2T[G_0(z)-G_0(w)]T.
\end{aligned}
\tag{19}
$$

In the last term use only the $L^2$ estimate (16), with (17) at its two ends. The other terms are $O(\delta)$ by the uniform free weighted bound. Since $s-1<1$, this proves

$$
\boxed{
\|G_0(z)-G_0(w)\|_{Y_s\to X_{-s}}
\le C_s\delta^{s-1}.
}
\tag{20}
$$

All massive elliptic estimates are on the physical Dirichlet form domain. They do not require that radial weights preserve higher operator-domain compatibility conditions at the boundary.

## Transfer to the actual inverse

For $1<s<2$, equation (2) gives $V_z:X_{-s}\to Y_{4-s}\hookrightarrow Y_s$. Its holomorphy in that stronger norm implies

$$
\|V_z-V_w\|_{X_{-s}\to Y_s}\le C_s|z-w|.
\tag{21}
$$

Put $\mathcal K_s(z)=G_0(z)V_z$. Equations (20) and (21) give

$$
\|\mathcal K_s(z)-\mathcal K_s(w)\|_{X_{-s}\to X_{-s}}
\le C_s|z-w|^{s-1}.
\tag{22}
$$

The inverse is already known to be uniformly bounded by (10)–(11). Therefore the exact inverse identity

$$
\mathcal C_s(z)-\mathcal C_s(w)
=-\mathcal C_s(z)
[\mathcal K_s(z)-\mathcal K_s(w)]\mathcal C_s(w)
\tag{23}
$$

proves the first line of (5). Multiplying by the free family and using (20) proves its second line. The old base weight is used only for existence and a uniform inverse bound; its weaker continuity exponent imposes no ceiling on (22)–(23).

The actual normalized exterior inverse before smooth elimination is, with the notation of that construction,

$$
F_z^{-1}=H_z+D_zP F_{{\rm eff},z}^{-1}P D_{L,z}.
\tag{24}
$$

The high-energy factors are holomorphic and bounded on the required weighted spaces. Hence (24) inherits the same $Y_s\to X_{-s}$ modulus. The energy-independent normal-form isomorphism and its inverse preserve these weighted form spaces, so undoing that normalization preserves it as well. The complete physical complementary reconstruction, when included, consists of the same uniformly gapped holomorphic weighted factors and therefore preserves the modulus on its stated physical source and output spaces.

Source dressing is retained in this transfer. In a compact-source matrix, the left source at $z$ is the adjoint of the reflected source at $\bar z$, as in the exact smooth-elimination formula; it is not replaced by an energy-independent cutoff. All these factors are regular in energy, including every lower open and threshold child multiplicity.

## Scope

The result is on each physical side of the continuous spectrum and concerns the actual exterior inverse. It does not remove a possible core matching eigenvalue of the whole Hamiltonian. At an internal threshold the incoming and outgoing values may differ. No continuation through the physical cut is asserted.

The proof never needs a uniform order-four estimate as the exterior boundary is moved. It uses one established inverse on the fixed exterior, the exact four-weight gain there, and the two-space identity (10). The endpoint $s=2$ is outside the stated result; the Hilbert–Schmidt integral in (15) becomes logarithmic there. No additional endpoint assertion is needed for (3)–(5).
