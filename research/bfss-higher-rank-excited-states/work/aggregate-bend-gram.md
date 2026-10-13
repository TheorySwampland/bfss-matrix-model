# Aggregate bend Gram

Date: 2026-10-14. Status: exact finite-fiber tensor calculation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. This note uses the actual decorated splitting maps and canonical fermion order of [the decorated crossing kernel](decorated-crossing-kernel.md). It concerns a sum of squared derivative outputs in different bend directions, not an integrated passage amplitude or a radiation map.

## Result

Put $s=a+b$, $\lambda=s^3/(2a^3b^3)$, and let $\eta_1,\ldots,\eta_8$ be an orthonormal basis of the real transverse bend space. Let $L_{D,\eta}$ and $L_{P,\eta}$ be the actual first bend derivatives from both decorated triangle orientations into the double-short-pair and long-pair occupations. All formulas act as identity on the complete Cartan Clifford module. Before tensoring that module, the exact aggregate spectra are

| Aggregate operator | Eigenvalue | Multiplicity |
| --- | --- | --- |
| $\sum_{\mu=1}^8L_{D,\eta_\mu}^*L_{D,\eta_\mu}$ | $7\lambda$ | $2048$ |
|  | $8\lambda$ | $4096$ |
|  | $9\lambda$ | $2048$ |
| $\sum_{\mu=1}^8(L_{D,\eta_\mu}^*L_{D,\eta_\mu}+L_{P,\eta_\mu}^*L_{P,\eta_\mu})$ | $7\lambda$ | $2048$ |
|  | $8\lambda$ | $4096$ |
|  | $11\lambda$ | $2048$ |

In particular,

$$
\boxed{\sum_{\mu=1}^8\|L_{D,\eta_\mu}\psi\|^2\ge7\lambda\|\psi\|^2}
\tag{1}
$$

for every decorated triangle vector, including arbitrary fast–Cartan entanglement. The constant is sharp. Two orthogonal bend directions already give a sharp lower bound $\lambda\|\psi\|^2$.

## Cross Gram

Write $K_{\pm,\eta}:U_\pm\to W_\pm$ for the even splitting map, where $\dim U_\pm=16$ and $\dim W_\pm=256$. The explicit vertex is real and linear in the real bend $\eta$. Its Ward identity has collective generators independent of $\eta$:

$$
Q_AK_{\pm,\eta}=K_{\pm,\eta}q_A,
\qquad K_{\pm,\eta}^*K_{\pm,\eta}=\lambda|\eta|^2I.
$$

Consequently $K_{\pm,\eta}^*K_{\pm,\nu}$ commutes with every irreducible source Clifford generator and is scalar. It is real in the real gamma basis. Transposition exchanges $\eta,\nu$ and leaves a real scalar unchanged. Polarizing the diagonal Gram identity therefore gives

$$
\boxed{K_{\pm,\eta}^*K_{\pm,\nu}=\lambda(\eta\cdot\nu)I.}
\tag{2}
$$

Thus $\lambda^{-1/2}K_{\pm,\eta_i}$ have mutually orthogonal ranges for orthonormal bends. This conclusion includes both spinor chiralities.

## Tensor reduction

Let $S=U_+\widehat\otimes U_-$, of dimension 256, and

$$
T_+=W_+\widehat\otimes U_-,\qquad
T_-=U_+\widehat\otimes W_-,\qquad T=T_+\oplus T_-.
$$

For an orthonormal family $\eta_1,\ldots,\eta_m$, define isometries

$$
V_{+,i}=\lambda^{-1/2}(K_{+,\eta_i}\widehat\otimes I):S\to T_+,
\qquad
V_{-,i}=\lambda^{-1/2}(I\widehat\otimes K_{-,\eta_i}):S\to T_-.
\tag{3}
$$

Within each orientation these ranges are mutually orthogonal by (2). The two physical derivative maps are

$$
\begin{aligned}
L_{D,\eta}(A,B)&=(I\widehat\otimes K_{-,\eta})A+(K_{+,\eta}\widehat\otimes I)B,\\
L_{P,\eta}(A,B)&=(K_{+,\eta}^*\widehat\otimes I)A+(I\widehat\otimes K_{-,\eta}^*)B.
\end{aligned}
\tag{4}
$$

Consider any nonnegative weighted collection of real bends and its covariance

$$
M=\sum_jw_j\eta_j\eta_j^t\ge0,
\qquad \tau=\operatorname{Tr}M.
$$

Diagonalizing $M$ reduces the weighted Gram sum to an orthonormal family with positive weights $d_1,\ldots,d_m$, the nonzero eigenvalues of $M$. The diagonal blocks of the double-pair Gram are $\lambda\tau I$. Its off-diagonal block is

$$
R_M=\sum_{i=1}^md_i(K_{+,\eta_i}\widehat\otimes K_{-,\eta_i}^*)
=\lambda\sum_{i=1}^md_iV_{+,i}V_{-,i}^*.
\tag{5}
$$

On $V_{+,i}S\oplus V_{-,i}S$, the double-pair aggregate therefore reduces exactly to

$$
\lambda\begin{pmatrix}\tau&d_i\\d_i&\tau\end{pmatrix}\otimes I_S.
\tag{6}
$$

The long-pair aggregate adds

$$
\lambda d_i\begin{pmatrix}1&1\\1&1\end{pmatrix}\otimes I_S.
\tag{7}
$$

On the orthogonal complement of all these active ranges, whose dimension is $8192-512m$, the double-pair aggregate is $\lambda\tau I$ and the long-pair aggregate is zero. These two-by-two reductions give the complete spectrum without constructing a large decorated matrix.

The double-pair eigenvalues are $\lambda(\tau-d_i)$ and $\lambda(\tau+d_i)$, each with multiplicity 256 for each $i$. After adding the long pair they become $\lambda(\tau-d_i)$ and $\lambda(\tau+3d_i)$, with the same multiplicities. The remaining eigenvalue is $\lambda\tau$ in either case. Coincident values combine their multiplicities.

## Sharp lower bound

For any nonzero covariance $M$, the exact lowest eigenvalue in either aggregate is

$$
\boxed{\lambda\bigl(\operatorname{Tr}M-\|M\|\bigr).}
\tag{8}
$$

It is positive exactly when $\operatorname{rank}M\ge2$. In particular the common derivative kernel for any two nonparallel real bend directions is zero on the full decorated triangle space. For two unit bends with inner product $\rho$, the sharp lower bound is $\lambda(1-|\rho|)$.

For $m$ orthonormal directions with unit weight, the double-pair eigenvalues are $(m-1)\lambda$, $m\lambda$, and $(m+1)\lambda$, with multiplicities $256m$, $8192-512m$, and $256m$. Adding the long pair replaces the last eigenvalue by $(m+3)\lambda$. Taking $m=8$ proves the table and (1).

For a vector in the kernel of one fixed unit-direction derivative, choose an orthonormal basis containing that direction. Such a vector has the form $(V_{+,1}C,-V_{-,1}C)$. It is in the lowest eigenspace, and every long-pair output in that basis vanishes. Thus its all-bend double-pair norm is exactly $7\lambda$ times its source norm, agreeing with the stronger full-space lower bound.

The weighted sum models separate squared observations. Coherent integration of amplitudes, a moving transverse wavepacket, and a physical radiation measurement need their own derivation; the positivity in (8) does not replace that step.
