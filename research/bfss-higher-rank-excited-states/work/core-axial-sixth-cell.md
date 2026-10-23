# Core axial sixth cell

Date: 2026-10-23. Batch: 084, scope corrected in 086 and linked to the separate conversion in 087. Status: an explicit static scalar sixth-order periodic-cell coefficient on the axial shear/cubic configuration plane, with exact classical charge and fixed-fast-action incidence for that variational cell. Its original identification with a canonical Hamiltonian sixth coefficient was withdrawn: the [dynamical cubic jet](bfss-axial-port-dynamical-cubic-jet.md) contains an additional slow-acceleration response. The subsequent [canonical sixth calculation](bfss-axial-canonical-sixth.md) derives the required zero-momentum conversion; the static formulas and values in this note are unchanged. The unit [ENTRY](../ENTRY.md) was reread in full. The accepted [quartic cell](weighted-quartic-core-operator.md), [active cubic coefficient](active-spin-three-quartic.md), and [fifth-weight incidence](core-weight-five-charge-incidence.md) are inputs. The new [exact BFSS factor](bfss-axial-cubic-factor.md) supplies the full ambient closure and charge identities used here. Independent review is pending.

The result is a concrete static sixth coefficient, not a further sufficient normal-form window. In the orthogonal periodic-cell coordinate specified below, at breathing amplitude one and with the slow coordinates frozen, the reduced-action term is

$$
\mathcal V_6(x,y)=a_6x^6+b_6x^4y^2+c_6x^2y^4+d_6y^6,
\tag{1}
$$

with exact Green-pairing formulas (20) and the numerical values

$$
(a_6,b_6,c_6,d_6)
\simeq(0.0917348881,-0.7474548064,20.5548826540,0.1037090954).
\tag{2}
$$

The decimals are high-precision Fourier evaluations, without interval certification. The strict sign \(d_6>0\) follows analytically. At general breathing amplitude \(A\), (1) is multiplied by \(A^{-2}\); at principal energy one, \(A=3^{-1/4}\), so the factor is \(\sqrt3\).

This is the static reduced-action coefficient at order six. Zero slow momentum still has nonzero slow acceleration, so the [dynamical cubic response](bfss-axial-port-dynamical-cubic-jet.md) and the separate [canonical conversion](bfss-axial-canonical-sixth.md) are required before interpreting a coefficient of the averaged Hamiltonian. This static calculation does not give the weight-six terms involving slow momentum, the matrix corrections on the complete Clifford module, or the physical \(\hbar^2\) charge square. Consequently it does not continue a chosen quantum source port to a commuting BFSS channel and does not prove regularization of the homogeneous normal escape.

## Actual constrained factor

Use the exact factor from the companion calculation,

$$
X_1=aT_1+bC_1,\quad X_2=aT_2+bC_2,\quad X_3=cT_3,
\qquad X_I=0\ (I>3),
\tag{3}
$$

where \((T_i)_{jk}=-i\epsilon_{ijk}\), \(C_1=\operatorname{diag}(1,-1,0)/2\), \(C_2=-(E_{12}+E_{21})/2\), and \(C_3=0\). Its mass metric in \((a,b,c)\) is \(\operatorname{diag}(4,1,2)\), and

$$
V=\left(a^2-\frac12b^2\right)^2+2c^2(a^2+b^2).
\tag{4}
$$

Put \(a=r+s/\sqrt{12}\), \(c=r-2s/\sqrt{12}\). Then \(s,b\) are mass-one shear and cubic coordinates, and

$$
T=3\dot r^2+\frac12\dot s^2+\frac12\dot b^2,
\qquad
V=3r^4+\frac{rs^3}{2\sqrt3}+\frac{s^4}{16}
+r^2b^2-\frac5{\sqrt3}rsb^2+\frac7{12}s^2b^2+\frac14b^4.
\tag{5}
$$

The ambient force is tangent to (3) for every amplitude. Thus the Hessian and its self-adjoint Green inverse preserve the factor, after removal of the full periodic kernel. Restricting the cell to (5) loses no ambient response to these source profiles.

Every loop in (3), with arbitrary amplitude derivatives, obeys the exact identities

