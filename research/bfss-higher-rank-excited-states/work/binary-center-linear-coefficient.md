# Binary center-linear coefficient

Date: 2026-10-23. Batch: 092. The [entry](../ENTRY.md) was read in full and the current batch-091 result inspected. This note determines the part linear in bounded physical center momentum through radial order $m^{-3}$ in the matched normalized true-chart graph of [binary normal chart transfer](binary-normal-chart-transfer.md). That coefficient vanishes, including a possible noncommuting-child Berry term and neutral Clifford term. No child spectral gap is used.

The accepted center quadratic coefficient and the zero leading child–center quadratic contraction are inputs from [child kinetic return](survivor-child-kinetic-return.md). They are not recomputed. The new steps are an actual fast determinant symmetry excluding its potentially order-$m^{-3}$ center Berry coefficient, and the source enumeration needed to exclude the other linear terms. A bounded radial special case was already established by [positive threshold radial symbol](positive-threshold-radial-symbol.md); the present argument also covers transverse physical center momentum.

## Coefficient convention

Write $C=reE_0$, $m=\sqrt{3/2}\,r$, $|e|=1$, and $|B|\le K$ with fixed $K$. All center momenta are conjugate to the trace-orthonormal center coordinates. Work on a fixed angular patch and fixed smooth child source graph, with $p_C$ in a bounded physical momentum set. A concrete realization is the modulated annular class $f_R(C)=e^{ik\cdot C}R^{-9/2}F(C/R)$, $|k|\le P$, with $F$ supported in a fixed annulus and taking values in the complete prepared child Schwartz class. The exact boost adds $k\cdot p_C+|k|^2/2$; the common scalar $|k|^2/2$ cancels in the fast Sylvester equation. The complete child output and all neutral Clifford components are retained.

Coefficients are taken in a Hermitian, equivalently Weyl at the leading displayed order, expansion. Differentiating a coefficient in a center coordinate costs one additional inverse power of $m$. The claim is

$$
\boxed{
[m^{-3}]\,\sigma_{\text{linear in }p_C}
H_{\mathrm{eff,true}}=0.
}
\tag{1}
$$

There is also no lower radial-order linear term. The known scalar-leading child–center quadratic contraction is zero, so (1) includes a possible coefficient multiplying $p_Cp_B$ at this order. It does not exclude order-$m^{-4}$ spin or mixed terms.

## Noncommuting fast determinant Berry coefficient

On one oriented complex off-block color doublet, the fast one-particle matrix is

$$
\mathcal D(C,B)
=\sum_i\Gamma_i\otimes(me_iI_2+B_i).
\tag{2}
$$

Choose real symmetric $16\times16$ Euclidean gamma matrices. For traceless Hermitian $2\times2$ matrices the antiunitary

$$
\Theta=(I_{16}\otimes i\sigma_2)\mathcal K
\tag{3}
$$

satisfies $\Theta\mathcal D(C,B)\Theta^{-1}=\mathcal D(C,-B)$, where $\mathcal K$ is complex conjugation. The occupied complex space has dimension sixteen. Consequently the induced antiunitary on its determinant line has square $+1$ and fixes a suitably phased scalar-center vacuum $\Omega_0(C)$. Use the same positive-overlap phase relative to $\Omega_0(C)$ as in [vacuum geometry](fixed-rank-vacuum-geometry.md).

The gapped determinant section then obeys

$$
\Omega_F(C,-B)=\widehat\Theta\,\Omega_F(C,B),
\qquad
\mathcal A_C(C,-B)=-\mathcal A_C(C,B),
\quad
\mathcal A_C=-i\langle\Omega_F,\nabla_C\Omega_F\rangle.
\tag{4}
$$

The second equality follows from antiunitarity and the purely imaginary normalized derivative pairing. It is specific to center differentiation: the reversal of a child coordinate would also reverse that derivative.

