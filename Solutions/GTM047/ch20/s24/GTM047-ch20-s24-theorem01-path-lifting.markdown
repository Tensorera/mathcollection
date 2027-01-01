# Theorem 24.1 — path-lifting verification

**Label:** Theorem 24.1 — path-lifting verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch20-s24-covering-spaces.tex#L98)

**Status:** Solved

Let $p:[0,1]\to M$ and prescribe a point over $p(t_0)$. Compactness and the Lebesgue number lemma give a finite partition containing $t_0$ such that the image of each closed subinterval lies in an evenly covered open set. Starting at $t_0$, lift the next interval on the right by the inverse of the unique sheet containing the prescribed point. Use its terminal value to choose the next sheet and continue. Carry out the same construction to the left, working in reverse order. The pieces agree at their endpoints and so paste to a continuous lift.

A lift of a connected subinterval lying over an evenly covered set must remain in a single sheet. Its value at one endpoint determines that sheet and all its values there. Induction in both directions proves uniqueness. In the preceding disk argument the simplex of the domain triangulation must contain $Q_0$, rather than the target point $P_0=f(Q_0)$ appearing in the source.
