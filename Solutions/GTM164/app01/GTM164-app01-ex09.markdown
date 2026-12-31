# GTM164 · Exercise A.9

- **Statement:** [back01-s11-a-10-exercises.tex](../../../ConvertedLatex%28EN%29/GTM164/chapters/back01-s11-a-10-exercises.tex)
- **Status:** Solved

Let $x\geq2$. $\sum_{n\leq x}d(n)=\sum_{d\leq x}\big[\frac xd\big]=x\log x+O(x)\gg x\log x$. By the Cauchy–Schwarz inequality $\big(\sum_{n\leq x}d(n)\big)^2\leq\sum_{n\leq x}1\cdot\sum_{n\leq x}d(n)^2\leq x\sum_{n\leq x}d(n)^2$. So $\sum_{n\leq x}d(n)^2\gg x(\log x)^2$ (for small $x$ the sum is positive, so the constant can be adjusted). $\blacksquare$
