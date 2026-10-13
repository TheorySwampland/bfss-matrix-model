# Long-pair dark contact coefficient

Date: 2026-10-14. Status: an exact cancellation of the selected endpoint-renormalized scalar-ray coefficient. It combines the actual cubic first-order coupling jet, exact order-$h$ diagonal internal transport, and the canonical second-order vertex. The cancellation holds for every bosonic long-source coefficient parametrizing the decorated central-ray kernel, with the complete Cartan Clifford module. It concerns the pure-bosonic long-pair output; other output polarizations and higher passage orders are not computed. The unit [ENTRY](../ENTRY.md) was reread in full.

## Result

Use the canonical fixed-$e$ oscillator frame and off-resonant dressing of [the second-order crossing vertex](second-order-crossing-vertex.md). At equal unit spacing let

$$
c_1=-e,\qquad c_2=z\eta,\qquad c_3=e,
\qquad |\eta|=1,\quad \eta\perp e,
\qquad z(0)=0,\quad \dot z(0)=\nu\ne0.
\tag{1}
$$

Subtract the common center and velocity if working in center-of-mass-free coordinates. Write $K_\pm=K_{\pm,\eta}$ for the actual splitting derivative at zero and define

$$
\psi_C=\bigl((K_+\widehat\otimes I)C,
 -(I\widehat\otimes K_-)C\bigr),
\qquad \|\psi_C\|^2=8\|C\|^2.
\tag{2}
$$

The result below applies to every

$$
C\in U_{+,B}\otimes U_{-,B}\otimes\mathcal F_C,
\qquad p=|\eta\rangle\langle\eta|,
\qquad \mathcal D=p\otimes I-I\otimes p.
\tag{3}
$$

Thus the allowed source coefficient has $64$ fast dimensions, tensored with the full Cartan module. The actual triangle vector $\psi_C$ is generally decorated: the splitting maps in (2) include their two-fast-fermion components. Let $\Pi$ be the full central-ray derivative-kernel projection, so $\Pi\psi_C=\psi_C$, and let $\Pi_{P,BB}$ retain the pure-bosonic long-pair output.

After exact order-$h$ within-occupation transport, denote the first-order triangle-to-long-pair coefficient by $\widehat C_{PT}(t)$ and its principal gap by $\delta_{PT}(t)$. Put

$$
F_P(t)=\frac{\widehat C_{PT}(t)\Pi}{\delta_{PT}(t)}.
\tag{4}
$$

The quotient is the smooth divided coefficient of [renormalized dark passage](renormalized-dark-passage.md). The selected values are

$$
\boxed{
\Pi_{P,BB}\dot F_P(0)\psi_C=-\frac\nu4\mathcal D C,
\qquad
\Pi_{P,BB}H_2^{\mathrm{eff}}(0)\psi_C
=\frac{i\nu}{4}\mathcal D C.
}
\tag{5}
$$

Consequently its invariant contact coefficient cancels:

$$
\boxed{
\Pi_{P,BB}\mathcal R_P\psi_C
=\Pi_{P,BB}\left(\dot F_P(0)-iH_2^{\mathrm{eff}}(0)\Pi\right)\psi_C
=0
\quad\text{for every }C\text{ in (3).}
}
\tag{6}
$$

In particular, for $C=\eta\otimes f\otimes\sigma$ with $f\perp\eta$, the two normalized contributions are $-\nu/(8\sqrt2)$ and $+\nu/(8\sqrt2)$. The nonzero canonical second-order entry therefore does not survive as this selected order-$h^{4/3}$ dressed ray amplitude. This cancellation also applies when $\sigma$ lies in any of the three matched Cartan classes considered in the frozen model.

Equation (6) extends to the symmetric principal trajectory with the initial geometry and transverse velocity in (1). The principal-flow scope is detailed below. It is not a BFSS packet or radiation conclusion, and it is not a vanishing statement for all long-pair polarizations of the same source.

## Raw splitting

