# Smooth opening return

Date: 2026-10-16. Batch: 052. Status: an exact smooth kinetic elimination and preservation of the three-power opening source gain. The high inverse uses the fixed-reference weighted order-zero estimate stated below. This proves the return algebra and its opening bootstrap, conditional on that estimate; it does not supply the separate radiation-free regular-response bound. The unit [entry](../ENTRY.md) was reread in full.

Keep the fixed reference, complete finite opening fiber, normalized inclusion, dressed source, and finite reference correction of [mixed positive threshold reference](mixed-positive-threshold-reference.md). No reference parameter or exterior radius changes in this argument. Put

$$
\epsilon=z-\tau,\qquad D=T+\gamma-\epsilon,
\qquad 1<s<\frac54,\qquad \frac12<t<1,
\qquad s+t<\frac52.
\tag{1}
$$

The stricter last inequality is used on the unfiltered right source. The filtered left source retains its three-power gain throughout the elimination.

## Fixed weighted input

Write $L^2_a=\{u:r^au\in L^2\}$ and retain all finite coordinates in

$$
\mathcal B_a=L^2_a(\mathscr H_{\mathrm o})\oplus\mathbb C^m.
$$

Conjugating the complete return matrix by $\operatorname{diag}(D^{1/2},1)$ gives

$$
\mathcal L(z)=\mathcal L_0(z)+V(z),\qquad
\mathcal L_0(z)=\operatorname{diag}(T-\epsilon,1).
\tag{2}
$$

The required high-inverse input is the fixed-reference estimate

$$
V(z):\mathcal B_{-s}\longrightarrow\mathcal B_s,
\qquad \|V(z)\|\le C_{\mathrm r},
\tag{3}
$$

uniformly on the fixed small complex neighborhood and its physical boundary values. It is an order-zero estimate for the complete conjugated return, rather than a compactness assertion for an unfiltered second-order form. The massive factors remove the opening derivative order: the source and dressing bounds used below are

$$
ED^{-1/2}:L^2_a\longrightarrow\mathcal Y_{a+5/2},
\qquad J_dD^{-1/2}:L^2_a\longrightarrow\mathcal D_a.
\tag{4}
$$

Together with the reflected source estimate and the fixed reference LAP, (4) gives the opening part of (3) when (1) holds. The finite coordinates and their actual cross terms are included in (3). All constants may depend on the already fixed reference.

For every $-s\le a\le s$, the embeddings $\mathcal B_a\subset\mathcal B_{-s}$ and $\mathcal B_s\subset\mathcal B_a$ have norm at most one. Therefore (3) bounds $V$ on each $\mathcal B_a$ with the same constant. This simple observation will permit a single high cutoff for every bootstrap weight.

## Smooth high inverse

Choose a fixed smooth function $0\le\chi\le1$ on $[0,\infty)$ that equals one near zero and vanishes above a finite energy. For sufficiently large $\Lambda$, define

$$
\chi_\Lambda=\chi(T/\Lambda),\qquad q_\Lambda=1-\chi_\Lambda,
\qquad R_\Lambda=q_\Lambda(T-\epsilon)^{-1}.
\tag{5}
$$

The last expression is the smooth Fourier multiplier with symbol $q_\Lambda(|p|^2/2)/(|p|^2/2-\epsilon)$; its numerator vanishes around the possible zero of its denominator. It is not a boundary free inverse on the low kinetic region. Its exact identities are

$$
(T-\epsilon)R_\Lambda=R_\Lambda(T-\epsilon)=q_\Lambda.
\tag{6}
$$

For the fixed bounded neighborhood of $\epsilon=0$,

$$
\|R_\Lambda\|_{L^2_a\to L^2_a}\le C_s\Lambda^{-1},
\qquad |a|\le s.
\tag{7}
$$

Indeed, rescaling $p=\sqrt\Lambda\,\xi$ writes the multiplier as $\Lambda^{-1}m_{\epsilon/\Lambda}(\xi)$. Its kernel has an integrable order-minus-two singularity at the origin and arbitrarily rapid decay at infinity, uniformly for the indicated parameter. Weighted Young's inequality and $r(x)^a/r(y)^a\le C_s\langle x-y\rangle^s$ prove (7), uniformly for $|a|\le s$. The same multiplier maps weighted $H^{-1}$ to weighted $H^1$. Smooth $\chi_\Lambda$ preserves every fixed polynomial weight; no sharp Fourier projection on a weighted space occurs.

Extend the cutoffs to the finite coordinates by

$$
\mathsf X=\operatorname{diag}(\chi_\Lambda,1),\qquad
\mathsf Q=\operatorname{diag}(q_\Lambda,0),\qquad
\mathsf R=\operatorname{diag}(R_\Lambda,0).
$$

Then $\mathsf X+\mathsf Q=1$ and $\mathcal L_0\mathsf R=\mathsf R\mathcal L_0=\mathsf Q$. Fix $\Lambda$ large enough that $C_sC_{\mathrm r}/\Lambda<1/2$. The operator

$$
\boxed{B=1+\mathsf R V}
\tag{8}
$$

has its Neumann inverse on every $\mathcal B_a$, $|a|\le s$, uniformly in that range of weights. These inverses agree on intersections because they are the same convergent series. This is a full-space inverse, not an inverse on the generally nonclosed range of a smooth cutoff.

