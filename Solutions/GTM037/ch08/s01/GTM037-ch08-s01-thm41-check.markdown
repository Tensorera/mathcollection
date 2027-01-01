# Theorem 8.41. (model-set verification)

**Label:** Theorem 8.41. (model-set verification)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L805) · [Construction](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L799)

**Status:** Solved

Let $P=\{s_0,\ldots,s_m\}$. For a valuation $h$ define $C_h=\bigwedge_{j\le m}\chi_{hj}$ with $\chi_{hj}$ the positive literal for $s_j$ if $h(s_j)=1$ and its negation otherwise. For any valuation $v$, the literal $\chi_{hj}$ is true under $v$ exactly when $v(s_j)=h(s_j)$. By Proposition 8.35, $C_h$ is true under $v$ exactly when these equalities hold for every $j$, equivalently $v=h$.

For nonempty $\Gamma\subseteq{}^P2$ the finite disjunction $\varphi_\Gamma=\bigvee_{h\in\Gamma}C_h$ is true under $v$ exactly when $v=h$ for some $h\in\Gamma$, which says $v\in\Gamma$. For the empty set use $s_0\wedge\neg s_0$, writing the atom by its symbol. It has no model. Hence every subset of the valuation space is exactly the truth set of a sentence. A Boolean-valued function is determined by its truth set, so all $2^{2^{|P|}}$ truth functions occur.
