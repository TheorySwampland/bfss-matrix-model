# Spectator planar incoming flux exhaustion

Date: 2026-10-22. Batch: 076. Status: an actual maximal-domain signed-flux theorem under finite incoming observation, with an explicit positive endpoint trace form; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the full [one-way factorization](spectator-planar-one-way-flux.md), [oriented side current](spectator-planar-oriented-side-flux.md), and [signed source and clock estimate](spectator-planar-signed-side-flux.md). No previous coefficient, trajectory, or operator certificate is rerun.

Throughout, \(P_{\min}\) is the actual minimal realization of \(P_h-\zeta h^{4/3}\) for fixed real \(\zeta\), and \(P_{\max}=P_{\min}^*\) is its maximal adjoint realization in the same full physical Hilbert space.

## Result

The original weighted side hypothesis \(\mathcal Y_h(\psi)<\infty\) is not needed for the following exhaustion theorem. Suppose only

$$
\psi\in D(P_{\max}),\qquad J_{\mathrm{in}}(\psi)<\infty,
\tag{1}
$$

where \(J_{\mathrm{in}}\) is the actual unweighted incoming side current of the complete one-way aperture. Then the outgoing current is finite and the aperture energy has an endpoint limit

$$
J_{\mathrm{out}}(\psi)<\infty,\qquad
e_\infty(\psi)=\lim_{t\downarrow0}\|C_a(t)w_\psi(t)\|^2
\in[0,\infty).
\tag{2}
$$

Put \(T=c/R_0\), \(I=E_{\mathrm{ent}}+J_{\mathrm{in}}\), and

$$
\mathcal F_h(\psi)
=\|P_{\max}\psi\|
+h^2R_0^{-2}\|\psi\|
+C_Nh^N\|\psi\|.
\tag{3}
$$

The complete estimate is

$$
\boxed{
\frac{M_C}{T}+J_{\mathrm{out}}+e_\infty
\le CI+\frac{CT}{h^2}\mathcal F_h(\psi)^2
+ChT^2\|\psi\|^2,
}
\tag{4}
$$

and

$$
\boxed{
\left|
\sqrt{J_{\mathrm{out}}+e_\infty}
-\sqrt{E_{\mathrm{ent}}+J_{\mathrm{in}}}
\right|
\le C\left(
\frac{\sqrt T}{h}\mathcal F_h(\psi)
+\sqrt h\,T\|\psi\|
\right).
}
\tag{5}
$$

All forty-four tangential variables and the complete Clifford and physical coefficient fiber remain present. The endpoint term is a genuine limit of the actual aperture observation. It is not an auxiliary self-adjoint boundary condition or an assumed absent channel.

These conclusions apply in particular to \(D(P_{\min})\cap\{J_{\mathrm{in}}<\infty\}\). They do **not** by themselves show that \(e_\infty=0\) throughout that intersection.

## Objects defined before an endpoint condition

Keep the wider proper outgoing localization, positive factor \(E_h\), and polar half-density map from the accepted construction:

$$
w_\psi(t)=E_hB_{\mathrm{wide}}\mathcal U_{\mathrm{pol}}\psi,
\qquad t=c/r,\qquad 0<t\le T.
\tag{6}
$$

The operator estimate

$$
\|w_\psi\|_{L^2((0,T);\mathcal H_\Sigma)}
\le C\|\psi\|
\tag{7}
$$

uses only the positive normalization and ordinary \(L^2\) boundedness. It does not use \(\mathcal Y_h\), an endpoint trace, or a global first-order source norm.

On every compact subinterval \([\delta,T]\), the properly localized full equation gives

$$
(-ih\partial_t+K_t)w_\psi=f_{\mathrm{wide},\psi}
\tag{8}
$$

in the local Hilbert-valued sense. The wider source is allowed to fail to be in \(L^2\) on the entire half-open interval. The quantity needed for the aperture current is its localized source:

$$
g_\psi=C_a f_{\mathrm{wide},\psi}.
$$

The two-cutoff source calculation is an identity of proper operators and distributions. Its separated angular composition, elliptic radial-window reduction, and bounded factorization remainder therefore give directly on \(D(P_{\max})\)

$$
\boxed{\|g_\psi\|_{L^2((0,T);\mathcal H_\Sigma)}
\le C\mathcal F_h(\psi).}
\tag{9}
$$

No global weighted-core approximation is used to extend (9). The right side involves bounded operators applied to \(\psi\) and \(P_{\max}\psi\). The equality of those distributions follows from the accepted factorization. In particular, the original absolute estimate for the wider source by \(h\mathcal Y_h\) is unnecessary here.

As in the signed-flux construction, all aperture transitions lie inside the wider angular plateau, radial-momentum transitions are uniformly elliptic, and the wider radial onset lies strictly below the entry. Any additional actual interface would require its explicit port or source.

