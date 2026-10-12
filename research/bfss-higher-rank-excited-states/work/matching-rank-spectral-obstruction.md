# Matching rank and spectral obstruction

Date: 2026-10-12. Status: new obstruction to deciding the actual finite matching kernel from channel counts or Hermitian spectral flow, together with a calibrated conditional count and a concrete BFSS evaluation target. The deduction has not been independently reviewed. No SU(3) positive eigenvalue or absence result is obtained.

## Result

The exact channel multiplicities, Clifford multiplicity, positivity of outgoing flux, and negative physical-norm derivative at genuine matching zeros do not force an embedded eigenvalue when the core coordinate count exceeds the open-channel count. They also do not exclude one. This failure persists for positive self-adjoint continuum models with exact anti-Herglotz matching matrices, and even when the entire Hermitian inertia profile is fixed.

The first missing finite BFSS datum is the action of $A_E$ from $\ker T_E$ into its orthogonal complement. A zero of the compression of $A_E$ to $\ker T_E$ gives an eigenfunction only if this additional mixing vanishes. The companion [matching observability obstruction](matching-observability-obstruction.md) provides the exact reduced test, a calibrated phase count under a fixed regular energy chart, and compact-source formulas for the actual entries. The [positive passive counterexample](passive-radiation-rank-counterexample.md) proves that the unknown mixing cannot be inferred from the existing multiplicity and derivative constraints.

## Why the coordinate count is not a spectral index

Fix an ordinary reducing sum covered by the [finite core construction](finite-core-radiation-matrix.md), and an energy interval between admitted thresholds. The number $n$ of open amplitudes is fixed there. At one energy, write

$$
M=A-iT^*T,\qquad A=A^*,\qquad T:\mathbb C^m\longrightarrow\mathbb C^n.
\tag{1}
$$

The only immediate intersection bound is

$$
\dim(\ker A\cap\ker T)
\ge\dim\ker A-\operatorname{rank}T.
\tag{2}
$$

It is the dimension of $\ker A$ at the same energy that enters (2), not $m$. The large subspace $\ker T$ need not contain a zero vector of $A$, or even be invariant under $A$.

There is a direct actual-operator obstruction to using $m-n$. Enlarge the finite compact-boundary spectral cutoff in the existing construction. This retains more high boundary modes whose complementary block remains coercive. Exact Schur transitivity preserves the full reconstructed eigenkernel, while the open-channel count stays $n$. The retained dimension $m$ can therefore be made arbitrarily large without changing the spectral question. An inequality based only on $m>n$ cannot force a physical eigenvalue.

The full ordinary angular and exact superspin multiplicities do not repair this argument. On an invariant physical solution module, the universal Clifford factor and a fixed superspin factor multiply both the radiation rank and kernel dimension by $256\dim V_\kappa$. They cancel in the reduced rank comparison. Above the sector's own lowest threshold and away from thresholds there is at least one admitted open channel. A simple zero in the reduced Hermitian problem can be observed by that one channel. Moreover the raw finite Hermitian kernel need not be a Clifford module, as proved in [supersymmetric radiation matrix](supersymmetric-radiation-matrix.md).

## The missing mixing block

Use the fixed finite coordinate metric and split

$$
\mathbb C^m=N\oplus R,
\qquad N=\ker T,\qquad R=\operatorname{Ran}T^*.
$$

Write

$$
A=\begin{pmatrix}B&C^*\\C&D\end{pmatrix},
\qquad
B=P_NA|_N,\qquad C=P_RA|_N.
\tag{3}
$$

Then

$$
\boxed{
\ker M\cong\ker B\cap\ker C
=\ker\bigl(B^2+C^*C\bigr),
\qquad B^2+C^*C=P_NA^2|_N.}
\tag{4}
$$

The last matrix is positive. Its nullity is the actual multiplicity supplied by this ordinary finite reduction. A certified positive lower bound excludes an eigenvalue at that energy. A zero of $B$ alone does not suffice: its eigenvector can have nonzero $C$ image.

For example, with $T=(1,0)$ and

$$
A(E)=\begin{pmatrix}a(E)&h\\h&d-E\end{pmatrix},
\qquad h\ne0,
$$

the one-dimensional radiation-free coordinate has compressed energy $d-E$. It crosses zero at $E=d$, but $C=h$ remains nonzero, so no joint zero occurs. This is precisely the mechanism realized by the positive continuum model below.

## Positive continuum counterexample

On $\mathbb C^2\oplus L^2(0,\infty)$ let $L$ be multiplication by $t$, put

$$
w(t)=\frac{t}{(1+t)^3},\qquad g=\sqrt w,\qquad B_0=(1,0),
\qquad Wx=gB_0x,
$$

and define

$$
\mathsf H=\begin{pmatrix}C_0&W^*\\W&L\end{pmatrix},
\qquad
C_0=\frac12\begin{pmatrix}5&1\\1&5\end{pmatrix}.
\tag{5}
$$

