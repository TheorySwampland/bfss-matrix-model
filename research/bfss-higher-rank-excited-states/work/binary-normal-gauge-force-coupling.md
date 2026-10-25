# Normal and gauge force coupling

This batch 100 calculation identifies the finite-dimensional origin of the difference between the accepted physical normal vacuum and the covariant quadratic vacuum. It does not recalculate the physical vacuum, determine the fifth-order constant, or construct a quantum change of variables.

The inputs are the [physical normal geometry](su3-explicit-binary-normal-geometry.md), the accepted [scalar sextic coefficient](binary-scalar-sextic.md), and its [coordinate partner](binary-cubic-partner-comparison.md). All statements about homogeneous coefficients are formal expansions at fixed bounded child tuple and large binary mass.

## Identity

Let \(K_i=-i\,\operatorname{ad}(C_i+B_i)\) on the four real off-diagonal color directions, let \(L\) be the vertical stack of the nine \(K_i\), and write

\[
 S=L^{\mathsf T}L=-\sum_iK_i^2,\qquad
 (M_0)_{ij}=S\delta_{ij}-2[K_i,K_j].
 \tag{NG1}
\]

The center is \(C=me\), and the child normalization is the orthonormal SU(2) normalization of the preceding calculations. If

\[
 U=\sum_{i<j}|B_i\times B_j|^2,\qquad
 F_i=\partial_{B_i}U=2(\tau I-A)B_i,\quad
 A=\sum_iB_iB_i^{\mathsf T},\quad \tau=\operatorname{tr}A,
 \tag{NG2}
\]

then the exact matrix identity is

\[
 M_0L-LS=\mathcal K(F),\qquad
 \mathcal K(F)=\operatorname{col}_i K(F_i).
 \tag{NG3}
\]

Indeed, its \(i\)-th component is

\[
 [S,K_i]-2\sum_j[K_i,K_j]K_j
 =\sum_j[K_j,[K_i,K_j]]=K(F_i).
 \tag{NG4}
\]

Thus the gauge range is invariant under \(M_0\) only when its force leakage vanishes. In particular one cannot replace the physical normal compression by deleting four eigenvalues of the full matrix for a general noncommuting child tuple.

Let \(T\) be any orthonormal frame of the normal complement and \(Q_g=LS^{-1/2}\). In this orthogonal decomposition,

\[
 [T,Q_g]^{\mathsf T}M_0[T,Q_g]
 =\begin{pmatrix}N&C\\C^{\mathsf T}&G\end{pmatrix},
 \quad
 G=S+S^{-1/2}L^{\mathsf T}\mathcal K(F)S^{-1/2},
 \quad C=T^{\mathsf T}\mathcal K(F)S^{-1/2}.
 \tag{NG5}
\]

Here \(N=T^{\mathsf T}M_0T\) is exactly the physical normal Hessian. Equation (NG5) is independent of the choice of normal frame.

## Vacuum difference

The common fermionic term cancels from the difference between the physical and covariant quadratic vacuum energies:

\[
 E_{\rm ph}=\tfrac12\operatorname{Tr}_{32}\sqrt N-E_{\rm f},
 \qquad
 E_{\rm cov}=\tfrac12\operatorname{Tr}_{36}\sqrt{M_0}
             -\tfrac12\operatorname{Tr}_{4}\sqrt S-E_{\rm f}.
 \tag{NG6}
\]

The subtraction in the second expression is the net time-component/ghost contribution. Formula (NG6) defines the precise quadratic comparison here; it does not identify either expression with the complete normalized quantum Hamiltonian.

The leading off-diagonal block is

\[
 C=m^{-1}\mathcal K(F_\perp)+O(m^{-2}|B|^4),
 \qquad
 \operatorname{Tr}\mathcal K(X)^{\mathsf T}\mathcal K(X)=2|X|^2.
 \tag{NG7}
\]

At homogeneous degree six the diagonal blocks can be replaced by \(m^2I\) in the term quadratic in \(C\). The binomial coefficient \(-1/8\) and the two off-diagonal products give

\[
 \left[\operatorname{Tr}\sqrt{M_0}
       -\operatorname{Tr}\sqrt N-\operatorname{Tr}\sqrt G\right]_{6}
 =-\frac{\operatorname{Tr}C^{\mathsf T}C}{4m^3},
 \qquad
 [E_{\rm ph}-E_{\rm cov}]_{6,\rm cross}
 =\frac{|F_\perp|^2}{4m^5}.
 \tag{NG8}
\]

Corrections to a diagonal block or to the leading \(C\) increase child degree, so they cannot contribute to this coefficient.

## Gauge coefficient

