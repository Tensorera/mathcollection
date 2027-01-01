# Theorem 30.4. — Monadic truth is undefinable internally

**Label:** Theorem 30.4.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-monadic-second-order-logic.tex#L14)

**Status:** Solved

Since the full induction axiom makes the set of numeral values exhaustive, $Q^m$ is categorical in standard arithmetic. Its monadic consequences are exactly the true monadic arithmetic sentences. Suppose $T$ defined their codes. The graph $D(n,k)$ of substituting the numeral for $n$ into the formula with code $n$ to obtain code $k$ is recursive with a default on invalid inputs, hence first-order arithmetically definable. Form $\eta(x)=\exists k(D(x,k)\land\neg T(k))$ and let $a$ be its code. The unique output at $a$ codes $\eta(\bar a)$. Thus this sentence holds precisely when its code fails $T$, contradicting the defining property. The malformed operation symbol in the displayed structure is read as successor, which is also definable from ordinary arithmetic.
