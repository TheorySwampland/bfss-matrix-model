# Physical charge-graph reconstruction at mass order

## Result

The leading energy coefficient one in the [native physical lift](core-quadratic-curvature-lift.md) has a consequence stronger than its stated norm reconstruction. On the whole original low spectral subspace, the same physical output reconstructs the original scalar observation in the mass-scaled physical form norm. The proof uses form polarization with the original Hamiltonian; it does not differentiate the small norm error.

Write

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
m=hN^{-4/3}\asymp h^{5/3},\qquad e\le C_0m.
\tag{1}
$$

Fix the observation parameter $a$ and all its geometric buffers. Let $H$ be the original global physical operator or its full native Dirichlet realization. Its physical form is induced by any of the sixteen charges $Q_\beta$. Let $\mathscr H_{\rm row}$ be the direct integral of copies of this original physical space over the scalar observation and selected-spinor labels. All outputs below are pulled back to these original physical copies.

Let $R$ be the actual real scalar observation row and $T\Pi_e$ the contractively normalized physical lift from the preceding theorem. Thus $R\psi=(a_\ell\psi)_\ell$, where $\ell$ includes continuous labels and no label-count factor is introduced. The new conclusion is

$$
\boxed{
\begin{aligned}
\|(T-R)\Pi_e\|&\le C_a h^{1/4},\\
\|Q_\beta^{\oplus}(T-R)\Pi_e\|&\le C_a h^{41/48},\qquad \beta=1,\ldots,16,\\
\|(I+H^{\oplus}/m)^{1/2}(T-R)\Pi_e\|
&\le C_a h^{1/48}.
\end{aligned}
}
\tag{2}
$$

The same $T$ appears for every charge. These are actual physical graph estimates on the original observed row, not a canonical-to-physical identification by a change of form domain. They hold without a positive observation lower bound.

For the global realization there is also a form-dual intertwining estimate:

$$
\boxed{
\left\|(H^{\oplus}+m)^{-1/2}
\bigl(H^{\oplus}T-TH\bigr)\Pi_e\right\|
\le C_a h^{41/48}=o(\sqrt m).
}
\tag{3}
$$

Here $H^{\oplus}T$ is interpreted as a map into the physical form dual. Equation (3) is not an assertion that $T\Pi_e$ lies in the operator domain of $H^{\oplus}$. Its proof uses preservation of the global spectral subspace by the global self-adjoint charge; that argument is not assigned to a native Dirichlet charge image.

These are fifty-ninth-batch direct derivations, pending independent review. They do not prove that the original observation is nonzero, transfer an exact eigenvector to a canonical child operator, or retain a positive spectral atom.

## Scalar commutator budget

For each charge, set

$$
C_\beta=Q_\beta^{\oplus}R-RQ_\beta.
\tag{4}
$$

It is a row of Clifford-valued multiplication operators. The real scalar principal symbol and CAR give, up to the fixed charge convention,

$$
\|C_\beta\psi\|^2
\le C h^2\int\sum_\ell|\nabla a_\ell(y)|^2\,|\psi(y)|^2\,dy.
\tag{5}
$$

The row sum denotes the original measure integral. It is not a sum of separate supremum bounds over labels.

The actual [quadratic observation](core-quadratic-block.md) has a fixed-radius scalar frame with bounded derivative square at fixed $a$. Its final force-width factor is

$$
\beta\!\left(\frac{xD_t}{K\gamma_0^{-2}s^{-3/2}}\right).
\tag{6}
$$

