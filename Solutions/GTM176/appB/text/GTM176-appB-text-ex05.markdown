# GTM176 · Exercise B.5

- **Statement:** [ch12-s22-tensor-bundles-and-tensor-fields.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s22-tensor-bundles-and-tensor-fields.tex)
- **Status:** Solved

"Defined on $U$" is used for $U$ and, since smoothness is local, for open subsets of $U$.

**Smooth $\Rightarrow$ smooth functions.** Let $F$ be smooth on $U$, and let $(x^i)$ be coordinates on an open $V\subseteq U$. By Exercise B.4 the components $F^{i_1\dots i_k}_ {j_1\dots j_l}$ of $F$ in the coordinate frame are smooth on $V$. On $V$, $F(\omega^1,\dots,X_l)=F^{i_1\dots i_k}_ {j_1\dots j_l}\omega^1_{i_1}\cdots\omega^k_{i_k}X_1^{j_1}\cdots X_l^{j_l}$, a smooth function. So it is smooth on $U$.

**Converse.** Let $p\in U$ and let $(x^i)$ be coordinates on a neighborhood $V\subseteq U$ of $p$. Let $\psi$ be a bump function supported in $V$ and equal to $1$ on a neighborhood $V'$ of $p$. The fields $\psi\thinspace dx^i$, $\psi\thinspace \partial_j$, extended by $0$, are smooth on $U$. By assumption $F(\psi dx^{i_1},\dots,\psi\partial_{j_l})$ is smooth on $U$; on $V'$ it is the component $F^{i_1\dots i_k}_ {j_1\dots j_l}$. So the components of $F$ are smooth near $p$, and by the local trivialization of Exercise B.4 $F$ is smooth near $p$. $\blacksquare$
