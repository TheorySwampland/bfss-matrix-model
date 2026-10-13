# Angular radial crossing dynamics

Date: 2026-10-14. Status: an exact normalized shell representation, a finite radial reduction, and a controlled passage law for the frozen quadratic normal model using the complete actual collinear Yukawa matrix. The normalized stabilizer-singlet packet has a nonzero endpoint-dressed double-short-pair amplitude of order $h^{7/6}$, with error $O(h^{19/16})$. Its probability has an explicit positive coefficient at order $h^{7/3}$. This is a theorem for the specified radial model, not yet a propagation theorem for the full BFSS Hamiltonian or a full Spin(9) sector. The distinction and the remaining comparison problem are stated below. The unit [ENTRY](../ENTRY.md) was reread in full.

## Result

Freeze a regular collinear geometry with short lengths $a,b>0$, $s=a+b$, and put

$$
\lambda=\frac{s^3}{2a^3b^3},\qquad
c=\frac ab+\frac ba+1,\qquad
\chi=1+\frac{a^2+b^2}{s^2},\qquad
\alpha=\frac{\chi s}{2ab},\qquad
b_Y^2=\frac{4\lambda c}{s}.
\tag{1}
$$

The normal bend coordinate is $q=z/\sqrt\chi\in\mathbb R^8$, so its scalar kinetic energy is $|p|^2/2$. Let $L_{P,q}$ and $L_{D,q}$ be the actual first bend derivatives in the unnormalized bend convention $z$; the normal-coordinate vertex is $\sqrt\chi L_{j,q}$. Keep both decorated triangle orientations in $T$, all long-pair polarizations in $P$, all double-short-pair polarizations in $D$, and the full Cartan Clifford module. Let $Y_j$ be the complete collinear within-occupation Yukawa matrix of [the internal calculation](internal-crossing-algebra.md).

The model studied here is

$$
\begin{aligned}
H_{P,h}^{(0)}&=\frac{p^2}{2}+2s+hY_P,\\
H_{T,h}^{(0)}&=\frac{p^2}{2}+2s+\alpha|q|^2+hY_T,\\
H_{D,h}^{(0)}&=\frac{p^2}{2}+2s+2\alpha|q|^2+hY_D,\\
(H_h^{\mathrm{rad}})_{jT}&=h\sqrt\chi L_{j,q},\quad j=P,D,
\qquad (H_h^{\mathrm{rad}})_{DP}=0.
\end{aligned}
\tag{2}
$$

The reverse blocks are adjoints. A fixed radial cutoff equal to one near $q=0$ may be inserted in the off-diagonal vertices. It changes the local statements by arbitrarily high powers of $h$. The model uses actual matrices but freezes the tangential geometry and truncates the normal principal potentials to quadratic order; it does not silently identify (2) with the full Hamiltonian.

Choose a unit Spin(8)-invariant coefficient $C$ in the long-pair fast–Cartan space and define the isometric vector copy

$$
J_u=\frac1{\sqrt{2\lambda}}
\bigl((K_{+,u}\widehat\otimes I)C,
-(I\widehat\otimes K_{-,u})C\bigr),
\qquad \langle J_u,J_v\rangle=u\cdot v.
\tag{3}
$$

Here Spin(8) fixes the chosen long axis. The normalized projected contact packet is

$$
F_h(q)=\frac{(\pi h)^{-2}}{N_h}e^{-|q|^2/(2h)}
\int_{S^7}e^{i\nu u\cdot q/h}J_u\,d\omega(u),
\qquad \nu>0,\quad \|F_h\|=1,
\tag{4}
$$

with normalized sphere measure and exact normalization $N_h$ given below. The definition retains the coherent angular amplitudes.

Take $\rho=h^{5/16}$. At $t=\pm\rho$ apply the annular inverse-gap endpoint unitary specified below, and use the exact diagonal propagators of (2) for the incoming and outgoing references. Denote this dressed passage comparison by $S_h^{\mathrm{rad},d}$. Set $\kappa=\alpha\nu^2$ and $c_1=3^{1/6}\Gamma(2/3)$. Then

