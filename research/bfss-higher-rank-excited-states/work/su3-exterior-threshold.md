# SU(3) exterior threshold

Research date: 2026-10-12. This continues the accepted-source exploration recorded in [channel-analysis.md](channel-analysis.md). The supplied exact slice formula is used as a baseline. The new argument is a positive-energy extension of its local estimates, followed by a rotation-equivariant exterior localization.

## Claim and status

For a Spin(9) highest weight with \(\lambda_3>4\), define the physical channel set and threshold as in the previous note:

\[
\begin{aligned}
\mathcal A_\lambda
&=\left\{\mu:\mathcal H_{2,\mu}\ne0,\
\operatorname{Hom}_{\operatorname{Spin}(9)}
\bigl(V_\lambda,V_\mu\otimes F_{16}\otimes L^2(S^8)\bigr)\ne0
\right\},\\
\tau_\lambda
&=\inf_{\mu\in\mathcal A_\lambda}\inf\sigma(h_{2,\mu}).
\end{aligned}
\]

The exterior argument developed below gives

\[
\boxed{\inf\sigma_{\mathrm{ess}}(h_{3,\lambda})=\tau_\lambda.}
\tag{1}
\]

The upper bound was obtained in the previous note by disjoint-channel form trials. The new part is the reverse inequality. The proof retains the full internal SU(2) Hamiltonian; it does not replace the internal state by a threshold kernel or impose bounded internal size. Its key quantitative estimate is proved in [positive-energy-projection.md](positive-energy-projection.md). The covariant slice construction and the global argument are set out below so that the statement does not rely on an unproved invocation of a sector HVZ theorem.

This is a research derivation using the authorized source, not an independently reviewed theorem. It supplies an essential threshold, not a positive eigenvalue.

## Positive-energy projection

The source is [Section 4 of the threshold manuscript](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), particularly its exact slice identity and remainder formula. On the dimensionless annulus \(1\leq |x|\leq2\), put

\[
X=Rx,\qquad h=R^3,\qquad
Q_v=R^{-1}D_v(h,0).
\]

Near the scalar \(2+1\) stratum, write \(b=c+w\), \(|w|\leq\delta\), and \(z=t/\sqrt h\). In the source's flat slice representation,

\[
D_v=\sqrt h\,E_v(b)+D_v^s+\mathcal R_v.
\]

For a localized vector \(\psi\), let \(n=\|\psi\|\), \(d=R^{-1}\|D_v\psi\|=q_3(\Psi)^{1/2}\). Raw estimates give

\[
\|t\psi\|+\|p_t\psi\|+
h^{-1/2}\|p_b\psi\|
\leq C(n+R^{-1/2}d).
\tag{2}
\]

Let \(P_v(b)\) be the exact fast kernel projection. Cut the oscillator coordinate off at \(M=R^{1/2}\). The source remainder contains only \(t^2,tp_t,h^{-1/2}tp_b\) and bounded terms. On this cutoff, its norm is \(O(M(n+R^{-1/2}d))\), using \(\|t^2\psi\|\leq 2M\|t\psi\|\). Divide the charge by \(\sqrt h\), square the fast-plus-slow part, and use the fast gap. Its anticommutator contains only a derivative of the fast coefficients; the large internal bracket multiplier anticommutes with the fast operator. This yields

\[
\|(1-P_v(b))\psi\|
\leq C R^{-1/2}(d+n).
\tag{3}
\]

The detailed cutoff, anticommutator, and form-domain argument is in equations (1)–(7) of the projection note.

Use the common scalar-center vacuum \(P_0(c)\), rather than \(P_v(b)\), for the actual extraction. It is Spin(9)-equivariant. Its section \(\chi_0(c)\) satisfies \(E_v(c)\chi_0(c)=0\) for every \(v\), and

\[
\|E_v(b)\chi_0(c)\|\leq C\delta.
\]

Crucially, \(E_v(b)P_v(b)=0\). The potentially growing scalar-projected fast term is therefore

