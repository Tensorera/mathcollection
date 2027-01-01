# Chapter 17 · Proposition 17.27.

**Label:** Proposition 17.27.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1234-L1236)

**Status:** Solved

If $w\notin f(\sigma(x))$, the function $h(z)=1/(w-f(z))$ is analytic on an open neighborhood of $\sigma(x)$. The unital homomorphism property gives $(w1-f(x))h(x)=h(x)(w1-f(x))=1$. Hence $w\notin\sigma(f(x))$.

Conversely take $\lambda\in\sigma(x)$. The function $g(z)=(f(z)-f(\lambda))/(z-\lambda)$ extends analytically through $\lambda$ by assigning $f'(\lambda)$. Thus

$$f(x)-f(\lambda)1=(x-\lambda1)g(x)=g(x)(x-\lambda1).$$

For commuting elements $a,b$, invertibility of $ab$ implies invertibility of $a$, since $a$ commutes with $(ab)^{-1}$ and $b(ab)^{-1}$ is its two-sided inverse. Applying this observation here, invertibility of the left side would contradict $\lambda\in\sigma(x)$. Therefore $f(\lambda)\in\sigma(f(x))$, proving equality of the spectra.
