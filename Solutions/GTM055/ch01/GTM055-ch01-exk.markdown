# Chapter 1 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L101-L107)

**Status:** Solved

Inserting $c$ cannot decrease variation by the triangle inequality. Thus one can take the supremum over partitions containing $c$. Such partitions are precisely concatenations of independent partitions of $[a,c]$ and $[c,b]$, and their sums add. The supremum is at most the sum of the two suprema, and choosing each partition within $\varepsilon/2$ of its supremum proves the reverse inequality in the limit. A singleton contributes zero. Consequently $V(t)-V(s)=V(f;s,t)\ge0$ for $s\le t$.

For real $f$ the same argument applies to each part because $(u+v)^\pm\le u^\pm+v^\pm$. This proves monotonicity of $f_+$ and $f_-$. Applying [Problem J](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L78-L88) on $[a,t]$ gives $V(t)=f_+(t)+f_-(t)$ and $f(t)=f_+(t)-(f_-(t)-f(a))$, the stated Jordan decomposition.
