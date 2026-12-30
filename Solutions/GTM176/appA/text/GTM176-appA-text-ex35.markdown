# GTM176 · Exercise A.35

- **Statement:** [ch12-s13-vector-bundles.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s13-vector-bundles.tex)
- **Status:** Solved

Let $\sigma$ be a smooth section of $E|_ M$. Each $p\in M$ has a neighborhood $U_p$ in $\widetilde M$ on which $E$ has a smooth local frame $(s_1,\dots,s_k)$. On $M\cap U_p$, $\sigma=\sum\sigma^is_i|_ M$ with smooth functions $\sigma^i$ on $M\cap U_p$. $M\cap U_p$ is an embedded submanifold of $U_p$; by Exercise A.23, after shrinking $U_p$, $\sigma^i$ extends to a smooth function $\widetilde\sigma^i$ on $U_p$. Let $\sigma_p=\sum\widetilde\sigma^is_i$, a smooth section of $E$ over $U_p$ with $\sigma_p=\sigma$ on $M\cap U_p$.

As in Exercise A.23: on the neighborhood $\bigcup U_p$ of $M$ take a subordinate partition of unity $(\psi_p)$ and $\widetilde\sigma=\sum\psi_p\sigma_p$; if $M$ is closed, take a partition of unity subordinate to the cover $\lbrace U_p\rbrace \cup\lbrace \widetilde M\setminus M\rbrace$ of $\widetilde M$ and $\widetilde\sigma=\sum_{p\in M}\psi_p\sigma_p$ on $\widetilde M$. In both cases $\widetilde\sigma|_ M=\sigma$, since the fibers are vector spaces and $\sum_p\psi_p=1$ on $M$. $\blacksquare$
