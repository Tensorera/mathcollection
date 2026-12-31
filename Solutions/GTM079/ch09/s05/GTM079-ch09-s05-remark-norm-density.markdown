# Remarks after Theorem 9.16 (2)

**Label:** Remarks after Theorem 9.16 (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L140)

Let $P$ be the pressure functional on the Banach space $C(X,\mathbb R)$. For the finite-alphabet full shift it is finite and continuous, and upper semicontinuity of entropy gives $t_f=M_f$ by Theorem 9.15. Fix an invariant probability $\mu$. By Theorem 9.12, for any $a>0$ there is $f$ with $0\leq P(f)-\mu(f)-h_\mu(T)<a$. For every $g$, the variational principle implies

$$P(g)\geq h_\mu(T)+\mu(g)\geq P(f)+\mu(g-f)-a.$$

Thus $\mu$ is an $a$-subgradient of $P$ at $f$. Apply the Brøndsted–Rockafellar approximation theorem for proper lower semicontinuous convex functions on Banach spaces. It gives a point $f'$ and an exact subgradient $\nu\in\partial P(f')$ with $\|\nu-\mu\|\leq\sqrt a$ (using the distance parameter $\sqrt a$). This subgradient is an equilibrium state by Theorem 9.15. Letting $a\downarrow0$ proves norm density, which implies weak-star density because norm convergence implies convergence on each continuous test function.
