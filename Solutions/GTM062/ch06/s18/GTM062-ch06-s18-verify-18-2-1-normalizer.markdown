# 18.2.1. Theorem (B. I. Plotkin). The normalizer argument.

**Label:** 18.2.1. Theorem (B. I. Plotkin). The normalizer argument.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s18-ss02-the-normalizer-condition.tex#L12)

**Status:** Solved

Let $H$ be a maximal locally nilpotent subgroup and put $N=N_G(H)$. If $g\in N_G(N)$, then conjugating $H\trianglelefteq N$ gives $H^g\trianglelefteq N^g=N$. Both $H$ and $H^g$ are locally nilpotent, so their product in $N$ is locally nilpotent by Theorem 18.1.2(ii). Maximality of $H$ yields $HH^g=H$, whence $H^g\le H$.

For infinite groups this inclusion alone need not be equality. Apply the same argument to $g^{-1}\in N_G(N)$ to obtain $H^{g^{-1}}\le H$. Conjugating this last inclusion by $g$ gives $H\le H^g$. Thus $H^g=H$ and $g\in N$.

We have proved $N_G(N)=N$. Under the normalizer condition no proper subgroup is self-normalizing, so $N=G$ and $H$ is normal. The maximal-subgroup covering argument then proves local nilpotence of $G$.
