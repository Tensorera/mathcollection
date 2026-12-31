# Theorem 4.17 (Kolmogorov–Sinai Theorem)

**Label:** Theorem 4.17 (Kolmogorov–Sinai Theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L56-L66) · [Theorem 4.12 proof](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s05-properties-of-h-t-a-and-h-t.tex#L62-L94)

Let $T$ be invertible and set $\mathcal D_k=\bigvee_{i=-k}^kT^{-i}\mathcal A$. These finite algebras increase to $\mathcal B$ modulo zero by the generator hypothesis. For any finite $\mathcal C$, Corollary 4.16.1 gives $H(\mathcal C\mid\mathcal D_k)\to0$.

The length-$n$ block of $\mathcal D_k$ uses the times from $-k$ through $n-1+k$. Shifting all indices by $k$ preserves entropy by invertibility and yields a block of length $n+2k$ of $\mathcal A$. Thus $h(T,\mathcal D_k)=h(T,\mathcal A)$ for every fixed $k$.

The conditional estimate of Theorem 4.12 gives $h(T,\mathcal C)\le h(T,\mathcal D_k)+H(\mathcal C\mid\mathcal D_k)$. Let $k\to\infty$ to get $h(T,\mathcal C)\le h(T,\mathcal A)$. Taking the supremum over $\mathcal C$ gives $h(T)\le h(T,\mathcal A)$, and the reverse inequality is the definition of the supremum.
