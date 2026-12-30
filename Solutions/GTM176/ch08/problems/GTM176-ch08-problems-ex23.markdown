# GTM176 · Problem 8-23

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $n\ge2$

By the solution of Problem 5-12, for every orthonormal frame $b\in O(M)$ the orbit map $G\to O(M)$, $\varphi\mapsto\varphi\cdot b$, is an injective immersion. Now $\dim G=\dim O(M)$, so it is a local diffeomorphism and all orbits of $G$ in $O(M)$ are open. The orbits are disjoint, so each orbit is also closed, i.e. a union of components of $O(M)$.

For a frame $b=(p;b_1,\dots,b_n)$ let $k(b)=\sec(b_1,b_2)$. $k$ is a continuous function on $O(M)$, invariant under $G$, so it is constant on each orbit, hence on each component of $O(M)$ (a component is contained in one orbit). Also $k(p;b_1,b_2,\dots)=k(p;-b_1,b_2,\dots)$.

$O(M)$ has at most two components: $M$ is connected, and each fiber has two components (the orbits of $SO(n)$), interchanged by $b_1\mapsto-b_1$. In fact by parallel transport along curves, every frame can be connected to a frame at a fixed point $p_0$ and then to $(b_1^0,\dots,b_n^0)$ or $(-b_1^0,b_2^0,\dots,b_n^0)$. $k$ has the same value at these two frames. So $k$ is constant on $O(M)$, i.e. all sectional curvatures are equal. $\blacksquare$
