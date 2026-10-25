# Binary ground force domain

Date: 2026-10-25. Batch: 101. The [entry](../ENTRY.md) was reread fully. The nonlinear force Ward family below turns spatial moments into moments of the actual force multiplier. With the improved [SU(2) singlet ground decay](su2-singlet-ground-decay.md), the complete fifth-order child multiplier acts on the ground space in weighted \(L^2\). The quartic supercharge variation then belongs to each charge domain, and the ground double-commutator identity holds with full \(L^2\) output.

The inputs are the actual [constant scalar assembly](binary-constant-scalar-assembly.md), the [force Ward identity](binary-force-supercharge-ward.md), the [force inequality and ordered commutator](binary-force-yukawa-bound.md), and the physical charge domains. No coefficient, Clifford contraction, or preceding source calculation is repeated.

## Spatial input and notation

Let \(G\) be the finite SU(2) ground projection and retain any center Clifford spectator. Put

\[
\rho=\langle B\rangle,\quad F=\nabla U,\quad
f=\langle F\rangle=(1+|F|^2)^{1/2},\quad
H=T+U+V,\quad W=\nabla V.
\tag{GFD1}
\]

The computed child multiplier is

\[
\mathcal M=\mathcal R_5=\tfrac14(|F|^2+F\cdot W).
\tag{GFD2}
\]

For clarity, first assume only that for some \(P_*>0\),

\[
\rho^{p/2}G\in\mathcal B(\operatorname{Ran}G,L^2)
\quad\text{for every }0\le p<P_*.
\tag{GFD3}
\]

The earlier [all-rank moment theorem](zero-mode-moment.md) supplies \(P_*=5\). The new [singlet reduction](su2-singlet-ground-decay.md) supplies \(P_*=9\) for this SU(2) ground space; its full physical reconstruction is essential to the applications below. The moment endpoint is not included.

All vectors in the ground space satisfy \(Q_\alpha\psi=0\), are locally smooth, and are in the physical maximal Hamiltonian domain. The constants below are uniform on its unit sphere because the ground space is finite dimensional. No ground-state existence, normalization convention beyond this one, or uniqueness argument is needed.

## Nonlinear Ward family

Write \(Q_\alpha=c_{A,\alpha}p_A+\mathcal P_\alpha\) in the convention of the preceding Ward calculation. For any smooth real equivariant vector field \(g\), let

\[
Y_{g,\alpha}=g_B\partial_B\mathcal P_\alpha,\qquad
\mathcal E_g=-\frac i{16}
\sum_{\alpha,A,B}c_{A,\alpha}(\partial_Ag_B)
\partial_B\mathcal P_\alpha .
\tag{GFD4}
\]

The same local algebra gives

\[
\frac1{16}\sum_\alpha\{Q_\alpha,Y_{g,\alpha}\}
=g\cdot F+g\cdot W+\mathcal E_g.
\tag{GFD5}
\]

This is a differential identity for smooth \(g\), not only for polynomial \(g\): its derivation differentiates \(g\) once, while the vanished first-order symbol is the same spinor trace. Compactly supported tests make all terms legitimate without an a priori global multiplier domain.

Choose \(q\ge1\) and

\[
g_q=f^{2q-2}F.
\tag{GFD6}
\]

The added one in \(f\) removes every singularity at the commuting set. The quartic and quadratic polynomial degrees of \(U\) and \(\mathcal P_\alpha\) imply

\[
\begin{aligned}
g_q\cdot F&=f^{2q}-f^{2q-2},\\
|g_q\cdot W|&\le C f^{2q-1},\\
\|Y_{g_q,\alpha}\|&\le C_q\rho f^{2q-1},\\
\|\mathcal E_{g_q}\|&\le C_q\rho^3 f^{2q-2}.
\end{aligned}
\tag{GFD7}
\]

Indeed \(|\partial F|\le C\rho^2\), \(|\partial\mathcal P|\le C\rho\), and \(|\partial g_q|\le C_q\rho^2f^{2q-2}\). These estimates retain every Clifford component.

Take \(s\ge0\) and a radial smooth cutoff \(\eta_R\), equal to one below \(R\), zero above \(2R\), with \(|\nabla\eta_R|\le C/R\). It may be chosen flat at its endpoints. Test the ground charge equation using

\[
w_RY_{g_q,\alpha}\psi,\qquad
w_R=\eta_R^{\,2q}\rho^{2s}.
\tag{GFD8}
\]

The power \(2q\) is important for noninteger \(q\) as well as for integer \(q>1\). A power-two cutoff would not directly absorb its derivative uniformly near its zero set. Flatness makes \(\eta_R^{2q}\) smooth.

Summing the sixteen tests, the ground charges vanish and (GFD5) leaves only the commutator with \(w_R\). On the cutoff annulus \(\rho/R\) is bounded, so its absolute value is at most

\[
C_{q,s}\int
\eta_R^{2q-1}\rho^{2s} f^{2q-1}|\psi|^2.
\tag{GFD9}
\]

