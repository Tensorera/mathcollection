# GTM176 · Problem 6-21

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

$M$ is complete and noncompact, so it is unbounded (Problem 6-14(b)). Let $p\in M$ and choose $q_i\in M$ with $l_i=d_g(p,q_i)\to\infty$. Let $\gamma_i(t)=\exp_p(tv_i)$, $0\le t\le l_i$, be unit-speed minimizing geodesics from $p$ to $q_i$. The unit sphere in $T_pM$ is compact, so after passing to a subsequence $v_i\to v$, $|v|=1$. Let $\gamma(t)=\exp_p(tv)$, $t\in[0,\infty)$, defined by completeness.

For $b\gt 0$ and $i$ so large that $l_i\gt b$: $\gamma_i|_ {[0,b]}$ is minimizing, so $d_g(p,\exp_p(bv_i))=b$. Let $i\to\infty$: $d_g(p,\gamma(b))=b$ by continuity of $\exp_p$ and $d_g$. So $\gamma|_ {[0,b]}$, of length $b$, is minimizing. So $\gamma$ is a ray starting at $p$. $\blacksquare$
