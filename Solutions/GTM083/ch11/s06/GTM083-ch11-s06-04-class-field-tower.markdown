# 11.4

**Label:** 11.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch11-s06-ex01-exercises.tex#L32)

## Solution

If $H_{i+1}=H_i$, then $h(H_i)=[H_{i+1}:H_i]=1$. Thus $H_i$ itself is the desired number field containing $K$.

Conversely suppose $K\subseteq L$ and $h_L=1$. We prove inductively that every $H_i$ lies in $L$, working in a fixed algebraic closure. The assertion holds for $H_0=K$. If $H_i\subseteq L$, base change of the unramified abelian extension $H_{i+1}/H_i$ gives an unramified abelian extension $LH_{i+1}/L$. Unramifiedness at finite primes is preserved by local base change, and real places split because they split in the Hilbert class field. The class number one hypothesis forces $LH_{i+1}=L$, proving the induction step.

Thus all $[H_i:K]$ are bounded by $[L:K]$. Each strict inclusion increases the degree by a factor at least two, so eventually $H_i=H_{i+1}$. The defining recursion then makes all subsequent fields equal.
