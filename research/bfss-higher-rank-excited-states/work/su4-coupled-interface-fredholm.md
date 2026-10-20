# SU(4) coupled interface Fredholm family

Date: 2026-10-20. Batch: 065. Status: a selected Fredholm realization of the actual complete-child coupled principal, including its narrow angular connection, massive feedback, a reflected finite-dimensional border, and unweighted bounds for its massive compression. A finite selected kernel is retained; its square integrability is not inferred from compactness. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The inputs are the actual [conic Born comparison](su4-conic-born-comparison.md), the [whole fine leaf extension](su4-whole-fine-leaf-extension.md), and the solved exterior matrix in [covariant interface resolvent](su4-covariant-interface-resolvent.md). The Born comparison is used with a padded conic inverse-square weight. No Born-kernel injectivity or small angular derivative is assumed.

## Actual coupled form

Retain the complete coarse product and the complete finite positive fine leaf:

$$
L=H_3+T_y,\qquad l=e+T_x+T_y,\qquad e>0.
\tag{1}
$$

Let \(U\) be the actual globally cut comparison column. Its cutoff is one on every coefficient support below. The full unused child and fine components remain as in the extension construction. Write

$$
D=\nabla\theta\cdot\nabla+\tfrac12\Delta\theta,\qquad
D^*=-D,\qquad
v=\tfrac12|\nabla\theta|^2.
\tag{2}
$$

The original angle \(\theta\) is fixed, possibly narrow. Outside its fixed core, its derivatives are supported in a padded comparable cone and have orders
\[
\nabla\theta=O(r^{-1}),\qquad
\Delta\theta=O(r^{-2}),\qquad r=\langle x,y\rangle.
\]
The coupled principal is the closed form

$$
\mathbb P=
\begin{pmatrix}
L+UvU^*&UD\\
D^*U^*&l+v+\gamma
\end{pmatrix}.
\tag{3}
$$

Fix a bounded real window \(\mathcal I\) with
\[
\delta=e+\gamma-\sup\mathcal I>0.
\]
The massive inverse

$$
R_m(z)=(l+v+\gamma-z)^{-1}
\tag{4}
$$

is uniformly bounded \(H^{-1}\to H^1\) on a complex neighborhood of that window, and is norm holomorphic there. The form \(l+v+\gamma\) has the usual \(H^1\) domain: \(v\) is bounded on the fixed exterior and its retained core. Positivity of \(v\) supplies the gap; its size need not be small. The mixed form in (3) is continuous on \(\mathcal V_L\oplus H^1\) and has arbitrarily small relative fine kinetic bound plus a coarse Hilbert bound. Thus (3) has its ordinary self-adjoint form realization.

Choose a nonnegative smooth

$$
w=r^{-1}\psi_{\rm cone},
\tag{5}
$$

where the padded cutoff is one on the supports of \(v,\nabla\theta,\Delta\theta\), and is supported inside the admitted child exterior. A fixed full-radius core contribution is retained separately as described below. Division by \(w\) is performed only on those coefficient supports. Put

$$
A=w^{-1}D,\qquad
V_0=w^{-2}v,\qquad
C(z)=V_0-A R_m(z)A^*.
\tag{6}
$$

The coefficients of \(A\) and their required derivatives are bounded, so
\[
A:H^1\longrightarrow L^2,\qquad A^*:L^2\longrightarrow H^{-1}.
\]
Consequently \(C(z)\) is a bounded norm-holomorphic operator on the ordinary fine Hilbert space, with \(C(\bar z)^*=C(z)\). Its norm may depend on the fixed narrow angle and on \(\delta\). Most importantly, the exact form identity is

$$
\boxed{
v-D R_m(z)D^*=wC(z)w.
}
\tag{7}
$$

The factor \(A^*\) includes the derivative of the coefficients in its true adjoint. It is not replaced by the pointwise negative of \(w^{-1}D\).

## Selected source equation

Let

$$
J=Uw,\qquad R(z)=(L-z)^{-1},\qquad
B(z)=J^*R(z)J.
\tag{8}
$$

