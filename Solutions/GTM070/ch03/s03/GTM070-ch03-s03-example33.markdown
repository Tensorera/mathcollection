# Example 3.3.

**Label:** Example 3.3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s03-homology-of-finite-graphs.tex#L287-L316) · [Figure 3 and vertex conventions](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s03-homology-of-finite-graphs.tex#L243-L275)

Parametrize the circle by $e^{i\theta}$ for $0\le\theta\le2\pi$. The first closed edge maps from $+1$ to $-1$ along the upper semicircle, so its continuous lifted angle goes from $0$ to $\pi$. The next two edges remain at angle $\pi$. The fourth edge maps from $-1$ to $+1$ along the lower semicircle, so continue the lifted angle from $\pi$ to $2\pi$. Keep it equal to $2\pi$ on the last two edges. This defines a continuous function $G$ with $g(e^{i\theta})=e^{iG(\theta)}$ and $G(2\pi)-G(0)=2\pi$.

The formula $H(t,e^{i\theta})=\exp(i((1-t)G(\theta)+t\theta))$ agrees at the two representatives of the starting point, hence descends continuously to a homotopy from $g$ to the identity. With the target orientations in Figure 3, the two noncollapsed edges contribute $-e'_0$ and $-e'_1$. Thus the source cycle represents the same class as $-y$, in agreement with the calculation.

**Source defect.** In condition (c) the target of the homeomorphism from the closed edge must be the closed semicircle $\overline e'_1$. The open edge alone cannot contain the specified endpoints.