The center Berry covector is invariant under simultaneous child SU(2) conjugation. Its Taylor term linear in $B$ would therefore be an invariant linear functional on the traceless child adjoint, which is zero. The oddness in (4) removes every even degree, in particular the quadratic noncommuting term allowed by the older coarse bound $O(|[B,B]|/m^3)$. Homogeneity and analyticity of the separated fast projection now give

$$
\boxed{\mathcal A_C(C,B)=O_K(m^{-4}).}
\tag{5}
$$

Equivalently, the dimensionless analytic coefficient $m\mathcal A_C$ starts at cubic child degree. This argument uses the actual full determinant line, not commuting-child diagonalization. No neutral polarization is chosen; the quadratic fast vacuum acts as the identity on that entire factor.

## Actual geometric direct term

The bosonic Gaussian and its positive cutoff are real. Their ordinary derivative has zero normalized momentum expectation. The canonical normal connection acts by a divergence-free real skew rotation in the normal coordinate, whose expectation in that real Gaussian also vanishes. These are the exact two bosonic identities in the vacuum-geometry input; they are not a bound that discards the connection.

For the exact binary inverse metric, the mixed base–orbit coefficient is $O(Y/m)$ in the covectors $(p_b,p_Y,k)$, where $k=S^{-1/2}\eta$. After imposing the actual parent Gauss constraint in the physical body frame, $\eta$ is its complete finite Clifford gauge generator, including its neutral–fast part. Thus the center-linear gauge source on a fast column has size

$$
C_{\mathrm{gauge},C}(p_C)=O_K(m^{-5/2})|p_C|.
\tag{6}
$$

Its bare compression is zero: it has one fast coordinate and one fast Majorana. The leading Yukawa graph is $O(m^{-3/2})$, so its direct overlap with (6), or the corresponding virtual return with the $O(m^{-1/2})$ Yukawa Hamiltonian source, starts at order $m^{-4}p_C$. The gauge-square term has no independent center momentum. This keeps the physical gauge-spin action rather than replacing the mixed operator by zero before compression.

The exact half-density potential is a multiplication operator. The remaining divergence terms from metric coefficients are included in Hermitian differential ordering. A center derivative of the known $m^{-3}$ quadratic metric gives a linear term only at order $m^{-4}$. Likewise, the leading child–center metric contraction is identically zero by the internal–center color trace, so differentiating it in the child variable does not produce a missing order-$m^{-3}$ linear term.

## Massive return ledger

Use the complete bounded-child quadratic fast vacuum as the reference for the finite coefficient calculation. It includes the exact quadratic boson frequencies and fast fermion polarization, so an unabsorbed $O(1)$ child-dependent oscillator source is not introduced. Put $H_{f,0}$ for the scalar leading positive fast Hamiltonian on its complement.

The relevant actual Hamiltonian sources have the following orders and excitation properties:

$$
\begin{array}{c|c|c}
\text{source}&\text{size}&\text{leading fast content}\\ \hline
W_Y&m^{-1/2}&\text{one boson, one fermion}\\
C_C(p_C)=-i\,p_C\cdot\nabla_C I_q&m^{-1}|p_C|
&\text{two bosons radially; two fermions transversely}\\
R_{\mathrm{stat}}&m^{-1}&\text{real scalar bosonic quadratic}\\
C_{\mathrm{gauge},C}(p_C)&m^{-5/2}|p_C|
&\text{one boson, one fermion}.
\end{array}
\tag{7}
$$

The third row is the leading true-normal/affine normal-potential difference on bounded child coordinates. It is a real quadratic polynomial in the normal coordinate and acts as the neutral identity. A reference chosen with the exact true-normal quadratic fiber absorbs this row instead; the conclusion below is unchanged. Its coefficient comes from the actual normal potential. The other static geometry, density, gauge-square and slow-section terms start at $m^{-2}$. The correction to the normal Yukawa multiplier from $T_b-I$ is odd in the fast fermion and starts at $m^{-3/2}$.