$$
\boxed{
P_DS_h^{\mathrm{rad},d}F_h
=i\sqrt\chi\,c_1\kappa^{-2/3}h^{2/3}L_{D,q}Y_TF_h
+O_{L^2}(h^{19/16}).
}
\tag{5}
$$

The displayed vector has norm of order $h^{7/6}$, because $\|L_{D,q}Y_TF_h\|^2=b_Y^2(h/2+O(h^2))$. Consequently

$$
\boxed{
\|P_DS_h^{\mathrm{rad},d}F_h\|^2
=\frac{\chi b_Y^2}{2}\,3^{1/3}\Gamma(2/3)^2\kappa^{-4/3}h^{7/3}
+O(h^{113/48}).
}
\tag{6}
$$

The error exponent exceeds $7/3$ by $1/48$. At equal unit spacing, $\chi=\alpha=3/2$, $b_Y^2=24$, and the coefficient is $18\,3^{1/3}\Gamma(2/3)^2((3/2)\nu^2)^{-4/3}$. No positivity is inferred by averaging fixed-carrier probabilities. It follows from a direct calculation on the normalized state (4).

The analogous order-$h^{7/6}$ long-pair coefficient is zero. The same model estimates give $\|P_PS_h^{\mathrm{rad},d}F_h\|=O(h^{5/4})$; they do not identify its first nonzero later term.

## Normalized shell

Put $r=|q|$, $A=\nu^2/(2h)$, and $n=q/r$. Differentiating the scalar sphere integral gives

$$
\int_{S^7}e^{izu\cdot n}\,d\omega(u)=48z^{-3}J_3(z),
\qquad
\int_{S^7}e^{izu\cdot n}J_u\,d\omega(u)=48i z^{-3}J_4(z)J_n.
\tag{7}
$$

Thus (4) has the exact form

$$
F_h(q)=\frac{48i}{N_h(\pi h)^2}
e^{-r^2/(2h)}\frac{J_4(\nu r/h)}{(\nu r/h)^3}J_n,
\qquad
N_h^2=48e^{-A}\frac{I_4(A)}{A^3}.
\tag{8}
$$

The normalization agrees with [the projection calculation](angular-projected-crossing-packet.md): $N_h^2=384h^{7/2}/(\sqrt\pi\nu^7)(1+O(h))$. In the present argument this factor is included before any estimate. No old unnormalized remainder is divided by $N_h$.

Under the unitary semiclassical Fourier transform, write $\varrho=|p|$ and $\omega=p/\varrho$. Then

$$
\widehat F_h(p)=B_h(\varrho)J_\omega,
\qquad
B_h(\varrho)=\frac{48}{N_h(\pi h)^2}
e^{-(\varrho^2+\nu^2)/(2h)}
\frac{I_4(\nu\varrho/h)}{(\nu\varrho/h)^3}.
\tag{9}
$$

Since $|S^7|=\pi^4/3$, its radial half-density on a fixed annulus about $\nu$ satisfies

$$
|S^7|^{1/2}\varrho^{7/2}B_h(\varrho)
=(\pi h)^{-1/4}e^{-(\varrho-\nu)^2/(2h)}(1+O(h)),
\tag{10}
$$

with the corresponding weighted derivative estimates. The complement of a smaller fixed annulus has exponentially small norm. Formula (10) follows directly from the large-positive-argument expansion of $I_4$ in (9), with its normalization retained. In particular,

$$
\|q^{\mu}p^{\gamma}F_h\|\le C_{\mu,\gamma}h^{|\mu|/2},
\qquad
\|(p^2-\nu^2)^mF_h\|\le C_mh^{m/2}.
\tag{11}
$$

These are estimates on normalized momentum-shell states. There is no fixed Schwartz envelope at one carrier momentum.

For later use, Gaussian integration before angular averaging gives the radial Laplace transform

$$
\mathbb E_h e^{-\sigma r^2/h}
=(1+\sigma)^{-1}
e^{A-A/(1+\sigma)}\frac{I_4(A/(1+\sigma))}{I_4(A)}.
\tag{12}
$$

Hence