\[
\begin{aligned}
R^{1/2}\|\langle\chi_0,E_v(b)\psi\rangle_f\|
&\leq C R^{1/2}\delta\|(1-P_v(b))\psi\|\\
&\leq C\delta(d+n).
\end{aligned}
\tag{4}
\]

The projected remainder costs \(O(R^{-1})\) in the physical charge. Define \(T_R\Psi\) to be the scalar coefficient, returned to physical slow coordinates. Equations (11)–(13) of the projection note give, uniformly for \(0<\delta\leq\delta_0\),

\[
\begin{aligned}
q_s(T_R\Psi)^{1/2}
&\leq(1+C\delta+CR^{-3/2})q_3(\Psi)^{1/2}
+C(\delta+R^{-1})\|\Psi\|,\\
\|T_R\Psi\|^2
&\geq
\bigl[1-C(\delta^2+R^{-1})\bigr]\|\Psi\|^2
-CR^{-1}q_3(\Psi).
\end{aligned}
\tag{5}
\]

Here \(q_s\) is exactly the internal SU(2) plus free-center form. The constants on the \(2+1\) tube remain bounded as \(\delta\downarrow0\), since its outer center gap is bounded below on the annulus. This is what allows the order of limits \(R\to\infty\), followed by \(\delta\downarrow0\).

## Covariant slice

A fixed spectral axis is useful for proving estimates, but a cutoff to an angular chart does not preserve an exact rotation type. The following intrinsic slice avoids that defect.

For a rank-one Hermitian projector \(p\) on \(\mathbb C^3\), set

\[
\mathcal F_x(p)=\sum_{I=1}^9
\bigl(\operatorname{Tr}(p x_I)\bigr)^2.
\]

At a scalar \(2+1\) point with double center \(a\) and single center \(-2a\), the singleton projector is the unique maximizer. Indeed, if \(t=\operatorname{Tr}(p p_{\rm single})\), then \(\mathcal F_x(p)=|a|^2(1-3t)^2\), with the unique maximum at \(t=1\). Its Hessian on the rank-one Grassmannian is negative definite there. The implicit function theorem and compactness of the normalized scalar stratum give a unique smooth maximizing projector \(p(x)\) throughout a sufficiently small tube. It obeys

\[
p(gxg^{-1})=g p(x)g^{-1},\qquad p(Rx)=p(x)
\]

for color \(g\) and spatial rotation \(R\), respectively. The second equality means that only the spatial components of the tuple are rotated.

Put \(P=1-p\), decompose \(x\) into its \(P\)-block, its \(p\)-block, and \(z_I=P x_Ip+p x_IP\), and let \(c\) be the relative scalar-center vector. Stationarity of \(\mathcal F_x\) gives

\[
\sum_I c_I z_I=0.
\tag{6}
\]

Thus the fast bosons lie in the center-perpendicular normal space. This is a global rotation-covariant gauge slice, with residual \(U(2)\times U(1)\) equivariance. The internal traceless block is still expressed in the original nine spatial coordinates; only a local fast frame in \(c^\perp\) is needed.

At \(z=0\), the slow principal symbol is the ordinary block charge, and the fast principal symbol and linear potential are exactly the source's \(E_v(b)\) with the spectral direction chosen along \(c\). Changing the local frame in \(c^\perp\) affects only the fast coordinates. Differentiating that frame produces a slow-derivative connection proportional to \(t p_t\). In the full coordinate differential, the deviation from the \(z=0\) principal symbol is \(O(z)\): after \(z=t/\sqrt h\), it produces \(t p_t\) and \(h^{-1/2}t p_b\). Higher Taylor terms have additional powers of \(h^{-1/2}t\). The commutator multiplier still has exactly its slow, linear-fast, and quadratic-fast parts, giving \(h[b,b]\), \(\sqrt h[b,t]\), and \([t,t]\).

More explicitly, in slow, transverse-fast, and longitudinal-fast rows, and slow, transverse, and gauge columns, the orbit–slice differential is

