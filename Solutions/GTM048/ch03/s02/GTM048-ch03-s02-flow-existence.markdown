# Proposition 3.2.3, omitted existence argument

**Label:** Proposition 3.2.3, omitted existence argument

[Hypotheses](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch03-s02-particle-flows.tex#L30) · [Omitted proof](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch03-s02-particle-flows.tex#L48)

**Status:** Solved

Let $\mu_s$ be the maximal local flow of $P$. On the open set $D=\{(s,y):\mu_s(\phi(y))\text{ exists}\}\subset\mathbb R\times N$, define $H(s,y)=\mu_s(\phi(y))$. The exact-once intersection assumption gives surjectivity and injectivity. Indeed two representations of one point would give two crossings of the initial hypersurface on its maximal integral curve, and periodicity is excluded by the same assumption.

At $(0,y)$ the derivative maps $(a,v)$ to $aP_{\phi(y)}+d\phi_yv$. This is an isomorphism because a nonzero causal vector cannot lie in a spacelike tangent space of dimension three. At $(s,y)$ apply the invertible differential of $\mu_s$ to the same splitting, using preservation of $P$ by its flow. Thus $H$ is a bijective local diffeomorphism and has a smooth inverse.

Define

$\eta(H(s,y))=\eta_0(y)\exp(-\int_0^s(\operatorname{div}P)(H(v,y))\,dv)$.

Each flow domain on a fixed initial point is an interval containing zero. Smooth parameter dependence of the integral follows locally by compactness of the segment between zero and $s$ and openness of $D$. Hence $\eta$ is smooth and nonnegative. At $s=0$ it has the required data. Differentiation gives $P\eta=-\eta\operatorname{div}P$, equivalently $\operatorname{div}(\eta P)=0$. This proves existence alongside the uniqueness in the text.