The remaining calculation uses only four-dimensional matrices. Set \(m=1\), write the child matrices in unnormalized Pauli coordinates \(b_i\), and replace \(b\) by \(\epsilon b\). Put \(h=b_e\), \(Q=\sum_{i\perp e}b_ib_i^{\mathsf T}\), and use

\[
 a=|h|^2,\quad t=\operatorname{tr}Q,\quad b=h^{\mathsf T}Qh,\quad
 c=\operatorname{tr}Q^2,\quad d=h^{\mathsf T}Q^2h,\quad e_3=\operatorname{tr}Q^3.
 \tag{NG9}
\]

The use of \(b\) for the single invariant in (NG9) is confined to the following invariant formulas. Let \(H(x)=K_0^{\mathsf T}K(x)\), where \(K_0=K(C_e)\) at unit mass. Then

\[
 H(x)^2=|x|^2I_4,\quad
 \operatorname{Tr}H(x)H(y)=4x\cdot y,\quad
 S=I_4+2\epsilon H(h)+\epsilon^2(a+t)I_4.
 \tag{NG10}
\]

Writing \(z=(tI-Q)h\) and \(q=2at-2b+t^2-c\), the numerator in (NG5) is

\[
 L^{\mathsf T}\mathcal K(F)
 =4\epsilon^3H(z)+4\epsilon^4qI_4=:N_{\rm g}.
 \tag{NG11}
\]

The color-vector part of the fourth-order coefficient vanishes by \(\sum_i b_i\times F_i=0\). Since \(N_{\rm g}\) begins at order three, cyclicity of the first trace derivative and the quadratic Taylor term at the identity give

\[
 \left[\tfrac12\operatorname{Tr}(\sqrt S-\sqrt G)\right]_6
 =-\tfrac14[\operatorname{Tr}S^{-3/2}N_{\rm g}]_6
   +\tfrac1{16}\operatorname{Tr}(N_{{\rm g},3}^2).
 \tag{NG12}
\]

This trace formula does not assume that \(S\) and \(N_{\rm g}\) commute. The required coefficients of \(S^{-3/2}\) are

\[
 [S^{-3/2}]_2=\tfrac12[-3(a+t)+15a]I,\qquad
 [S^{-3/2}]_3=\tfrac12[15(a+t)-35a]H(h).
 \tag{NG13}
\]

Divide the degree-six answer by eight to restore the orthonormal child coordinates. Equations (NG10)–(NG13) yield

\[
 \begin{split}
 m^5[E_{\rm ph}-E_{\rm cov}]_{6,\rm gauge}
 ={}&-a^2t-\tfrac{19}{4}at^2+\tfrac34t^3+ab+3ac\\
 &+\tfrac54tb-\tfrac34tc+\tfrac12d
 =P_6+\tfrac14|F_e|^2,
 \end{split}
 \tag{NG14}
\]

where the already determined coordinate partner is

\[
 P_6=-a^2t-\tfrac{23}{4}at^2+\tfrac34t^3+ab+3ac
        +\tfrac{13}{4}tb-\tfrac34tc-\tfrac12d,
 \qquad \tfrac14|F_e|^2=at^2-2tb+d.
 \tag{NG15}
\]

The [new exact script](binary-normal-gauge-force-coupling.py) evaluates this four-dimensional jet on ten determining configurations, with determinant \(576\), and separately evaluates the leading cross norm. Its [record](binary-normal-gauge-force-coupling.json) agrees exactly with (NG14) and (NG8). A new generic tuple also gives zero residual in (NG3). The script loads reusable matrix and jet definitions; it executes no preceding physical or fermionic vacuum calculation.

## Consequence

Combining the two contributions gives

\[
 m^5[E_{\rm ph}-E_{\rm cov}]_6=P_6+\tfrac14|F|^2.
 \tag{NG16}
\]

The right side equals the accepted complete scalar sextic coefficient \(V_6\) of the physical vacuum. Consequently the covariant quadratic expression in (NG6) has zero sixth-order coefficient. This follows from the new block calculation together with the previously calculated physical coefficient, rather than from assuming a literature cancellation.

The decomposition explains precisely how the positive force-square residual can coexist with cancellation in the covariant quadratic expression: the gauge diagonal shift supplies \(P_6+|F_e|^2/4\), and normal/gauge mixing supplies \(|F_\perp|^2/4\). Both effects disappear when \(F=0\), while their off-shell sum is nonzero.

No equality of complete quantum effective operators has been established. In particular (NG16) does not authorize dropping the physical force-square term, changing the actual cubic Clifford coefficient, or assigning a value to \(c_0\). A comparison at that level would have to derive the slow-field map, time-derivative terms, density and operator ordering in the same convention. The full binary remainder remains \(O(R^{-5})\), and the positive-point-spectrum assertion is unresolved.