$$
\mathbb E_h r^{2m}
=h^m\frac{\Gamma(m+1/2)}{\sqrt\pi}(1+O(h)),
\qquad
Q_h:=\mathbb E_h r^2
=\frac h2+\frac{63h^2}{4\nu^2}+O(h^3).
\tag{13}
$$

The limiting radial density for $r/\sqrt h$ is $2e^{-s^2}ds/\sqrt\pi$, rather than the radial density of an eight-dimensional scalar Gaussian.

## Radial system

Let $K=\operatorname{Spin}(7)$ fix a unit normal direction $n_0$ inside the stabilizer group $G=\operatorname{Spin}(8)$. For each occupation block let $\mathcal F_j$ denote its entire finite fast–Cartan fiber and set

$$
\mathcal H_j=\mathcal F_j^K,
\qquad
\mathcal C_j=-\sum_{i<k}d\rho_j(E_{ik})^2\big|_{\mathcal H_j}.
\tag{14}
$$

A $G$-invariant wavefunction satisfies $\Psi(rgn_0)=\rho_j(g)\Psi(rn_0)$ and is determined by its value in $\mathcal H_j$. Conversely, every such radial value defines a $G$-invariant function. This is an exact unitary reduction after multiplying its radial value by $|S^7|^{1/2}r^{7/2}$.

In $L^2(\mathbb R_+,dr;\mathcal H_P\oplus\mathcal H_T\oplus\mathcal H_D)$, the diagonal blocks of (2) become

$$
-\frac{h^2}{2}\partial_r^2
+\frac{h^2}{2r^2}\left(\mathcal C_j+\frac{35}{4}\right)
+\lambda_j^{(2)}(r)+hY_j\big|_{\mathcal H_j},
\tag{15}
$$

and the off-diagonal block is $h\sqrt\chi\,rL_j(n_0)$. Here $\lambda_j^{(2)}$ is the appropriate scalar quadratic potential in (2). The matrices $Y_j$ commute with $\mathcal C_j$, while multiplication by the vector $q$ connects spherical degrees $l$ and $l\pm1$. This finite matrix system keeps the full Cartan operator; replacing it by a scalar polarization average would change the model.

On spherical degree $l$, $\mathcal C_j=l(l+6)$ and the flattened centrifugal coefficient is $(l+3)^2-1/4$. The regular endpoint inherited from smooth Cartesian functions is $u_l(r)=O(r^{l+7/2})$. The second local behavior $r^{-l-5/2}$ is not square integrable. The initial vector copy $J_n$ has $l=1$, hence

$$
H_{\mathrm{kin},1}
=-\frac{h^2}{2}\partial_r^2+\frac{63h^2}{8r^2},
\qquad
w_h(r)=\frac{i16\sqrt3\,h}{\nu^3N_h}
\sqrt r\,e^{-r^2/(2h)}J_4(\nu r/h).
\tag{16}
$$

The radial half-density $w_h$ has norm one and the regular behavior $O(r^{9/2})$. Thus total stabilizer invariance does not mean zero orbital angular momentum: the orbital vector harmonic compensates the fiber vector representation.

The centrifugal operator must remain inside the exact radial reference. For example,

$$
\mathbb E_h r^{-2}\sim\frac{\sqrt\pi\nu}{4h^{3/2}},
\qquad
\mathbb E_h r^{-4}\sim\frac{\sqrt\pi\nu^3}{120h^{7/2}}.
\tag{17}
$$

