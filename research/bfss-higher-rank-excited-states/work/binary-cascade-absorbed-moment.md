# Binary cascade absorbed moment

Date: 2026-10-22. Batch: 074. Status: the actual complete impedance source drive is the output of one dissipative physical cascade. Its exact norm, model difference quotient, and energy graph are expressed by absorbed physical mass. A quantitative finite-history formula retains the entire coherent Cook source and every cross term. The remaining infinite absorbed-residence estimate is identified, not assumed. No prescribed-energy bound or eigenvalue claim is made. The unit [ENTRY](../ENTRY.md) and [passive feedback source](binary-passive-feedback-source.md) were read in full; no old certificate or independent review was run.

## Actual cascade

Use the complete physical core and exterior, their common interface, and the energy-independent positive impedance \(Z\) of the passive-feedback note. Write
\(\mathcal H_c=\mathcal H_i\oplus\mathcal H_e\).
Restriction identifies the uncut physical Hilbert space unitarily with this direct sum; it does not identify the operators' domains.

Keep the original port convention: the core incoming and outgoing ports are \(a_-^i,a_+^i\), whereas the exterior incoming and outgoing ports are \(a_+^e,a_-^e\). Define the cascade realization \(H_c\) by the actual physical differential expression on the two domains and the conditions

$$
a_-^i=0,
\qquad
a_+^e=a_+^i .
\tag{1}
$$

Its observed output is

$$
B_cu=a_-^e(u_e).
\tag{2}
$$

Thus the core's outgoing field enters the true exterior. The exterior return is observed before it is fed back into the core. Closing that last connection gives the uncut physical problem; it is not part of \(H_c\).

Let \(R_{i,d}(z)\) and \(R_{e,d}(z)\) be the actual zero-incoming dissipative resolvents, and retain \(P_e,j_i,j_e,R_e\) from the passive-feedback note. Solving (1) for an arbitrary physical source \(q=(q_i,q_e)\) gives the exact resolvent

$$
\boxed{
R_c(z)q=(H_c-z)^{-1}q
=\left(
R_{i,d}(z)q_i,\;
R_{e,d}(z)q_e+P_e(z)j_i(z)q_i
\right).
}
\tag{3}
$$

The outgoing port of this field is precisely the unchanged complete drive:

$$
\boxed{
B_cR_c(z)q
=j_e(z)q_e+R_e(z)j_i(z)q_i
=d_q(z).
}
\tag{4}
$$

Both particular solutions and the exterior field produced by the core source remain in (3). In particular (4) includes early interior forcing and the noncompact completed-wave contribution in the exterior source.

For a domain vector, the core and exterior physical energy identities are

$$
\begin{aligned}
\frac{d}{dt}\|u_i\|^2
&=\|a_-^i\|^2-\|a_+^i\|^2,\\
\frac{d}{dt}\|u_e\|^2
&=\|a_+^e\|^2-\|a_-^e\|^2.
\end{aligned}
\tag{5}
$$

Equation (1) cancels the transmitted flux exactly. Hence

$$
\frac{d}{dt}\|u_i\oplus u_e\|^2
=-\|B_cu\|^2.
\tag{6}
$$

The same Green identity proves dissipativity of \(H_c\). Formula (3) supplies a solution for every \(q\) when \(\operatorname{Im}z>0\), using the actual dissipative impedance problems and full physical Poisson map. The energy identity gives
\(\|R_c(z)\|\le(\operatorname{Im}z)^{-1}\).
Thus \(H_c\) is maximal dissipative and generates the contraction evolution

$$
V_c(t)=e^{-itH_c/h},
\qquad t\ge0 .
\tag{7}
$$

The observed trace in (6) extends by the closed energy form to every \(q\in\mathcal H_c\). No norm estimate obtained by adding separate core and exterior outputs is used.

## Absorbed mass

The bounded positive operators \(V_c(t)^*V_c(t)\) decrease with \(t\). Define their strong limit and the complementary absorbed-mass operator by

