# Theorem 7.36, unitary spectral integral verification

**Label:** Theorem 7.36, unitary spectral integral verification

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s05-the-spectral-theorem-for-normal-operators.tex#L385) · [Theorem 7.36](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s05-the-spectral-theorem-for-normal-operators.tex#L377)

Let $G$ be the projection-valued spectral measure of the unitary $U$. It is supported on the unit circle. The open parameter interval $0<t<2\pi$ in the proof misses $1$, so use the Borel argument $\theta:\mathbb T\to[0,2\pi)$ with $\theta(1)=0$, consistent with the following displayed formula in the text.

Define $P(B)=G(\{z\in\mathbb T:\theta(z)\in B\})$ for Borel subsets of the real line. This pushforward is a projection-valued measure. Its distribution family $E(t)=P(( -\infty,t])$ is precisely zero for $t<0$, the indicated arc projection for $0\le t<2\pi$, and $I$ for $t\ge2\pi$. Monotonicity and right continuity follow from nesting and continuity of the finite scalar measures on decreasing half-lines.

For simple functions $v$ the identity $\int v(t)\,dP(t)=\int_{\mathbb T}v(\theta(z))\,dG(z)$ follows from the definition. Uniform simple approximation proves it for bounded Borel $v$. Taking $v(t)=e^{it}$ gives $\int e^{it}\,dE(t)=\int_{\mathbb T}z\,dG(z)=U$, including the entire spectral mass at $1$.
