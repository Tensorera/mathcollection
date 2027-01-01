# Chain Conditions and Composition Series

**Label:** Chain Conditions and Composition Series — minimal condition

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch03-s05-chain-conditions-and-composition-series.tex#L4-L8)

The minimal condition on a partially ordered set $P$ means that every nonempty subset contains an element with no strictly smaller element in that subset. The descending chain condition forbids infinite strictly descending sequences $x_1>x_2>\cdots$.

If such a sequence exists, its set of terms has no minimal element, since $x_{i+1}<x_i$ for each $i$. Conversely, if a nonempty subset $S$ has no minimal element, choose $x_1\in S$ and recursively choose $x_{i+1}\in S$ strictly below $x_i$. Each choice is possible by the hypothesis on $S$. This gives a forbidden infinite chain. The recursive selection uses dependent choice, available under the usual axiom of choice.
