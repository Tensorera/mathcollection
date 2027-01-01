# GTM063 · 5.3 · 2. Major and minor vertices

- **Label:** 2. Major and minor vertices
- **Statement:** [Embedded assertion 2, parts (a)–(c)](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch05-s03-graphs-on-surfaces.tex#L88)
- **Status:** Solved

Suppose none of (a), (b), (c) occurs. Let $f,s,m$ count the vertices of degrees five, six and at least seven, respectively, and let $E=\sum_{d(v)\ge7}(d(v)-6)$. Euler's formula for a triangulation gives $f=12+E$, with $E\ge m$. Call vertices of degree at least six high for this argument.

By absence of (a), a five-vertex has at least two high neighbors, since otherwise three consecutive five-neighbors occur. Let $t$ count the five-vertices with exactly two high neighbors. At each such vertex the two high neighbors cannot be consecutive. The gaps between them therefore contain one and two five-vertices. Each of the two high neighbors consequently sees three consecutive five-vertices in its own cyclic order, namely the original vertex and its two adjacent five-neighbors. This uses the triangular faces. By absence of (a) both high neighbors must be major.

Every five-vertex has at least one major neighbor by absence of (b), giving at least $f+t$ incidences with majors. Each major has at least two high neighbors by absence of (c), giving at most $4m+E$ such incidences. Thus $t\le4m-12$ and $m\ge3$.

Counting all five-to-high incidences gives at least $3f-t$. A six-vertex has at most four five-neighbors by absence of (a), and the majors again contribute at most $4m+E$. Hence $3f-t\le4s+4m+E\le4(25-f)+E$. Substituting $E=f-12$ gives $6f\le88+t$. Combining with the preceding estimate and $f=12+E$ yields $72+6E\le76+4m$. Since $E\ge m$, this implies $m\le2$, contradicting $m\ge3$. At least one listed configuration must occur.
