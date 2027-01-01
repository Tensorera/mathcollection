# 2.

**Label:** 2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex06-exercises.tex#L11-L17)

Existence of a suitable $s$ follows from Cauchy's theorem applied to the group $\mathbf F_p^\times$ of order $p-1$, which has an element of order $q$.

(a) Multiplication of exponents by $s$ respects equality modulo $p$ and addition modulo $p$, so $\alpha$ is a homomorphism. Since $s$ is nonzero modulo $p$, multiplication by its modular inverse gives the inverse automorphism.

(b) Induction yields $\alpha^j(a^i)=a^{s^ji}$. Thus $\alpha^q=1_{C_p}$ by $s^q\equiv1\pmod p$. Consequently $b^i\mapsto\alpha^i$ depends only on $i$ modulo $q$, and the exponent law for composition makes it a homomorphism.

(c) Exercise 1 gives a group with $pq$ elements. The embedded cyclic subgroups have their original orders, and every pair $(a^i,b^j)$ equals $(a,e)^i(e,b)^j$. Multiplying in the opposite order gives $(e,b)(a,e)=(a^s,b)=(a,e)^s(e,b)$. With the prescribed notation this is $ba=a^sb$. Since $s\not\equiv1\pmod p$, the group is nonabelian. These relations suffice as a presentation, since they reduce every word to one of the $pq$ forms $a^ib^j$ with $0\le i<p$, $0\le j<q$, and the constructed group realizes all these forms distinctly.