The actual massive Schur complement is

$$
S(z)=L-z+J C(z)J^*.
\tag{9}
$$

The complete free-\(y\) critical product estimate makes \(B(z)\) uniformly bounded on the fine Hilbert space and supplies its selected strong boundary limits, with reflected adjoint continuity. All child atoms, including zero, and the entire continuous child spectrum remain in \(R\). The same holds for

$$
B_f(z)=w(l-z)^{-1}w.
\tag{10}
$$

The Batch 064 comparison applies verbatim to the test multiplier \(w^2\): it is a bounded nonnegative conic inverse-square multiplier on the same actual section support. Hence

$$
\boxed{
B^\pm(E)-B_f^\pm(E)
\text{ is compact and norm continuous on }\mathcal I.
}
\tag{11}
$$

This includes selected nonreal-to-boundary norm convergence of the difference. No norm continuity of \(B\) itself at a critical threshold is required.

For a coarse effective source \(f_0\), set \(a=J^*u\). The selected Schur equation is exactly

$$
\boxed{
F(z)a=J^*R(z)f_0,\qquad
F(z)=1+B(z)C(z),\qquad
u=R(z)\bigl(f_0-JC(z)a\bigr).
}
\tag{12}
$$

This defines the selected solution class. An arbitrary distributional homogeneous addition to \(R^\pm\) is not admitted.

The free counterpart is
\[
F_f(z)=1+B_f(z)C(z).
\]
Its Schur inverse is the upper-left compression of the complete free matrix
\[
\mathbb P_f=
\begin{pmatrix}l+v&D\\D^*&l+v+\gamma\end{pmatrix}.
\]
On the solved exterior realization the exact source identity is

$$
F_f(z)^{-1}
=1-w[S_f(z)]^{-1}w\,C(z),
\tag{13}
$$

where \(S_f=l-z+wCw\). The full matrix inverse from Batch 063 bounds the right side uniformly and gives selected strong and reflected continuity, including at \(E=e\). The connection and its Born term remain in that solved matrix; neither is treated as a compact scalar error.

Combining (11) and (13) gives

$$
F_f^{-1}F
=1+F_f^{-1}(B-B_f)C.
\tag{14}
$$

The correction in (14) is compact and norm continuous. Uniformly bounded strong convergence is uniform on a fixed compact image, so the critical strong topology of \(F_f^{-1}\) is sufficient. Thus the actual selected source equation is Fredholm of index zero through the opening threshold.

## Fixed full-radius core

The exterior model is not silently identified with an arbitrary whole-space extension of the actual coefficients. A fixed inner core changes the comparison by a compact norm-continuous term and can contribute to the finite kernel.

For clarity, suppose the conic coefficient supports lie beyond a sphere \(r=2R_0\), while the exterior model has its Dirichlet boundary at \(R_0\). Let \(\chi\) be zero near that boundary and one near the coefficient supports. With \(R_f^{\rm w}\) and \(R_f^{\rm D}\) denoting the whole and exterior free inverses, their actual exterior source comparison is

$$
w(R_f^{\rm w}-R_f^{\rm D})w
=-wR_f^{\rm w}[T_x+T_y,\chi]R_f^{\rm D}w.
\tag{15}
$$

The commutator is supported in a fixed full-radius annulus. The right critical resolvent has a uniformly bounded local \(H^2\) image there; its first-order commutator leg is therefore compact into \(L^2\) by local Rellich compactness. The left inverse is bounded from compact sources to the critical weighted output. Selected strong and reflected continuity, or the corresponding local one-leg argument, give norm continuity of (15), including at zero free energy.

The massive comparison uses the same identity with \(R_m\). Since \(A\) is supported where \(\chi=1\),

$$
A(R_m^{\rm w}-R_m^{\rm D})A^*
=-A R_m^{\rm w}[T_x+T_y,\chi]R_m^{\rm D}A^*.
\tag{16}
$$

