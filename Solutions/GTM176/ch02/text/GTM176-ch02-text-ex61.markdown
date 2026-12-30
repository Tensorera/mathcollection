# GTM176 · Exercise 2.61

- **Statement:** [ch02-s19-pseudo-riemannian-metrics.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s19-pseudo-riemannian-metrics.tex)
- **Status:** Solved

(a) $\Leftrightarrow$ (c): By Lemma 2.56, $S$ is nondegenerate if and only if no nonzero $v\in S$ satisfies $q(v,w)=0$ for all $w\in S$, i.e. $S\cap S^\perp=\lbrace 0\rbrace$.

(b) $\Leftrightarrow$ (c): Apply the same to $S^\perp$: it is nondegenerate if and only if $S^\perp\cap(S^\perp)^\perp=\lbrace 0\rbrace$, and $(S^\perp)^\perp=S$ by Lemma 2.59(b).

(c) $\Leftrightarrow$ (d): By Lemma 2.59(a), $\dim S+\dim S^\perp=\dim V$. So $\dim(S+S^\perp)=\dim V-\dim(S\cap S^\perp)$, and $S+S^\perp=V$ if and only if $S\cap S^\perp=\lbrace 0\rbrace$; in that case the sum is direct. $\blacksquare$
