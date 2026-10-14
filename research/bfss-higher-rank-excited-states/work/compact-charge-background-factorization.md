# Compact charge background factorization

Date: 2026-10-14. Batch: 043. Status: the actual compact Clifford core gives a triangular physical charge and two constrained Hamiltonian backgrounds obtained from one closed complementary charge. Their common compact-source Stieltjes response has exactly known total mass $\Delta_h$. This yields an integrated radiation sum rule with all atoms retained, an evaluated finite-height response bound, and an exact two-by-two charge matching matrix with a mixed-parity conservative kernel. It does not evaluate the width at a conservative center. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the actual [compact Clifford frame](compact-clifford-core-frame.md), its [parity-width identity](compact-core-parity-width.md), and the closed physical charge realization in [holomorphic physical supercharge](holomorphic-physical-supercharge.md). Every background below is formed from the actual BFSS charge and the actual compact frame. No replacement spectral model is used.

## Triangular physical charge

Suppress $h$. Fix one real physical charge $Q=Q_\alpha$, with $Q^2=P\ge0$, and let $J_E,J_O$ be the even and odd parts of the balanced compact frame. Each coefficient space has dimension $n=128d_\kappa$. Identify the two coefficient spaces through the unitary off-diagonal block of $\Gamma_\alpha$, so the exact retained charge equals $aI$ between them. Put

$$
\mathscr H_O=J_O\mathbb C^n\oplus\mathscr K_O,
\qquad
\mathscr H_E=J_E\mathbb C^n\oplus\mathscr K_E.
\tag{1}
$$

The parity-changing restriction $q=Q|_{\mathscr H_O}:\mathscr H_O\to\mathscr H_E$ is closed, with adjoint $q^*=Q|_{\mathscr H_E}$. The exact absence of odd-core leakage gives

$$
\boxed{
q=\begin{pmatrix}aI&L^*\\0&C\end{pmatrix},
\qquad
q^*=\begin{pmatrix}aI&0\\L&C^*\end{pmatrix},
\qquad
L^*L=\Delta I.
}
\tag{2}
$$

Here $L:\mathbb C^n\to\mathscr K_O$ is the physical charge leakage from the even core, and

$$
D(C)=D(Q)\cap\mathscr K_O,
\qquad
C=(1-J_EJ_E^*)q|_{D(C)}.
\tag{3}
$$

The finite core projections preserve $D(Q)$ because all retained vectors are smooth and compactly supported. On $D(C)$, the graph norms of $q$ and $C$ are equivalent: their difference in squared norms is $\|L^*u\|^2$, a bounded term. Thus $C$ is densely defined and closed. Subtracting the bounded finite-rank upper row in (2) from $q$ leaves $0\oplus C$; taking its adjoint proves

$$
D(C^*)=D(Q)\cap\mathscr K_E,
\qquad
C^*=(1-J_OJ_O^*)q^*|_{D(C^*)}.
\tag{4}
$$

These are closed operator statements with the physical domains, rather than formal differential block products. The columns of $L$ are smooth compact vectors, so they belong to $D(C)$ and $CL$ is another finite-rank compact $L^2$ source.

## Two actual constrained backgrounds

Define the nonnegative self-adjoint operator

$$
A=C^*C\quad\text{on }\mathscr K_O.
\tag{5}
$$

The odd and even constrained Hamiltonian backgrounds are exactly

$$
\boxed{
B_O=C^*C+LL^*=A+LL^*,
\qquad
B_E=CC^*.
}
\tag{6}
$$

Indeed, on $\mathscr K_O$ the restricted physical form is $\|Cu\|^2+\|L^*u\|^2$, while on $\mathscr K_E$ it is $\|C^*v\|^2$. The actual Hamiltonian core blocks and couplings are therefore

$$
\begin{array}{c|c|c}
\text{parity}&\text{core energy}&\text{coupling into background}\\ \hline
O&a^2I&V_O=aL\\
E&(a^2+\Delta)I&V_E=CL.
\end{array}
\tag{7}
$$

Thus the two constrained backgrounds are a supersymmetric square pair with one explicit positive finite-rank perturbation on the odd side. No spectral gap or lower singular value is used in (6).

## Common compact-source response

For nonreal $z$ define