The right factor is bounded \(L^2\to H^1\), and its compactly supported first-order commutator maps into \(L^2\). The other factor is compact after that fixed support restriction: its adjoint has a bounded local \(H^1\) image. This proves compactness of (16); the gap makes its dependence on \(z\) norm holomorphic. Fixed bounded full-radius coefficient differences are treated by the same gapped/local elliptic argument.

Thus both the \(B_f\) and \(C\) differences between the actual full-core reference and the solved exterior reference are compact and norm continuous. Insert these differences into (14). Products of a compact norm-continuous factor with bounded selected strong/reflected factors remain compact and norm continuous. The Fredholm conclusion survives, but invertibility of the whole-core reference is not assumed. This is gluing across a fixed full-radius annulus; it makes no statement that conic propagation is compact without the Batch 064 theorem.

## Fine-threshold source weight

At the fine opening \(E=e\), the solved complete free matrix has a useful tilted source bound. Let \(\mathscr F_\epsilon=\{a:r^\epsilon a\in\mathscr F\}\). For every fixed sufficiently small \(|\epsilon|<1/4\),

$$
\boxed{
F_f(e)^{-1}:\mathscr F_\epsilon\longrightarrow
\mathscr F_\epsilon
\quad\text{is bounded}.
}
\tag{16a}
$$

Here \(F_f\) is the solved exterior comparison, before any unknown finite core kernel is included. The proof retains the full massive coordinate. Write its free matrix relative to the opening as
\[
\mathbb P_f-e=O_\theta^*(T\oplus T)O_\theta+\gamma P_2.
\]
The scalar radial weight commutes with \(O_\theta\) and with \(P_2\). In eighteen dimensions the Dirichlet Hardy bound is
\[
\mathbb P_f-e\ge32r^{-2}.
\]
The real part of the form conjugated by \(r^\epsilon\) loses exactly \(\epsilon^2\|r^{-1}u\|^2/2\). Thus it remains coercive on the homogeneous form space for \(|\epsilon|<8\), and weighted testing, first with bounded weights, gives

$$
\left\|r^{\epsilon-1}(\mathbb P_f-e)^{-1}
r^{-\epsilon-1}\right\|
\le\left(32-\frac{\epsilon^2}{2}\right)^{-1}.
\tag{16b}
$$

Its inverse is the same form-selected zero Green inverse as in the exterior construction. Taking its upper-left compression and using \(w\le Cr^{-1}\) shows that \(wS_f(e)^{-1}w\) preserves \(\mathscr F_\epsilon\).

The coefficient \(C(e)\) preserves the same weight. Multiplication by \(V_0\) does so directly; \(A\) preserves the weighted first graph, and its weight commutator is a bounded zeroth-order coefficient. Weighted testing of the massive equation shows that \(R_m:H^{-1}_\epsilon\to H^1_\epsilon\) is bounded. On the exterior, the conjugation error is at most \(\epsilon^2/(2R_0^2)\), and the fixed radius can be chosen after the positive massive gap. Formula (13) proves (16a).

This is an exact opening-energy statement, not a claim of a uniform asymmetric matrix LAP on an entire punctured energy window. If an actual comparison correction in (14) maps \(\mathscr F\) to \(\mathscr F_\epsilon\), then (16a) immediately gives that same positive weight to its opening kernel coordinate. Compactness alone gives no such gain. The compact-test border below has all moments and is compatible with that implication.

## Common kernel and reflected border

At a real energy write \(C=C(E)=C^*\). A source null vector obeys
\[
a=-B^\pm C a.
\]
Put \(b=Ca\). Then

$$
\operatorname{Im}\langle b,B^\pm b\rangle
=-\operatorname{Im}\langle Ca,a\rangle=0.
\tag{17}
$$

The upper product boundary has \(\operatorname{Im}B^+\ge0\), and \(B^-=(B^+)^*\). Thus (17) implies \((B^+-B^-)b=0\). The two selected source kernels coincide. The map \(a\mapsto Ca\) is injective on that kernel and maps it to the adjoint nullspace; it need not have a nondegenerate quadratic pairing on the kernel.

