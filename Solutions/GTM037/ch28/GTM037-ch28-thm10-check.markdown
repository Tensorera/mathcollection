# Theorem 28.10. — Countable saturation implies existence of a prime model

**Label:** Theorem 28.10.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L169)

**Status:** Solved

Suppose no elementarily prime model exists. By 27.10 there is a consistent atomless formula $\psi_\varnothing$ of some arity $r$. Recursively, given atomless $\psi_s$, it is not an atom, so some formula $\theta_s$ is undecided by it. Set $\psi_{s0}=\psi_s\land\theta_s$ and $\psi_{s1}=\psi_s\land\neg\theta_s$. Both are consistent, and an atom below either would be below $\psi_s$, so both are atomless.

Along any infinite binary branch the formulas are finitely consistent because the deepest of any finite selection implies all earlier ones. By compactness they extend to a complete $r$-type. Branches differing at a split yield incompatible types, so there are at least $2^{\aleph_0}$ types. A countable saturated model of the complete theory realizes them all by 28.2, yet has only countably many $r$-tuples. This contradiction proves the theorem.