$$
H(z)=L^*(A-z)^{-1}L
=\int_{[0,\infty)}\frac{d\boldsymbol\mu(t)}{t-z},
\qquad
\boldsymbol\mu(\Delta')=L^*\mathbf1_{\Delta'}(A)L.
\tag{8}
$$

The measure is positive and has the exactly known total mass

$$
\boldsymbol\mu([0,\infty))=L^*L=\Delta I.
\tag{9}
$$

The finite-rank resolvent identity and (6) give

$$
\Sigma_O(z)=a^2H(z)(I+H(z))^{-1}.
\tag{10}
$$

For the even block, the closed-operator identity

$$
C^*(CC^*-z)^{-1}C=I+z(C^*C-z)^{-1}
\tag{11}
$$

is interpreted on $D(C)$, where both pairings against $L$ are legitimate. It follows that

$$
\boxed{
\Sigma_E(z)=\Delta I+zH(z),
\quad
F_E(z)=a^2I-z(I+H(z)),
\quad
F_O(z)=a^2(I+H(z))^{-1}-zI.
}
\tag{12}
$$

The balanced-frame physical resolvent is already scalar on each parity. Hence (12) implies $H(z)=h(z)I$, with a scalar positive measure $\mu$ of total mass $\Delta$. The response is independent of the chosen real charge after the indicated core identification, even though the complementary operator $C$ itself can depend on that choice. In scalar notation,

$$
\boxed{
h(z)=\int\frac{d\mu(t)}{t-z},\qquad
\mu([0,\infty))=\Delta,
\qquad
F_E=(1+h)F_O.
}
\tag{13}
$$

This is the common actual background response behind the previous fractional relation $F_E=a^2F_O/(z+F_O)$. Its source is the compact leakage vector, and its Hamiltonian is the nonnegative physical complementary charge square $C^*C$.

## Width congruence and atom

At $e>0$ where the actual outgoing values are finite and $1+h(e+i0)\ne0$, write $h=u+iv$, with $v\ge0$. Equations (12) give the exact radiation strengths

$$
\boxed{
\gamma_E(e)=e\,v(e),
\qquad
\gamma_O(e)=\frac{a^2v(e)}{|1+h(e+i0)|^2}.
}
\tag{14}
$$

Before scalar reduction the corresponding positive identity is

$$
\Gamma_E=e\operatorname{Im}H,
\qquad
\Gamma_O=a^2(I+H)^{-*}(\operatorname{Im}H)(I+H)^{-1}.
\tag{15}
$$

Thus the widths vanish together on this regular domain. Their common zero set is the zero set of the actual source density for $C^*C$; (15) does not evaluate that density.

The scalar even self-energy has the global positive representation

$$
\Sigma_E(z)=\Delta+zh(z)
=\int_{[0,\infty)}\frac{t}{t-z}\,d\mu(t).
\tag{16}
$$

A positive atom $\mu(\{p\})$ gives the even self-energy pole $p\mu(\{p\})/(p-z)$. A zero atom is present in $h$ but cancels from (16). Zeros of $1+h$ are the finite-rank perturbation's additional possible odd-background poles and cannot be divided away. Invisible background atoms are likewise not excluded by the finiteness of a source pairing. These distinctions are retained whenever the identities are used at real energies or continued poles.

## Evaluated radiation budget

Stieltjes inversion gives $v(e)=\pi\,d\mu_{\mathrm{ac}}/de$ for Lebesgue-almost every $e>0$. Consequently the integrated width obeys the exact sum rule

$$
\boxed{
\frac1\pi\int_0^\infty\frac{\gamma_E(e)}e\,de
=\mu_{\mathrm{ac}}((0,\infty))\le\Delta.
}
\tag{17}
$$

Where an actual matching construction is available, the integrand is the physical outgoing radiation width. Elsewhere the statement is the almost-everywhere boundary density of the exact spectral self-energy (16). The equality does not presume a purely absolutely continuous measure. With the atomic and singular-continuous parts displayed,

$$
\boxed{
\Delta=\mu(\{0\})
+\sum_{p>0}\mu(\{p\})
+\mu_{\mathrm{sc}}((0,\infty))
+\frac1\pi\int_0^\infty\frac{\gamma_E(e)}e\,de.
}
\tag{18}
$$

For the actual compact family $\Delta_h=O(h^{8/3})$. In particular, on a fixed $I=[e_-,e_+]\Subset(0,\infty)$,