## Exact low equation

For the complete equation $\mathcal L u=f$, put $p=\mathsf Xu$. Its exact reduction is

$$
\begin{aligned}
u&=B^{-1}(p+\mathsf Rf),\\
\bigl(\mathcal L_0+\mathsf X V B^{-1}\bigr)p
&=\mathsf Xf-\mathsf X V B^{-1}\mathsf Rf.
\end{aligned}
\tag{9}
$$

No projection identity for $\mathsf X$ is used. To check the converse, suppose both equations in (9) hold, initially distributionally in the weighted form domains. Multiplying the first equation by $\mathcal L_0$ and adding the second gives $\mathcal Lu=f$. Substituting this equality into $Bu=p+\mathsf Rf$ then gives

$$
u+\mathsf R(f-\mathcal L_0u)=p+\mathsf Rf,
\qquad p=(1-\mathsf Q)u=\mathsf Xu.
\tag{10}
$$

Thus the low equation enforces its own smooth-cutoff consistency. It requires neither a closed band-limited subspace nor an artificial orthogonal splitting. In particular, every high return in (9) remains to the right of the outer factor $\mathsf X V$.

## Reflected source gain

Let $G=G_{\mathrm r}(z)$ and suppress arguments only where harmless. The reflected exact source identity gives

$$
\mathcal W=(1-G_0)D+E(\bar z)^*J_d(z)
-E(\bar z)^*G E(z).
\tag{11}
$$

Consequently the low opening row of its diagonal interaction is

$$
\begin{aligned}
\chi_\Lambda V_{\mathrm{oo}}
={}&\gamma\chi_\Lambda D^{-1/2}(1-G_0)D^{1/2}\\
&+\gamma\bigl(E(\bar z)D(\bar z)^{-1/2}\chi_\Lambda\bigr)^*
\bigl[J_d(z)-G E(z)\bigr]D^{-1/2}.
\end{aligned}
\tag{12}
$$

The compact inner multiplier $1-G_0$ and the smooth outer Fourier cutoff make the first line compatible with every fixed pair of spatial weights. One may commute $D^{1/2}$ across that multiplier; the resulting commutator has a kernel with rapid off-diagonal decay because $D$ is massive. This also justifies the expression on weighted $L^2$ input, without assuming an extra derivative of that input.

Since $D^{-1/2}$ and $\chi_\Lambda$ commute, the improved actual source estimate is precisely

$$
E D^{-1/2}\chi_\Lambda:
L^2_a\longrightarrow\mathcal Y_{a+3}.
\tag{13}
$$

Its reflected adjoint gains three weights on an arbitrary physical charge-form input. Therefore the direct term in (12) maps $L^2_a$ to $L^2_{a+3}$. The regular feedback has output in $L^2_{3-t}$, since $G$ takes its admissible source into $\mathcal D_{-t}$. For $a\ge-s$, right-source admissibility follows from $a+5/2\ge5/2-s>t$. Thus

$$
\chi_\Lambda V_{\mathrm{oo}}:
L^2_a\longrightarrow L^2_{\min(a+3,\,3-t)},
\qquad -s\le a\le s.
\tag{14}
$$

The opening-to-finite-coordinate column is also retained. Its exact reflected expression is

$$
\begin{aligned}
\chi_\Lambda V_{\mathrm{of}}
={}&-\sqrt\gamma\,\chi_\Lambda D^{-1/2}
J_d(\bar z)^*\Phi C^{1/2}\\
&+\sqrt\gamma\,
\bigl(E(\bar z)D(\bar z)^{-1/2}\chi_\Lambda\bigr)^*
G\Phi C^{1/2}.
\end{aligned}
\tag{15}
$$

The probes have every prescribed finite moment, so the first line has all weights needed here; the second has weight $3-t$. The finite rows carry no spatial-weight loss. In particular (14) extends to the complete low opening row with finite coordinates included.

Combining (8), (14), and (15) proves the desired preservation:

$$
\boxed{
\operatorname{pr}_{\mathrm o}\mathsf X V B^{-1}:
\mathcal B_a\longrightarrow
L^2_{\min(a+3,\,3-t)}.
}
\tag{16}
$$

The reconstructed vector $B^{-1}p$ need not be band-limited. The gain comes from the left low source leg in (12), which survives the exact return unchanged.

## Opening bootstrap

For a homogeneous outgoing solution of the exact low equation at $\epsilon=0$, suppose initially $p\in\mathcal B_{-s}$. Applying the nine-dimensional zero-energy free division estimate to its opening row and (16) gives each strict improvement

$$
a\longmapsto a'
<\min\{a+1,\ 1-t,\ 5/2\}.
\tag{17}
$$

A finite sequence reaches $0<a<1-t$. The same already fixed $B^{-1}$ reconstructs $u$ in $\mathcal B_a$, hence its entire opening component is in $L^2$. Smooth-cutoff consistency supplies the low kinetic graph, and (6) supplies the high graph from the complete equation. The finite reference correction has not been discarded.

This closes the smooth-cutoff return and the opening weight bootstrap under (3). It does not turn the regular boundary response $G_{\mathrm r}^{+}F\in\mathcal D_{-t}$ into an $L^2$ physical vector. That separate step still requires the source-specific vertical response bound or radiation-free division described in the mixed-reference note.
