# Lemma 26.12. — A strategy from a system of partial isomorphisms

**Label:** Lemma 26.12.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L189)

**Status:** Solved

Choose an initial map in $I_m$. After $k$ rounds keep a map in $I_{m-k}$ containing all pairs played. If player I chooses $a$ in $A$, choose an extension in $I_{m-k-1}$ whose domain contains $a$, and answer with its value there. If I chooses $b$ in $B$, choose the corresponding range extension and answer with the unique inverse image of $b$. Fix these choices for every possible history, giving a strategy function, with arbitrary legal answers on histories inconsistent with the strategy. After $m$ rounds the recorded pairs are contained in a partial isomorphism in $I_0$. Its restriction preserves equality and all atomic facts on the played tuples, which is the winning condition.
