# GTM063 · 6.4 · §4 — ultrafilter semigroup verification

- **Label:** §4 — ultrafilter semigroup verification
- **Statement:** [§4, addition and verification](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch06-s04-subsequences.tex#L74)
- **Status:** Solved

Write $T_U(A)=\{n:A-n\in U\}$. Translation on subsets of the positive integers preserves intersections, complements relative to $\mathbb N$, and the whole set. The ultrafilter axioms therefore imply $T_U(A\cap B)=T_U(A)\cap T_U(B)$, $T_U(A^c)=T_U(A)^c$ and $T_U(\mathbb N)=\mathbb N$. Pulling back membership in $V$ through this Boolean homomorphism gives an ultrafilter, namely $U+V$.

The identity $(A-n)-m=A-(n+m)$ implies $T_U(A-n)=T_U(A)-n$, hence $T_{U+V}(A)=T_V(T_U(A))$. It follows directly that $(U+V)+W=U+(V+W)$. For fixed $P$, the inverse image of the basic clopen set $\widehat A=\{U:A\in U\}$ under $U\mapsto P+U$ is $\widehat{T_P(A)}$, proving the continuity asserted in the text.

For the idempotent argument, choose a minimal nonempty compact subsemigroup $K$ of the compact Hausdorff space $\beta\mathbb N$. It exists by the nested-intersection property and Zorn's lemma. For $p\in K$, $p+K$ is compact by the stated continuity and is a subsemigroup since $(p+x)+(p+y)=p+(x+p+y)$. Thus $p+K=K$. The set $L=\{x\in K:p+x=p\}$ is consequently nonempty and closed, and associativity makes it a subsemigroup. Minimality gives $L=K$, hence $p+p=p$. Principal ultrafilters on positive integers add as their integers do, so none is idempotent.