Set

$$
C(t)=C_a(t)^*C_a(t),\qquad
e_\psi(t)=\|C_a(t)w_\psi(t)\|^2,\qquad
M_C=\int_0^T e_\psi(t)\,dt.
\tag{10}
$$

The finite entry \(E_{\mathrm{ent}}=e_\psi(T)\) is well-defined by local proper phase smoothing. At fixed \(h\), this finite-section trace is bounded in the maximal graph norm. It is still treated as an explicit incoming datum in the uniform estimates.

The actual oriented-current identity is

$$
\partial_tC+\frac ih[K_t,C]
=\frac1t(J_+^*J_+-J_-^*J_-)+\mathcal E_t,
\qquad \|\mathcal E_t\|\le Ch t^2.
\tag{11}
$$

All aperture faces are included in the positive columns \(J_\pm\). Define their currents first as extended nonnegative forms:

$$
J_{\mathrm{out/in}}(\psi)
=\int_0^T\frac{\|J_\pm(t)w_\psi(t)\|^2}{t}\,dt
\in[0,\infty].
\tag{12}
$$

These definitions require no endpoint trace and no prior finiteness of the outgoing form. The sign is physical: \(J_+\) is outgoing because \(t\) runs opposite to increasing radial distance.

## Finite-radius identity

On every interval \([\delta,T]\), the local equation and (11) give

$$
e_\psi'(t)=q_+(t)-q_-(t)+s_\psi(t)+\epsilon_\psi(t),
\tag{13}
$$

where

$$
q_\pm(t)=t^{-1}\|J_\pm(t)w_\psi(t)\|^2,
$$

$$
s_\psi(t)=-\frac2h\operatorname{Im}
\langle C_aw_\psi,g_\psi\rangle,\qquad
\epsilon_\psi(t)=\langle w_\psi,\mathcal E_tw_\psi\rangle.
\tag{14}
$$

The source and error are globally integrable without a side-weight assumption. If \(F=\|g_\psi\|_{L^2}\), then

$$
\int_0^T|s_\psi|\,dt\le\frac{2F}{h}\sqrt{M_C},
\qquad
\int_0^T|\epsilon_\psi|\,dt
\le ChT^2\|\psi\|^2.
\tag{15}
$$

Write \(J_{\pm,\delta}=\int_\delta^Tq_\pm\,dt\) and \(M_\delta=\int_\delta^Te_\psi\,dt\). Direct integration gives the exact identity

$$
\boxed{
e_\psi(\delta)+J_{+,\delta}
=E_{\mathrm{ent}}+J_{-,\delta}
-\int_\delta^T(s_\psi+\epsilon_\psi)\,dt.
}
\tag{16}
$$

The endpoint term on the left is nonnegative. It must not be set to zero merely because \(\psi\) belongs to the minimal domain.

Multiplication by \(t\) gives a second exact identity:

$$
\boxed{
M_\delta+\int_\delta^Ttq_+\,dt+\delta e_\psi(\delta)
=TE_{\mathrm{ent}}+\int_\delta^Ttq_-\,dt
-\int_\delta^Tt(s_\psi+\epsilon_\psi)\,dt.
}
\tag{17}
$$

These are finite-radius statements for the actual operator. No endpoint evolution, global one-way propagator, or incoming graph-density assertion is hidden in them.

## Exhaustion and endpoint form

Assume \(J_{\mathrm{in}}<\infty\). Since \(M_C<\infty\) by (7), equations (15)–(16) imply a bound independent of \(\delta\):

$$
0\le J_{+,\delta}
\le I+\frac{2F}{h}\sqrt{M_C}+ChT^2\|\psi\|^2.
$$

Monotone convergence proves \(J_{\mathrm{out}}<\infty\). Every term on the right side of

$$
e_\psi(\delta)
=E_{\mathrm{ent}}+J_{-,\delta}-J_{+,\delta}
-\int_\delta^T(s_\psi+\epsilon_\psi)\,dt
$$

now converges. Hence \(e_\psi(\delta)\) has the nonnegative finite limit in (2), and

$$
\boxed{
e_\infty+J_{\mathrm{out}}
=E_{\mathrm{ent}}+J_{\mathrm{in}}
-\int_0^T(s_\psi+\epsilon_\psi)\,dt.
}
\tag{18}
$$

In particular \(\delta e_\psi(\delta)\to0\). Passing to the limit in (17) gives

$$
M_C+\int_0^Ttq_+\,dt
=TE_{\mathrm{ent}}+\int_0^Ttq_-\,dt
-\int_0^Tt(s_\psi+\epsilon_\psi)\,dt.
\tag{19}
$$

There is no need to choose a subsequence of radii or assume a zero endpoint trace.

