# GTM176 · Exercise 6.26

- **Statement:** [ch06-s07-closed-geodesics.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s07-closed-geodesics.tex)
- **Status:** Solved
- **Statement issue:** a nonconstant geodesic segment is meant

Let $\gamma:[a,b]\to M$ be closed: $\gamma(a)=\gamma(b)$, $\gamma'(a)=\gamma'(b)$. Define $\widetilde\gamma:\mathbb R\to M$ by $\widetilde\gamma(t+k(b-a))=\gamma(t)$ for $t\in[a,b]$, $k\in\mathbb Z$. It is well defined and periodic. It is a geodesic on the interior of each interval. Near the point $b$: let $\sigma$ be the geodesic with $\sigma(b)=\gamma(b)$, $\sigma'(b)=\gamma'(b)=\gamma'(a)$. By uniqueness $\sigma(t)=\gamma(t)$ for $t\le b$ near $b$, and $\sigma(t)=\gamma(t-(b-a))$ for $t\ge b$ near $b$. So $\widetilde\gamma=\sigma$ near $b$, and $\widetilde\gamma$ is a geodesic on $\mathbb R$.

Conversely suppose $\gamma:[a,b]\to M$ extends to a geodesic $\widetilde\gamma:\mathbb R\to M$ with period $b-a$ (this is the meaning of the statement; the segment covers a whole number of periods). Then $\widetilde\gamma(t+(b-a))=\widetilde\gamma(t)$ for all $t$; at $t=a$, and after differentiating, we get $\gamma(b)=\gamma(a)$, $\gamma'(b)=\gamma'(a)$. $\blacksquare$
