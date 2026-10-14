# SU(4) channel spectrum

Date: 2026-10-14. Batch: 043. Status: the complete $3+1$ channel spectrum and the combined SU(4) channel set, with full form inverses and threshold geometry. This is a model theorem used by the separate global assembly; it does not assume that assembly in its proof. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Fix a sufficiently small positive angle $\theta$ common to the actual child forms, and write

$$
A_j=H_j(i\theta),\qquad a=e^{-2i\theta},\qquad j=2,3.
$$

The full physical $3+1$ channel is

$$
\mathcal A_{31}=A_3\otimes I+I\otimes aT_C,
\qquad T_C=-\frac12\Delta_c,\quad c\in\mathbb R^9,
\tag{1}
$$

after an orthonormal normalization of the center mass metric. Its complete relative Clifford module is tensored into the space. No child position, energy, occupation or angular cutoff is imposed. Then

$$
\boxed{
\sigma(\mathcal A_{31})=\sigma_{\mathrm{ess,F}}(\mathcal A_{31})
=\Sigma_{31}:=\sigma(A_3)+a[0,\infty).
}
\tag{2}
$$

The set is already closed. Off it, the inverse is locally uniformly bounded from the entire channel form dual to its form domain.

Together with [the complete two-child channel theorem](two-child-distorted-spectrum.md), the SU(4) channel set is

$$
\boxed{
\Sigma_4=\bigl[\sigma(A_3)+a[0,\infty)\bigr]
\cup\bigl[\sigma(A_2)+\sigma(A_2)+a[0,\infty)\bigr].
}
\tag{3}
$$

The $2+1+1$ and complete-breakup model spectra are subsets of (3). Both equal-block exchange sectors in the second model retain its entire set. A fixed ordinary-type or exact-superspin restriction can change a channel set and is not imposed in (2)–(3).

Put $\mathcal P_j=\sigma_{\mathrm p}(H_j)\cap(0,\infty)$ and $\Lambda_2=\{0\}\cup\mathcal P_2$. Its exact positive-real intersection is

$$
\boxed{
\Sigma_4\cap(0,\infty)
=\mathcal P_3\cup\bigl[(\Lambda_2+\Lambda_2)\cap(0,\infty)\bigr].
}
\tag{4}
$$

All nonreal child poles remain in the complex set (3). The zero in $\Lambda_2$ is a spectral threshold; (3)–(4) do not require a normalizable child zero mode.

## Actual SU(3) spectral wedge

The established [global SU(3) theorem](su3-distorted-essential-spectrum.md) gives

$$
\sigma_{\mathrm{ess,F}}(A_3)
=\Sigma_3=\sigma(A_2)+a[0,\infty),
\tag{5}
$$

with Fredholm index zero off this set and a meromorphic resolvent there. The complete child spectrum $\sigma(A_2)$ lies in the closed wedge $\mathcal W_\theta$ between $[0,\infty)$ and $a[0,\infty)$. This wedge is a convex cone for the stipulated small angle, so $\Sigma_3\subset\mathcal W_\theta$.

The same physical-sheet argument extends the wedge inclusion to the full $A_3$ spectrum, rather than just its essential part. The actual SU(3) form has the initial physical resolvent matrix-element identity and total forward analytic test families at both parameter signs, as recorded in the real-pole part of the global theorem. Test its meromorphic resolvent against those two families. On the connected open complement of $\mathcal W_\theta$, the physical resolvent is holomorphic, and the tested initial identity near the negative real axis continues uniquely. At a putative pole there, every tested Laurent coefficient vanishes. Totality at the two signs makes the operator coefficient zero. Such a pole is impossible.

There is no remaining non-Fredholm spectral point outside the wedge by (5). Hence

$$
\boxed{\sigma(A_3)\subset\mathcal W_\theta.}
\tag{6}
$$

