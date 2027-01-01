# I§5 Theorem 5.2, meet and join formulas

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s05-closure-operators.tex#L28-L64)

**Label:** I§5 Theorem 5.2, meet and join formulas

**Status:** Solved

For arbitrary $A_i\subseteq A$, put $M=\bigcap_i C(A_i)$. Monotonicity and idempotence give $C(M)\subseteq C(C(A_i))=C(A_i)$ for each $i$. Extensivity therefore gives $C(M)=M$. Every closed lower bound is contained in $M$, proving the meet formula.

Put $J=C(\bigcup_i A_i)$. It is closed, and monotonicity gives $C(A_i)\subseteq J$ for every $i$. If a closed $B$ contains every $C(A_i)$, it contains every $A_i$ and hence their union. Thus $J\subseteq C(B)=B$, proving the join formula. For an empty family these formulas give $A$ as top and $C(\varnothing)$ as bottom.
