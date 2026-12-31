# GTM154 · Chapter 9 · W.

- **Statement:** [ch09-ex01-problems.tex · W.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch09-ex01-problems.tex)
- **Status:** Solved

Inverse images preserve arbitrary unions, finite intersections, the empty set and the whole set, giving a topology and continuity of projection.

(i) Put $\widetilde\phi([x])=\phi(x)$, well defined by constancy on classes and forced by surjectivity. For each open $V$ the preimage under $\phi$ is $\pi^{-1}(\widetilde\phi^{-1}(V))$. By the quotient definition it is open exactly when $\widetilde\phi^{-1}(V)$ is open. Testing all $V$ proves equivalence.

(ii) Empty and whole sets satisfy the ball criterion. For a union use a ball in any contributing set and for a finite intersection take the smallest of the finitely many radii. Pseudoballs themselves are open by the triangle inequality using the unused radius at each point. Since $\rho([x],[y])=\sigma(x,y)$, the inverse image of a metric ball is exactly the corresponding pseudoball, and projection maps it onto that ball. Thus open inverse image is equivalent to having a metric ball inside at each quotient point, proving equality of topologies.
