# Corollary 4.9.1

**Label:** Corollary 4.9.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-entropy-of-a-measure-preserving-transformation.tex#L76-L84) · [Definition 4.9](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-entropy-of-a-measure-preserving-transformation.tex#L14-L20)

For a finite subalgebra $\mathcal A$ write $\mathcal A_n=\bigvee_{i=0}^{n-1}T^{-i}\mathcal A$ and $a_n=H(\mathcal A_n)$. Split the observations at time $n$ to get $\mathcal A_{n+p}=\mathcal A_n\vee T^{-n}\mathcal A_p$. Entropy subadditivity and preservation under inverse images give

```math
a_{n+p}\le H(\mathcal A_n)+H(T^{-n}\mathcal A_p)=a_n+a_p.
```

Theorem 4.9 proves that $a_n/n$ converges to its infimum. Nonnegativity and $a_n\le nH(\mathcal A)$ make the limit a finite number between zero and $H(\mathcal A)$.

Line 76 contains a corrupted description of the algebra and a radical in place of the joined partition. Definition 4.9 and the first sentence of the proof identify the sequence above. The final index in the block of length $n+p$ is $n+p-1$, not the $n-p-1$ printed in the proof display.
