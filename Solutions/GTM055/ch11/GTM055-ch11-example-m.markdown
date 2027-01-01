# Chapter 11 · Example M.

**Label:** Example M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L565-L571)

**Status:** Solved

Let $T:E\to F$ be linear, with $F$ normed. Then $\sigma(x)=\|Tx\|$ is nonnegative, $\sigma(ax)=\|aTx\|=|a|\sigma(x)$, and $\sigma(x+y)=\|Tx+Ty\|\le\sigma(x)+\sigma(y)$. These are the pseudonorm axioms. Since the norm of $F$ is definite, $\sigma(x)=0$ exactly when $Tx=0$. Thus its zero space is $\ker T$, and it is a norm precisely when $T$ is injective.

Conversely, given a pseudonorm $\sigma$, put $Z=\{x:\sigma(x)=0\}$. The reverse triangle inequality makes $\sigma$ constant on each coset of $Z$, and $\|x+Z\|=\sigma(x)$ is the associated norm by Proposition 11.17. The quotient map $\pi:E\to E/Z$ is linear and satisfies $\sigma(x)=\|\pi x\|$, proving the universality assertion.
