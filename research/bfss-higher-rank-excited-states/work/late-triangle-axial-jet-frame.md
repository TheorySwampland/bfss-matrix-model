# Late-triangle axial frame jet

This Batch 066 construction supplies the oscillator, spin, source, and parity data for a new first derivative away from the symmetric late crossing. It does not rerun a previously evaluated symmetric coefficient. In particular, a derivative in a fixed physical basis is distinguished below from the derivative on the original internally transported source.

## Resonance curve

Keep the long-root length \(s\), the plane directions \(e,u\), and the transverse highest vector \(z=(f_1+if_2)/\sqrt2\) fixed. Put

\[
c_1=-\frac s2e,\qquad
c_2=xe+y(x)u,\qquad
c_3=\frac s2e.
\tag{1}
\]

The late resonance \(r_{12}+r_{23}=3s\) is the upper ellipse

\[
\frac{x^2}{(3s/2)^2}+\frac{y(x)^2}{2s^2}=1,
\qquad
y(x)=\sqrt2s-\frac{2\sqrt2}{9s}x^2+O(x^4).
\tag{2}
\]

Thus \(y'(0)=0\). For ascending roots write \(\delta_{ab}=|c_{a,e}-c_{b,e}|\). At \(x=0\),

\[
\begin{array}{c|cc}
 &12&23\\ \hline
r_{ab}&3s/2&3s/2\\
r'_{ab}&1/3&-1/3\\
\delta_{ab}&s/2&s/2\\
\delta'_{ab}&1&-1\\
v_{ab,u}&-\sqrt2s&\sqrt2s\\
v'_{ab,u}&0&0
\end{array}
\tag{3}
\]

The long root and all its oscillator coefficients are unchanged along this curve.

## Oscillator jet

Use the exact fixed-slice coefficient convention

\[
t_{ab,u}
 =\frac{\kappa_{ab}}{\sqrt{2r_{ab}}}
  (B^\dagger_{ab,u}+B_{ba,u}),
\qquad
p_{ab,u}
 =\frac{i\sqrt{r_{ab}/2}}{\kappa_{ab}}
  (B^\dagger_{ab,u}-B_{ba,u}),
\qquad
\kappa_{ab}=\frac{r_{ab}}{\delta_{ab}}.
\tag{4}
\]

For \(w\perp e,u\), remove \(\kappa\) from both formulas. Direct differentiation gives

\[
\kappa_{12}'=-\frac{16}{3s},
\qquad
\kappa_{23}'=\frac{16}{3s},
\qquad
\kappa_{12}(0)=\kappa_{23}(0)=3.
\tag{5}
\]

The following table lists the logarithmic derivative of each scalar oscillator coefficient. The creator and annihilator terms carry the same logarithmic derivative.

| Coefficient | Root \(12\) | Root \(23\) |
| --- | ---: | ---: |
| \(t_u\) | \(-17/(9s)\) | \(17/(9s)\) |
| \(p_u\) | \(17/(9s)\) | \(-17/(9s)\) |
| \(t_w\) | \(-1/(9s)\) | \(1/(9s)\) |
| \(p_w\) | \(1/(9s)\) | \(-1/(9s)\) |
| \(p_0=-(v_u/d)p_u\) | \(-1/(9s)\) | \(1/(9s)\) |

For the last row, the derivative of the Gauss coefficient \(v_u/d\) must be included. Equivalently, on either ascending root

\[
p_0
 =\frac{iv_u}{\sqrt{2r}}
   (B^\dagger_{ab,u}-B_{ba,u}),
\tag{6}
\]

since \(d<0\) throughout the small neighborhood. Equation (6) makes the last row immediate from \(v_u'(0)=0\).

## Spin jet

Use the radial lift derived in the [Gauss/frame note](late-triangle-gauss-frame-hamiltonian.md#spin-frame-extension):

\[
R(d,v)=
\frac{(r+|d|)I+\operatorname{sgn}(d)\gamma(v)\Gamma}
     {\sqrt{2r(r+|d|)}},
\qquad
\Gamma=\gamma_e.
\tag{7}
\]

Set \(K_u=\gamma_u\Gamma\), \(a=\sqrt{2/3}\), and \(b=1/\sqrt3\). At the symmetric point,

\[
R_{12}=aI+bK_u,\qquad R_{23}=aI-bK_u,
\tag{8}
\]

and their derivatives are

\[
\begin{aligned}
R_{12}'&=\frac{2a}{9s}I-\frac{4b}{9s}K_u,\\
R_{23}'&=-\frac{2a}{9s}I-\frac{4b}{9s}K_u.
\end{aligned}
\tag{9}
\]

At \(s=1\), the cosine derivatives are \(2\sqrt6/27,-2\sqrt6/27\), while both sine derivatives equal \(-4\sqrt3/27\). A useful equivalent identity is

\[
R_{12}^{T}R_{12}'=R_{23}^{T}R_{23}'
 =-\frac{2\sqrt2}{9s}\gamma_u\Gamma .
\tag{10}
\]

The Cartan spin frame and long-root spin frame are fixed. Equations (3)–(10) give exact first derivatives of the accepted Hamiltonian coefficients in its instantaneous oscillator coordinates.

## Horizontal source

Keep the matrices

\[
U_C=\gamma_u\gamma_z|_{S_-},
\qquad
U_E=\gamma_z:S_+\longrightarrow S_-
\tag{11}
\]

constant in the horizontal coordinates. Define

\[
S_{RA}(x)
 =-\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
 \left(
 F^\dagger_{12,\mu}(x)B^\dagger_{23,z}(x)
 -B^\dagger_{12,z}(x)F^\dagger_{23,\mu}(x)
 \right)
 B^\dagger_{31,z}\Omega(x)\otimes c_{A,\nu}.
\tag{12}
\]

All oscillator changes in (12) are already represented in (4) and (7). The matrix \(U_A\) is not rotated a second time. The two placements remain orthogonal, each has norm one for a fixed spin index, and \(\|U_A\|_{\mathrm F}^2=8\). Therefore (12) has norm exactly one for every sufficiently small \(x\).

The fixed plane has the same \(\operatorname{Spin}(7)\) stabilizer along (1). Its highest tensor and the unchanged three Cartan highest factors retain \(\sigma=(6,0,0)\). The color-parity projector, opposite-orientation companion, and normalized angular body-map construction of [the four-column note](binary-four-column-radiation.md#physical-input) extend this to a smooth unit physical basis family. This is a choice of physical basis; it is not an assertion that the normalized projection of the exact transported source has constant coefficients in that basis.

## Reflection and detector

The exact symmetry \(\kappa=C\,U(-S_e)\,W_{13}\) of [the principal radiation calculation](binary-principal-radiation-tensor.md#symmetry-reduction) sends \(x\) to \(-x\) along (1). Its horizontal short-root action interchanges \(B_{12},B_{23}\) and interchanges \(F_{12},-F_{23}\). Thus the difference in (12) has positive relative \(\kappa\) character, while a target with exactly one \(F_{13}\) has negative relative character.

Two normalized proposed target rows are

\[
\begin{aligned}
t_{5,A}
 &=\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
 F^\dagger_{13,\mu}B^\dagger_{13,u}
 (B^\dagger_{31,z})^2\Omega\otimes c_{A,\nu},\\
t_{6,A}
 &=\frac1{\sqrt8}\sum_{\mu,\nu}(U_A)_{\mu\nu}
 F^\dagger_{13,\mu}B^\dagger_{13,z}
 B^\dagger_{31,u}B^\dagger_{31,z}\Omega\otimes c_{A,\nu}.
\end{aligned}
\tag{13}
\]

The factor \(1/4\) in the first line includes the repeated-boson factorial. Both have the required highest tensor: \(U_A\) supplies one vector highest factor, the two \(z\) bosons supply two more, and the three unchanged Cartan factors complete weight six. They are orthogonal to the \(F_{31}\) detectors of the four-column note.

The long-root frame does not vary along (1), so these horizontal detector coefficients have zero \(x\) derivative. For either row the fixed-basis matrix coefficient satisfies

\[
m_{j,A}(x)
 :=\langle t_{j,A},b_3(x)S_{RA}(x)\rangle,
\qquad
m_{j,A}(-x)=-m_{j,A}(x),
\qquad j=5,6.
\tag{14}
\]

In particular its value at zero is symmetry-forced, while its first derivative is permitted. The same reflection law includes the ordinary angular right action and companion completion: those common factors cancel in the relative source/target character.

The original disconnected construction uses an odd scalar asymmetry envelope; see [the fixed-type discrete condition](fixed-type-crossing-packet.md#discrete-condition). Multiplication by the odd coefficient (14) gives an even outgoing scalar envelope in the opposite body character. This is compatible with the same physical Weyl condition. It is not a reason to discard the derivative by averaging the two reflected shapes.

Both detectors remain in the bosonic long-trace kernel throughout this planar curve, since the relevant contractions are \(u\cdot z=0\) or \(z\cdot z=0\). A geometric fermion pair would introduce an additional long fermion, which is incompatible with the selected one-\(F_{13}\) target at degree five. The direct \(AL\)-to-\(t_5,t_6\) coefficient also needs seven external legs because its original \(F_{31}\) is absent in the target. These observations concern the displayed basis columns.

## New coefficient

The new [exact first-jet script](late-triangle-asymmetry-jet.py) and its [successful record](late-triangle-asymmetry-jet.txt) give

\[
\boxed{m_{5,C}'(0)=m_{5,E}'(0)=\frac23s^{-9/2}.}
\tag{15}
\]

At \(s=1\), the three canonical static contributions are \(29/3,\ 0,\ -9\), which sum to \(2/3\). The calculation includes the derivative-only Hamiltonian monomials and the derivatives of every homological denominator. Equation (15) includes the geometric exclusion above, and is a fixed-horizontal-source coefficient. The \(t_6\) derivative has not been computed.

## Actual transport correction

Away from equal short lengths, the exact short-root internal couplings need not agree. Consequently the normalized projection of the transported source can have a first derivative in the symmetric short-placement direction

\[
S_{QA}
 =-\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
 \left(
 F^\dagger_{12,\mu}B^\dagger_{23,z}
 +B^\dagger_{12,z}F^\dagger_{23,\mu}
 \right)
 B^\dagger_{31,z}\Omega\otimes c_{A,\nu}.
\tag{16}
\]

This vector has norm one, is orthogonal to \(S_{RA}\), and has negative relative \(\kappa\) character. Hence \(xS_{QA}\) is allowed in a source family with the same reflection law as (12).

The accepted [odd-column matrix](late-triangle-odd-column.md#matrix-identity) gives, at \(s=1\),

\[
M_{12}=M_{23}
 =-\frac34I+\frac i4K,
\qquad
K=\gamma_{f_1}\gamma_{f_2}|_{S_-},
\qquad
KU_A=iU_A.
\tag{17}
\]

Thus \(M_{12}U_A=M_{23}U_A=-U_A\). Applying that accepted matrix to the new sum (16), and retaining the repeated-boson factorial in (13), yields

\[
\boxed{
\langle t_{5,A},b_3(0)S_{QA}\rangle
 =2s^{-7/2}.
}
\tag{18}
\]

No old coefficient calculation is rerun in this deduction. The geometric exclusion for this target is independent of the difference or sum of the two short placements, so (18) is the full selected coefficient.

For example, if the normalized actual source projection is

\[
\widetilde S_A(x)
 =S_{RA}(x)+x\alpha_A S_{QA}+O(x^2)
\tag{19}
\]

in the chosen horizontal gauge, then the actual derivative is

\[
\left.\partial_x
\langle t_{5,A},b_3(x)\widetilde S_A(x)\rangle
\right|_{x=0}
 =m_{5,A}'(0)+2\alpha_As^{-7/2}.
\tag{20}
\]

Other source-jet components, if present in the retained projection, must be included by the same product rule. The derivative of an overall scalar amplitude on \(S_{RA}\) does not contribute to this selected row, because its value at zero is zero. Equation (20) exhibits an explicit possible same-order cancellation: the displayed terms cancel if \(\alpha_A=-1/(3s)\). A nonzero fixed-basis derivative alone is therefore not a nonzero derivative of the original transported source.

Finally, on the original packet the axial asymmetry at a fixed flight is of order \(h^{1/3}\). A linear coefficient multiplying the usual \(h^{5/2}\) late stationary factor has size \(h^{17/6}\). This is the scale already present in the previously bounded coefficient-freezing remainder. The new derivative can be useful for a matrix-valued observation on a neighborhood, but it does not by itself improve the captured original-source lower bound or close a full-rank claim. That requires the actual transport jet and a corresponding remainder estimate.
