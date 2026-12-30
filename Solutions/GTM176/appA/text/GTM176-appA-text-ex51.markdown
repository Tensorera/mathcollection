# GTM176 · Exercise A.51

- **Statement:** [ch12-s16-smooth-covering-maps.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s16-smooth-covering-maps.tex)
- **Status:** Solved

Let $\pi:\widetilde M\to M$ be a covering map.

**Proper $\Rightarrow$ finite-sheeted.** For $y\in M$ the fiber $\pi^{-1}(y)$ is compact and discrete, so it is finite.

**Finite-sheeted $\Rightarrow$ proper.** Let $K\subseteq M$ be compact and let $\mathcal W$ be an open cover of $\pi^{-1}(K)$. For $y\in K$ let $\pi^{-1}(y)=\lbrace x_1,\dots,x_k\rbrace$, $U$ an evenly covered neighborhood of $y$ and $\widetilde U_i\ni x_i$ the sheets over $U$. Choose $W_i\in\mathcal W$ with $x_i\in W_i$, and let $V_y=\bigcap_{i=1}^k\pi(\widetilde U_i\cap W_i)$. $\pi$ is an open map, so $V_y$ is a neighborhood of $y$. If $x\in\pi^{-1}(V_y)$, then $x$ is in some $\widetilde U_i$, and $\pi(x)\in\pi(\widetilde U_i\cap W_i)$; as $\pi$ is injective on $\widetilde U_i$, $x\in W_i$. So $\pi^{-1}(V_y)\subseteq W_1\cup\dots\cup W_k$. Finitely many of the sets $V_y$ cover $K$, so finitely many sets of $\mathcal W$ cover $\pi^{-1}(K)$. $\blacksquare$