These follow by scaling the exact Bessel integrals $\int_0^\infty J_4(z)^2dz/z=1/8$ and $\int_0^\infty J_4(z)^2dz/z^3=1/240$, specializations of [DLMF 10.22.57](https://dlmf.nist.gov/10.22.E57). In particular, $\|h^2r^{-2}F_h\|=O(h^{1/4})$, even though the full kinetic energy is concentrated near $\nu^2/2$. There is a focal core at $r=O(h)$ with mass of order $\sqrt h$. Estimating the centrifugal term by the typical radius $r\asymp\sqrt h$ would miss it.

## Internal defect

The complete derivative-dark identity polarizes to

$$
L_iJ_j+L_jJ_i=0,
\qquad L_i=L_{P\oplus D,e_i},\quad J_i=J_{e_i}.
\tag{18}
$$

Since $F_h=J_qg_h(r)$, differentiation and (18) give two exact identities:

$$
\boxed{L_qF_h=0,\qquad L_pF_h=0.}
\tag{19}
$$

Every scalar radial Hamiltonian preserves the subspace $J_qg(r)$, so its exact propagation preserves the first identity. Thus scalar radial dispersion, including its passage through the focus, does not itself create the first-derivative output.

The full internal matrix changes this conclusion. Put

$$
\mathcal B(n)=L_{D,n}Y_TJ_n,
\qquad
\mathcal B_0=\frac18\sum_{i=1}^8\mathcal B(e_i),
\qquad
\mathcal B_2(n)=\mathcal B(n)-\mathcal B_0.
\tag{20}
$$

The actual Yukawa defect and its mixed-direction extension imply

$$
\boxed{
\|\mathcal B(n)\|^2=b_Y^2,
\qquad
\|\mathcal B_0\|^2=\frac{b_Y^2}{8},
\qquad
\|\mathcal B_2(n)\|^2=\frac{7b_Y^2}{8},
\qquad \mathcal B_0\perp\mathcal B_2(n).
}
\tag{21}
$$

The two outputs have spherical degrees $0$ and $2$, with Casimirs $0$ and $16$. At equal unit spacing their squared norms are $3$ and $21$. In particular, the scalar target channel is present; the defect is not confined to a quadrupole angular state.

Here is the finite algebra behind the angular split. For one orientation write $D_i=Y_WK_i-K_iY_U$. The mixed Ward compression gives $K_i^*R_AK_j=0$ for all $i,j$: this fast-odd operator anticommutes with every source Clifford generator and would otherwise be proportional to fast parity, which is even. Consequently $K_i^*D_j=0$. Together with $K_i^*K_j=\lambda\delta_{ij}I$, the two tensor terms

$$
\mathcal B(e_i)=\frac1{\sqrt{2\lambda}}
\left(D_{+,i}\widehat\otimes K_{-,i}
-K_{+,i}\widehat\otimes D_{-,i}\right)C
\tag{22}
$$

are orthogonal, and $\mathcal B(e_i)\perp\mathcal B(e_j)$ for $i\ne j$. This proves the norm of the trace in (21). Equivariance and invariance of $C$ identify the trace as degree zero and the remainder as degree two, giving the pointwise orthogonality. The same mixed compression gives

$$
L_{P,i}Y_TJ_j=0\quad\text{for all }i,j.
\tag{23}
$$

These are identities of the full Clifford module, not statements about selected Cartan expectation values.

Finally, (13) and (21) give directly on the normalized state

$$
\|L_{D,q}Y_TF_h\|^2=b_Y^2Q_h
=\frac{b_Y^2h}{2}+O(h^2).
\tag{24}
$$

Although $Y_TJ_{n_0}$ stays in degree one, repeated $Y_j$ and $L_j(n_0)$ need not close on the initial vector and the two outputs (20). Equation (15), with its full finite multiplicity spaces, is the exact reduced system; a three-state truncation is not justified by (21).

## Normalized propagation estimate

Write $G_j(t)$ for the exact scalar quadratic propagator in block $j$, excluding its constant matrix $Y_j$. These scalar propagators preserve the vector-harmonic dark subspace. Their Heisenberg coordinates satisfy

$$
q_T(t)=G_T(t)^*qG_T(t)
=q+tp+O(t^2q+t^3p).
\tag{25}
$$

The error is an exact linear combination of $q,p$ with the stated scalar bounds. On (4), the resulting moment estimates are $\||q|^mG_T(t)F_h\|\le C_m(\sqrt h+|t|)^m$. They follow from (11), or directly from the exact harmonic lens transform. They hold uniformly through the Bessel focus; no half-line WKB approximation near $r=0$ is used.

Let

$$
W(t)=G_D(t)^*G_T(t),\qquad
\mathscr D=q\cdot p+p\cdot q,\qquad
E(t)=\exp\left(\frac{i\alpha t^3p^2}{3h}\right).
\tag{26}
$$

All inverse powers of $p^2$ below are multiplied by a fixed momentum cutoff equal to one near $|p|=\nu$. Formula (9) makes the cutoff error arbitrarily small, including after the finite derivatives used here. The following estimates on the indicated normalized vectors suffice:

$$
\begin{aligned}
\left\|\left[W(t)-E(t)\left(1+\frac{i\alpha t^2}{2h}\mathscr D\right)\right]
L_{D,p}Y_TF_h\right\|
&\le C\left(|t|+\frac{t^4}{h}\right),\\
\|(W(t)-E(t))L_{D,q}Y_TF_h\|
&\le C(t^2+\sqrt h\,|t|).
\end{aligned}
\tag{27}
$$

Here is a direct weighted-operator proof. The right generator of $W$ is $i\alpha q_T(t)^2/h$. Conjugating out $E$ gives the dilation term $i\alpha t\mathscr D/h$, together with

$$
\frac{i\alpha}{h}\left[q^2+O(t^2q^2+t^3\mathscr D+t^4p^2)\right].
\tag{28}
$$

The exact dilation $\exp(i\alpha t^2\mathscr D/(2h))$ preserves the normalized weighted estimates up to bounded factors. On $L_{D,p}Y_TF_h$, one has $\|q^2u\|=O(h)$, $\|\mathscr D u\|=O(\sqrt h)$, and $\|\mathscr D^2u\|=O(h)$. Two Duhamel expansions therefore give the first line of (27). The scalar conjugation by $E$ shifts $q$ by $O(t^3p)$, and $t^3\le\sqrt h$ throughout the chosen window, so it preserves the same bounds. Applying the first expansion to $L_{D,q}Y_TF_h$, which has one additional $\sqrt h$ factor in these weighted estimates, gives the second line. The harmonic corrections in (25) are contained in (28). This establishes (27) for the exact relative quadratic propagator, rather than by freezing the spatial phase on a ray.

Now expand the complete constant internal transport only to the order required. The exact scalar darkness (19) removes its zeroth term. The first Born contribution to the double-pair output is

$$
\begin{aligned}
\mathcal A_{D,h}^{(1)}
={}&-\sqrt\chi\int_{-\rho}^{\rho}
t\,W(t)L_{D,q_T(t)}Y_TF_h\,dt
 +O(\rho^4+\sqrt h\,\rho^3)\\
={}&-\sqrt\chi\left[
I_1L_{D,q}+I_2L_{D,p}
+\frac{i\alpha}{2h}I_4\mathscr D L_{D,p}
\right]Y_TF_h
+O(h^{19/16}),
\end{aligned}
\tag{29}
$$

where

$$
I_m=\int_{-\rho}^{\rho}t^mE(t)\,dt,
\qquad \rho=h^{5/16}.
\tag{30}
$$

The first line includes the source factor $e^{-itY_T}$ and the target factor $e^{itY_D}$; their next Taylor terms give the displayed error. In the second line the largest relative-propagator error is $\rho^7/h=h^{19/16}$. Other errors include $\rho^4$, $\sqrt h\rho^3$, and $\rho^5$, all smaller. Notice that the dilation term in (27) must be retained: it changes the leading coefficient after the nominal $t^2$ contribution is integrated.

The order-$C^2$ Dyson contribution from $T$ to $D$ vanishes by the star graph of (2). The first action on the source is bounded by $C|t|(\sqrt h+|t|)$ because of (19) and the internal rotation. With the fixed local vertex cutoff, the third and higher terms are bounded by $C(\sqrt h\rho^4+\rho^5)$. The same conclusion follows without a cutoff from the quadratic weighted estimates. Thus the error in (29) controls the full passage of model (2), not just a formal first Born coefficient.

## Endpoint and bulk

Put $\Delta E=E(\rho)-E(-\rho)$. Two exact integrations by parts give

$$
I_2=\frac{h}{i\alpha p^2}\Delta E,
\qquad
I_4=\frac{h\rho^2}{i\alpha p^2}\Delta E
-\frac{2h}{i\alpha p^2}I_1.
\tag{31}
$$

Consequently the undressed output is

$$
\begin{aligned}
\mathcal A_{D,h}
={}&\mathcal E_{D,h}
+\sqrt\chi\,I_1\left[(p^2)^{-1}\mathscr D L_{D,p}-L_{D,q}\right]Y_TF_h
+O(h^{19/16}),\\
\mathcal E_{D,h}
={}&-\frac{\sqrt\chi h}{i\alpha p^2}\Delta E\,L_{D,p}Y_TF_h
-\frac{\sqrt\chi\rho^2}{2p^2}\Delta E\,\mathscr D L_{D,p}Y_TF_h.
\end{aligned}
\tag{32}
$$

The two endpoint terms have sizes $O(h)$ and $O(h^{9/8})$. They are larger than $h^{7/6}$ and cannot be dropped merely because the whole-line cubic integral of $t^2$ has zero stationary contribution.

The remaining ordered operator simplifies specifically on the normalized radial shell. To see this without a commutative-symbol replacement, write $\widehat F_h(p)=J_pb_h(|p|)$, put $\mathcal S(p)=L_{D,p}Y_TJ_p$ and $\mathcal T=\sum_iL_{D,i}Y_TJ_i$, and use $q=ih\partial_p$. Direct differentiation gives

$$
\begin{aligned}
\widehat{L_{D,q}Y_TF_h}
&=ih\left(\mathcal T b_h+\mathcal S\frac{b_h'}{|p|}\right),\\
\widehat{(p^2)^{-1}\mathscr D L_{D,p}Y_TF_h}
&=ih\left(12\mathcal S\frac{b_h}{p^2}
+2\mathcal S\frac{b_h'}{|p|}\right).
\end{aligned}
\tag{33}
$$

On the fixed annulus the undifferentiated $b_h$ terms have norm $O(1)$ after the displayed bounded angular multipliers. It follows that

$$
\left[(p^2)^{-1}\mathscr D L_{D,p}-L_{D,q}\right]Y_TF_h
=L_{D,q}Y_TF_h+O_{L^2}(h).
\tag{34}
$$

This is the point where radial momentum alignment replaces the generic fixed-carrier transverse fluctuation. The two contributions in (29) combine; ignoring relative propagation would give the wrong sign and coefficient.

Uniformly on that annulus, the remaining cubic integral satisfies

$$
I_1=i c_1h^{2/3}(\alpha p^2)^{-2/3}+O(h/\rho).
\tag{35}
$$

Its tail error acts on a vector of norm $O(\sqrt h)$, hence contributes $h^{3/2}/\rho=h^{19/16}$. Replacing $p^2$ by $\nu^2$ in the leading multiplier costs $O(h^{5/3})$ by (9)–(11). Equations (32)–(35) already prove (5) for the explicitly endpoint-subtracted amplitude. The next paragraph identifies that subtraction with a unitary preparation and measurement.

## Unitary endpoint

Choose a smooth radial annular cutoff $\vartheta_\rho(q)$ equal to one when $|q|/(\nu\rho)$ is near one and supported where that ratio is bounded above and below by fixed positive constants. Define a skew-adjoint matrix multiplier by

$$
\begin{aligned}
(S_\rho)_{DT}(q)&=-\vartheta_\rho(q)
\frac{\sqrt\chi L_{D,q}}{\alpha|q|^2},\\
(S_\rho)_{PT}(q)&=-\vartheta_\rho(q)
\frac{\sqrt\chi L_{P,q}}{-\alpha|q|^2},\\
(S_\rho)_{Tj}&=-(S_\rho)_{jT}^*,\qquad
T_\rho=e^{hS_\rho}.
\end{aligned}
\tag{36}
$$

All other blocks of $S_\rho$ are zero. There is no division at the focus: this multiplier is used only to prepare and measure the endpoints, where the normal wave is on the annulus. It is bounded with $\|S_\rho\|=O(\rho^{-1})$, and $T_\rho$ is exactly unitary.

Write $D_h(t,s)$ for the exact block-diagonal propagator of (2), including $Y_j$, and $U_h(t,s)$ for its full matrix propagator. The comparison used in (5) is precisely

$$
S_h^{\mathrm{rad},d}
=D_h(0,\rho)T_\rho^*U_h(\rho,-\rho)T_\rho D_h(-\rho,0).
\tag{37}
$$

The same geometric multiplier works at both endpoints. The scalar source has radius $\nu|t|+O(t^3)$ and width $O(\sqrt h)$ there. Since $\sqrt h/\rho\to0$, the complement of the chosen annulus has arbitrarily small fixed-power norm. This follows directly by applying (11) to the exact harmonic Heisenberg coordinate, or from the harmonic Bessel formula. Fixed vertex cutoffs can be handled by the same normalized moments.

To first order, (36) contributes the boundary correction

$$
h\left[
U_D^{(0)}(0,t)\frac{\sqrt\chi L_{D,q}}{\alpha|q|^2}
U_T^{(0)}(t,0)F_h
\right]_{-\rho}^{\rho}.
\tag{38}
$$

The raw Born boundary has the opposite sign. Expanding the exact internal source factor, replacing $q_T(t)$ by $q+tp$, and using annular localization identifies (38) with $-\mathcal E_{D,h}$ up to $O(h^{3/2}/\rho)=O(h^{19/16})$. More explicitly, the leading inverse-gap factor is $(p^2)^{-1}L_{D,p}$, and the relative dilation in (27) supplies the second term of (32). Thus the second endpoint term is included by the same unitary dressing; it is not an additional arbitrary subtraction.

There is no unaccounted $h/\rho$ correction on this prepared source. Scalar radial darkness gives, at $t=\pm\rho$,

$$
S_\rho U_T^{(0)}(t,0)F_h
=S_\rho(e^{-itY_T}-I)G_T(t)F_h=O(1).
\tag{39}
$$

Consequently the exponential remainder on that state is $O(h^2/\rho)=O(h^{27/16})$. Evolution of the added order-$h$ endpoint component contributes at most $O(h\rho)=O(h^{21/16})$ beyond the displayed boundary terms. Both are smaller than the error in (5). This proves the stated unitary endpoint interpretation.

Using (23) in the same expansion eliminates the first internal-rotation term toward $P$. Its Born integrand starts with $t^2L_{P,q_T(t)}Y_T^2F_h$, bounded by $C(\sqrt h\,t^2+|t|^3)$. Integration, endpoint matching, and the star-graph remainder give the $O(\rho^4)=O(h^{5/4})$ long-pair bound stated above.

## Outgoing radial profile

The leading output has a concrete normalized shell description. Define $\mathcal B(\omega)$ by (20). In Fourier variables, (5) can equivalently be written

$$
\widehat{P_DS_h^{\mathrm{rad},d}F_h}(p)
=\sqrt\chi\,c_1\kappa^{-2/3}h^{7/6}
\frac{|p|-\nu}{\sqrt h}\,B_h(|p|)\mathcal B(\widehat p)
+O_{L^2}(h^{19/16}).
\tag{40}
$$

Thus the first internal defect produces the first odd radial Gaussian profile about the momentum shell. Its angular fiber splits into the scalar and degree-two outputs (21); their leading probabilities are in the ratio $1:7$. The incoming source is stabilizer-invariant, and so is this complete output. The angular statement describes its orbital and fiber decomposition, not a breaking of that total invariance.

There is also a useful description of the incoming focus. Under the free scalar reference, let $a_t=1+it$. Formula (8) evolves exactly into

$$
F_h(t,q)=\frac{48i\,a_t^{-4}}{N_h(\pi h)^2}
\exp\left[-\frac{r^2+it\nu^2}{2ha_t}\right]
\frac{J_4(\nu r/(ha_t))}{(\nu r/(ha_t))^3}J_n.
\tag{41}
$$

Its second moment is $\nu^2t^2+(1+t^2)Q_h$. On the scale $t=\tau h^{1/3}$, $\tau\ne0$ fixed, the normal phase-space measure is supported on the shell $q/h^{1/3}=\tau\nu\omega$, $p=\nu\omega$, uniformly in $\omega$. Negative times describe an incoming radial wave and positive times an outgoing one. Their flattened radial reflection phase is $-i$. Near $|t|\lesssim\sqrt h$, the exact Bessel expression is necessary; a separate incoming/outgoing Hankel expansion has no uniform small error strong enough for the present coefficient.

The quadratic scalar potentials in (2) remain in the exact references throughout the proof. Their lens transforms replace the free functions $1,t$ by the corresponding harmonic solutions. Simply replacing those potentials by zero would create an order-one phase error on the crossing scale, even though their force changes the shell center only at order $t^3$.

## Actual comparison and scope

The calculation establishes a positive normalized, coherently projected passage into $D$ for (2). It improves on the earlier projection calculation in two ways: it controls the normalized radial family itself, and it includes the full actual internal Yukawa defect rather than treating the instantaneous dark fiber as invariant. It also explains why the first surviving power differs from the fixed-carrier transverse law. Exact scalar radial transport remains dark; the internal rotation and the initial radial position spread combine only after the order-$h$ endpoint contribution is removed.

Several parts of the actual BFSS problem are still outside the theorem. The tangential lengths and axis are dynamical quantum variables, whereas (2) freezes their normal-form parameters. The complete diagonal coefficient varies with position and momentum, and the actual principal normal potentials have higher terms. A full Spin(9) reduction also introduces the shape metric and the compensated angular operator described in [the fixed-type shape calculation](fixed-type-shape-crossing.md). These terms must be compared on the normalized shell family, with its inherited radial boundary condition. They cannot be estimated by replacing the initial packet with a fixed Schwartz envelope.

Tangential aspect fluctuations can enter at the same candidate $h^{7/6}$ order: a width-$\sqrt h$ length fluctuation multiplied by the linear-in-time bend vertex has a cubic-phase contribution of that size. Such terms are not included in the error of the frozen model theorem. The actual comparison must evaluate them together with the radial output.

Even for a scalar radial potential differing from the quadratic one by $O(r^4)$, the crude full-state Duhamel estimate on this family is only

$$
\|(U-U_{\mathrm{quad}})F_h\|
\le C\left(\frac{|t|^5}{h}+h|t|\right).
\tag{42}
$$

At $t\asymp h^{1/3}$ it is $O(h^{2/3})$, much larger than $h^{7/6}$. This does not disprove stability of (5), but it prevents importing it by a bare propagator comparison. A useful next step is a relative-propagator estimate retaining the radial annihilators (19) and the weighted first-action gain in (29). Direct cubic vertex remainders have a smaller integral on this family, but the coupled principal, angular, and tangential dynamics still require that stronger comparison. The established [second-order physical band comparison](second-order-band-dressing.md) has an adequate $O(h^2)$ precision once such a slow radial reduction is justified; it does not itself supply that reduction.

All angular claims here concern the Spin(8) stabilizer at a fixed long axis. They do not identify a full Spin(9) label, prove that a further full-group projection is nonzero, or control its different normalization. In particular, an ordinary stabilizer-singlet packet cannot be used to infer a law in every high angular representation. The full-group representation issue and the local radial passage estimate are separate.

The separate [full angular projection calculation](full-angular-projected-packet.md) now gives nonzero projections and their normalization for the specified invariant-coefficient seed at generic unequal spacing. That seed has only two-row angular support. It does not promote the present radial-model evolution into a normalized full-group passage theorem.

Finally, $D$ is the double-short-pair occupation, rather than an established escaping long-pair channel. The positive coefficient (6) does not give a radiation width, an outgoing global scattering map, or an exclusion of positive eigenstates. The current result is a controlled radial-model mechanism and an exact finite radial system for continuing the actual angularly constrained analysis.

The subsequent [actual squeezed-packet theorem](actual-radial-crossing-packet.md) extends this law to the local BFSS operator and its physical second-order reconstruction at equal spacing, for tangential position width $h^{2/3}$. It uses the actual Cartesian shape potential, an annihilator estimate for its nonradial force, weighted principal comparison, and actual endpoint gaps. The amplitude $h^{7/6}$ and remainder $O(h^{19/16})$ survive for that prepared Spin(8)-invariant family. General tangential envelopes and normalized full Spin(9) evolution remain separate.
