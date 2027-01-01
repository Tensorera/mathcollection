# Lemma 31.6 — Strong compactness implies the strong-limit property

**Label:** Lemma 31.6.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L28)

**Status:** Solved

Suppose $n<m$ and $2^n\ge m$. Use unary predicates $P_{\xi,e}$ for $\xi<n$ and $e<2$. Require a singleton universe and $\bigwedge_{\xi<n}\bigvee_{e<2}\forall xP_{\xi,e}(x)$. For each $f:n\to2$ also require $\neg\bigwedge_{\xi<n}\forall xP_{\xi,f(\xi)}(x)$. These are legal $L_{mm}$ sentences. In any model choosing one true alternative at each coordinate produces an $f$ contradicting its own exclusion.

A subfamily of size $<m$ omits at least one exclusion, say for $f$. On a singleton make exactly the predicates $P_{\xi,f(\xi)}$ full. For every other $g$ choose a coordinate where it differs from $f$. Its corresponding predicate is empty, so the exclusion for $g$ holds. The fragment is therefore satisfiable. This contradicts strong compactness and proves $2^n<m$ for every $n<m$.