Since $\int_0^\infty w(t)t^{-1}\,dt=1/2$ and $C_0-\tfrac12B_0^*B_0\ge\tfrac32I$, completion of the square proves $\mathsf H\ge0$. Its exact core Schur matrix is

$$
M(z)=C_0-zI-f(z)B_0^*B_0,
\qquad f(z)=\int_0^\infty\frac{w(t)}{t-z}\,dt.
\tag{6}
$$

It has the correct anti-Herglotz sign and the exact reconstruction norm identity in the upper half-plane. For every $E>0$, $\operatorname{Im}f(E+i0)=\pi w(E)>0$, so the radiation matrix has rank one while the core has dimension two. Yet

$$
\det M(E+i0)
=\bigl(\tfrac52-E-\operatorname{Re}f(E+i0)-i\pi w(E)\bigr)
(\tfrac52-E)-\tfrac14
\tag{7}
$$

never vanishes on the positive real axis. Its imaginary part would force $E=5/2$, where its real part equals $-1/4$.

The companion proves that $A(E)=\operatorname{Re}M(E+i0)$ has exactly two simple downward zero crossings on $[1,4]$. A diagonal model with the same continuum density and channel count can be calibrated to have the same complete inertia function of $A(E)$ on this interval, but with an actual embedded eigenvalue at its upper crossing. Thus even the locations and signs of the Hermitian crossings do not determine how many are physical matching zeros.

The same construction obeys the genuine-kernel derivative identity: whenever a real joint kernel exists, its derivative is minus the norm of the reconstructed eigenvector. Tensoring the positive full operator with $F_{256}\otimes V_\kappa$ and defining $Q_\alpha=c_\alpha\sqrt{\mathsf H}$ supplies all sixteen charges, the chosen superspin factor and a fixed conjugation sign. This is a counterexample to the proposed inference from these constraints, not a BFSS realization or a claim about its local differential charges.

## What a calibrated phase count would require

A useful index can count genuine zeros if it includes additional dynamical data. Assume a fixed finite chart on $[a,b]$ in which $A(E)$ and $T(E)$ are $C^1$, $A(a)$ and $A(b)$ are invertible, and every genuine zero has the already known negative definite physical Gram derivative. These regularity hypotheses are additional to the previous pointwise construction; no new proof of them for the entire BFSS energy family is supplied here.

Away from a joint zero, define the finite matching unitary

$$
S_M(E)=I+2iT(E)M(E)^{-1}T(E)^*.
\tag{8}
$$

It extends continuously through a genuine zero. Let $\det S_M(E)=e^{i\Phi(E)}$ with a continuous real phase lift, and at the endpoints set

$$
\beta(E)=\operatorname{tr}\arctan\bigl(T(E)A(E)^{-1}T(E)^*\bigr).
$$

The companion derives the integer

$$
w_M=\frac{\Phi(b)-\Phi(a)-2\beta(b)+2\beta(a)}{2\pi}
$$

and the exact calibrated count

$$
\boxed{
\sum_{E\in(a,b)}\dim\ker M(E)
=n_-(A(b))-n_-(A(a))-w_M.}
\tag{9}
$$

The phase path subtracts the radiating Hermitian crossings. It is not determined by endpoint inertia or channel count. The unitary in (8) is the unitary defined by this matching chart; identifying it with another physical scattering convention requires the corresponding reference phase. Also, zeros reached only after continuation away from the real axis are resonances and do not enter the left side of (9).

## First actual BFSS evaluation

For the actual finite matrix choose its coordinate basis $e_j$, exact high-boundary lift $\mathcal L_Ee_j$, and boundary component $b_j$. Let $e_{b_j}$ be a compact exterior collar extension. The already constructed physical incoming tests $\Xi_a^-$ give the exact radiation entry

$$
\boxed{
(T_E)_{aj}
=-\frac{\sqrt{2k_a}}{h_a^+(R)}
\left\langle\Xi_a^-,(H_3-E)e_{b_j}\right\rangle.}
\tag{10}
$$

The pairing is compactly sourced and includes the full complementary response through the exact test and lift. The Hermitian entries are the real part of the complete interior-plus-exterior conormal form on the same lifted vectors, with the pole coordinate retained. These formulas reduce evaluation to actual bounded-core elliptic solves, the coercive high-boundary solve and the convergent exterior inverse; they do not replace any of them by bare-channel overlaps.

After obtaining $T_E$, the first additional target is $C_E=P_{\operatorname{Ran}T_E^*}A_E|_{\ker T_E}$ in (3), especially on $\ker B_E$ near a candidate crossing. Certified entry bounds can be propagated to the positive matrix in (4). Alternatively, the full phase path in (8), together with certified endpoint inertia and a regular energy chart, evaluates (9). Neither quantity has been evaluated for BFSS in this batch. A nonzero bare fast coupling, the number of admitted angular channels, and a derivative identity at an assumed eigenvector do not give those bounds.
