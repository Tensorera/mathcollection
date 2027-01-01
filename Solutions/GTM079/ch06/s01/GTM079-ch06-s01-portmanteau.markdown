# Remarks after Theorem 6.4 (3)

**Label:** Remarks after Theorem 6.4 (3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L110-L136)

(i) implies (ii). For a nonempty closed $F$ use $h_k(x)=\max(0,1-kd(x,F))$. These continuous functions decrease to $1_F$. Since $\mu_n(F)\le\int h_k\,d\mu_n$, weak* convergence gives $\limsup_n\mu_n(F)\le\int h_k\,d\mu$ for every $k$. Bounded convergence gives the desired inequality. The empty set is immediate.

(ii) and (iii) are equivalent by applying the respective inequalities to complements and using $\mu_n(X)=\mu(X)=1$.

(ii) and (iii) imply (iv). If $\mu(\partial A)=0$, the measures of $A^\circ,A,\overline A$ under $\mu$ coincide. Consequently $\mu(A)\le\liminf_n\mu_n(A^\circ)\le\liminf_n\mu_n(A)\le\limsup_n\mu_n(A)\le\limsup_n\mu_n(\overline A)\le\mu(A)$.

(iv) implies (i). For real $f\in C(X)$ only countably many level sets $\{f=t\}$ have positive $\mu$-measure, since they are disjoint. Given $\epsilon>0$ choose a finite subdivision covering the bounded range of $f$, with endpoints outside this exceptional set and successive gaps below $\epsilon$. Take the outer endpoints strictly beyond the range. The inverse images of the half-open subintervals form a partition whose boundaries lie in the endpoint level sets, hence are $\mu$-null. A step function $s$ taking a value from each corresponding interval approximates $f$ uniformly within $\epsilon$. By (iv) its integrals converge. The error in comparing the integrals of $f$ is thus at most $2\epsilon$ in the limit superior. Let $\epsilon$ decrease to zero and apply the argument separately to real and imaginary parts. This supplies the reverse implication omitted in the source.