A symmetric linearization avoids requiring such a pairing. On two copies of the ordinary fine source space define

$$
\Lambda(z)=
\begin{pmatrix}-C(z)&1\\1&B(z)\end{pmatrix}.
\tag{18}
$$

Its null vectors are \((a,Ca)\). It is Fredholm of index zero by the elementary elimination relating it to \(F\). Moreover
\[
\Lambda(\bar z)^*=\Lambda(z),\qquad
\ker\Lambda^+(E)=\ker\Lambda^-(E)
=\ker\Lambda^+(E)^*.
\]

Fix \(E_0\). The first-coordinate projection \((a,Ca)\mapsto a\) is injective on the common finite kernel. By density, choose \(m\) smooth compactly supported fine source tests \(Z_{1,j}\) whose pairing matrix with a basis of these first coordinates is invertible. Put \(Z=(Z_1,0)^{\mathsf T}\). Then

$$
\boxed{
\begin{pmatrix}\Lambda^\pm(E_0)&Z\\Z^*&0\end{pmatrix}
\quad\text{is invertible}.
}
\tag{19}
$$

Indeed the range of \(\Lambda^\pm(E_0)\) is the orthogonal complement of the same kernel. Pairing the first equation of a homogeneous bordered system with that kernel makes its finite coefficient zero, because the test pairing is invertible. Its remaining vector is in the kernel and is annihilated by \(Z^*\), so it too is zero. The bordered operator is Fredholm of index zero, hence injectivity proves bounded invertibility. The tests need not be unknown kernel vectors and require no moment of those vectors.

The border remains invertible locally on either selected side. To see stability at a critical threshold, precondition by the solved exterior linearization and the identity on the finite border. The resulting infinite block is identity plus a norm-continuous compact operator, while the preconditioned finite columns are norm continuous because a strongly continuous bounded family converges uniformly on a finite-dimensional image. The entire preconditioned bordered matrix is therefore norm continuous. Its inverse is locally bounded and norm continuous. Undoing the preconditioner gives selected strong and reflected continuity for the actual bordered inverse. No moving orthogonal complement or constant-nullity assumption is used.

There is an exact reflected physical realization of this compact-test border. Define

$$
G=JZ_1=UwZ_1.
\tag{20}
$$

This column is independent of \(z\), has every required physical spatial moment, and has the actual physical charge regularity. The source tests are compact in \(x,y\), and the actual cut finite-leaf section has bounded child and fast support over that compact set. If the bordered source equation has right side \((0,J^*R f_0,d)\), reconstruct
\[
u=R(f_0-Jb).
\]
Its equations give \(J^*u=a\) exactly, and direct substitution yields

$$
\begin{pmatrix}
S(z)&-G\\
-G^*&0
\end{pmatrix}
\binom uc
=\binom{f_0}{-d}.
\tag{21}
$$

Restoring the massive slot replaces \(S\) by \(\mathbb P-z\) and the border column by \((G,0)^{\mathsf T}\). Thus every finite coordinate and cross term can be retained in a reflected coupled form with compact physical columns and zero finite diagonal. This border is not identified with an orthogonal physical eigenprojection.

## Mixed source and massive compression

Use the outer weighted complete coarse form spaces

$$
X_{c,b}=\{u:r_y^bu\in D((L+1)^{1/2})\},
\qquad
Y_{c,b}=(X_{c,-b})^*,
\tag{22}
$$

and let \(\mathcal V_f=H^1_{x,y}\). The actual section preserves these product graphs in its admitted slots. Its independence of \(y\), together with the conic coefficient bounds, gives

$$
\begin{aligned}
J&:\mathscr F\to Y_{c,1},&
J^*&:X_{c,-1}\to\mathscr F,\\
UDR_m&:\mathcal V_f^*\to Y_{c,1},&
D^*U^*&:X_{c,-1}\to\mathscr F.
\end{aligned}
\tag{23}
$$

For example \(r_yD:H^1\to L^2\) is bounded on the comparable cone. This supplies the first outer source weight in \(UDR_m\); the second line does not require unweighted control of the coarse response.