$$
A_\infty=\operatorname*{s-lim}_{t\to\infty}
V_c(t)^*V_c(t),
\qquad
A_{\rm abs}=I-A_\infty .
\tag{8}
$$

No strong-stability assumption is made. In particular mass can survive in the exterior without subsequently reaching the absorbing interface output. The exact integrated identity is

$$
\boxed{
\int_0^\infty\|B_cV_c(t)q\|^2\,dt
=\langle q,A_{\rm abs}q\rangle .
}
\tag{9}
$$

Semigroup invariance gives
\(V_c(t)^*A_\infty V_c(t)=A_\infty\).
Consequently the mass which will be absorbed after time \(t\) is

$$
\begin{aligned}
\mathcal A_q(t)
&=\|V_c(t)q\|^2-\langle q,A_\infty q\rangle\\
&=\|A_{\rm abs}^{1/2}V_c(t)q\|^2
=\int_t^\infty\|B_cV_c(s)q\|^2\,ds .
\end{aligned}
\tag{10}
$$

Thus \(\mathcal A_q(t)\) is future absorbed mass, rather than the entire norm of the exterior field.

The Laplace representation of the actual source drive is

$$
d_q(z)=\frac{i}{h}\int_0^\infty
e^{izt/h}B_cV_c(t)q\,dt,
\qquad \operatorname{Im}z>0 .
\tag{11}
$$

Plancherel and (9) sharpen the earlier triangle bound to an exact correlated identity:

$$
\boxed{
\|d_q\|_{H^2(\mathbb C_+)}^2
=\frac{2\pi}{h}\langle q,A_{\rm abs}q\rangle
\le\frac{2\pi}{h}\|q\|^2 .
}
\tag{12}
$$

The factor is \(2\pi/h\), rather than the \(4\pi/h\) bound obtained by estimating the two terms of (4) separately. More substantially, the positive quadratic form in (12) retains their physical correlation.

For comparing energy graphs, define the normalized port

$$
\widetilde d_q=\sqrt{\frac{h}{2\pi}}\,d_q .
\tag{13}
$$

This definition fixes the norm convention; it does not identify the port with an independently chosen source or channel coefficient. Its squared Hardy norm is exactly \(\langle q,A_{\rm abs}q\rangle\).

## Physical model difference quotient

The same fixed-domain resolvent in (3) gives

$$
\boxed{
\frac{d_q(z)-d_q(w)}{z-w}
=d_{R_c(w)q}(z),
\qquad \operatorname{Im}z,\operatorname{Im}w>0 .
}
\tag{14}
$$

Indeed,
\(R_c(z)-R_c(w)=(z-w)R_c(z)R_c(w)\);
apply the actual output trace. In particular the model difference quotient stays in the actual physical source-port range. Its exact norm is

$$
\boxed{
\left\|\frac{d_q(\,\cdot\,)-d_q(w)}
{\,\cdot\,-w}\right\|_{H^2}^2
=\frac{2\pi}{h}
\|A_{\rm abs}^{1/2}R_c(w)q\|^2 .
}
\tag{15}
$$

The right side is absorbed resolvent mass. It is not replaced by an arbitrary Hardy-space norm or by the full resolvent norm of a surrogate source.

The resolvent in (14)–(15) is \(R_c\), with the one-pass conditions (1). It is distinct from the uncut self-adjoint resolvent \(R_H\) that appears after closing the full feedback. In particular the physical Cook evolution below cannot be changed from \(e^{itH_h/h}\) to a backward cascade evolution.

## Exact energy-moment identity

Let \(|hD_E|^\sigma\), \(\sigma>0\), denote the Fourier multiplier by \(t^\sigma\) on the positive spectral-time support in (11). The following equalities hold as extended nonnegative quantities:

$$
\boxed{
\begin{aligned}
\bigl\||hD_E|^\sigma d_q\bigr\|_{H^2}^2
&=\frac{2\pi}{h}\int_0^\infty
t^{2\sigma}\|B_cV_c(t)q\|^2\,dt\\
&=\frac{4\pi\sigma}{h}\int_0^\infty
t^{2\sigma-1}\mathcal A_q(t)\,dt .
\end{aligned}
}
\tag{16}
$$