This uses the same residue argument as [physical-sheet pole exclusion](su3-binary-model-spectrum.md#physical-sheet-pole-exclusion), with the actual SU(3) essential set retained. It does not diagonalize a nonnormal child or assume a resolvent upper bound from spectral distance.

The existing nonthreshold real-pole correspondence and (5) also give

$$
\boxed{
\sigma(A_3)\cap[0,\infty)=\{0\}\cup\mathcal P_2\cup\mathcal P_3.
}
\tag{7}
$$

Indeed every positive child energy belongs to the essential set. At every positive real point outside $\mathcal P_2$, a spectral point is an isolated finite pole and is exactly a physical $H_3$ eigenvalue. A physical $H_3$ eigenvalue already lying in $\mathcal P_2$ is covered by the first term. No finite-pole description at a child threshold is asserted. Zero belongs to (5).

## Channel realization and closed set

Let $\mathcal Q_3$ be the physical common form domain, equipped with the graph norm of $H_3+C_0\ge1$. The product form of (1) is closed sectorial on

$$
\mathcal V_{31}
=L_c^2(\mathcal Q_3)\cap H_c^1(\mathcal H_3).
\tag{8}
$$

This follows from the actual child form estimate and the positive rotated center kinetic term. The sum is defined first on algebraic form tensors, then completed in the sum norm. A bounded scalar shift gives coercivity. Its associated operator is the realization meant in (1).

If $\mu_n+a t_n$ converges with $\mu_n\in\sigma(A_3)$ and $t_n\ge0$, (6) and $\operatorname{Re}a>0$ bound the real parts of both summands. The wedge then bounds their imaginary parts. A convergent subsequence of $\mu_n$ and of $t_n$ yields a point in the same sum, proving that $\Sigma_{31}$ is closed. The same reasoning proves closedness of the $2+2$ set; their finite union in (3) is closed.

## Full form inverse

Fourier transformation in $c$ gives fibers $A_3+a t$, $t=|\xi|^2/2$. For fixed bounded $z$, the actual child coercivity gives

$$
\operatorname{Re}\{q_{3,i\theta}[u]+(at-z)\|u\|^2\}
\ge c\|u\|_{\mathcal Q_3}^2
+(\operatorname{Re}a\,t-C-\operatorname{Re}z)\|u\|^2.
\tag{9}
$$

For large $t$, this is uniformly coercive in

$$
\|u\|_{\mathcal Q_{3,t}}^2
=\|u\|_{\mathcal Q_3}^2+t\|u\|^2.
$$

It gives a uniform form-dual inverse and a Hilbert inverse of order $(1+t)^{-1}$. If $z\notin\Sigma_{31}$, each remaining fiber is invertible. On the compact remaining $t$ interval, its Hilbert resolvent is uniformly bounded by norm continuity on the actual resolvent set.

The passage to the form inverse is explicit. For $w=z-at$, choose a fixed coercive form parameter $-c_0$, write $\mathbb A_3(w):\mathcal Q_3\to\mathcal Q_3^*$ for the form map, and set

$$
u_0=\mathbb A_3(-c_0)^{-1}F,
\qquad
u=u_0+(w+c_0)(A_3-w)^{-1}u_0.
\tag{10}
$$

The energy estimate from the child form bounds the Hilbert resolvent into $\mathcal Q_3$. Therefore (10) is a bounded solution of $\mathbb A_3(w)u=F$, with norm continuous in $w$. On the compact fiber interval all $\mathcal Q_{3,t}$ norms are uniformly equivalent. Integrating the large and compact fiber bounds proves

$$
\boxed{
\| (\mathcal A_{31}-z)^{-1}\|_{\mathcal V_{31}^*\to\mathcal V_{31}}
\le C_{\theta,z},\qquad z\notin\Sigma_{31},
}
\tag{11}
$$

locally uniformly off that closed set. This proves the spectral upper inclusion in (2). It includes the whole nonnormal child response at each compact fiber; no inverse-distance upper estimate or nonself-adjoint square-root-domain identity is used.

## Essential lower inclusion

Every point $\mu\in\sigma(A_3)$ has a normalized child sequence with bounded form norm and vanishing form residual. Off $\Sigma_3$ use an actual eigenvector at the finite pole, since the Fredholm index is zero. On $\Sigma_3$ use the actual physical form singular sequence in [the global SU(3) construction](su3-distorted-essential-spectrum.md#essential-lower-inclusion). Its norm and form graph were controlled in that proof. Approximate by the physical compact form core when needed.

Fix $t\ge0$. Take normalized smooth free-center packets $f_n$ with residual at $t$ tending to zero and with centers tending to infinity, their widths tending to infinity more slowly than their displacement. Tensor them with the child vectors and a fixed relative Clifford vector. The product has unit Hilbert norm, bounded $\mathcal V_{31}$ norm, and

$$
\| (\mathcal A_{31}-\mu-at)\Psi_n\|_{\mathcal V_{31}^*}\longrightarrow0.
\tag{12}
$$

The supports escape in the free center variable, so the bounded sequence is weakly null in the form space. This contradicts form Fredholmness: the embedding $\mathcal V_{31}\hookrightarrow\mathcal H_{31}$ gives a uniform lower bound on its form norm, while a Fredholm map is bounded below modulo a compact error. The standard shifted-form realization identity used in the child theorem equates form Fredholmness with operator Fredholmness. This proves the reverse inclusion in (2).

The proof deliberately uses form-core approximation. It does not assert that a spatial cutoff approximates a complex child eigenvector in its full operator graph norm. A $3+1$ partition has no equal-size block exchange. The corresponding $2+2$ exchange assertion, with its graded child swap and center reversal, was already established in the two-child model theorem.

## Refined partition and index geometry

The direct $2+1+1$ model is $A_2$ plus free motion in eighteen center coordinates and its full center Clifford module. The same Fourier argument gives its spectrum and form inverse with set

$$
\Sigma_{211}=\sigma(A_2)+a[0,\infty).
\tag{13}
$$

Its two free kinetic energies fill a single nonnegative half-line. The equal singleton exchange can be imposed by pairing packets supported in disjoint chambers, preserving the singular sequence. Since $0\in\sigma(A_2)$,

$$
\Sigma_{211}\subset\Sigma_{22}.
$$

Alternatively (5) gives $\Sigma_{211}\subset\sigma(A_3)\subset\Sigma_{31}$. Complete breakup gives $a[0,\infty)$, also a subset. Hence the refinements contribute no additional spectral set beyond (3), although their actual chart estimates are necessary in a global parametrix.

Each set in (3) is invariant under addition of $a[0,\infty)$, so

$$
\Sigma_4+a[0,\infty)=\Sigma_4.
\tag{14}
$$

If $z\notin\Sigma_4$, then $z-ta\notin\Sigma_4$ for every $t\ge0$; otherwise adding $ta$ would put $z$ in the set. The wedge bound puts $\Sigma_4$ in $\operatorname{Re}(\bar az)\ge0$. Thus every point of its complement can be joined by such a path to the opposite open half-plane, where all points can be joined. The complement is connected.

For any actual global SU(4) operator whose Fredholm set contains this complement and which has a sufficiently negative real resolvent point, this geometry makes its Fredholm index zero there. Establishing the required global Fredholm estimate is the separate assembly problem; (14) does not establish it alone.

## Positive-real threshold geometry

In the positive-angle convention, every summand in (3) has nonpositive imaginary part by the child wedges. A positive real sum forces every summand to be real and all center kinetic parameters to be zero. Equations (7) and the child real-pole correspondence yield

$$
\Sigma_{31}\cap(0,\infty)=\mathcal P_2\cup\mathcal P_3,
$$

$$
\Sigma_{22}\cap(0,\infty)
=(\Lambda_2+\Lambda_2)\cap(0,\infty).
$$

The second set already contains $\mathcal P_2$, proving (4). It is countable. The established finite total SU(3) point count below each ceiling makes $\mathcal P_3$ locally finite. The child set $\mathcal P_2$ is locally finite away from zero; possible zero accumulation is kept.

If distinct pair sums converge to a positive $E$, nonnegative summands remain bounded. If both stay bounded away from zero, child local finiteness leaves only finitely many pairs, a contradiction. Thus one summand tends to zero, and the other tends to $E\in\mathcal P_2$. Adding the locally finite $\mathcal P_3$ does not create a new positive accumulation point. Consequently

$$
\boxed{(\Sigma_4\cap(0,\infty))'\cap(0,\infty)
\subset\mathcal P_2.}
\tag{15}
$$

In particular the positive-real set is locally finite away from $\mathcal P_2$. At inherited child energies it may accumulate through two-child sums. No claim of uniform threshold clearance at high energy is made; the child mesh already prevents one.

## Global boundary

The actual local $3+1$ and $2+2$ Schur reductions compare to the models here with decaying form errors. Their complementary inverses and the model inverses (11) supply local pieces of a possible global inverse. The $2+1+1$ and regular-overlap constructions still have to match the actual coordinate deformation, and noncompact cutoff commutators must be small in the complete physical form norm. Those are not compactness consequences of the spectral set.

Once a separate global construction proves the full Fredholm equality, (3) and (4) identify its essential set and positive-real thresholds. As a model theorem, this note does not produce a physical SU(4) eigenvalue. A child eigenstate is accompanied by free center motion, and its translated energy belongs to the essential channel set.