First take the explicit bend curve (1), with its endpoints fixed. Put $r=\sqrt{1+z^2}$. The two short-root quadratic bosonic Hamiltonians in the fixed-$e$ slice have kinetic and potential matrices

$$
A=I+z^2p,\qquad V=r^2I-z^2p.
\tag{7}
$$

Every transverse frequency is $r$. The real oscillator frame that diagonalizes these matrices has coordinate and momentum coefficients

$$
\begin{array}{c|cc}
&t&p_t\\ \hline
\eta&\sqrt{r/2}&i/\sqrt{2r}\\
f\perp\eta&1/\sqrt{2r}&i\sqrt{r/2}
\end{array}
\tag{8}
$$

for a creator; an annihilator reverses the momentum sign. The long-root coefficients remain $1/2$ and $i$. In particular, the first bosonic frame derivative is zero at $z=0$, but its second derivative cannot be dropped in a cubic coupling calculation.

Let $V_\pm(z)$ denote the raw order-$h$ splitting coefficient from a long excitation to two short excitations, so $V_\pm(0)=0$ and $V_\pm'(0)=K_\pm$. For a bosonic source, the exact cubic potential and eliminated-momentum cross term from [the triangle–pair calculation](triangle-pair-transition.md#potential-coefficient), evaluated in (8), give

$$
\begin{aligned}
V_{BB}(z)\eta
&=z\left[\left(1+\frac1{2r}\right)\eta\otimes\eta
-\frac1{2r}I_{\eta^\perp}\right],\\
V_{BB}(z)f
&=\frac z2\left(1+\frac1r\right)
(\eta\otimes f+f\otimes\eta),\qquad f\perp\eta.
\end{aligned}
\tag{9}
$$

Here $I_{\eta^\perp}=\sum_{j=1}^7f_j\otimes f_j$. For example, the potential contribution to $\eta\to f_jf_j$ is $-z/(2r)$ and its kinetic contribution is zero. For $f\to\eta f$ the potential gives $z/4$, while the kinetic term gives $z(1/4+1/(2r))$. The $\eta\to\eta\eta$ potential is zero and the entire coefficient is kinetic. These identities follow from the exact linear-in-$z$ slice expressions before oscillator normalization; retaining only the collinear oscillator coefficients would miss their cubic terms.

The two-short-fermion block has the equally explicit formula

$$
\boxed{
V_{FF}(z)w=-\frac{z}{2r}\gamma^{\eta,w_\perp},
\qquad w_\perp=w-(\eta\cdot w)\eta.
}
\tag{10}
$$

To see this, the short-root spin frames rotate by opposite angles $\pm\alpha/2$, where $\alpha=\arctan z$. On the common eight-dimensional chirality, the sandwich of the transverse Yukawa gamma matrix vanishes for $w=\eta$, while for $w\perp\eta$ it is $-\sin\alpha\,\gamma^{\eta,w}$. The long-boson coordinate normalization contributes $1/2$, and $\sin\alpha=z/r$. The longitudinal Gauss-spin term would require the long-root transverse center difference; this is zero along (1), so it adds nothing to (10). Both charge orientations have the same displayed coefficients on their respective chiralities.

## Raw quotient

Contract (9)–(10) with the fixed initial splitting derivative $K=V'(0)$. The two relevant contractions are

$$
\begin{aligned}
V_{BB}(z)^*K_{BB}
&=z\left(\frac32+\frac5{2r}\right)p
+z\left(1+\frac1r\right)(I-p),\\
V_{FF}(z)^*K_{FF}
&=\frac{2z}{r}(I-p).
\end{aligned}
\tag{11}
$$

The second line uses the squared Hilbert–Schmidt norm $8$ of a unit transverse gamma two-form. Thus, on the bosonic long source,

$$
\boxed{
V(z)^*K
=z\left(1+\frac3r\right)I
+\frac z2\left(1-\frac1r\right)p.
}
\tag{12}
$$