The reduced fast inverse in a two-source return costs $m^{-1}$. The apparent $m^{-5/2}p_C$ return between $W_Y$ and $C_C$ is zero by fast fermion parity. The only remaining two-source candidate of order $m^{-3}p_C$ is the return between $R_{\mathrm{stat}}$ and $C_C$. Its transverse two-fermion pairing is orthogonal. Its radial bosonic pairing is real. More explicitly, with $D_j=\partial_{C_j}I_q$ at leading order,

$$
a_j=D_j^*(H_{f,0}|_Q)^{-1}R_{\mathrm{stat}}
\quad\text{is a real scalar multiple of }I_{\mathrm n},
\qquad a_j=O_K(m^{-3}).
\tag{8}
$$

The two Hermitian return terms proportional to $p_{C_j}$ are $i p_{C_j}a_j-i a_jp_{C_j}$. Their principal linear coefficient is zero. The remaining commutator differentiates $a_j$ in a center coordinate and is $O_K(m^{-4})$. Thus a real static bosonic mismatch cannot create the missing order-$m^{-3}$ vector potential.

The momentum–momentum return has a possible $p_Cp_B$ component. Its scalar-leading color contraction vanishes between the center and child factors, as in the accepted kinetic calculation; both columns act as the neutral identity. Bounded-child corrections carry another factor $B/m$. There is therefore no hidden Clifford version of that zero contraction at the order in question.

## Yukawa graph and Gram term

The first normalized Yukawa graph has size $m^{-3/2}$. Its center derivative gains $m^{-1}$. A direct cross of that graph with a derivative of the quadratic vacuum vanishes by fast fermion parity. The first nonzero matrix connection from the nonlinear graph is consequently

$$
I_{\mathrm{nonlin}}^*\nabla_C I_{\mathrm{nonlin}}
-I_q^*\nabla_C I_q
=O_K(m^{-4})
\tag{9}
$$

in the retained neutral matrix connection, where $I_{\mathrm{nonlin}}$ is the exact normalized nonlinear affine-band column in the matched phase. Even second corrections of size $m^{-3}$ also meet a quadratic-vacuum center derivative of size $m^{-1}$ and start at $m^{-4}$. The real bosonic true-chart mismatch was separately retained in (8). The same counting includes the finite polynomial normal moments needed for these products.

The leading reconstruction metric is the accepted scalar $48m^{-3}I$. Its unnormalized return with the common center kinetic energy is canceled by positive Gram normalization. Terms where that kinetic energy differentiates the metric or a Yukawa graph have one additional center derivative and start at $m^{-4}p_C$. A child Hamiltonian insertion in the same Yukawa return can produce the already calculated static child coefficient, but contains no center momentum. These statements retain the full intermediate child output and take only the massive fast inverse.

Equations (5)–(9) exhaust the center-linear sources through order $m^{-3}$: direct Berry/geometric terms, the two-source returns, and the common-kinetic/Gram contribution. Changing from the accepted affine dressed frame to the matched true frame adds $[-i m^{-3}D_\perp,T_C]$, which also starts at $m^{-4}p_C$ on bounded physical momentum. Its explicit center connection was retained in the chart-transfer note.

## Conclusion and scope

The coefficient in (1) is zero on the complete neutral fiber. In particular no term $B^2p_C/m^3$ is hidden in the noncommuting fast Berry connection, and no center-neutral Clifford term survives at that order. This supplies the missing center-linear part when combining the accepted child-only and center-quadratic coefficients on bounded physical center momentum.

The discarded center-linear terms are of order $m^{-4}$ on the stated modulated annular source class, uniformly for bounded $k$, with a finite number of derivatives controlled by the same normal moment estimates. Their coefficients are not calculated here and need not vanish. This note also does not supply an unrestricted pseudodifferential or high-momentum remainder, a child spectral-gap inverse, preservation of a point window, or exponentially long propagation. The new deduction awaits independent review; no earlier coefficient calculation or numerical certificate was rerun.