$$
i\sum_I[X_I,\dot X_I]=0,
\qquad
\operatorname{Tr}(X_I\dot X_J-X_J\dot X_I)=0.
\tag{6}
$$

These are the full bosonic gauge and spatial charges. The full diagonal-\(D_3\) fixed set adds a gauge phase \(d\), with charge proportional to \(a\dot d-d\dot a\); its zero-charge reduction admits the exact slice \(d=0\) used in (3). Hence the stationary angular drift is zero here to all orders, and no negative angular Routh term has been dropped from (1).

Equation (6) is a statement about the scalar classical factor. In the fixed physical representation the complete bosonic moment remains \(J^{\rm bos}=J^{\rm tot}-\hbar S^{\rm F}\), including the normal orbital incidence and the full Clifford action. Its \(O(\hbar)\) value must still be retained in the quantum operator. The scalar calculation does not replace that representation by a zero-spin state.

## Cell coordinate and second response

For the moment take \(A=1\). Write \(q''=-2q^3\), \(q'^2=1-q^4\), \(q(0)=1\), and let brackets denote normalized full-period averages. Set

$$
\mu=\langle q^2\rangle,\qquad
\langle q^4\rangle=\frac13,\qquad
U=(-\partial_t^2)^\dagger q,\qquad
k=\langle qU\rangle.
\tag{7}
$$

Here the dagger on \(-\partial_t^2\) is its zero-mean periodic inverse. The functions \(q,U\) are even in time and change sign under a half-period shift. Integration by parts gives

$$
\langle q^3U\rangle=\frac\mu2,
\qquad
\kappa=\frac14+\frac32k.
\tag{8}
$$

Choose the normal configuration coordinate by orthogonal projection onto the Jacobi kernels: the coefficient of the constant shear profile is \(x\), and the coefficient of the cubic profile \(q\) is \(y\). Every higher shape correction is orthogonal to the complete kernel. This fixes the nonlinear configuration coordinate used in (1); another nonlinear choice can change a sixth coefficient by reexpressing the quartic potential.

For

$$
(r,s,b)=(q,0,0)+\epsilon Z+\epsilon^2W_2+\epsilon^3W_3+\cdots,
\qquad Z=(0,x,yq),
\tag{9}
$$

the variational Jacobi blocks in these coordinates are

$$
J_R=6(-\partial_t^2-6q^2),\qquad
J_s=-\partial_t^2,\qquad
J_b=-\partial_t^2-2q^2.
\tag{10}
$$

Their periodic kernels are \(q'\), \(1\), and \(q\). The already required second response is

$$
W_2=
\left(-\frac{y^2q}{12},\quad
\frac{\sqrt3}{2}x^2U-\frac5{2\sqrt3}y^2q,\quad
\frac5{\sqrt3}xy\right).
\tag{11}
$$

It is orthogonal to those kernels. It solves \(JW_2=\tfrac12D^3V[Z,Z]\) with the mass factor six retained in \(J_R\). The accepted quartic potential on this plane is

$$
\mathcal V_4(x,y)=\frac\kappa4x^4-9\mu x^2y^2+\frac34y^4.
\tag{12}
$$

All frozen loops in this construction can be chosen even in time. Therefore their averaged slow one-form \(\langle X_t,\partial_{x,y}X\rangle\) vanishes exactly. This removes a static term linear in slow velocity. It does not identify those frozen loops with the invariant canonical embedding at zero slow momentum: differentiating that embedding includes its momentum column multiplied by \(\dot P=-\nabla\mathcal V_4\). The earlier claim that the one-form argument alone identified (1) with the canonical potential is withdrawn.

The quadratic on-shell cell Lagrangian vanishes for every breathing frequency. The cubic and fifth coefficients vanish by the accepted symmetry, and (12) is independent of the breathing amplitude. Thus the frequency-to-fixed-fast-action Legendre transform of this static cell has no lower-order action shift whose product contributes at order six. Its sixth reduced-energy coefficient is minus its sixth stationary loop-Lagrangian coefficient. This static action statement remains valid; it does not perform the additional dynamical canonical conversion.

## Sixth reduction

Let \(\Pi\) project off the full periodic Jacobi kernel and set

$$
D=\Pi\left(D^3V[Z,W_2]+\frac16D^4V[Z,Z,Z]\right),
\qquad W_3=J^\dagger D.
\tag{13}
$$

Expanding the averaged action through order six cancels every occurrence of \(W_4\), using the second cell equation. The remaining coefficient gives

$$
\boxed{
\mathcal V_6
=\frac12\langle D,J^\dagger D\rangle
+\left\langle[\epsilon^6]V\bigl(X_0+\epsilon Z+\epsilon^2W_2\bigr)\right\rangle.
}
\tag{14}
$$

For example the part depending on \(W_3\) in the sixth Lagrangian is \(\tfrac12\langle W_3,JW_3\rangle-\langle D,W_3\rangle\). Its stationary value is \(-\tfrac12\langle D,J^\dagger D\rangle\), which fixes the sign in (14). The second term in (14) includes both the cubic \(W_2^3\) and the quartic \(Z^2W_2^2\) contributions. No kinetic term of that local order is present for \(X_0+\epsilon Z+\epsilon^2W_2\).

Define

$$
f=qU-k,\qquad g=q^2-\mu,\qquad
h=q^3-\frac{q}{3\mu}.
\tag{15}
$$

The exact projected source is

$$
\begin{aligned}
D_R&=\frac{x^3}{2\sqrt3}+5\sqrt3xy^2q^2,\\
D_s&=\frac32x^3f-18xy^2g,\\
D_b&=\frac52x^2yJ_bU+9y^3h.
\end{aligned}
\tag{16}
$$

The unprojected cubic entry is \(x^2y(-5q^2U-31q/2)+9y^3q^3\). Its difference from the last line of (16) is a multiple of the kernel \(q\). In particular \(J_bU=q-2q^2U\) is orthogonal to \(q\), by (8); omitting this projection would give a different and invalid Green expression.

The radial inverse is elementary:

$$
J_R^{-1}1=-\frac{q^2}{12},\qquad
J_R^{-1}q^2=-\frac1{36}.
\tag{17}
$$

The exact symbolic local sixth term is

$$
\begin{aligned}
[\epsilon^6]V={}&x^6\left(\frac3{16}qU^3+\frac9{32}U^2\right)\\
&+x^4y^2\left(-\frac12q^2U^2-16qU+\frac{175}{36}\right)\\
&+x^2y^4\left(\frac5{16}q^3U+\frac{3685}{96}q^2\right).
\end{aligned}
\tag{18}
$$

Its pure \(y^6\) coefficient cancels identically. This cancellation includes the radial response in (11).

Put

$$
F=\langle f,J_s^\dagger f\rangle,\quad
G=\langle f,J_s^\dagger g\rangle,\quad
H=\langle g,J_s^\dagger g\rangle,\quad
M=\langle q^2U^2\rangle,\quad
Q=\langle h,J_b^\dagger h\rangle.
\tag{19}
$$

Equations (14)–(18) give the requested exact coefficients:

$$
\boxed{\begin{aligned}
a_6&=-\frac\mu{288}+\frac98F
+\frac3{16}\langle qU^3\rangle+\frac9{32}\langle U^2\rangle,\\
b_6&=\frac{115}{24}-\frac{103}{8}k-\frac{27}{4}M-27G,\\
c_6&=\frac{195}{4}\mu-\frac{15k}{2\mu}+162H,\\
d_6&=\frac{81}{2}Q.
\end{aligned}}
\tag{20}
$$

At amplitude \(A\), time rescaling makes \(W_2\) proportional to \(A^{-1}\), \(D\) proportional to \(A^0\), and \(J^\dagger\) proportional to \(A^{-2}\). The local term has the same scaling. This proves the stated factor \(A^{-2}\).

## Strict cubic sign and evaluation

The function \(h\) is even and half-antiperiodic, and it is orthogonal to \(q\). On this symmetry class, \(J_b\) is the Neumann–Dirichlet operator on the first quarter period. The function \(q\) is its positive ground state with eigenvalue zero. Let

$$
K=K(1/2),\qquad
\omega=\frac{\pi\sqrt2}{2K}.
\tag{21}
$$

The next free Neumann–Dirichlet eigenvalue is \(9\omega^2\). Since \(-2q^2\ge-2\), the min–max principle bounds the next eigenvalue of \(J_b\) below by \(9\omega^2-2>0\). Indeed the integral definition gives \(K(1/2)\le\pi/\sqrt2\), hence \(\omega\ge1\), so this positivity requires no decimal evaluation. Consequently \(J_b^\dagger\) is strictly positive on this symmetry class orthogonal to \(q\). Since \(h\ne0\),

$$
\boxed{d_6=\frac{81}{2}\langle h,J_b^\dagger h\rangle>0.}
\tag{22}
$$

For evaluation, write \(\theta=\omega t\), \(\nu=e^{-\pi}\), and use the standard Jacobi Fourier series

$$
q(t)=\sum_{n\ge0}\frac{2\sqrt2\pi}{K}
\frac{\nu^{n+1/2}}{1+\nu^{2n+1}}\cos((2n+1)\theta),
\qquad
\mu=\frac{2E(1/2)}{K}-1.
\tag{23}
$$

The corresponding complex Fourier coefficients of \(q^2\) are

$$
(q^2)_0=\mu,\qquad
(q^2)_{\pm2n}=\frac{2\pi^2}{K^2}
\frac{n\nu^n}{1-\nu^{2n}},\quad n\ge1.
\tag{24}
$$

The series are [DLMF 22.11.2](https://dlmf.nist.gov/22.11.E2) and the consequence of [DLMF 22.11.13](https://dlmf.nist.gov/22.11.E13) obtained from \(\operatorname{cn}^2=1-\operatorname{sn}^2\). All Green pairings except \(Q\) are then diagonal Fourier sums. For \(Q\), the source coefficients follow directly from \(q''=-2q^3\). In the orthonormal basis \(\sqrt2\cos((2n+1)\theta)\), solve the bordered Galerkin system with the exact Fourier coefficient of the kernel \(q\) as the constraint column. This enforces orthogonality instead of numerically inverting the almost-zero eigenvalue.

The [new source](core-axial-sixth-cell.py) verifies (18) and the unprojected source in exact SymPy arithmetic, then evaluates (20) with 70 decimal digits and 12, 20, and 28 cosine modes. The [record](core-axial-sixth-cell.json) contains all pairings, the multiplier enforcing the kernel constraint, and the numerical identity residual in (8). The displayed ten-digit values in (2) agree across those truncations. Agreement is a numerical check; the analytic formula and proof (22) do not depend on a numerical error claim.

## Consequence and remaining continuation

In the physical shrinking normal window, \(Q=\hbar^{1/3}y_{\rm normal}\), the quartic is order \(\delta^4\) and this static homogeneous term is order \(\delta^6\), where \(\delta=\hbar^{1/3}L\ll1\). The accepted finite-scale quartic comparison already retains the complete weight-six remainder and does not depend on identifying (1) with the canonical coefficient. The core parameter \(\hbar\) remains distinct from the native normal-annulus parameter \(L^{-3}\).

The static pure cubic sign supplies no turning theorem for the canonical dynamics. Even a hypothetical one-coordinate truncation with negative kinetic term \(-\mu p_y^2/2\) and positive potential \(3y^4/4+A^{-2}d_6y^6\) would have no outer turning point from that addition. The separately derived [canonical conversion](bfss-axial-canonical-sixth.md) changes the pure cubic coefficient and retains this dynamical limitation. An actual escaping phase orbit also has momentum of quadratic size, so omitted weight-six terms such as \(Q^2P^2\) occur at exactly the same order as (1). A conclusion at \(\delta=O(1)\) additionally requires the finite-amplitude BFSS dynamics, beyond this static Taylor coefficient.

The companion exact positive-kinetic factor is globally complete at finite energy and has genuine commuting affine escape lines, including \(c=0\), \(b=\pm\sqrt2a\). This shows where unaveraged scalar continuation can be posed. It does not prove that the actual finite normal source port, with its rest component and full matrix-valued quantum transport, reaches one of those lines with nonzero outgoing current. That connection, the momentum-dependent sixth jet, and the original higher-rank positive-point-spectrum assertion remain open.
