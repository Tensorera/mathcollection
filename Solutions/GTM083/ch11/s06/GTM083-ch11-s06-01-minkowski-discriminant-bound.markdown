# 11.1

**Label:** 11.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch11-s06-ex01-exercises.tex#L5)

## Solution

Let $D$ be the absolute discriminant and $n=r_1+2r_2$. Every nonzero integral ideal has norm at least one. The Minkowski bound therefore implies

$$1\le\frac{n!}{n^n}\left(\frac4\pi\right)^{r_2}\sqrt D.$$

Rearranging gives $D^{1/n}\ge(n^n/n!)^{2/n}(\pi/4)^{2r_2/n}$. Stirling's formula yields

$$\left(\frac{n^n}{n!}\right)^{2/n}=e^2(2\pi n)^{-1/n}(1+o(1))=e^2(1+o(1)).$$

Finally $e^2=(e^2)^{r_1/n}(e^2)^{2r_2/n}$. Substitution gives precisely $D^{1/n}\ge(e^2)^{r_1/n}(e^2\pi/4)^{2r_2/n}(1+o(1))$.