The endpoint form has a polarized version on

$$
\mathcal D_{\mathrm{in}}
=D(P_{\max})\cap\{J_{\mathrm{in}}<\infty\}.
\tag{20}
$$

This is a vector space, since the incoming observation is a linear map into a direct-sum \(L^2\) space. Applying (2) to linear combinations and polarizing proves that

$$
\mathfrak e_\infty(\psi,\varphi)
=\lim_{t\downarrow0}
\langle C_aw_\psi(t),C_aw_\varphi(t)\rangle
\tag{21}
$$

exists. It is a positive sesquilinear form. No strong limit of \(w_\psi(t)\) or of the transverse unitary evolution is asserted.

## Strong clock bound

Drop the nonnegative terms on the left of (17), and apply Cauchy–Schwarz to its actual localized source:

$$
M_\delta+\int_\delta^Ttq_+\,dt
\le TI+\frac{2TF}{h}\sqrt{M_\delta}
+ChT^3\|\psi\|^2.
$$

Young's inequality and monotone convergence give

$$
\frac12M_C+\int_0^Ttq_+\,dt
\le TI+\frac{2T^2}{h^2}F^2+ChT^3\|\psi\|^2.
\tag{22}
$$

Insert this mass bound into (18), using (15). One obtains

$$
\frac{M_C}{T}+J_{\mathrm{out}}+e_\infty
\le CI+\frac{CT}{h^2}F^2+ChT^2\|\psi\|^2.
\tag{23}
$$

This proves (4) by (9). More precisely, with

$$
\delta_h=\frac{\sqrt T}{h}F+\sqrt h\,T\|\psi\|,
$$

the same calculation yields

$$
|J_{\mathrm{out}}+e_\infty-I|
\le C\delta_h\sqrt I+C\delta_h^2.
$$

Splitting into \(\sqrt I\le\delta_h\) and its complement proves (5).

The endpoint defect therefore has its own explicit bound:

$$
0\le e_\infty
\le CI+\frac{CT}{h^2}\mathcal F_h(\psi)^2+ChT^2\|\psi\|^2.
\tag{24}
$$

At fixed entry radius, normalized \(\psi_h\), and residual \(o(h^{4/3})\), the amplitude error in (5) is again \(o(h^{1/3}L)\). The original source budget survives removal of \(\mathcal Y_h\). What changes is the complete output: it now contains the endpoint contribution as well as lateral outgoing flux.

## Incoming graph and zero-defect completion

The raw incoming map

$$
\mathcal C_{\mathrm{in}}\psi
=t^{-1/2}J_-(t)w_\psi(t)
\tag{25}
$$

is closed on \(L^2\) with its natural domain. Indeed, its restriction to every \([\delta,T]\) is bounded on \(L^2\); a strong limit of (25) is therefore identified with the same local map, and exhaustion identifies it on the whole interval. Thus (20), equipped with the maximal graph norm and \(\|\mathcal C_{\mathrm{in}}\psi\|\), is a Hilbert graph space.

At fixed \(h\), (24) and finite-section boundedness show that \(\mathfrak e_\infty\) is a bounded positive form on this graph space. Equivalently, completing the quotient by its null space gives an endpoint Hilbert space and a bounded linear map

$$
\gamma_\infty:\mathcal D_{\mathrm{in}}\longrightarrow
\mathcal H_\infty,\qquad
\|\gamma_\infty\psi\|^2=e_\infty(\psi).
\tag{26}
$$

This is a current trace constructed from the actual limiting observation. It does not choose a self-adjoint extension.

Every compact physical core vector has zero endpoint trace by properness. Consequently

$$
\overline{\mathcal D_0}^{\,
\|\psi\|+\|P_{\max}\psi\|+\|\mathcal C_{\mathrm{in}}\psi\|}
\subset D(P_{\min})\cap\mathcal D_{\mathrm{in}}\cap\ker\gamma_\infty.
\tag{27}
$$

On this closure the defect in (18) vanishes, and the preceding lateral-flux comparison is recovered without requiring the stronger original side weight. The [minimal flux completion](spectator-planar-minimal-flux-completion.md) formulates this closure using the actual minimal graph space and supplies its approximation criterion.

No equality between the closure in (27) and

$$
D(P_{\min})\cap\{\psi:J_{\mathrm{in}}(\psi)<\infty\}
\tag{28}
$$

is asserted here. Nor is a nonzero endpoint defect on (28) constructed. The precise remaining implication is whether membership in (28), without additional incoming-graph approximation, forces \(\gamma_\infty\psi=0\).

The completed result removes the original \(\mathcal Y_h\) hypothesis from the full finite-incoming exhaustion, positive boundary form, and strong source budget. It retains independent incoming flux and the endpoint output until an actual minimal-domain argument removes that output.
