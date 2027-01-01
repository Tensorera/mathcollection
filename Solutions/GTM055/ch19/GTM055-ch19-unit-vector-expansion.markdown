# Chapter 19 · Unit vector expansion

**Label:** As has already been noted several times, the sequence of unit vectors $\{e_{n}\}_{n=0}^{\infty}$ plays a quite special role in the spaces $(\ell_{p})$

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L326-L332)

**Status:** Solved

The vector $e_r$ in the converted formula (1) should be $e_n$, with the same index as its scalar coefficient. For $x=(\xi_n)\in\ell_p$, $1\le p<\infty$, let $s_N=\sum_{n=0}^N\xi_ne_n$. Its coordinates agree with $x$ through index $N$ and vanish thereafter. Hence $\|x-s_N\|_p^p=\sum_{n>N}|\xi_n|^p\to0$. This proves the expansion. Each coordinate evaluation $u\mapsto u_j$ is continuous since $|u_j|\le\|u\|_p$. Applying it to any convergent expansion in these unit vectors recovers its $j$th coefficient as $\xi_j$, proving uniqueness. With a fixed $e_r$ all partial sums would lie on one line and could not represent arbitrary vectors.
