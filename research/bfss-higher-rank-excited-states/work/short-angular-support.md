# Short-sector angular support

Date: 2026-10-14. Batch: 030. Status: an explicit stabilizer coefficient and its signed ordinary angular extension, pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. This concerns the selected long-fermion/bosonic-spectator compression calculated in [the coherent passage](short-sector-coherent-passage.md) and used in [the crossing packet](short-sector-crossing-packet.md). It supplies no normalized fixed-type PDE estimate.

## Result

The computed nonzero coefficient misses the integral positive-threshold label $(5,5,5,0)$, but reaches the half-integral positive-threshold label

$$
\boxed{\lambda_*=(9/2,9/2,9/2,1/2)}
$$

through the physical phase-point stabilizer type

$$
\boxed{\nu_*=(9/2,3/2,3/2),\qquad H=\operatorname{Spin}(7).}
$$

Both color-conjugation signs admit a nonzero normalized body coefficient. The value on the explicit isometric stabilizer embeddings constructed below is $-(3i/4)\sqrt{7/2}$, before the common cubic-phase factor. This is not the unprojected scalar matrix element $-3i\sqrt2/4$ with its original source and target normalization.

## Selected map

Write $S=S_-\downarrow H=\mathbf8$, $V\downarrow H=\mathbf1\oplus\mathbf7$, and $U=\mathbf1\oplus\mathbf7\oplus\mathbf8$. The protected positive short factor is $\operatorname{Sym}^4_0(S)$ of highest weight $(2,2,2)$. Include the opposite collective Cartan module $U_C$, opposite relative Cartan module $U_R$, and negative long boson $V_B$.

The selected Cartan-linear contraction is

$$
(DT)_{ikl}=\sum_j E_jT_{ijkl},\qquad
D:\operatorname{Sym}^4_0(S)\otimes U_C
\longrightarrow\operatorname{Sym}^3_0(S)\otimes U_C.
\tag{1}
$$

