# §2 Congruences and Residue Classes

**Label:** §2, multiplication of a complete reduced system

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch01-s02-congruences-and-residue-classes.tex#L140-L148)

Let $h=\varphi(n)$ and suppose $\gcd(a,n)=1$. Each $ax_i$ is relatively prime to $n$, since a prime dividing both would divide $a$ or $x_i$. If $ax_i\equiv ax_j\pmod n$, Bézout's identity for $a,n$ permits cancellation of $a$, so $x_i\equiv x_j\pmod n$ and $i=j$. We have obtained $h$ distinct reduced classes, hence the entire reduced system.

Multiplying these congruences after matching the two systems by their permutation gives $a^h\prod_{i=1}^h x_i\equiv\prod_{i=1}^h x_i\pmod n$. The product is a unit modulo $n$, so $a^h\equiv1\pmod n$. This remains true for $|n|=1$.

**Source note.** Line 144 ends the product with $x_k$, although the system has $h$ representatives. The following display correctly ends it with $x_h$.