\[
\begin{pmatrix}
I&0&B\\
C_t&I&D\\
C_\ell&0&K
\end{pmatrix},
\qquad
Bw=[w,z],\quad Kw=[w,b_e],\quad C_t,C_\ell=O(z).
\]

Hence its exact density, apart from the fixed orbit-volume normalization, is

\[
j(b,z)=|\det(K-C_\ell B)|
=|\det K|\,[1+O(|z|^2)].
\tag{6a}
\]

The projection note derives this differential and its inverse explicitly. The extra derivative classes are \(tp_t\), \(h^{-1/2}t^2p_t\), and \(h^{-1}t^2p_b\), with smooth bounded coefficients incorporating higher powers of \(z\). Conjugating by \(j^{1/2}\) adds bounded spin and density multipliers. On the fast cutoff \(|t|\leq R^{1/2}\), these obey the same or smaller bounds than (2)–(4). In a scalar matrix element, all powers of \(t\) and fast derivatives move onto the uniformly Schwartz vacuum bra; slow derivative terms retain at least the factor \(h^{-1/2}\) already present in the source estimate. Consequently (5) applies to this covariant slice, with the same uniform dependence on \(\delta\).

The scalar vacuum is the globally covariant even section supplied in Lemma lem:fast-line. Its contraction, including the positive density normalization, defines a single equivariant map \(T_R\) into the physical slow channel Hilbert space. It is independent of the choice of local fast frame. Fast-frame transitions are unitary fiber changes, not angular cutoffs. Hence

\[
T_R\mathcal H_{3,\lambda}
\subset \mathcal H_{2+1,\lambda}.
\tag{7}
\]

The decomposition \(2+1\) has no exchange of equal-sized blocks. Gauge orbit normalization changes only the fixed positive slice factor already included in the source formula.

## Annular partition

Work first with normalized \(\Psi_R\in\mathcal H_{3,\lambda}\) supported in \(R\leq|X|\leq2R\), with \(q_3(\Psi_R)\leq E\). The raw square estimate gives

\[
\int\sum_{I<J}\|[x_I,x_J]\|^2|\psi_R(x)|^2\,dx
=O_E(R^{-3}).
\tag{8}
\]

Consequently the norm outside any fixed neighborhood of the commuting locus tends to zero.

The commuting locus in the compact normalized annulus has only two proper strata: \(2+1\) and \(1+1+1\). Choose a smooth gauge- and Spin(9)-invariant squared partition of unity with the following support.

* The \(2+1\) cutoff lies in its tubular neighborhood of radius \(O(\delta)\), and equals one on a smaller neighborhood.
* The regular singleton cutoff lies near the remaining compact commuting subset, whose pair separations have a positive lower bound depending on \(\delta\).
* The final cutoff is supported away from the commuting locus.

Invariant cutoffs exist by using the invariant tubular distance and averaging ordinary smooth scalar cutoffs over the compact color and rotation groups. Their physical derivatives are \(O_\delta(R^{-1})\). The IMS identity therefore costs \(O_\delta(R^{-2})\), and each localized energy stays bounded because every localized form is nonnegative.

The final component loses its norm by (8). For the regular singleton component, use the ordinary normal bundle of the regular commuting manifold, with fibers orthogonal to the gauge orbit. Nearest-point tubular projection is covariant under both compact groups. Its scalar vacuum contraction is consequently an equivariant map to the two-relative-vector free channel, with its two \(F_{16}\) factors and the Weyl permutation condition. On this compact regular set, linearization of the commutator map has a uniform positive lower bound on the normal space. The quadratic correction is absorbed by shrinking the tube, so the raw commutator estimate gives the required \(\|t\psi\|\) bound. The normal-coordinate charge has the same leading frozen fast oscillator and free slow charge as the supplied slice, with smooth metric corrections of types \(tp_t\), \(h^{-1/2}tp_b\), and smaller terms. Thus the proof of (3) applies here as well. All constants may depend on \(\delta\), which is harmless because \(R\to\infty\) is taken first.

