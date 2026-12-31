# IV§4 Theorem 4.6(b), point ultrafilter verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s04-stone-duality.tex#L200-L240)

**Label:** IV§4 Theorem 4.6(b), point ultrafilter verification

**Status:** Solved

For $x\in X$ put $\alpha(x)=\{N\in X^*:x\in N\}$, where $X^*$ is the Boolean algebra of clopen subsets. This family contains $X$, omits $\varnothing$, is upward closed and is closed under finite intersections. Exactly one of each clopen set and its complement contains $x$. Hence $\alpha(x)$ is an ultrafilter.

If $U$ is an ultrafilter of $X^*$, all finite intersections of its members are nonempty. Its members are closed in the compact space $X$, so $\bigcap U\ne\varnothing$. For $x\in\bigcap U$ every member of $U$ contains $x$, giving $U\subseteq\alpha(x)$. Both are proper filters and $U$ is maximal, so equality holds. If two distinct points belonged to this intersection, a clopen neighborhood of one excluding the other would distinguish their point ultrafilters, contradicting equality. Thus the representing point is unique.