For sources \(f\in Y_{c,1}\) and \(g\in\mathcal V_f^*\), set

$$
f_0=f-UDR_m g,\qquad
u=R(f_0-JCa),\qquad
v_m=R_m(g-D^*U^*u),
\tag{24}
$$

where \(a\) solves (12), or use the equivalent bordered reconstruction (21). The complete product critical graph estimate and (23) prove

$$
\boxed{
\mathcal R_\theta^\pm:
Y_{c,1}\oplus\mathcal V_f^*
\longrightarrow
X_{c,-1}\oplus\mathcal V_f
}
\tag{25}
$$

locally bounded wherever the unbordered source equation is invertible, and locally bounded on the exact finite bordered realization near every energy. The selected families have strong and reflected continuity. Total-radius physical source spaces embed in the source space in (25), while the outer-weighted output embeds in the corresponding total-radius space. Thus (25) is sufficient for the physical source-discrepancy pairings.

In particular, for the original massive source \(K_0=(0,C_f)^{\mathsf T}\), with \(C_f\) bounded on its complete source fiber,

$$
\boxed{
\mathcal R_\theta^\pm K_0:
\mathscr C_f\to X_{c,-1}\oplus\mathcal V_f,
\qquad
G_0^\pm=K_0^*\mathcal R_\theta^\pm K_0:
\mathscr C_f\to\mathscr C_f
}
\tag{26}
$$

are locally bounded, with selected strong and reflected continuity. They include every finite border coordinate from (21). No full unweighted coarse resolvent is asserted.

Where the unbordered equation is invertible, put

$$
T(z)=F(z)^{-1}B(z),\qquad j(z)=A R_m(z).
\tag{27}
$$

Then the actual massive compression has the exact unweighted formula

$$
\boxed{
[\mathcal R_\theta(z)]_{22}
=R_m(z)+j(\bar z)^*T(z)j(z).
}
\tag{28}
$$

All factors in (28) are bounded on the displayed unweighted source or massive space. This is the stronger compression needed for a penalty column; it follows from the Schur construction even though the coarse response has only critical spatial weight.

For an exactly matched exterior comparator with the same \(C\), set \(T_f=F_f^{-1}B_f\). The algebraic identity

$$
T-T_f
=F^{-1}(B-B_f)(1+C B_f)^{-1}
\tag{29}
$$

shows that the difference is compact and norm continuous wherever the finite obstruction is invertible. The fixed-core corrections above have the same compactness. Thus the massive compression differs from the solved exterior one by a compact norm-continuous family, with any finite border retained. In a kernel-free neighborhood of \(E=e\), its unweighted threshold norm continuity follows from the Batch 063 compression theorem. Critical norm continuity of the whole coupled resolvent is still not claimed.

## Kernel meaning and remaining issue

A source kernel vector \(a\) reconstructs

$$
u=-R_L^\pm(E)JC(E)a,\qquad
v_m=-R_m(E)D^*U^*u.
\tag{30}
$$

It satisfies \(a=J^*u\) exactly and solves \((\mathbb P-E)(u,v_m)=0\) distributionally in the selected class. The correspondence is injective and onto that selected homogeneous class. The two sides agree by (17).

Equation (17) is also the complete product optical zero for the source \(JC(E)a\). It includes every open child spectral fiber. It does not by itself improve the available source weight one. The present estimates give \(u\in X_{c,-1}\) and \(v_m\in\mathcal V_f\); they do not yet prove \(u\in L^2\). If the actual source has one additional outer moment, the established complete-product radiation-free division puts \(u\) in \(L^2\), and the equation then identifies an actual coupled eigenvector. A separate exact improved-source bootstrap can serve the same purpose.

The completed advance is therefore the full coupled selected Fredholm family, its exact reflected finite border, and the massive source bounds (26). The connection \(UD\), arbitrary fixed Born strength, complete child dynamics, fixed core, and all finite source obstructions have been retained. Kernel square integrability or injectivity remains a separate question, as does the treatment of the actual transformed source discrepancy using these mixed bounds.
