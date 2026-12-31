# Equation (5) — Symbols for elementary constructions

**Label:** (5)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch17-unprovability-of-consistency.tex#L350)

**Status:** Solved

Read an elementary construction as a finite tree. At leaves choose the primitive arithmetic or projection symbols with the indicated arities. Replace each composition node by the composition symbol with its translated children in order, and each bounded sum or product node by the corresponding $\Sigma$ or $\Pi$ symbol, permuting arguments by projections when necessary. For relations apply $R_O$ to the symbol for their zero-one characteristic function, with one indicating membership. If a construction uses auxiliary elementary results, expand those definitions first. This algorithm applies to each finite construction in Chapters 2 and 10.

Induction on the tree proves that interpreting the translated symbol gives exactly the original function, since every constructor has its defining semantic operation in 17.4. The predicate clause follows by taking the inverse image of one. For example $|x-x|$ realizes the unary zero function and $\prod_{i<n}(i+1)$ realizes factorial, including $0!=1$.
