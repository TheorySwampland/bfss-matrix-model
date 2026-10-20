# Late triangle four-source static block

Date: 2026-10-20. Batch 065. This note computes the previously missing \(CL/EL\) entries into the accepted bright detector and two new three-fast-fermion detectors. The static \(2\times2\) block using the first fermionic detector is invertible in each Cartan color. However, the stronger detector annihilating every neutral vector fermion pair gives identical coefficients on the two sources, so that harmonic block has rank one per color. Every contraction uses the full accepted \(H_1,H_2\), including the 32 real Cartan generators, mixed Gauss terms, and the retained first-order diagonal. The older coefficient certificates were not rerun. The complete geometric contribution in the vector-pair trace direction is not evaluated here.

The unit [ENTRY](../ENTRY.md) was reread in full. The computation is confined to this research unit; the new script and output records linked below contain the selective contractions.

## Convention

Use the symmetric late crossing and Clifford convention of [the accepted bright column](late-triangle-bright-column.md):

$$
c_1=-\tfrac12e,\qquad c_2=\sqrt2u,\qquad c_3=\tfrac12e,
\qquad r_{12}=r_{23}=\tfrac32,\qquad s=1,
\qquad z=(f_1+if_2)/\sqrt2.
$$

Let \(D\) be the fast-energy preserving part of \(H_1\), \(O=H_1-D\), and \([H_0,S_1]=-O\). The evaluated tensor is

$$
b_3^{\rm stat}
=P\left([H_2,S_1]+\frac12[[D,S_1],S_1]
+\frac13[[O,S_1],S_1]\right)P.
\tag{1}
$$

All results below are homogeneous of degree \(s^{-7/2}\). The scripts build coefficients in \(\mathbb Q(i,\sqrt2,\sqrt3)\). They import the [accepted engine](late-triangle-bright-column.py), which constructs 7,968 first-order and 43,828 second-order monomials, without invoking that engine's earlier main certificate.

Write

$$
J=\gamma(u)\gamma(z)|_{S_-},\qquad
L=\gamma(z):S_+\longrightarrow S_-,
\qquad T_C=\gamma(u)J,\qquad T_E=\gamma(u)L.
\tag{2}
$$

Then \(\|J\|_{\rm F}^2=\|L\|_{\rm F}^2=\|T_A\|_{\rm F}^2=8\), and \(J\) is skew. Put

$$
R_\mu^\dagger
=F_{12,\mu}^\dagger B_{23,z}^\dagger
-B_{12,z}^\dagger F_{23,\mu}^\dagger,
\qquad
\mathcal P_z^\dagger
=\sum_{a<b}J_{ab}F_{13,a}^\dagger F_{13,b}^\dagger.
\tag{3}
$$

The pair vector has norm two:
\(\|\mathcal P_z^\dagger\Omega\|^2=\sum_{a<b}|J_{ab}|^2=4\).

## Source and detector

For \(A=C,E\), set \(U_C=J\), \(U_E=L\), and let \(c_{A,\nu}\) denote respectively the changed \(C_+\) or \(E_-\) Cartan factor, with the other three factors retained at their original highest vectors. The normalized ordered source vectors are

$$
\begin{aligned}
S_{RA}
&=-\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
R_\mu^\dagger B_{31,z}^\dagger\Omega\otimes c_{A,\nu},\\
S_{AL}
&=\frac1{\sqrt8}\sum_{\lambda,\nu}(T_A)_{\lambda\nu}
B_{12,z}^\dagger B_{23,z}^\dagger F_{31,\lambda}^\dagger
\Omega\otimes c_{A,\nu}.
\end{aligned}
\tag{4}
$$