The first equality is Plancherel, initially at positive height and then by monotone convergence. The second follows directly from (10) and Tonelli:

$$
\int_0^\infty t^{2\sigma-1}
\int_t^\infty\|B_cV_c(s)q\|^2\,ds\,dt
=\frac1{2\sigma}\int_0^\infty
s^{2\sigma}\|B_cV_c(s)q\|^2\,ds .
\tag{17}
$$

No boundary term at infinity is discarded. For a finite \(T\), the corresponding identity is

$$
\begin{aligned}
\int_0^T t^{2\sigma}\|B_cV_c(t)q\|^2\,dt
&=2\sigma\int_0^T t^{2\sigma-1}\mathcal A_q(t)\,dt\\
&\quad-T^{2\sigma}\mathcal A_q(T).
\end{aligned}
\tag{18}
$$

In the normalized convention (13), two useful special cases are

$$
\boxed{
\begin{aligned}
\bigl\||hD_E|^{1/2}\widetilde d_q\bigr\|_2^2
&=\int_0^\infty\mathcal A_q(t)\,dt,\\
\|h\partial_E\widetilde d_q\|_2^2
&=2\int_0^\infty t\,\mathcal A_q(t)\,dt .
\end{aligned}
}
\tag{19}
$$

These are precise source-conditioned equivalences. A first energy graph for the actual port requires the first weighted absorbed-residence integral; a half graph requires its unweighted integral. Counting all surviving exterior norm instead would generally give a different and stronger condition.

For example, if the original \(q\) has norm \(O(h^5)\), the bound

$$
\int_0^\infty t\,\mathcal A_q(t)\,dt\le Ch^{10}
\tag{20}
$$

is exactly the additional \(O(h^5)\) normalized first graph needed beyond the already proved \(O(h^5)\) normalized port norm. Equation (20) is not inferred from dissipation alone.

## Entire coherent Cook source

Let \(\mathcal I_{\rm sp}\) be the physical restriction into \(\mathcal H_c\), and put

$$
\begin{aligned}
q_h&=\mathcal I_{\rm sp}e_{0,h},\\
f_h(s)&=\mathcal I_{\rm sp}e^{isH_h/h}F_{0,h}(s),\\
q_h&=\frac{i}{h}\int_0^\infty f_h(s)\,ds .
\end{aligned}
\tag{21}
$$

Here \(F_{0,h}=\chi(H_h)\mathcal F_h^\sharp\) is the entire original completed source. Its terminal \(-\chi(H_h)W_hb_4\) term, early core contribution, all exterior histories, and all physical complements remain. The unitary group in (21) is the full physical group, not \(V_c\). The accepted source estimate gives

$$
\|f_h(s)\|\le Ah^6(1+s)^{-3}.
\tag{22}
$$

For \(\sigma\ge0\) and finite \(T\), define the bounded positive observation form

$$
G_{\sigma,T}
=\int_0^T
t^{2\sigma}V_c(t)^*B_c^*B_cV_c(t)\,dt,
\qquad
0\le G_{\sigma,T}\le T^{2\sigma}I .
\tag{23}
$$

The integral in (23) is defined by the admissible output form from (9). The full coherent quadratic expression is

$$
\boxed{
\begin{aligned}
\int_0^T t^{2\sigma}
\|B_cV_c(t)q_h\|^2\,dt
=\frac1{h^2}\int_0^\infty\!\!\int_0^\infty
\langle f_h(r),G_{\sigma,T}f_h(s)\rangle\,dr\,ds .
\end{aligned}
}
\tag{24}
$$

For finite \(T\), (22) and boundedness of \(G_{\sigma,T}\) justify the double integral. If the original source is expanded into its histories, (24) contains every ordered pair of histories, including the cross terms with the negative terminal completion. The total quadratic form is positive; its individual cross terms are not replaced by positive separate-source estimates.