$$
\int_I\gamma_{E,h}(e)\,de\le\pi e_+\Delta_h=O(h^{8/3}).
\tag{19}
$$

This is an evaluated integrated radiation bound. It neither bounds the width at a specified conservative center nor removes any atom from (18).

## Evaluated finite-height bound

The same actual measure gives, for $\eta>0$,

$$
\boxed{
|h(e+i\eta)|\le\frac\Delta\eta,
\qquad
\operatorname{Im}H(e+i\eta)
=\eta L^*(A-e+i\eta)^{-1}(A-e-i\eta)^{-1}L\succeq0.
}
\tag{20}
$$

No unknown complementary inverse constant enters this bound. In particular

$$
|F_E(z)-(a^2-z)|\le\frac{|z|\Delta}{\eta},
\qquad
|F_O(z)-(a^2-z)|\le\frac{a^2\Delta}{\eta-\Delta}
\quad(\eta>\Delta).
\tag{21}
$$

For every fixed positive height this evaluates the common actual background response as $O(h^{8/3})$. On shrinking heights it retains the explicit loss $\eta^{-1}$. The exact finite-height normalization

$$
\frac1\pi\int_{\mathbb R}\operatorname{Im}h(e+i\eta)\,de=\Delta
\tag{22}
$$

follows by Fubini from the Poisson kernel. Equations (20)–(22) supply no bound uniform as $\eta\downarrow0$ at a selected energy.

The new structural reduction is the actual square pair and positive finite-rank perturbation in (6). It identifies one compact leakage source with known mass, provides the atom-respecting radiation budget (18), and gives the evaluated finite-height response (20). The remaining stationary question is the density of this source measure at the actual conservative center; supersymmetry and the total mass do not determine it.

## Finite charge matching matrix

The same closed complementary charge gives an exact first-order finite Schur matrix. Order the background by even and odd parity, so

$$
Q_b=\begin{pmatrix}0&C\\C^*&0\end{pmatrix}
\quad\text{on}\quad
D(C^*)\oplus D(C).
\tag{23}
$$

This operator is self-adjoint: it is the complementary restriction after subtracting the bounded retained and leakage blocks from the self-adjoint physical charge. For $\operatorname{Re}w>0$, $\operatorname{Im}w>0$, put $z=w^2$. The odd-to-odd block of its resolvent is exactly $w(A-w^2)^{-1}$. Since only even core coefficients leak into that odd background, elimination yields

$$
\boxed{
\mathfrak F_Q(w)
=\begin{pmatrix}
-w[1+h(w^2)]&a\\
a&-w
\end{pmatrix}\otimes I_n,
\qquad
\det\mathfrak F_Q(w)=[-F_E(w^2)]^n.
}
\tag{24}
$$

The determinant identity keeps the background factors: poles of $h$ are not removed by calling (24) a finite matching matrix. Where an actual meromorphic continuation exists, the identity continues with those factors retained.

At a positive real $w=\sqrt e$, assume the required outgoing source value $h(e+i0)=u+iv$ is finite. Then

$$
\operatorname{Re}\mathfrak F_Q
=\begin{pmatrix}-w(1+u)&a\\a&-w\end{pmatrix}\otimes I_n,
\qquad
-\operatorname{Im}\mathfrak F_Q
=\begin{pmatrix}wv&0\\0&0\end{pmatrix}\otimes I_n.
\tag{25}
$$

Its conservative kernel is nonzero precisely when $e(1+u)=a^2$, which is the even Hamiltonian conservative equation $\operatorname{Re}F_E(e+i0)=0$. That kernel has dimension $n$ and the explicit mixed-parity form

$$
x_O=\frac a{\sqrt e}\,x_E.
\tag{26}
$$

On its normalized coefficient space, the radiation form is the scalar

$$
\boxed{
\frac{\sqrt e\,\gamma_E(e)}{e+a^2}\,I_n.
}
\tag{27}
$$

Thus the charge conservative equation can have a kernel with both physical parity components while the Hamiltonian conservative kernel occupies only one parity. It does not produce simultaneous conservative zeros of $F_E$ and $F_O$. Equations (24)–(27) identify the actual finite first-order matching structure and its radiation; they do not supply an outgoing limit where none has been established, or make the remaining scalar width vanish.
