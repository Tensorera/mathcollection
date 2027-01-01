# 4.4

**Label:** 4.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch04-s01-ex01-exercises.tex#L50)

## Solution

Let $K=\mathbb Q(\zeta_m)$, $E=\mathbb Q(\zeta_n)$, and let $H$ be the Hilbert class field of $K$. We show that $H\cap E=K$. Under the Chinese remainder decomposition of $\operatorname{Gal}(E/\mathbb Q)$, the subgroup fixing $K$ is the product, over $p\mid n$, of the kernels of reduction from units modulo $p^{v_p(n)}$ to units modulo $p^{v_p(m)}$, taking the target trivial when $p\nmid m$. Each kernel is exactly the intersection of $\operatorname{Gal}(E/K)$ with the $p$-inertia group of $E/\mathbb Q$, hence is the relative inertia group at $p$. Together these kernels generate $\operatorname{Gal}(E/K)$. Any intermediate extension unramified at every finite prime must therefore be trivial, proving the intersection claim.

The extension $HE/E$ is abelian and unramified because these properties of $H/K$ persist under base change, including splitting at real places. It lies in the Hilbert class field of $E$. Its degree is $[H:H\cap E]=[H:K]=h(K)$, which therefore divides $h(E)$.