The scalar transverse derivative bound preceding that construction gives derivative at most $C_as^{3/2}$. Its derivative support is an exponentially suppressed region on the whole original low spectral subspace. The potential collar has derivative at most $C_as$, with the same suppression property. The selected-spinor refinement has integrated squared derivative at most $C_a$, including its actual coordinate pullback; see the [whole scalar family](core-quadratic-pair-metric.md#actual-scalar-family). All regular scalar factors and their normalized label integrals retain fixed-$a$ bounds.

Consequently the same complete row has two different useful bounds:

$$
\boxed{
\|C_\beta\|\le g_a:=C_a h s^{3/2},\qquad
\|C_\beta\Pi_e\|^2\le i_a^2:=C_a h^2+e_a(N),
}
\tag{7}
$$

where $e_a(N)$ decreases faster than every fixed power for fixed $a$. The first is an unrestricted multiplication bound, needed on an output error. The second uses the original physical spectral observation and is applied only to an original low spectral input. The force-collar derivative is not declared uniformly $O(1)$.

The scalar row is a contraction. It preserves the original physical form domain, and its adjoint maps the row form domain to that domain. To see the adjoint assertion without a finite label assumption, first use compact physical cores and finite label truncations. The product rule and (7) give a uniform graph bound, which passes to the direct-integral closure. Real invariant multiplication also preserves the native zero trace. No charge image is given an artificial Dirichlet operator condition.

## Physical lift input

For $\psi\in\operatorname{Ran}\Pi_e$, put $U=\|\psi\|^2$ and

$$
M=\|R\psi\|^2,\qquad Q_R=q_{H^{\oplus}}[R\psi].
\tag{8}
$$

The actual scalar row and the preceding native lift give

$$
\begin{gathered}
M\le U,\qquad Q_R\le C_a mU,\qquad \|T\psi\|^2\le M,\\
\|(T-R)\psi\|^2\le C_a(Q_R/h+s^{-2}M),\\
q_{H^{\oplus}}[T\psi]\le Q_R+C_a h^{41/24}U.
\end{gathered}
\tag{9}
$$

In the first energy bound one retains the accepted norm of the whole observation row on the spectral subspace. It is not replaced by $eM$ for a general spectral vector. The argument below does not make that replacement either.

Since $m/h=O(h^{2/3})$ and $s^{-2}=O(h^{1/2})$, (9) implies

$$
\|(T-R)\psi\|\le d_a\sqrt U,
\qquad d_a=C_a h^{1/4}.
\tag{10}
$$

The leading one in the last line of (9) is essential. The weaker bound with leading two would leave an error of order $m$ in the following argument.

## Form polarization lemma

The following estimate is useful independently of the particular construction. Suppose a real scalar contraction $R$ and a physical output $T\psi$ obey

$$
\begin{gathered}
\psi\in\operatorname{Ran}\Pi_e,\quad U=\|\psi\|^2,\quad
\|(T-R)\psi\|\le d\sqrt U,\\
q[T\psi]\le q[R\psi]+\delta U,\quad
\|C\|\le g,\quad \|C\psi\|\le i\sqrt U,
\end{gathered}
\tag{11}
$$

where $C=Q^{\oplus}R-RQ$. Then

$$
\boxed{
q[(T-R)\psi]
\le\bigl(2\delta+4ed+4i^2+4g\sqrt e\,d\bigr)U.
}
\tag{12}
$$

Let $v=(T-R)\psi$. The original Hamiltonian is used through form duality, with $R^*v$ in its form domain. The product rule gives

$$
q(v,R\psi)
=\langle v,RH\psi\rangle
+\langle Q^{\oplus}v,C\psi\rangle
+\langle C^*v,Q\psi\rangle.
\tag{13}
$$

For a native realization the charges in this equation are their physical form maps. The identity follows first on the compact core and then by form approximation. In particular it requires neither $v\in D(H^{\oplus})$ nor a derivative estimate for a merely small norm remainder.

Expanding $q[R\psi+v]$ and using (11) yields

$$
q[v]\le\delta U+2edU
+2i\sqrt{q[v]U}+2g\sqrt e\,dU.
\tag{14}
$$

Here $\|H\psi\|\le e\sqrt U$ and $\|Q\psi\|\le\sqrt e\sqrt U$ are original spectral facts. The middle term is absorbed with
$2i\sqrt{q[v]U}\le q[v]/2+2i^2U$, proving (12). This estimates the form of the already defined actual error; it never applies $Q$ to an uncontrolled norm approximation.

Apply (12) with the four budgets in (7), (9) and (10). Their powers are

$$
\delta=O_a(h^{41/24}),\qquad
ed=O_a(h^{23/12}),\qquad
i^2=O_a(h^2),\qquad
g\sqrt e\,d=O_a(h^{41/24}).
\tag{15}
$$

For the last identity, $hs^{3/2}\asymp h^{5/8}$. Thus

$$
\boxed{q_{H^{\oplus}}[(T-R)\psi]\le C_a h^{41/24}U.}
\tag{16}
$$

The estimate is uniform for every real physical charge polarization and in particular all sixteen fixed charges. Combining (10) and (16), then dividing the latter by $m\asymp h^{40/24}$, proves (2).

## Form and synthesis consequence

Let $\Pi=\Pi_e$. Polarization of the difference of the two actual row forms gives a bounded operator on the original low subspace:

$$
\begin{aligned}
&\left\|\Pi\bigl(T^*H^{\oplus}T-R^*H^{\oplus}R\bigr)\Pi\right\|\\
&\qquad\le
\|Q^{\oplus}(T-R)\Pi\|
\bigl(\|Q^{\oplus}T\Pi\|+\|Q^{\oplus}R\Pi\|\bigr)
\le C_a h^{27/16}=o(m).
\end{aligned}
\tag{17}
$$

The products with $H^{\oplus}$ in (17) denote forms, not an unproved operator-domain inclusion. The last exponent is $41/48+5/6=27/16$. This is a two-sided form comparison; its upper side also retains the sharper one-sided bound in (9).

For full physical synthesis define

$$
A=R^*R,\qquad K=R^*T.
\tag{18}
$$

Then $(K-A)\psi=R^*v$. The adjoint product rule, (7), (10) and (16) give

$$
\begin{gathered}
\|(K-A)\Pi_e\|\le C_a h^{1/4},\\
\|Q_\beta(K-A)\Pi_e\|
\le C_a(h^{41/48}+h^{5/8+1/4})
\le C_a h^{41/48}.
\end{gathered}
\tag{19}
$$

$A$ is the original positive observation operator. $K$ is the actual synthesized lift and is not asserted to be positive. Neither $A$ nor $K$ is an identity unless an additional original observation statement supplies it. Synthesis only over the selected-spinor frame, as in the preceding lift, has the same bound with its smaller $O_a(h)$ commutator.

## Global form intertwining

Now restrict to the original global realization. Its self-adjoint physical charge commutes with $H=Q_\beta^2$. Hence $Q_\beta\psi$ remains in the same original low spectral subspace and (7) gives

$$
\|C_\beta Q_\beta\Pi_e\|\le i_a\sqrt e.
\tag{20}
$$

For a row form vector $z$, the exact weak scalar commutator is

$$
\langle z,(H^{\oplus}R-RH)\psi\rangle
=\langle Q_\beta^{\oplus}z,C_\beta\psi\rangle
+\langle z,C_\beta Q_\beta\psi\rangle.
\tag{21}
$$

Test against the row norm $\|z\|_{m}^2=q[z]+m\|z\|^2$. Equations (7) and (20) imply

$$
\left\|(H^{\oplus}+m)^{-1/2}
(H^{\oplus}R-RH)\Pi_e\right\|
\le i_a(1+\sqrt{e/m})=O_a(h).
\tag{22}
$$

Writing $D=T-R$ on the original low subspace, the two remaining terms satisfy

$$
\begin{gathered}
\|(H^{\oplus}+m)^{-1/2}H^{\oplus}D\Pi_e\|
\le\|(H^{\oplus})^{1/2}D\Pi_e\|
\le C_a h^{41/48},\\
\|(H^{\oplus}+m)^{-1/2}DH\Pi_e\|
\le m^{-1/2}e\,\|D\Pi_e\|
\le C_a h^{13/12}.
\end{gathered}
\tag{23}
$$

This proves (3). For an actual global eigenvector with energy in this window, it controls the physical form-dual residual of the same lifted observed row. It remains an approximate residual and does not establish the presence or retention of any spectral atom.

For a native Dirichlet input, (20) has not been proved: its form charge image cannot be assigned the original Dirichlet spectral band. The graph reconstruction (2), two-sided form comparison (17) and synthesis estimate (19) do not require (20) and retain their native scope.

## Provenance and limit

The exact unit entry was reread before this batch. This proof uses the already established original scalar force observation, scalar-frame derivative budget and native physical lift at their stated interfaces. Its new steps are the form-polarization estimate (12), the mass-scaled graph reconstruction and the global form-dual intertwining consequence. No external source, numerical research calculation, partner-local or partner-linked material, excluded batch material or other research-unit file was used.

The same physical reconstruction is now close in charge norm relative to the mass scale, as well as in ordinary norm. This closes neither the original observation lower bound nor an exact canonical reduction of an eigen-equation. It supplies no independent state count, global radius coverage or affirmative or negative answer to Physics Atlas #70.

## Sixtieth-batch continuation

The [sixtieth-batch cluster return](core-quadratic-cluster-return.md) now carries this same physical graph reconstruction through the actual finite cluster row and its synthesis. It also proves form-small curvature discard and a positive strict global return. At the critical cluster radius the IMS cost is of mass order; no internal child factorization or observation lower bound is inferred.