Applying the merging vertex to the two summands of (2) cancels the scalar part of (12). Hence the selected raw interoccupation coefficient is exactly

$$
\boxed{
\Pi_{P,BB}C_{PT}(z)\psi_C
=d(z)\mathcal D C,
\qquad d(z)=\frac z2\left(1-\frac1r\right)
=\frac{z^3}{4}+O(z^5).
}
\tag{13}
$$

The principal triangle and long-pair energies are $2r+2$ and $4$. Their outgoing-minus-source gap is

$$
\delta_{PT}(z)=2(1-r).
\tag{14}
$$

Therefore, before diagonal internal transport, the selected quotient has the exact removable expression

$$
\boxed{
\frac{\Pi_{P,BB}C_{PT}(z)\psi_C}{\delta_{PT}(z)}
=-\frac{z}{4r}\mathcal D C.
}
\tag{15}
$$

Its time derivative at the event is $-\nu\mathcal D C/4$. This is the raw value in (5); the next section verifies that exact internal transport does not change the selected derivative.

## Internal transport

Let $G_T(t)$ and $G_P(t)$ be the complete within-occupation order-$h$ generators in the same frame. Define $U_j$ by $i\dot U_j=G_jU_j$, $U_j(0)=I$, and

$$
\widehat C(t)=U_P(t)^*C_{PT}(t)U_T(t),
\qquad L=\dot C_{PT}(0)=\nu L_{P,\eta}.
\tag{16}
$$

At the event $G_j(0)=Y_j$. Direct differentiation gives

$$
\begin{aligned}
\widehat C'''(0)={}&C_{PT}'''(0)
+3i\bigl(Y_PC_{PT}''(0)-C_{PT}''(0)Y_T\bigr)\\
&+3i\bigl(G_P'(0)L-LG_T'(0)\bigr)\\
&-3\bigl(Y_P^2L-2Y_PLY_T+LY_T^2\bigr).
\end{aligned}
\tag{17}
$$

Three exact selection facts remove all additional terms after applying this formula to (2) and projecting to the pure-bosonic long pair.

