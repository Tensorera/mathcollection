# Chapter 15 · Lemma 15.1.

**Label:** Lemma 15.1.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L289-L313)

**Status:** Solved

For $\sigma_f(x)=|f(x)|$, nonnegativity is immediate, $\sigma_f(\lambda x)=|\lambda|\sigma_f(x)$ by linearity, and $\sigma_f(x+y)\leq\sigma_f(x)+\sigma_f(y)$ by the scalar triangle inequality. Thus $\sigma_f$ is a pseudonorm, possibly vanishing on a nontrivial kernel.

If $f$ is continuous, so is its modulus. Conversely continuity of $\sigma_f$ at zero gives continuity of $f$ there, since $|f(x)-f(0)|=\sigma_f(x)$. Linearity and translations give continuity everywhere. The pseudometric balls centered at $x_0$ are exactly $\{x:|f(x)-f(x_0)|<r\}$. Thus a linear topology makes $f$ continuous exactly when it contains the pseudometric topology of $\sigma_f$. Taking the coarsest topology satisfying these requirements for all $f\in E^*$ gives precisely the topology induced by the entire family of pseudonorms.
