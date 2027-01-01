# 2.5

**Label:** 2.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch02-s01-ex01-exercises.tex#L33)

## Solution

**(a)** Work in $E=\mathbb Q(t,i)$, $t=\zeta_5$, and write $u=(1+\sqrt5)/2$, $v=(1-\sqrt5)/2$. Parentheses denote principal ideals. The triples $(e,f,g)$ for $2,3,5,7,11$ are respectively $(2,4,1),(1,4,2),(4,1,2),(1,4,2),(1,2,4)$. Indeed remove the prime-power part of 20 at the prime in question, take the order of the prime modulo the remaining part for $f$, take the totient of the removed part for $e$, and use $efg=8$.

* $(2)=(1+i)^2$ as ideals, since $(1+i)^2=2i$ as elements. The ideal has norm $2^4$ and is prime.
* $(3)=(u+iv)(u-iv)$ and $(7)=(u^2+iv^2)(u^2-iv^2)$. The element products equal $3$ and $7$ because $u+v=1,uv=-1$. Conjugation interchanges the factors, giving norm $3^4$ or $7^4$ for each. These are the respective prime norms, and unramifiedness ensures distinctness.
* Put $A=t+t^{-1}+it^2$ and $B=t+t^{-1}-it^2$. Then $AB=2+t^2+t^3+t^4=1-t$. Thus $N_{E/\mathbb Q}(A)=N_{E/\mathbb Q}(B)=5$. They generate distinct primes since their difference is twice a unit. Total ramification in $\mathbb Q(t)$ gives $(5)=(A)^4(B)^4$.
* $(11)=\prod_{j=1}^4(2+t^j)$, since $\Phi_5(-2)=11$. Each generator has norm $11$ in $\mathbb Q(t)$ and $11^2$ in $E$, hence generates a prime in $E$. Two such primes cannot coincide since $t^j-t^k$ for $j\ne k$ has norm supported only at five.

**(b)** The discriminant formula gives $|d(E)|=20^8/(2^8 5^2)=4000000$. The bound is $2000(8!/8^8)(4/\pi)^4<13$ (about $12.63$). Every prime ideal dividing an integral ideal of norm at most this bound lies over a rational prime at most 12. All those ideals are principal by (a), hence so is their product with any multiplicities. Every ideal class is therefore trivial.
