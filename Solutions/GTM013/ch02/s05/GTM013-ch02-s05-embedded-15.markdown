# 5.15. Corollary — Embedded exercise

[Assignment](../../../../ConvertedLatex%28EN%29/GTM013/chapters/ch02-s08-essential-and-superfluous-submodules.tex#L68) · [Statement](../../../../ConvertedLatex%28EN%29/GTM013/chapters/ch02-s08-essential-and-superfluous-submodules.tex#L84)

**Status:** Solved

Let $K=\ker g$. Since $g$ is onto, for any $h:L\to M$ the composite $gh$ is onto exactly when $\operatorname{im}h+K=M$. Indeed, if $gh$ is onto, for each $m$ choose $l$ with $gh(l)=g(m)$, giving $m-h(l)\in K$. Conversely the sum equality implies $g(M)=g(\operatorname{im}h)$.

If $g$ is superfluous, $K\ll M$, and the equality forces $\operatorname{im}h=M$. Hence $h$ is epic. This also gives the implication for monomorphisms alone. Conversely assume the implication only for monomorphisms. Whenever $U+K=M$, the inclusion $i:U\hookrightarrow M$ has $gi$ epic by the preceding equivalence. Thus $i$ is epic, so $U=M$. This proves $K\ll M$ and therefore superfluity of $g$.
