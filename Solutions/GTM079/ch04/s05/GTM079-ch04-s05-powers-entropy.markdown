# Theorem 4.13 (i)–(ii)

**Label:** Theorem 4.13 (i)–(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s05-properties-of-h-t-a-and-h-t.tex#L110-L144)

**(i)** Fix a positive integer $k$ and a finite algebra $\mathcal A$. Put $\mathcal D=\bigvee_{j=0}^{k-1}T^{-j}\mathcal A$. The length-$n$ block of $\mathcal D$ under $T^k$ equals $\bigvee_{i=0}^{nk-1}T^{-i}\mathcal A$. Taking normalized entropies gives $h(T^k,\mathcal D)=kh(T,\mathcal A)$. The supremum over $\mathcal A$ yields $h(T^k)\ge kh(T)$.

Conversely the length-$n$ block of $\mathcal A$ under $T^k$ uses only the times $0,k,\ldots,(n-1)k$, all contained in the length-$nk$ block for $T$. Monotonicity gives $h(T^k,\mathcal A)\le kh(T,\mathcal A)\le kh(T)$. Take suprema to get equality, also when $h(T)=+\infty$.

**(ii)** If $T$ is invertible, pulling the join $\bigvee_{i=0}^{n-1}T^i\mathcal A$ back by $T^{n-1}$ gives $\bigvee_{i=0}^{n-1}T^{-i}\mathcal A$. The entropies agree by preservation, so $h(T^{-1},\mathcal A)=h(T,\mathcal A)$ and $h(T^{-1})=h(T)$. Positive powers of $T^{-1}$ now give $h(T^k)=|k|h(T)$ for negative $k$. For $k=0$ the transformation is the identity and its entropy is zero. If $h(T)$ is infinite, this last case is interpreted separately to avoid an undefined product $0\cdot\infty$.