* Every triangle-to-pair first-order vertex and its parameter derivatives are even in fast fermion parity and act trivially on the Cartan factor. The relevant cubic orbital, three-root Yukawa, and three-root Gauss-spin vertices all have this property. In contrast, each $Y_j$ is odd in fast fermion parity and odd on the Cartan module. Since $\psi_C$ has even fast parity, both terms containing one $Y$ and $C_{PT}''$ miss the pure-bosonic target. This does not require $C_{PT}''$ to vanish as a full matrix.
* The exact same-bend identities in [the long-pair moment calculation](factorized-crossing-channel.md#long-pair-moment) give $L\psi_C=LY_T\psi_C=LY_T^2\psi_C=0$. They remove the last line of (17) and its $G_P'L$ term.
* The surviving within-occupation part of $G_T'(0)$ is odd in fast fermion parity. Along this symmetric bend, the rootwise horizontal spin frames have zero occupation-diagonal connection. The changing real bosonic widths produce only pair squeezing, also with zero fixed-occupation compression. The derivative of the orbital–slow cross term is proportional to the symmetrized $p_\eta t_\eta$ and is likewise a pure $\pm2$ squeeze. Cubic and three-root terms change the occupation. The remaining Cartan–root Yukawa and Cartan–root Gauss-spin derivatives convert one boson to one fast fermion or conversely. Thus $\Pi_{P,BB}LG_T'(0)\psi_C=0$.

Consequently

$$
\boxed{
\Pi_{P,BB}\widehat C'''(0)\psi_C
=\Pi_{P,BB}C_{PT}'''(0)\psi_C
=\frac{3\nu^3}{2}\mathcal D C.
}
\tag{18}
$$

The corresponding second derivative has zero selected projection. Its raw value is zero by (13), while its internal terms involve $L\psi_C$ and $LY_T\psi_C$, both zero. Therefore the interaction-frame expansion has

$$
\boxed{
\Pi_{P,BB}A_2\psi_C=0,
\qquad
\Pi_{P,BB}A_3\psi_C=\frac{\nu^3}{4}\mathcal D C.
}
\tag{19}
$$

This proves that the selected derivative in (15) persists after exact diagonal transport, without freezing that transport or discarding its first derivative.

## Principal trajectory

The fixed-endpoint curve was used to compute the coefficient as a function of geometry. An actual symmetric principal trajectory can instead be written, after removal of the common center, using endpoints $\pm a(t)e$ and relative middle displacement $z(t)\eta$, with

$$
a(0)=1,\qquad z(0)=0,\qquad \dot z(0)=\nu.
\tag{20}
$$

At $z=0$ the splitting derivative scales as $a^{-3/2}K_\eta$. Its scalar Gram contribution still cancels between the two summands of the fixed source (2). More explicitly, rescaling (12) gives the selected raw coefficient and gap

$$
\begin{aligned}
d(a,z)&=\frac{z}{2a^{3/2}}
\left(1-\frac{a}{\sqrt{a^2+z^2}}\right),\\
\delta_{PT}(a,z)&=2a-2\sqrt{a^2+z^2},\\
\frac{d(a,z)}{\delta_{PT}(a,z)}
&=-\frac{z}{4a^{3/2}\sqrt{a^2+z^2}}.
\end{aligned}
\tag{21}
$$

Thus no common-length velocity or acceleration changes the selected derivative $-\nu/4$ at the base point. Corrections to $z(t)$ beyond its first derivative also leave it unchanged. Equivalently, $d(a(t),z(t))=\nu^3t^3/4+O(t^4)$.

For the triangle principal Hamiltonian, the relative kinetic energy is $\dot a^2+\dot z^2/3$ and the potential is $2\sqrt{a^2+z^2}+2a$. With initially transverse motion, $\dot a(0)=0$, its equations give $\ddot a(0)=-2$ and $\ddot z(0)=0$. Hence the actual gap has $\kappa=-\nu^2$ and $\mu=0$. More generally, even a symmetric parametrization with a nonzero cubic gap coefficient $\mu$ contributes nothing to the selected phase correction, since (19) gives $\Pi_{P,BB}A_2\psi_C=0$.

The internal selection argument remains valid for this symmetric principal jet. Common-length derivatives of the Cartan–root term remain fast-odd, while their rootwise width derivatives have zero occupation-diagonal Berry compression. For the stated initially transverse principal motion, the canonical second-order coefficient at the event is exactly the one in (5), since its base point and velocity agree with those used to compute it. Therefore (6) applies to this principal trajectory, rather than only to the artificially fixed-endpoint curve.

## Consequence

The nonzero selected $H_2^{\mathrm{eff}}$ entry in [the preceding calculation](second-order-crossing-vertex.md) remains correct. It breaks the frozen coefficient-level auxiliary symmetry, but its contribution to the selected invariant passage is canceled by the cubic first-order vertex. Omitting either the moving oscillator normalization, the two-fast-fermion component, the virtual Yukawa–Berry correction, or the required divided coupling would lose this cancellation.

The vanishing in (6) concerns all $64$ bosonic coefficient directions in (3), including the $14$ directions on which the second-order entry alone was nonzero. It does not cover the other $192$ fast coefficient directions of the full $256$-dimensional decorated kernel, nor the non-bosonic long-pair outputs from the same inputs. It also leaves higher contact orders and spatial packet terms unresolved. No nonzero long-pair passage or radiation width is established by this selected ray calculation.

The subsequent [complete contact calculation](complete-dark-contact-coefficient.md) extends the ray cancellation to every decorated coefficient and long-pair output, using the full principal charge, its slow momentum and the spatial Moyal obstruction. The separate [second-order packet calculation](second-order-dark-wavepacket.md) treats the spatial jets and endpoint convention needed to use that coefficient in the actual local PDE.