Its Clifford action interchanges the vector and spinor summands of $U_C$. The [selected-kernel calculation](short-sector-higher-coupling.md#selected-kernel) gives $DD^*=(7/2)I$ on the monogenic rank-three image. The coherent-passage identities on null fourth powers give the complete selected contact compression

$$
\mathcal R_{\mathrm{sel}}=-\frac{3i}{4}D\otimes I_{U_R}\otimes I_{V_B}.
\tag{2}
$$

Indeed the direct canonical term is $-iD$ and the transported cubic term is $iD/4$. The null fourth powers span $\operatorname{Sym}^4_0(S)$, while the opposite Cartan and bosonic spectator arguments are linear. Thus their polarization proves (2). This does not determine the other long-pair output compressions.

## Weight bound

The selected target has three fixed spinor factors: its long fast fermion and the two protected Cartan factors. Their total first weight is at most $3/2$. Each of $U_C,U_R$ has vector bound $1$ and spinor bound $1/2$; $V_B$ has bound $1$.

For an integral target exactly one of $U_C,U_R$ is spinorial. For a half-integral target either neither or both are spinorial. Hence

$$
\boxed{\nu_1\le4\quad\text{on the integral lattice},\qquad
\nu_1\le9/2\quad\text{on the half-integral lattice}.}
\tag{3}
$$

The physical branching inequality is $\lambda_3\le\nu_1$, as in [the angular crossing seed](angular-crossing-seed.md#third-row-range). Consequently the integral third row five of the complete protected triangle lies in the kernel of this selected compression. The first bound concerns the computed output, and does not remove that row from the unobserved source space or from other possible outputs.

## Highest coefficient

Choose compatible positive roots, a Hermitian-unit highest spinor $v\in S$ of weight $(1/2,1/2,1/2)$, and a Hermitian-unit highest vector $z\in\mathbf7$ of weight $(1,0,0)$. Both are null for their invariant complex-bilinear forms. Clifford multiplication $E(v)$ sends a collective vector to its spinor summand. Since the latter has no weight $(3/2,1/2,1/2)$,

$$
E(v)z=0.
\tag{4}
$$

The unit tensor

$$
M=v^{\otimes3}\otimes z_C\otimes z_R\otimes z_B
\tag{5}
$$

is therefore monogenic and is an $H$ highest vector of weight $\nu_*$. Its three spinors comprise the long fermion and the two protected Cartan factors. The Clifford relation gives an explicit normalized source in the original pure-null family:

$$
\sigma=\frac{E(\bar v)z_C}{\sqrt2},\qquad
E(v)\sigma=\sqrt2z_C,\qquad
\chi=z_R,\qquad
w=\frac{z_B+\bar z_B}{\sqrt2}.
\tag{6}
$$

Here $w$ is real and unit, as required by the packet preparation. To check its exact Cartan convention, write $v=(s_1+is_2)/\sqrt2$. Then $iE_1E_2\sigma=\sigma$, and $\sigma_0=(\sigma+\bar\sigma)/\sqrt2$ is a real unit vector satisfying $\sigma=(I+iE_1E_2)\sigma_0/\sqrt2$. Thus (6) is a permitted specialization of that preparation. Its normalized target has overlap $1/\sqrt2$ with (5), so its computed output has a nonzero $\nu_*$ component. In particular $\langle M,\mathcal R_{\mathrm{sel}}\Psi\rangle=-3i/4$.

For an explicit intertwiner, let $j_{\mathrm{out}}:W_{\nu_*}\to\mathcal F_P$ be the isometric $H$ embedding obtained by lowering the unit highest vector (5). Set

$$
j_{\mathrm{in}}=\sqrt{\frac27}\,D^*j_{\mathrm{out}}.
\tag{7}
$$

Then $j_{\mathrm{in}}$ is isometric, has protected triangle image, and

$$
\boxed{\mathcal R_{\mathrm{sel}}j_{\mathrm{in}}
=-\frac{3i}{4}\sqrt{\frac72}\,j_{\mathrm{out}}.}
\tag{8}
$$

This source may be a linear combination of the original pure-null preparations. The entire finite-dimensional source lies in their span, and (2) specifies its coefficient. The integral bound in (3) is also sharp: replace $z_C$ in (5) by a highest vector in its spinor summand. The resulting monogenic highest tensor has weight $(4,2,2)$ and can induce $(4,4,4,0)$.

## Cross block

Closing the selected spaces under the discrete symmetries below adds the reversed root orientation. Its target is $B_{13}^\dagger F_{31}^\dagger\Omega$, whereas the original protected input has $F_{12}^\dagger F_{23}^\dagger B_{31}^\dagger\Omega$. The cross contact coefficient between these two decorations is zero; this requires a support argument beyond covariance.

This transition needs five external fast fields: two short-fermion annihilators, the long-boson annihilator, and the two reversed-target creators. It also needs an odd number of Cartan Clifford fields. The Cartan-linear direct second-order terms have at most three fast fields and cannot supply this support. In the virtual second-order term only the product of a three-root Yukawa vertex $Y_3$ with a Cartan-root vertex $Y_{\mathrm{CR}}$ can have five fast fields and a Cartan field. Every field must be external, since any internal contraction lowers the available count. Root support then forces the fast fermion of $Y_{\mathrm{CR}}$ to be the final $F_{31}$: its boson can either annihilate the spectator $B_{31}$ or create the final $B_{13}$. In both allocations the two short fermions remain on $Y_3$. Both are in $S_-$, so the transverse Yukawa gamma pairing vanishes, in either operator ordering.

The transported cubic jet has the same zero. Its raw third derivative is Cartan-free and even in fast-fermion parity, while the required transition changes that parity. The surviving possible internal term is $L G_T'(0)$ on the protected source, with $L$ the first merging derivative. An internal flip on a short root produces the original $F_{13}B_{31}$ decoration. A flip of the opposite long spectator leaves the protected short tensor unchanged, and its subsequent merging is zero by the all-bend protected identity; the spectator direction is in fact fixed on this symmetric ray. The other internal-transport terms multiply the already vanished lower protected moments, as in the coherent-passage calculation. Thus the two orientation copies of (2) have zero cross blocks. Their symmetry closure preserves the singular value in (8), rather than introducing an uncomputed equivariant mixing.

## Physical extension

At the symmetric contact $c=(-e,0,e)$ and $p=(-\nu u/3,2\nu u/3,-\nu u/3)$, the connected phase-point stabilizer is $H$. Equal spacing adds a component: let $r$ fix $u$ and negate its eight-dimensional orthogonal complement, and let $w_{13}$ interchange colors $1,3$. Then $\tau=w_{13}r$ fixes the phase point and the whole symmetric ray. The Spin lift of $r$ is the volume element of that eight-plane; it centralizes $H$ and squares to $1$. The physical body coefficient must therefore intertwine the enlarged stabilizer $L=H\times\langle\tau\rangle$.

Restricting $V_{\lambda_*}$ through the Spin(8) subgroup fixing $u$ gives precisely two copies of $W_{\nu_*}$, through

$$
\mu_\pm=(9/2,9/2,3/2,\pm1/2).
\tag{9}
$$

The two copies have opposite $r$ eigenvalues. In the physical fiber, closing the source and output $H$ types under $\tau$ supplies both matching extensions; the two root orientations are retained. Thus the disconnected stabilizer does not exclude (8). This construction does not use the unequal-spacing Gaussian normalization constant from the earlier angular note.

To retain color conjugation, let $C$ be the physical color involution and let $g$ be a Spin lift of the $\pi$ rotation in the $(e,u)$ plane. The operator $J=Cg$ fixes this phase point and ray. On the half-integral fibers,

$$
\tau^2=1,\qquad J^2=-1,\qquad \tau J=-J\tau.
\tag{10}
$$

Both operators commute with $H$. The angular multiplicity space in (9) has the same relations for $r,g$. After choosing compatible bases these two-dimensional factors have matrices

$$
\tau=r=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
J=g=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\tag{11}
$$

On the $\tau$-matched body intertwiners $T=\operatorname{diag}(a,b)$, physical conjugation acts by

$$
C(T)=JTg^{-1}=\operatorname{diag}(b,a).
\tag{12}
$$

The normalized choices proportional to $\operatorname{diag}(1,1)$ and $\operatorname{diag}(1,-1)$ therefore give the two physical signs. The selected compression, closed under $\tau,J$, is equivariant and acts identically on this two-dimensional factor. Hence the nonzero singular coefficient (8) survives in both signs. One must close the full isotypic span under both operators; an arbitrary pair of raw orientation vectors need not already be $J$-stable. No color sign is assigned to the original unsymmetrized packet itself.

Concretely, choose the isometric angular and fiber embeddings for each matching $r,\tau$ sign. Their compositions, divided by $\sqrt{\dim W_{\nu_*}}$, are Hilbert–Schmidt unit elements of $\operatorname{Hom}_L(V_{\lambda_*},\mathcal F)$. The normalized sum and difference related by (12) give the signed intertwiners, and (8) holds between their input and output versions.

## Scope

The label $\lambda_*$ satisfies the established sufficient positive-threshold condition $\lambda_3>4$; it is one of the two minimal representative labels recorded in [the local radiation analysis](local-bfss-radiation-observability.md#lowest-channel-data). Thus there is no angular or color-sign obstruction to this particular nonzero body coefficient in a positive-threshold ordinary sector. The scalar crossing-packet theorem remains unprojected. A normalized fixed-$\lambda_*$ propagation theorem, with its angular differential operator, singular endpoint, reconstructed packet error and global observation, remains to be proved. Dividing the unprojected error by a polynomially small angular projection norm would not supply that theorem.

## Batch 031 continuation

The [half-integral harmonic calculation](half-integral-angular-harmonic.md) now determines the selected source and output's exact compensated normal degrees, with canonical physical signs for an even aspect envelope. It explicitly distinguishes the axis subgroup from the momentum subgroup used above. The [directly normalized packet](half-integral-crossing-packet.md) supplies the actual local fixed-type passage in both signs, including momentum-dependent dressing and physical endpoints.