That free channel has no type with \(\lambda_3>4\). Its orbital irreducibles have at most two rows, and tensoring by the two fixed Clifford modules increases the third orthogonal coordinate by at most 4. The scalar contraction of the singleton component therefore vanishes exactly. Equation (3), now with no internal perturbation and with constants allowed to depend on \(\delta\), forces the norm of this component to tend to zero.

It follows that the \(2+1\) component retains norm \(1-o_R(1)\), for each fixed \(\delta\). This argument includes configurations in which an internal SU(2) separation grows more slowly than the outer separation: they stay in the \(2+1\) tube.

## Threshold lower bound

By its definition through the angular decomposition of the full channel,

\[
q_s(f)\geq\tau_\lambda\|f\|^2
\qquad(f\in D(q_s)\cap\mathcal H_{2+1,\lambda}).
\tag{9}
\]

This holds on all internal scales. Apply (5), (7), and (9) to the \(2+1\) component. For each fixed \(\delta\), take \(R\to\infty\). The norm statement and the nonnegative IMS decomposition imply

\[
\tau_\lambda(1-C\delta^2)
\leq
\left((1+C\delta)\sqrt{\liminf_R q_3(\Psi_R)}
+C\delta\right)^2.
\]

Then let \(\delta\downarrow0\). Therefore every normalized bounded-energy annular escape sequence satisfies

\[
\liminf_R q_3(\Psi_R)\geq\tau_\lambda.
\tag{10}
\]

Equivalently, for every \(\epsilon>0\), sufficiently distant annuli have form lower bound \(\tau_\lambda-\epsilon\) on the specified type. A radial dyadic IMS partition extends this to arbitrary exterior-supported vectors: its error is \(O(R_0^{-2})\) outside radius \(R_0\). Local ellipticity and finite Clifford dimension give compactness on every bounded ball. The usual min–max argument with this local compactness then implies

\[
\inf\sigma_{\rm ess}(h_{3,\lambda})\geq\tau_\lambda.
\]

Together with the previously established channel upper bound, this proves (1).

## Consequence and remaining task

The threshold is strictly positive for every \(\lambda_3>4\), even before optimizing the quantitative constants. Apply the same scalar projection argument to SU(2), whose commuting exterior has just two singleton clusters. The scalar channel is \(L^2(S^8)\otimes F_{16}\), so it contains only types with \(\mu_2\leq2\). Let

\[
\mathcal H_{2,>2}=\widehat{\bigoplus}_{\mu_2>2}\mathcal H_{2,\mu}.
\]

Its scalar extraction vanishes identically. The fast-complement estimate is uniform over this entire closed reducing subspace; it depends on the form norm, not on a particular angular weight. Thus no normalized bounded-form sequence in \(\mathcal H_{2,>2}\) can escape to infinity. Local elliptic compactness then makes the form inclusion compact on this whole subspace. The accepted threshold theorem says that its kernel is zero, because the only zero state is a rotation singlet. Consequently

\[
g_*:=\inf\sigma(h_2|_{\mathcal H_{2,>2}})>0.
\tag{11a}
\]

Since every admissible channel has \(\mu_2\geq\lambda_3-2>2\), equation (1) gives

\[
\inf\sigma_{\rm ess}(h_{3,\lambda})=\tau_\lambda\geq g_*>0
\qquad(\lambda_3>4).
\tag{11b}
\]

This uses a compactness conclusion on a larger SU(2) reducing subspace; it makes no compactness claim for SU(3).

The previous channel selection \(\mu_2\geq\lambda_3-2\) and SU(2) Casimir estimate now give a lower bound for the actual operator:

\[
\inf\sigma_{\rm ess}(h_{3,\lambda})
\geq c(\lambda_3-C)_+^{4/3}.
\tag{11}
\]

This converts the earlier asymptotic-model bound into a full-operator exterior bound. It does not make the sector compact: the essential threshold is finite by the channel construction.

A strictly subthreshold variational state in such a sector would establish a positive eigenvalue of the full SU(3) Hamiltonian, since its zero kernel is a rotation singlet. The current work does not provide that trial state, and it does not prove an unbounded sequence of positive eigenvalues.
