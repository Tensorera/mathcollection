# §5. Cellular cochain supports, conditions (b), (c), and (d)

**Label:** §5. Cellular cochain supports, conditions (b), (c), and (d)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch07-s05-geometric-interpretation-of-cochains-cocycles-etc.tex#L67-L101)

Let $A(u)$ consist of the centers at which the corresponding cellular coefficient is nonzero. The coning operation retains its initial set, preserves inclusions and distributes over unions. It sends the empty set to itself. Thus $|u|=\varnothing$ exactly when $A(u)=\varnothing$, equivalently $u=0$. Also $A(u\pm v)\subset A(u)\cup A(v)$, so iteration gives the required support inclusion for sums and differences.

If $(\delta u)(e^{n+1})\ne0$, some $n$-cell with nonzero $u$-value has nonzero incidence number in the cellular boundary. The attaching map must hit its center, since otherwise the degree map obtained by collapsing the complement of that cell misses a point and has degree zero. Consequently the cone from that center includes the center of $e^{n+1}$. This gives $A(\delta u)\subset\Gamma(A(u))$ and hence $|\delta u|\subset|u|$. The starting centers form a closed set by closure finiteness and the weak topology. Each finite coning stage preserves closedness, so the support is closed in finite dimension.
