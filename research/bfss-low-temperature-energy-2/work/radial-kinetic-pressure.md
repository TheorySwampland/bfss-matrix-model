# Subplanar radial kinetic energy

The actual radial variational principle is uniform under a bounded change of the radial kinetic coefficient. Convexity in that coefficient then proves

\[
\boxed{
\frac{\langle T_{\mathrm{rad}}\rangle_{N,\beta,s}}{N^2}
\le C_{\mathcal C}N^{-4/3},
}
\tag{1}
\]

uniformly on each compact positive temperature–mass rectangle \(\mathcal C\). The same order holds with any fixed nonnegative power of the normalized energy inserted. In particular, the actual thermal squared norm of \([H_s,y]\), for \(y=\sqrt W/N\), tends to zero. This concerns the radial half-density kinetic energy; the geometric radial kinetic energy includes a separate centrifugal term.

The [entry](../ENTRY.md) was read in full in the current continuation. The only new extension of [actual radial variational principle](radial-angular-pressure.md) is the uniform kinetic-coefficient deformation below. No angular limit or mass-removal estimate is assumed.

## Kinetic coefficient deformation

On the same physical form domain set

\[
H_s(a)=aT_{\mathrm{rad}}+B_N(y)+sN^2y^2,
\qquad \frac12\le a\le2,
\qquad
p_N(a;\beta,s)=\frac1{N^2}\log\operatorname{Tr}e^{-\beta H_s(a)}.
\tag{2}
\]

The actual Hamiltonian is \(H_s(1)=H_s\). The global bound \(T_{\mathrm{rad}}\preceq H_s+Cd^{1/3}\), with \(d=N^2-1\), makes these forms equivalent after adding a constant. For example,

\[
\frac12H_s-Cd^{1/3}\preceq H_s(a)\preceq2H_s+Cd^{1/3}.
\]

Thus each deformation has compact resolvent and finite heat traces at positive mass. It need not have the physical supersymmetry algebra; it is used only as a variational parameter, and all expectations in (1) are at \(a=1\).

The angular maximization

\[
m_N(\beta,s)=\sup_{y>0}
\left\{\frac1{N^2}\log\operatorname{Tr}_{\mathrm{ang}}
e^{-\beta B_N(y)}-\beta sy^2\right\}
\]

does not depend on \(a\). In the upper heat bound, the scalar radial kernel prefactor changes from \(N/\sqrt{\pi\beta}\) to \(N/\sqrt{\pi a\beta}\). Its Dirichlet image factor changes accordingly and remains at most one. In the lower product trial, the radial ground-state energy changes from \(\pi^2/(4N^2\delta^2)\) to \(a\pi^2/(4N^2\delta^2)\). The angular heat envelope, compact maximizing-radius range and angular energy-variation estimate remain the same. Consequently the previous proof gives, uniformly also in \(a\in[1/2,2]\),

\[
\boxed{
-C_{\mathcal C}N^{-4/3}
\le p_N(a;\beta,s)-m_N(\beta,s)
\le C_{\mathcal C}\frac{\log(N+1)}{N^2}.
}
\tag{3}
\]

This argument does not differentiate the error in (3).

## Convex secant

The Gibbs variational principle makes \(a\mapsto p_N(a;\beta,s)\) convex. Differentiation of the finite heat trace along this common form family gives

\[
\partial_a p_N(a;\beta,s)
=-\frac\beta{N^2}\langle T_{\mathrm{rad}}\rangle_a.
\tag{4}
\]

The form comparison above bounds the kinetic insertion by an energy insertion plus a constant, justifying the derivative by form approximation and heat-trace domination. The left secant at the physical value therefore gives

\[
0\le\frac{\langle T_{\mathrm{rad}}\rangle}{N^2}
\le\frac2\beta\bigl[p_N(1/2;\beta,s)-p_N(1;\beta,s)\bigr]
\le C_{\mathcal C}N^{-4/3},
\tag{5}
\]

which proves (1). Equivalently, the unnormalized radial kinetic energy is at most \(C_{\mathcal C}N^{2/3}\).

## Positive normalized energy insertion

Let \(h=H_s/N^2\), and let \(q\ge0\) be fixed. The positive form trace satisfies

\[
\boxed{
\frac1{N^2}\operatorname{Tr}\left(\rho_\beta h^qT_{\mathrm{rad}}\right)
\le C_{q,\mathcal C}N^{-4/3}.
}
\tag{6}
\]

The expression is interpreted as the trace of \(T_{\mathrm{rad}}^{1/2}\rho_\beta h^qT_{\mathrm{rad}}^{1/2}\), hence is nonnegative even though the kinetic and energy operators do not commute.

Choose a fixed \(\eta>0\) small enough that \(\gamma=\beta-\eta/N^2\) stays in an expanded compact positive inverse-temperature interval. Spectral calculus gives \(h^q\le C_{q,\eta}e^{\eta h}\), so

\[
\frac1{N^2}\operatorname{Tr}(\rho_\beta h^qT_{\mathrm{rad}})
\le C_{q,\eta}\frac{Z(\gamma,s)}{Z(\beta,s)}
\frac{\langle T_{\mathrm{rad}}\rangle_{\gamma,s}}{N^2}.
\tag{7}
\]

The normalized energy is uniformly bounded on each such expanded positive-mass rectangle. This follows, for example, from the established fixed-mass energy bound or from inverse-temperature secants of the bounded pressures in the radial variational theorem. Thus

\[
\log\frac{Z(\gamma,s)}{Z(\beta,s)}
=\int_\gamma^\beta\langle H_s\rangle_{t,s}\,dt
\le\eta\sup_{t,s}\frac{\langle H_s\rangle_{t,s}}{N^2}
\le C_{\eta,\mathcal C}.
\]

Use (5) at \(\gamma\) in (7) to obtain (6). The inverse-temperature displacement is \(O(N^{-2})\), so no exponentially large fixed-temperature partition ratio enters this energy-weighted estimate.

## Actual radial velocity

In the normalized radial coordinate,

\[
T_{\mathrm{rad}}=\frac{p_y^2}{4N^2},
\qquad
i[H_s,y]=\frac{p_y}{2N^2}.
\]

These are symmetric-operator and quadratic-form identities; they require no self-adjoint half-line momentum. Consequently

\[
\boxed{
\|[H_s,y]\|_\rho^2
=\frac{\langle T_{\mathrm{rad}}\rangle}{N^2}
\le C_{\mathcal C}N^{-4/3},
\qquad
\|[H_s,y]h^{q/2}\|_\rho^2
\le C_{q,\mathcal C}N^{-4/3}.
}
\tag{8}
\]

The side of the energy insertion in (8) is part of the statement. It is not silently interchanged with the commutator.

More generally, for a real \(C^2\) radial function \(g\) with bounded first and second derivatives,

\[
[H_s,g(y)]
=-\frac{i}{2N^2}g'(y)p_y-\frac1{4N^2}g''(y),
\]

so (8) yields

\[
\|[H_s,g(y)]\|_\rho
\le C_{\mathcal C}\|g'\|_\infty N^{-2/3}
+\frac{\|g''\|_\infty}{4N^2}.
\tag{9}
\]

This is actual equal-time thermal control of the radial velocity and smooth radial observables, beyond a statement about filtered energy bands. It does not bound the angular kinetic energy, nor does it remove an unbounded radius factor from a signed current correlation. All constants above are controlled on positive-mass compact rectangles; their growth as \(s\downarrow0\) has not been bounded by a mass-integrable function.
