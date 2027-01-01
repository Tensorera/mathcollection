# Theorem 4.21

**Label:** Theorem 4.21

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L163-L185) · [Theorem 4.16](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L24-L40)

Let $L=\sup\{h(T,\mathcal D):\mathcal D\subseteq\mathcal B_0,\ \mathcal D\text{ finite}\}$. The defining supremum of $h(T)$ ranges over a larger family, so $L\le h(T)$.

For arbitrary finite $\mathcal C\subseteq\mathcal B$ and $\varepsilon>0$, Theorem 4.16 gives a finite $\mathcal D\subseteq\mathcal B_0$ with $d(\mathcal C,\mathcal D)<\varepsilon$, since $\sigma(\mathcal B_0)$ generates $\mathcal B$ modulo zero. The conditional entropy estimate gives $h(T,\mathcal C)\le h(T,\mathcal D)+H(\mathcal C\mid\mathcal D)\le L+\varepsilon$. If $L$ is finite, let $\varepsilon\downarrow0$ and take the supremum over $\mathcal C$. This proves $h(T)\le L$. If $L=+\infty$, the first inequality already gives equality.
