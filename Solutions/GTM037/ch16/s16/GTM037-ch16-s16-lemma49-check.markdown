# Lemma 16.49. — Finite inseparability

**Label:** Lemma 16.49.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L601)

**Status:** Solved

Choose disjoint effectively inseparable r.e. sets $A,B$ with recursive enumerating functions $f,g$. Take the enhanced spectral representations of 14.24–25 in separate vocabularies, relativized to nonempty unary domains $D_f,D_g$. Write $I_h,O_h$ for the input and output sets restricted to their respective domains. Let $J_f$ be the ordered position set for $f$ and $H_f(y,x)$ its output-fiber relation, likewise restricted to $D_f$.

Effectively form $\chi_t$ saying that if both representations hold, a further binary predicate bijects $I_f$ with $I_g$, and $|O_g|=t$, then some $x\in J_f$ has exactly $t$ elements in its $H_f$-fiber. Exact finite cardinality uses distinct witnesses and an exhaustiveness clause, with emptiness for zero. Restricting the fiber to $D_f$ corrects the mismatched domain in the printed (3).

If $t=f(m)$, then the antecedent forces $I_g$ infinite, since otherwise $t$ would belong to $B$. Thus $I_f$ is infinite. Starting at the first position and taking $m$ immediate successors gives a position with exactly $m$ predecessors and hence fiber size $t$. Therefore $\chi_t$ is valid. If $t=g(m)$, take disjoint finite representing models with both inputs of size $m$, add the domain predicates and any bijection of the inputs. Every position in the finite first order has a finite predecessor count $k$, so every fiber there has size $f(k)\ne t$. This finite structure falsifies $\chi_t$. The effective reduction transfers inseparability by 6.25.
