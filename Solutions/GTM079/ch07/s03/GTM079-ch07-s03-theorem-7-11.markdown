# Theorem 7.11

**Label:** Theorem 7.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L4-L28)

(i) Let $\alpha$ be the generator denoted inconsistently in line 10. Given an open cover $\beta$, choose a Lebesgue number for it. By Theorem 5.21 a sufficiently long symmetric join $\gamma=\bigvee_{j=-N}^NT^{-j}\alpha$ has diameter below that number and hence refines $\beta$. Its $n$-time join is $\bigvee_{j=-N}^{n-1+N}T^{-j}\alpha$. Applying a common homeomorphism to all members preserves minimum subcover cardinality, so its cover entropy equals that of the ordinary $(n+2N)$-time join of $\alpha$. On dividing by $n$ and passing to the limit, $(n+2N)/n\to1$ gives $h(T,\gamma)=h(T,\alpha)$. Thus $h(T,\beta)\le h(T,\alpha)$ for every $\beta$. Supremizing proves equality with $h(T)$.

(ii) Let $0<\delta_0<\delta/4$. Choose finitely many centers whose open balls of radius $\delta/2-2\delta_0$ cover $X$, and enlarge the radii to $\delta/2$ to obtain $\alpha$. Each closure has diameter at most $\delta$, so expansiveness makes $\alpha$ a generator. Every nonempty set of diameter at most $2\delta_0$ lies in a member of $\alpha$, since any one of its points belongs to a smaller ball and the triangle inequality puts the entire set in the enlarged one. Thus $2\delta_0$ is a Lebesgue number. Theorem 7.7(i) and part (i) yield $h(T)=h(T,\alpha)\le r(\delta_0,X,T)\le s(\delta_0,X,T)\le h(T)$. All inequalities are equalities.
