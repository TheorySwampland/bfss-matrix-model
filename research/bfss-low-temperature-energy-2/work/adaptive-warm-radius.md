# Adaptive warm radius

A single warm time chosen from the coarse floor \(E_*\asymp N^2D\) cannot remove an extensive collision logarithm from the existing scalar majorant: its optimal time is already a constant multiple of \(D^{-1}\). A genuine extension is possible when the actual Yukawa floor is smaller than the root-mean-square radius suggests, or when the retained field has smaller radii in verified orthogonal coordinate pieces.

The resulting criterion includes some regions with an extensive collided block, outside the [capped collision logarithm](capped-collision-logarithm.md) class. It remains a local scalar and warm-comparison criterion, subject to the separate physical chart construction. The [entry](../ENTRY.md) was read in full, the Markdown style skill was applied, and the new deduction has not undergone independent review.

## Optimal scalar time

Keep one fixed selected-root chart and retained domain from [dense partial bosonic heat](dense-partial-bosonic-heat.md). Write

\[
g=N^2-1,\qquad m+f=g,\qquad
d_h=8m,\qquad d_w=9f.
\tag{1}
\]

After the physical positive-spectrum comparison, all dependence of its displayed scalar upper-bound expression on \(\tau\) has the form

\[
\mathcal F(\tau)=B+E_*\tau-a\log\tau,
\qquad
a=d_h+d_w/2=8g-\tfrac72f,
\qquad 0<\tau\le\beta.
\tag{2}
\]

Here \(B\) includes the root determinant, retained volume, and fixed coefficients, and is independent of \(\tau\). Thus

\[
\tau_*=\min\{\beta,a/E_*\}
\tag{3}
\]

when \(E_*>0\); if \(E_*=0\), take \(\tau_*=\beta\). With
\(t=E_*\tau/a\) and \(t_*=\min\{1,E_*\beta/a\}\),

\[
\mathcal F(\tau)-\mathcal F(\tau_*)
=a\left[t-t_*-\log(t/t_*)\right].
\tag{4}
\]

For \(N\ge2\), \(27/8\le a/N^2\le8\). If
\(E_*=cN^2D\), where \(c\) lies between fixed positive constants, the admissible time \(b/D\) differs from the optimum in (3) by only \(O(N^2)\) in the bound (2). This follows from
\(\phi(t)=t-1-\log t\) and
\(\mathcal F(b/D)-\mathcal F(\tau_*)\le a\phi(cb/(a/N^2))\).

This conclusion concerns optimization of the stated upper-bound expression. It is not a lower bound on the physical trace. In particular, an upper estimate \(CN^2+Cf\log D\) alone does not prove that its logarithmic term is necessary.

## Effective fermion scale

The coarse radius floor can be sharpened for a specified region. For a commuting tuple \(C\), the original Yukawa operator satisfies exactly

\[
\boxed{\|F_N(C)\|=8\sum_e w_er_e.}
\tag{5}
\]

Indeed, on an unordered root of multiplicity \(w_e\), the original one-particle mass matrix has \(32w_e\) eigenvalues of absolute value \(r_e\). The Clifford vacuum magnitude is one quarter of their sum, as in [physical normal quadratic heat](physical-normal-quadratic-heat.md). The opposite occupation extreme has the same magnitude.

For an arbitrary perturbation \(Z\), the trace-norm argument used in [warm bosonic shell transfer](warm-bosonic-shell-transfer.md) gives

\[
\|F_N(Z)\|
\le4\sqrt{2N(N^2-1)}\,|Z|
\le4\sqrt2\,N^{3/2}|Z|.
\tag{6}
\]

Consequently, a region admitting \(X=C+Z\) has the valid uniform floor

\[
E_F=
8\sup\sum_e w_er_e
+4\sqrt2\,N^{3/2}\sup|Z|.
\tag{7}
\]

The decomposition in (7) need not be a nearest-point decomposition. Large commuting center displacements may be included in \(C\), leaving only the bounded internal and normal part in \(Z\).

Set \(D_F=E_*/N^2\), where \(E_*\) also includes any established scalar chart debt. The time
\(\min\{\beta,b/D_F\}\), interpreted as \(\beta\) when \(D_F=0\), is within \(O(N^2)\) of the optimizer. A small \(D_F\) can therefore justify a substantially colder comparison than \(D^{-1}\). It must come from a proved floor such as (7), rather than from root counting alone.

## Retained radius product

Suppose the retained domain is contained in a product of orthogonal Euclidean coordinate balls

\[
\Omega_w\subset\prod_j
\{z_j\in W_j:|z_j|\le\sqrt{n_j}R_j\},
\qquad
d_j=\dim W_j\le c_0n_j^2,
\qquad
\sum_jn_j\le N.
\tag{8}
\]

The balls may be translated; only their volumes enter. The scalar free heat prefactor and Euclidean ball volume give

\[
\left(\frac{N}{2\pi\kappa\tau}\right)^{\sum_jd_j/2}
|\Omega_w|
\le
\prod_j
\left(\frac{\mathrm e Nn_jR_j^2}{\kappa\tau d_j}\right)^{d_j/2}.
\tag{9}
\]

