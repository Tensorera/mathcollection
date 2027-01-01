# 8.

**Label:** 8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex06-exercises.tex#L55-L59)

Let $G$ be nonabelian of order $p^3$, with $p$ odd. Exercise 7 gives $Z=C(G)=G'$ of order $p$. In particular all commutators are central and have order dividing $p$. The quotient $G/Z$ is abelian of order $p^2$ and cannot be cyclic by Exercise 4.9, so it is $C_p\times C_p$.

**Case 1. An element $a$ has order $p^2$.** The subgroup $A=\langle a\rangle$ is normal, since its index is the smallest prime divisor of $|G|$. Choose $b\notin A$. Then $b^p\in A$ and $b^{-1}ab=a^r$ for a unit $r$ modulo $p^2$. Conjugation by $b^p$ fixes $a$, so $r^p\equiv1\pmod{p^2}$. Reducing modulo $p$ gives $r\equiv1\pmod p$ because the order of $\mathbf F_p^\times$ is $p-1$. Noncommutativity implies $r=1+up$ modulo $p^2$ with $p\nmid u$. Replacing $b$ by $b^v$ for $uv\equiv1\pmod p$ preserves generation modulo $A$ and changes $r$ to $r^v\equiv1+p\pmod{p^2}$.

Now $b^p\in A$ is fixed by conjugation by $b$. The fixed elements of $A$ under $a\mapsto a^{1+p}$ are exactly $\langle a^p\rangle$, so write $b^p=a^{pt}$. For central commutators, repeated collection gives $(xy)^p=x^py^p[y,x]^{\binom p2}$ with $[y,x]=yxy^{-1}x^{-1}$. This follows by moving each successive $x$ past the preceding copies of $y$. Since $p$ is odd and $G'$ has order $p$, the commutator factor is trivial. Thus $b_0=ba^{-t}$ satisfies $b_0^p=e$ and lies outside $A$. It has order $p$ and gives the same conjugation on $A$. This is the first presentation in the question. Its relations reduce words to at most $p^3$ forms $a^ib_0^j$, so any group of order $p^3$ in this case is uniquely determined up to isomorphism. The model exists as the semidirect product of $C_{p^2}$ by $C_p$ with the specified conjugation, since $1+p$ has order $p$ modulo $p^2$.

**Case 2. No element has order $p^2$.** An element of order $p^3$ would make $G$ cyclic. Thus every nonidentity element has order $p$. Choose $aZ,bZ$ forming a basis of $G/Z$ and put $c=a^{-1}b^{-1}ab$. This element is central. It is nontrivial, since if $a,b$ commuted then their lifts together with $Z$ would generate an abelian group. Therefore $c$ generates $Z$, and $a,b,c$ generate $G$ with the second set of relations in the question. The relation $ab=bac$ and centrality reduce words to the $p^3$ forms $a^ib^jc^k$ with exponents modulo $p$. The indicated presentation therefore determines at most one group of order $p^3$.

For existence in the second case, use upper unitriangular three-by-three matrices over $\mathbf F_p$. Take $a=I+E_{12}$, $b=I+E_{23}$ and $c=I+E_{13}$. Direct multiplication gives $a^{-1}b^{-1}ab=c$, and $c$ is central. The three entries above the diagonal vary independently in the normal forms, giving $p^3$ elements. Every such matrix is $I+N$ with $N^3=0$, so $(I+N)^p=I$ for odd $p$. This distinguishes it from the first model by exponent. In particular there are at most two, and indeed exactly two, nonabelian isomorphism types.