Young's inequality with exponents \(2q/(2q-1)\) and \(2q\) absorbs a fixed fraction of \(\eta_R^{2q}\rho^{2s}f^{2q}\). Its remaining term is \(C_{q,s}\rho^{2s}\). The Clifford terms in (GFD7) are absorbed in the same way; in particular

\[
\rho^3 f^{2q-2}
\le\epsilon f^{2q}+C_{\epsilon,q}\rho^{3q}.
\tag{GFD10}
\]

For \(q=1\) the last inequality just bounds \(\rho^3\) itself. The resulting estimate is

\[
\int\eta_R^{2q}\rho^{2s}f^{2q}|\psi|^2
\le C_{q,s}\int\rho^{2s+3q}|\psi|^2.
\tag{GFD11}
\]

Fatou's lemma proves the new force-power domain:

\[
\boxed{
\rho^s f^qG\in\mathcal B(\operatorname{Ran}G,L^2),
\qquad q\ge1,\ s\ge0,\quad 2s+3q<P_*.
}
\tag{GFD12}
\]

The result with \(q=1\), \(P_*=5\) includes the preceding force theorem. Even that earlier spatial input now gives \(f^qG\in L^2\) for every \(q<5/3\), and \(UG\in L^2\) by the force inequality. The stronger spatial input is needed for the full multiplier in the next paragraph.

## Full residual source

The accepted force inequality and finite-dimensional Clifford bound imply

\[
U\le C f^{4/3},\qquad
\|\mathcal M(B)\|\le C f^2,\qquad
\|\mathcal E_F(B)\|\le C\rho^3.
\tag{GFD13}
\]

Set \(P_*=9\). Taking \(q=2\) in (GFD12) yields

\[
\boxed{
\rho^s\mathcal R_5G\in
\mathcal B(\operatorname{Ran}G,L^2),
\qquad 0\le s<\tfrac32.
}
\tag{GFD14}
\]

Thus the actual scalar force square, as well as its cubic Clifford partner, has full \(L^2\) output on the ground space. This strengthens the earlier finite quadratic-form compression. It does not assign a sign to that compression.

More generally, \(G\) is in the domain of \(|\mathcal M|^\alpha\) for every \(0\le\alpha<3/2\), with the weight condition \(2s+6\alpha<9\) when \(2\alpha\ge1\). Smaller powers follow by domination. The upper endpoint is not claimed.

## Force derivative and quartic potential

A separate actual ground IMS identity controls the derivative of the force-weighted state. Use the real vector multiplier \(a_A=\eta_R\rho^sF_A\), sum its component identities, and retain \(T+U\ge0\):

\[
\begin{split}
\frac12\sum_A\|\nabla(a_A\psi)\|^2
+\int U|a|^2|\psi|^2
={}&-\int |a|^2\langle\psi,V\psi\rangle\\
&+\frac12\int\sum_A|\nabla a_A|^2|\psi|^2.
\end{split}
\tag{GFD15}
\]

This identity may be obtained directly by testing the physical ground equation with \(|a|^2\psi\). Individual colored components need not be physical singlets; their sum is invariant, and the displayed ordinary differential identity remains valid. All tests initially have compact support.

Since \(\|V\|\le C\rho\) and \(|\partial F|\le C\rho^2\), the right side is bounded by

\[
C_s\left(
\|\rho^{s+1/2}F\psi\|^2+
\|\rho^{s+2}\psi\|^2+
\|\rho^{s-1}F\psi\|^2
\right).
\tag{GFD16}
\]

Every term is finite uniformly in \(R\) whenever \(2s+4<P_*\), by (GFD3) and (GFD12). Removing the cutoff and subtracting the derivative of \(\rho^sF\) gives

\[
\boxed{
\rho^s F_A\partial_B G,\quad
\rho^s\sqrt U\,F G\in L^2,
\qquad 2s+4<P_*.
}
\tag{GFD17}
\]

For \(P_*=9\) this permits \(s<5/2\). It controls the full tensor of ordinary derivatives, not only a contracted charge derivative.

The same range controls \(UG\), by (GFD12) with \(q=4/3\), and the actual commutator output

\[
HUG=[H,U]G=-F\cdot\nabla G-16|B|^2G.
\tag{GFD18}
\]

Here \(\Delta U=32|B|^2\). In particular \(UG\in L^2\), while \(Q_\alpha UG=-ic_{A,\alpha}F_AG\in L^2\) by the maximal charge domain. Its next charge derivative is the \(L^2\) vector in (GFD18). Applying the same maximal-domain statement to \(Q_\alpha UG\) proves \(UG\in D(Q_\alpha^2)=D(H)\). This conclusion already follows from \(P_*=5\) with \(s<1/2\); the new spatial input improves its weights.

## Charge domain of the Ward multiplier

The actual quartic odd multiplier satisfies \(|Y_{F,\alpha}|\le C\rho f\). Thus \(Y_{F,\alpha}G\in L^2\) by (GFD12). To place it in a charge domain, estimate its actual differentiated expression:

\[
Q_\beta(Y_{F,\alpha}\psi)
=-ic_{A,\beta}(\partial_A Y_{F,\alpha})\psi
+c_{A,\beta}Y_{F,\alpha}p_A\psi
+\mathcal P_\beta Y_{F,\alpha}\psi.
\tag{GFD19}
\]