The same formula with \(G_{\sigma,T}\) replaced by \(A_{\rm abs}\) gives

$$
\|d_{q_h}\|_{H^2}^2
=\frac{2\pi}{h^3}
\int_0^\infty\!\!\int_0^\infty
\langle f_h(r),A_{\rm abs}f_h(s)\rangle\,dr\,ds .
\tag{25}
$$

Thus (12), (16), and (24) apply to the actual unchanged source, rather than to independent arbitrary Hardy vectors.

## Finite-history approximation

There is a quantitative way to retain the source correlation while truncating its birth integral. Set

$$
q_{h,S}=\frac{i}{h}\int_0^S f_h(s)\,ds .
\tag{26}
$$

This is an approximation used to estimate \(q_h\); it is not a new preparation. Equation (22) gives

$$
\|q_h-q_{h,S}\|
\le\frac A2h^5(1+S)^{-2}.
\tag{27}
$$

Because the unweighted cascade observation is a contraction by (9), for every finite absorption time \(T\),

$$
\boxed{
\left\|\mathbf1_{[0,T]}(t)t^\sigma
B_cV_c(t)(q_h-q_{h,S})\right\|_{L^2_t}
\le\frac A2h^5T^\sigma(1+S)^{-2}.
}
\tag{28}
$$

In particular, for any fixed \(\epsilon>0\), choose
\(S(T)=(1+T)^{\sigma/2+\epsilon}\). Then the right side is at most
\(Ch^5(1+T)^{-2\epsilon}\).
The reverse triangle inequality proves the exact extended-limit criterion

$$
\boxed{
\begin{aligned}
&\left|
\left\|\mathbf1_{[0,T]}t^\sigma
B_cV_c(t)q_{h,S(T)}\right\|_2
-\left\|\mathbf1_{[0,T]}t^\sigma
B_cV_c(t)q_h\right\|_2
\right|
\le Ch^5(1+T)^{-2\epsilon},\\
&\lim_{T\to\infty}
\left\|\mathbf1_{[0,T]}t^\sigma
B_cV_c(t)q_{h,S(T)}\right\|_2
=\|t^\sigma B_cV_c(t)q_h\|_2 .
\end{aligned}
}
\tag{29}
$$

The limit may be infinite. Therefore a uniform \(O(h^5)\) estimate for the finite-history fields on the first line, for \(T\ge1\), is equivalent to
\(\||hD_E|^\sigma\widetilde d_{q_h}\|_2=O(h^5)\)
in the normalized convention (13). The interval \(0\le t\le1\) is already controlled by (9). For the first graph, \(\sigma=1\), one may choose \(0<\epsilon<1/2\); absorption time \(T\) then requires only the source birth interval \(S(T)=(1+T)^{1/2+\epsilon}\), with the explicit vanishing error in (29).

Each finite-history field still has the exact quadratic form (24), with both birth integrals cut at \(S(T)\). No core/exterior term or history cross term is removed. This supplies a constructive finite-history criterion, while the uniform large-\(T\) absorbed-residence estimate itself remains to be proved.

## Physical atom and scope

The survival operator \(A_\infty\) belongs to the open cascade. It is not the point-spectrum projection of the uncut Hamiltonian, and \(A_{\rm abs}\) need not commute with \(H_h\). A genuine positive-energy physical atom of the original source therefore remains inside (21), (24), and (25), including its cross terms with other physical components. Its nonradiating closed-feedback residue is not a reason to delete it from the actual forced port.

This distinction is also why the cascade difference quotient (14) uses \(R_c(w)q_h\), while the closed-feedback model involves the full \(R_H(w)e_{0,h}\). Neither is substituted for the other.

The new correlated estimate is the exact cascade identity (12), together with the full-source finite-history error (28). The new source-conditioned graph criterion is the absorbed-residence equality (16)–(20), evaluated on the complete coherent expression (24). It identifies the remaining quantity without assuming a source-independent LAP bound, a generic Hardy input, or continued capture of the physical evolution.