The rank factors cost only \(O(N^2)\). To see this, split

\[
d_j\log\frac{Nn_j}{d_j}
=d_j\log\frac N{n_j}
+d_j\log\frac{n_j^2}{d_j}.
\tag{10}
\]

The first sum is bounded using \(d_j\le c_0n_j^2\),
\(\sum_j n_j/N\le1\), and
\(x\log(1/x)\le1/\mathrm e\).
The second is bounded by the same scalar inequality with
\(x=d_j/n_j^2\). Fixed constants inside the logarithms add \(O(N^2)\). Thus

\[
\boxed{
\log\left[
\left(\frac{N}{2\pi\kappa\tau}\right)^{\sum_jd_j/2}
|\Omega_w|
\right]
\le C_{\kappa,c_0}N^2
+\frac12\sum_jd_j\log_+(R_j^2/\tau).
}
\tag{11}
\]

Additional center coordinates of dimension \(r_0=O(N)\) and Hilbert–Schmidt radius \(O(\sqrt N D)\) contribute at most
\(CN^2+Cr_0\log(1+D/\sqrt\tau)\).

The product containment and disjoint rank accounting in (8) are hypotheses. A buffer-incident star of dimension \(O(Nq)\) is not automatically a rank-\(q\) internal ball, and overlapping pieces cannot reuse the same color rank.

## General local criterion

Combining the actual quartic integral with (11), a sufficient extensive entropy criterion is the existence of \(0<\tau\le\beta\) such that

\[
\boxed{
\tau E_*\le CN^2,\qquad
\sum_{e\ {\rm selected}}w_e\log_+\frac1{\tau r_e}\le CN^2,
\qquad
\sum_jd_j\log_+(R_j^2/\tau)\le CN^2.
}
\tag{12}
\]

The core small-relative-width hypothesis for the nonlinear bracket map is still required. Under (12), the scalar comparison has logarithmic cost \(CN^2\), apart from the explicit rank-linear center factor and the separately counted chart multiplicity.

Unlike the single global weak-radius estimate, (12) allows \(d_w\asymp N^2\) when most retained coordinates have \(R_j^2\lesssim\tau\). It also allows non-polynomial root distributions. The criterion is sufficient; negative fast-root logarithms were discarded and could improve particular bounds further.

## Large collision example

Split \(N=n+q\), with \(1\le q\le N/2\), and use two scalar blocks separated by

\[
\ell=N/q.
\tag{13}
\]

Choose their scalar means to make the tuple traceless. The normalized root-mean-square center radius is

\[
D^2=\frac{|C|^2}{N}
=\frac{nq}{N^2}\ell^2
=\frac nq.
\tag{14}
\]

Thus \(D\) can grow while one block contains almost every color. All within-block roots of this scalar reference are exactly zero, so its capped logarithmic moment is extensive times \(\log D\), rather than \(O(N^2)\).

Consider a local domain with:

* internal traceless block fields of operator norm at most a fixed \(R\);
* fast offblock normal field of operator norm at most a fixed \(K\);
* the nine relative center coordinates varying by at most a fixed sufficiently small fraction of \(\ell\).

The internal Hilbert–Schmidt radii are at most \(3\sqrt n R\) and \(3\sqrt q R\). Their dimensions are \(9(n^2-1)\) and \(9(q^2-1)\). These are legitimate product pieces of (8), rather than buffer stars.

The exact scalar-center Yukawa floor remains \(O(N^2)\):

\[
8nq\,O(\ell)\le CN^2.
\tag{15}
\]

Equations (6)–(7) add only \(CN^2(R+K)\) from the internal and normal fields. Thus, if the chart scalar debt is also \(O(N^2)\), one may use a fixed positive \(\tau\le\beta\), depending only on \(\beta,R,K\). The fast determinant costs at most \(CN^2\), since every selected root has length \(\ell\ge2\). Equation (11) likewise bounds the extensive internal contribution by \(CN^2\).

The nine center coordinates have radius \(O(\sqrt{nq/N}\,\ell)=O(\sqrt N D)\), and contribute only \(C\log(1+D)\) after absorbing their rank factors into \(CN^2\). Hence the local scalar expression has the form

\[
\log Z_{\rm local}
\le C_{\beta,R,K}N^2+C\log(1+D).
\tag{16}
\]

For sufficiently large \(\ell\), the nonlinear bracket-map hypothesis holds: the internal and fast widths are fixed, and the center variation is only a chosen small fraction of \(\ell\). The bounded range of \(\ell\) can be handled with the same fixed-radius constants.

This example does not cover a whole collision tube whose internal radius grows with \(D\). It shows a substantive extension of the local scalar method: a large collided block can be harmless when its actual retained radius is fixed and the sparse exterior centers have only an \(O(N^2)\) Yukawa floor. The global collision obstruction remains compatible with this statement because its warmed region contains growing internal directions and uses a different uniform floor.
