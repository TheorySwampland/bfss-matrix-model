# Late triangle asymmetry jet

Date: 2026-10-20. Batch 066. This note computes a new first derivative of the complete Cartan-contracted late-triangle coefficient. The one-\(F_{13}\) detector vanishes at the symmetric point by the accepted selection rule, but its first asymmetry derivative is nonzero. The calculation differentiates the full Hamiltonian, oscillator and spin frames, and every virtual energy denominator. It does not rerun the earlier zero-value certificate.

The unit [ENTRY](../ENTRY.md) was read in full for the current computational batch. The [new exact dual-number script](late-triangle-asymmetry-jet.py) and its [successful run record](late-triangle-asymmetry-jet.txt) preserve the computation.

## Shape and frame

Fix the long separation \(s\) and vary the middle center along the late-resonance ellipse:

$$
c_1=-\frac s2e,\qquad
c_3=\frac s2e,\qquad
c_2=xe+y(x)u,\qquad
r_{12}(x)+r_{23}(x)=3s.
\tag{1}
$$

Then \(y(0)=\sqrt2s\), \(y'(0)=0\), and

$$
r_{12}(0)=r_{23}(0)=\frac{3s}{2},\qquad
r_{12}'(0)=\frac13,\qquad
r_{23}'(0)=-\frac13.
\tag{2}
$$

The static engine uses the positive fixed-\(e\) oscillator scale \(\kappa=r/|d|\) in the \(u\) direction, scale one in the seven off-plane directions, and the radial spin lift of [the frame connection](late-triangle-frame-connection.md#fermionic-frame). At \(s=1\), their first jets are

| Quantity | Root \(12\) | Root \(23\) |
| --- | ---: | ---: |
| \(d'\) | \(-1\) | \(1\) |
| \(r'\) | \(1/3\) | \(-1/3\) |
| \(\kappa'\) | \(-16/3\) | \(16/3\) |
| \((\cos(\theta/2))'\) | \(2\sqrt6/27\) | \(-2\sqrt6/27\) |
| \((\sin(\theta/2))'\) | \(-4\sqrt3/27\) | \(-4\sqrt3/27\) |

The sine is signed: its central values are \(1/\sqrt3\) and \(-1/\sqrt3\). The long-root modes and Cartan frame are unchanged. The full derivative of \(p_0=-(v/d)p_u\) is retained through the varying \(d\), \(r\), and \(\kappa\).

Every coefficient is a dual number \(a+\epsilon a'\), \(\epsilon^2=0\), over \(\mathbb Q(i,\sqrt2,\sqrt3)\). Products and divisions therefore differentiate exactly; in particular

$$
\left(-\frac{O}{\Delta E}\right)'
=-\frac{O'}{\Delta E}
+\frac{O\,(\Delta E)'}{(\Delta E)^2}.
\tag{3}
$$

The retained part \(D\) consists of the Cartan-root monomials whose fast energy is identically zero. No new zero-gap cubic appears along this first jet. The script constructs \(H_1=D+O\), \(S_1=-\operatorname{ad}_{H_0}^{-1}O\), and extracts the derivative of

$$
b_3^{\rm stat}
=P\left([H_2,S_1]+\frac12[[D,S_1],S_1]
+\frac13[[O,S_1],S_1]\right)P.
\tag{4}
$$

Terms whose value vanishes at the center but whose derivative does not are retained. Accordingly the jet has 8,032 first-order monomials, including 2,304 retained terms, and 45,788 second-order monomials. Merely differentiating the nonzero monomials of a frozen Hamiltonian would miss some terms.

## Source and detector

Use \(z=(f_1+if_2)/\sqrt2\), \(J=\gamma(u)\gamma(z)|_{S_-}\), \(L=\gamma(z):S_+\to S_-\), \(U_C=J\), and \(U_E=L\). In the moving horizontal oscillator coordinates, keep these matrices fixed. The normalized source is

$$
S_{RA}(x)
=-\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
\left(F_{12,\mu}^\dagger B_{23,z}^\dagger
-B_{12,z}^\dagger F_{23,\mu}^\dagger\right)
B_{31,z}^\dagger\Omega\otimes c_{A,\nu}.
\tag{5}
$$

Here \(A=C,E\) denotes the same changed Cartan factors \(C_+,E_-\) as in [the four-source static block](late-triangle-four-source-static-block.md). The new unit detector is

$$
t_{5,A}(x)=\frac14\sum_{\lambda,\nu}(U_A)_{\lambda\nu}
F_{13,\lambda}^\dagger B_{13,u}^\dagger
(B_{31,z}^\dagger)^2\Omega\otimes c_{A,\nu}.
\tag{6}
$$

Its norm square is \(2\cdot8/16=1\). The same canonical-creator normalization keeps (5) and (6) unit along the shape path.

The accepted [symmetry reduction](binary-principal-radiation-tensor.md#symmetry-reduction) gives zero at \(x=0\): the short antisymmetric source has \(\kappa=+1\), while the one-\(F_{13}\) output has \(\kappa=-1\). That value was already known and was not separately recomputed.

At minimal fast degree five, the original \(B_{31,z}\) is a spectator. Write \(M_{12}(x)\) and \(M_{23}(x)\) for the coefficients of the new creator triple \(F_{13}^\dagger B_{13,u}^\dagger B_{31,z}^\dagger\), annihilating respectively the two short \(FB\) placements. The normalized contraction is

$$
\langle t_{5,A},b_3^{\rm stat}S_{RA}\rangle
=-\frac18\operatorname{tr}
\left(U_A^\dagger(M_{12}-M_{23})U_A\right).
\tag{7}
$$

The factor \(1/8\), rather than \(1/16\), includes the oscillator overlap two from the newly created \(B_{31,z}\) and its identical spectator. The Cartan contraction is
\((U_AU_A^\dagger)_{\mu\lambda}=(I-iK)_{\mu\lambda}\), where \(K=\gamma(f_1)\gamma(f_2)|_{S_-}\). The script queries exactly the 16 spin entries per placement needed by this contraction, with all four complex polarization combinations.

## Exact derivative

At \(s=1\), the derivatives of the three unnormalized trace contributions in (7) are

$$
\operatorname{tr}(U_A^\dagger M_{12}'U_A)
=\left(-\frac{116}{3},\,0,\,36\right),
\qquad
\operatorname{tr}(U_A^\dagger M_{23}'U_A)
=\left(\frac{116}{3},\,0,\,-36\right).
\tag{8}
$$

Thus the three normalized contributions and their sum are

$$
\boxed{
\left.\partial_x
\langle t_{5,A}(x),b_3^{\rm stat}(x)S_{RA}(x)\rangle
\right|_{x=0}
=\frac{29}{3}+0-9=\frac23.
}
\tag{9}
$$

The answer is the same for \(C\) and \(E\). Restoring the physical displacement \(x\) and long-root scale gives

$$
\boxed{
\left.\partial_x
\langle t_{5,A},b_{3,PT}S_{RA}\rangle\right|_{x=0}
=\frac23s^{-9/2}.
}
\tag{10}
$$

The passage from (9) to the complete coefficient in (10) uses the same geometric exclusion for this whole shape path. The long root remains aligned with \(e\). Its additional bosonic pair is a trace, which is killed by \(u\cdot z=z\cdot z=0\) in (6). A neutral fermionic pair creates an unwanted \(F_{31}\); the target has only \(F_{13}\). The minimal external degree does not permit removing and replacing the old spectator.

For the \(CL/EL\) input, the original long \(F_{31}\) would itself have to be removed to reach (6), requiring at least seven external fast factors. Consequently

$$
\langle t_{5,A}(x),b_{3,PT}(x)S_{AL}(x)\rangle=0
\tag{11}
$$

throughout this regular path at order three.

The previously considered second candidate,
\(F_{13}B_{13,z}B_{31,u}B_{31,z}\), was not computed: the first new derivative already supplies a nonzero row.

## Extension scope

Equations (9)–(10) concern the explicitly fixed horizontal source and detector extensions (5)–(6). They do not silently identify that source extension with the derivative of an actually transported core coefficient.

There is a concrete possible correction. The normalized symmetric short source

$$
S_{QA}
=-\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
\left(F_{12,\mu}^\dagger B_{23,z}^\dagger
+B_{12,z}^\dagger F_{23,\mu}^\dagger\right)
B_{31,z}^\dagger\Omega\otimes c_{A,\nu}
\tag{12}
$$

has the opposite \(\kappa\) sign. Direct composition of the accepted [odd-column matrices](late-triangle-odd-column.md) gives
\(\langle t_{5,A}(0),b_3(0)S_{QA}\rangle=2s^{-7/2}\); no old certificate was rerun for this consequence. If a chosen actual source extension has derivative component \(\alpha S_{QA}\), it adds \(2\alpha s^{-7/2}\) to the derivative in (10). A corresponding detector-extension correction must also be retained if that detector is changed.

The new coefficient establishes a transverse variation of the radiation tensor and distinguishes the displayed \(RA\) and \(AL\) columns away from the symmetric shape. It does not by itself evaluate the full source derivative of an arbitrary global matching vector.

## Run scope

The new invocation

```text
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-asymmetry-jet.py
```

completed with exit code zero in 31.958 seconds. The first-jet Hamiltonian construction took 30.865 seconds; the selected extraction used 800 inner coefficient keys. The run record prints first derivatives, not a new assertion of the already known symmetric values. All Cartan terms, mixed Gauss terms, retained-diagonal corrections, frame derivatives, and virtual denominator derivatives are included. No second detector, prior main certificate, full Fock-space matrix, or unrestricted outgoing tensor was evaluated.
