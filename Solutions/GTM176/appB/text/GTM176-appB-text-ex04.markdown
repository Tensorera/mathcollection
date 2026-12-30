# GTM176 · Exercise B.4

- **Statement:** [ch12-s22-tensor-bundles-and-tensor-fields.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s22-tensor-bundles-and-tensor-fields.tex)
- **Status:** Solved

$T^{(k,l)}TM=\coprod_pT^{(k,l)}(T_pM)$, with fibers of dimension $N=n^{k+l}$. Let $(E_i)$ be a smooth local frame for $TM$ over an open set $U$, $(\varepsilon^j)$ the dual coframe. The tensors $E_{i_1}\otimes\dots\otimes E_{i_k}\otimes\varepsilon^{j_1}\otimes\dots\otimes\varepsilon^{j_l}$ at $p$ form a basis of $T^{(k,l)}(T_pM)$. So

```math
\Phi_U:\pi^{-1}(U)\to U\times\mathbb R^N,\qquad\Phi_U(F)=\big(p,(F^{i_1\dots i_k}_{j_1\dots j_l})\big),\quad F\in T^{(k,l)}(T_pM),
```

is a bijection, linear on each fiber.

*Transition functions.* Let $(\widetilde E_i)$ be another smooth frame over $\widetilde U$: $\widetilde E_i=A_i^jE_j$ on $U\cap\widetilde U$, with a smooth matrix function $A$, and $\widetilde\varepsilon^i=B^i_j\varepsilon^j$ with $B=(A)^{-1}$ suitably transposed, i.e. $B^i_jA^j_k=\delta^i_k$, also smooth by Cramer's rule. The components change by

```math
\widetilde F^{i_1\dots i_k}_{j_1\dots j_l}=F(\widetilde\varepsilon^{i_1},\dots,\widetilde E_{j_l})=B^{i_1}_{p_1}\cdots B^{i_k}_{p_k}A^{q_1}_{j_1}\cdots A^{q_l}_{j_l}F^{p_1\dots p_k}_{q_1\dots q_l}.
```

So $\Phi_{\widetilde U}\circ\Phi_U^{-1}(p,x)=(p,\tau(p)x)$ with a smooth map $\tau:U\cap\widetilde U\to GL(N,\mathbb R)$. Every point has a neighborhood with a smooth local frame (coordinate frames). By the vector bundle chart lemma there is a unique topology and smooth structure on $T^{(k,l)}TM$ making it a smooth vector bundle with the maps $\Phi_U$ as smooth local trivializations. In particular there is a local trivialization over every open set which admits a smooth local frame. $\blacksquare$