The second line is \(S_{CL}\) or \(S_{EL}\). Its plus sign is the physical phase relative to the accepted first line: the common-family replacement \(R\mapsto L\) acts on the fast spinor as \(-\gamma(u)\). In the exact four-family transport of [late triangle transfer](binary-late-triangle-transfer.md#exact-transported-source), the positive-orientation coefficients of these normalized columns are \(-x_Rx_A\) and \(-x_Ax_L\), respectively.

The first normalized detector is the accepted one,

$$
t_{1,A}=\frac1{\sqrt8}\sum_{\lambda,\nu}(T_A)_{\lambda\nu}
B_{13,u}^\dagger B_{13,z}^\dagger
F_{31,\lambda}^\dagger B_{31,z}^\dagger
\Omega\otimes c_{A,\nu}.
\tag{5}
$$

The new detector is

$$
\begin{aligned}
t_{3,A}
&=\frac1{4\sqrt2}\sum_{\lambda,\nu}(T_A)_{\lambda\nu}
\mathcal P_z^\dagger F_{31,\lambda}^\dagger B_{31,z}^\dagger
\Omega\otimes c_{A,\nu}\\
&=\frac1{4\sqrt8}\sum_{a,b,\lambda,\nu}
J_{ab}(T_A)_{\lambda\nu}
F_{13,a}^\dagger F_{13,b}^\dagger
F_{31,\lambda}^\dagger B_{31,z}^\dagger
\Omega\otimes c_{A,\nu}.
\end{aligned}
\tag{6}
$$

The two expressions agree because the all-index fermion pair is twice its \(a<b\) sum. Their normalization is
\((4\cdot8)/(4\sqrt2)^2=1\). The sources in (4) are orthogonal by their different rootwise fast-fermion counts. The two detectors are orthogonal by their total fast-fermion counts. The two Cartan colors remain orthogonal.

The pair in (6) is the \(7_z\subset\Lambda^2S_-\) tensor; its contraction with the fast \(31\)-spinor and Cartan factor produces the required highest vector. The scalar fermionic pair annihilator kills it because \(J\gamma(u)^TT_A=0\), a consequence of \(\gamma(z)^2=0\). The bosonic pair annihilators kill it because there is no \(13\)-boson. These scalar-pair kernel identities do not alone exclude a geometric term with a nonscalar fermion pair.

## New contraction

The [long-spectator script](late-triangle-long-spectator.py) and its [run output](late-triangle-long-spectator.txt) extract the pure-bosonic quintic

$$
B_{13,u}^\dagger B_{13,z}^\dagger B_{31,z}^\dagger
B_{12,z}B_{23,z}.
\tag{7}
$$

The initial \(F_{31}\) and the full Cartan vector remain spectators. Complex creation-side polarization is projected with \(\overline z\); annihilation-side polarization is projected with \(z\). All 16 new polarization monomials are included. The three contributions to (7), in the order displayed in (1), are

$$
(-4,\ 0,\ 8/3),\qquad
\boxed{\langle t_{1,A},b_3^{\rm stat}S_{AL}\rangle=-4/3.}
\tag{8}
$$

There is no oscillator factorial because the \(13\)-polarizations \(u,z\) are orthogonal.

The [fermion-pair script](late-triangle-fermion-pair-row.py) and its [run output](late-triangle-fermion-pair-row.txt) compute the new row (6). For the long source, the selected operator annihilates the two short bosons and creates \(\mathcal P_z^\dagger B_{31,z}^\dagger\), while \(F_{31}\) is unchanged. For the short source, it annihilates the short \(BF\) pair and creates the three fermions, while \(B_{31,z}\) is unchanged.

In the explicit basis \(\gamma(u)=I\), contracting the unchanged Cartan index before coefficient extraction gives

$$
\sum_\nu\overline{(T_A)_{\lambda\nu}}(U_A)_{\mu\nu}
=(I-iK)_{\mu\lambda},
\qquad K=\gamma(f_1)\gamma(f_2)|_{S_-},
\tag{9}
$$

for both colors. The normalized long-source contraction has prefactor \(1/2\) multiplying the sum against \(\overline{J}_{ab}\), \(a<b\). The normalized short-source contraction has prefactor \(-1/(16\sqrt2)\) multiplying the difference of its two placements against \(\overline{J}_{ab}(I-iK)_{\mu\lambda}\). The normal fermion order is \(F_{13,a}^\dagger F_{13,b}^\dagger F_{31,\lambda}^\dagger F_{\rm short,\mu}\), so its action on the one-fermion input carries no additional sign.

The results are

| Normalized row | \([H_2,S_1]\) | \(\frac12[[D,S_1],S_1]\) | \(\frac13[[O,S_1],S_1]\) | Sum |
| --- | ---: | ---: | ---: | ---: |
| \(t_{3,A}\leftarrow S_{RA}\) | \(4/3\) | \(0\) | \(2/3\) | \(2\) |
| \(t_{3,A}\leftarrow S_{AL}\) | \(0\) | \(0\) | \(4/3\) | \(4/3\) |

Combining these new entries with the accepted first bright row gives

$$
\boxed{
\begin{pmatrix}
\langle t_{1,A},b_3^{\rm stat}S_{RA}\rangle&
\langle t_{1,A},b_3^{\rm stat}S_{AL}\rangle\\
\langle t_{3,A},b_3^{\rm stat}S_{RA}\rangle&
\langle t_{3,A},b_3^{\rm stat}S_{AL}\rangle
\end{pmatrix}
=s^{-7/2}
\begin{pmatrix}
-4/3&-4/3\\
2&4/3
\end{pmatrix}.
}
\tag{10}
$$

Its determinant is \((8/9)s^{-7}\), and its least singular value is

$$
\frac13\sqrt{42-10\sqrt{17}}\;s^{-7/2}>0.
\tag{11}
$$

Equation (10) is an exact full-static block. It separates the two sources in each Cartan color. A complete principal-radiation rank statement additionally requires controlling the geometric terms in the new row; the accepted first-row geometric exclusion does not automatically transfer to a target containing \(F_{13}\).

## Vanishing intermediate row

The new [second bosonic row script](late-triangle-second-bright-row.py), with its [run output](late-triangle-second-bright-row.txt), evaluates

$$
t_{2,C}=\frac14\sum_{\lambda,\nu}\gamma(u)_{\lambda\nu}
(B_{13,z}^\dagger)^2F_{31,\lambda}^\dagger B_{31,z}^\dagger
\Omega\otimes c_{C_+,\nu},
\tag{12}
$$

and its \(E_-\) counterpart with identity matrix in place of \(\gamma(u)\). Both are unit vectors: their norm square is \(2\cdot8/16=1\).

The complete normalized \(RC\) contraction is

$$
-\frac{5\sqrt2}{3}+\frac{\sqrt2}{3}
+\frac{4\sqrt2}{3}=0.
\tag{13}
$$

The \(RE\) contributions have the opposite signs and also sum to zero. Every one of the 16 spin entries per placement required by the physical contraction vanishes after summing (1); the other matrix entries were not requested. The two identical \(13\)-bosons contribute a bra factorial two, which is included in (13). The sorted bosonic monomials are each evaluated once.

The \(CL/EL\) sources cannot reach (12) at degree five: their long fermion is a spectator, and a scalar Cartan operator cannot turn the short highest tensor \(z\otimes z\), of weight two, into three highest bosons, of weight three. Thus this intermediate row supplies no additional rank.

## Vector-pair harmonic cancellation

For \(i=3,\ldots,7\), define

$$
J_i=\gamma(u)\gamma(f_i)|_{S_-},\qquad
K_i=J J_i,\qquad
V_{C,i}=\gamma(u)K_i,\qquad
V_{E,i}=-\gamma(u)K_i\gamma(u).
\tag{14}
$$

The \(K_i\) are skew two-form tensors in \(21\subset\Lambda^2S_-\), orthogonal to the \(7\)-valued tensor \(J\). A second normalized fermionic detector is

$$
t_{4,A}=\frac1{8\sqrt{10}}
\sum_{i=3}^7\sum_{a,b,\lambda,\nu}
(K_i)_{ab}(V_{A,i})_{\lambda\nu}
F_{13,a}^\dagger F_{13,b}^\dagger
F_{31,\lambda}^\dagger B_{31,z}^\dagger
\Omega\otimes c_{A,\nu}.
\tag{15}
$$

The five all-index terms are mutually orthogonal, each of norm square 128, so the normalization in (15) is exact. Equivalently its sorted-pair expression has coefficient \(1/(4\sqrt{10})\). It is orthogonal to \(t_{3,A}\).

The [new two-form row script](late-triangle-fermion-two-form-row.py) and its [run output](late-triangle-fermion-two-form-row.txt) evaluate only this new detector. In the explicit \(\gamma(u)=I\) basis, its short-source spin contraction is

$$
\sum_\nu\overline{(K_i)_{\lambda\nu}}J_{\mu\nu}
=(J K_i^\dagger)_{\mu\lambda}
=\bigl((I-iK)J_i\bigr)_{\mu\lambda}.
\tag{16}
$$

The same matrix occurs for the \(E\) source because both its source and detector spin matrices acquire a minus sign. The code computes \(\sqrt5\) times the normalized coefficient to remain in the existing exact field; its prefactor is then \(-1/(16\sqrt2)\), rather than \(-1/(16\sqrt{10})\).

The new result is

$$
\boxed{
\langle t_{4,A},b_3^{\rm stat}S_{RA}\rangle
=-\frac{2\sqrt5}{3}s^{-7/2},
}
\qquad
\left(-\frac{4\sqrt5}{3},\ 0,\ \frac{2\sqrt5}{3}\right)
\tag{17}
$$

for the three terms in (1). The long-source coefficient is zero: its \(F_{31}\) and Cartan tensor \(T_A\) are spectators, and
\(\operatorname{tr}(K_i^\dagger J)=0\) for every \(i\). This exclusion applies before evaluating the created pair.

There is a stronger harmonic detector

$$
t_{H,A}=\frac{\sqrt5\,t_{3,A}+t_{4,A}}{\sqrt6}.
\tag{18}
$$

To see its advantage, let \(Q(v)\) annihilate a neutral \(13/31\) fermion pair with the vector Clifford matrix \(\gamma(v)\). Direct contraction gives, for \(i=1,\ldots,7\),

$$
Q(f_i)t_{3,A}=z_i v_A,\qquad
Q(f_i)t_{4,A}=-\sqrt5\,z_i v_A,\qquad
Q(u)t_{3,A}=Q(u)t_{4,A}=0,
\tag{19}
$$

where \(v_A\) is the corresponding unit residual \(F_{13}B_{31,z}\)-Cartan vector. In the common \(\operatorname{Cl}(7)\) convention these identities reduce to

$$
J J_i J=-2z_iJ,\qquad
\sum_{a=3}^7 K_a J_i K_a=10z_iJ.
\tag{20}
$$

Thus \(Q(v)t_{H,A}=0\) for every transverse vector \(v\), not merely for the scalar pair using \(u\). Nevertheless (17) gives the exact cancellation

$$
\boxed{
\langle t_{H,A},b_3^{\rm stat}S_{RA}\rangle
=\langle t_{H,A},b_3^{\rm stat}S_{AL}\rangle
=\frac{4\sqrt5}{3\sqrt6}s^{-7/2}.
}
\tag{21}
$$

The block with rows \(t_{1,A},t_{H,A}\) therefore has rank one. This stronger harmonic projection does not supply a geometric bypass proving four-column rank.

More explicitly, the four evaluated row coordinates of the static difference are

$$
\begin{pmatrix}
\langle t_{1,A},b_3^{\rm stat}(S_{RA}-S_{AL})\rangle\\
\langle t_{2,A},b_3^{\rm stat}(S_{RA}-S_{AL})\rangle\\
\langle t_{3,A},b_3^{\rm stat}(S_{RA}-S_{AL})\rangle\\
\langle t_{4,A},b_3^{\rm stat}(S_{RA}-S_{AL})\rangle
\end{pmatrix}
=s^{-7/2}
\begin{pmatrix}0\\0\\2/3\\-2\sqrt5/3\end{pmatrix}.
\tag{22}
$$

Within these rows, the separating static component lies entirely along
\((t_{3,A}-\sqrt5t_{4,A})/\sqrt6\), with coefficient \(2\sqrt6/3\). That is precisely the vector-pair trace direction where the geometric correction remains relevant. Equation (10) remains a valid static invertibility statement; equation (21) prevents inferring the same rank from the all-vector-pair harmonic projection.

## Run scope

The four new invocations were

```text
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-long-spectator.py
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-second-bright-row.py
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-fermion-pair-row.py
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-fermion-two-form-row.py
```

Their output was redirected to the corresponding linked `.txt` files. All four completed with exit code zero, in 9.428, 10.561, 12.943, and 18.448 seconds respectively. The first adapter's initial attempt stopped on a NumPy/algebraic-field scalar multiplication error; the elementwise conversion was corrected before the recorded successful run. This was a new-adapter repair, not an unchanged-certificate rerun.

The long-spectator contraction queried 88 inner coefficient keys; the second bosonic row queried 572; the first fermionic row queried 2,592; the two-form row queried 4,672. No full Fock-space matrix, unrestricted coefficient tensor, or previous main certificate was evaluated. The original source and source-exhaustive cap are unchanged.
