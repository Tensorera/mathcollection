# Chapter III, §3, embedded proof of the corollary on Teichmüller expansions

**Label:** Chapter III, §3, embedded proof of the corollary on Teichmüller expansions

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s03-the-algebraic-closure-of-q-p.tex#L56) · [Deferred proof](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s03-the-algebraic-closure-of-q-p.tex#L64)

**Status:** Solved

Let $A$ be the valuation ring, $\pi A$ its maximal ideal and $q=p^f$ the size of its residue field. Each residue class has exactly one representative $a$ satisfying $a^q=a$. Indeed every residue is a root of $X^q-X$, whose derivative reduces to $-1$, so Hensel's lemma over the complete discrete valuation ring $A$ applies.

For $\alpha\ne0$ put $m=ev_p(\alpha)$ and $x_m=\pi^{-m}\alpha\in A^\times$. Having defined $x_i\in A$, let $a_i$ be the representative of its residue and put $x_{i+1}=(x_i-a_i)/\pi$. Induction gives

```math
\alpha=\sum_{i=m}^{N}a_i\pi^i+\pi^{N+1}x_{N+1}.
```

The remainder tends to zero, and $a_m\ne0$. If two expansions first differ at position $j$, dividing their difference by $\pi^j$ leaves a nonzero residue $a_j-a'_j$ modulo $\pi A$, which cannot be zero. This proves uniqueness.

**Source qualification.** The formula $m=ev_p(\alpha)$ is for nonzero $\alpha$. Zero has the all-zero digit expansion, with no finite first nonzero position.