The first term is bounded by \(C\rho^3|\psi|\). The second is bounded by \(C\rho f|\nabla\psi|\), using (GFD17) at \(s=1\) and the ordinary weighted gradient bound for the remaining constant in \(f\). The superpotential has norm at most \(C\sqrt U\), so the third is bounded by \(C\rho\sqrt U\,f|\psi|\); (GFD17) at \(s=1\) and the ordinary \(\sqrt U\) weighted bound control it. These ordinary first-graph bounds are part of the same physical ground reconstruction, or follow by scalar weighted IMS with \(\|V\|\le C\rho\).

Every term in (GFD19) is therefore in \(L^2\). The maximal charge domain gives

\[
\boxed{
Y_{F,\alpha}G\in D(Q_\beta)
\quad\text{for all }\alpha,\beta.
}
\tag{GFD20}
\]

The preceding Ward formula consequently upgrades to the full-output identity

\[
\boxed{
4\mathcal R_5G+\mathcal E_FG
=\frac1{16}\sum_\alpha Q_\alpha Y_{F,\alpha}G
\quad\text{in }L^2.
}
\tag{GFD21}
\]

Compressing on the left again gives \(G\mathcal R_5G=-G\mathcal E_FG/4\). The new conclusion is the domain and full-output statement, not an additional vanishing of the right side before compression.

## Ground double commutator

The stronger spatial input also makes the previously formal Hessian output an actual Hilbert-space vector. Indeed \(\rho^2UG\in L^2\) follows from (GFD12) because \(2(2)+3(4/3)=8<9\). The ground equation therefore gives \(\rho^2\Delta G\in L^2\), since \(\rho^2VG\) is bounded by \(C\rho^3G\). The ordinary weighted gradient estimate and the Euclidean elliptic estimate for \(\rho^2\psi\) then give

\[
\rho^2\partial_A\partial_BG\in L^2,\qquad
\operatorname{Op}^{\rm W}(p_AU_{AB}p_B)G\in L^2.
\tag{GFD22}
\]

The polynomial coefficients here satisfy \(U_{AB}=O(\rho^2)\), \(\partial_CU_{AB}=O(\rho)\). Their Weyl correction is the already computed \(-\Delta^2U/4=-432\).

The exact distributional double commutator now has only \(L^2\) terms:

\[
H^2UG
=4\mathcal R_5G-\operatorname{Op}^{\rm W}(p_AU_{AB}p_B)G.
\tag{GFD23}
\]

Here is a charge-domain justification of this second Hamiltonian power. Put \(v=HUG\) and \(A_{F,\alpha}=c_{A,\alpha}F_A\). Distributional charge commutation gives

\[
Q_\alpha v=-i[H,A_{F,\alpha}]G,\qquad
[H,A_{F,\alpha}]
=-c_{A,\alpha}U_{AB}\partial_B
-\tfrac12c_{A,\alpha}\Delta F_A+[V,c_{A,\alpha}]F_A.
\tag{GFD23a}
\]

This vector lies in \(L^2\): its three coefficients are bounded by \(C\rho^2|\nabla G|\), \(C\rho|G|\), and \(C\rho|F G|\), respectively, and all have been controlled above or by the ordinary ground gradient estimate. Thus \(v\in D(Q_\alpha)\). Equation (GFD23) says that its next charge derivative \(Q_\alpha^2v=Hv\) is also in \(L^2\). The maximal charge domain then gives \(v\in D(H)\), hence \(UG\in D(H^2)\). This uses no unproved equality between a differential maximal domain and a Hamiltonian domain. In particular the ordered ground compression is

\[
\boxed{
G\mathcal R_5G=-108G+\frac14G\,p_AU_{AB}p_BG.
}
\tag{GFD24}
\]

The indefinite Hessian is retained; this formula does not determine the ground sign.

There is also a full-output resolvent limit with no child gap:

\[
\boxed{
\left\|(H-i\eta)^{-1}H^2UG-HUG\right\|
\le\eta\|UG\|,\qquad \eta>0.
}
\tag{GFD25}
\]

It follows from \(R(i\eta)H^2=H+i\eta R(i\eta)H\) on \(D(H^2)\) and \(\|R(i\eta)H\|\le1\). The norm is the operator norm from the finite ground space. The reflected-height statement is identical.

## Scope

The new results supply the actual ground domains of the completed order-five multiplier, its quartic Ward variation and its ordered double commutator. The strict ground-compression sign is a separate [cubic Ward and radial IMS result](binary-ground-cubic-ward.md), which needs only the preceding weaker moment and force domain. Neither result improves the full binary remainder on arbitrary ground-supported data or justifies a long-time or prepared-window approximation. Such an extension still has to control every other physical coefficient and the unbounded child cutoff error.

The proof uses local charge identities, weighted IMS, the companion physical spatial moment and ordinary elliptic regularity. It adds no numerical calculation or independent review of unchanged inputs. These new deductions await independent review, and the higher-rank positive-point-spectrum assertion remains unresolved.
