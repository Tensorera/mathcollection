# 24.1. The ultrafilter of a local covering.

**Label:** 24.1. The ultrafilter of a local covering.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s24-ss24-algebraic-systems.tex#L20)

**Status:** Solved

For a nonempty directed covering define $I_\alpha=\{i:A_i\supseteq A_\alpha\}$. If $A_\gamma$ contains $A_\alpha$ and $A_\beta$, every index in $I_\gamma$ belongs to both $I_\alpha$ and $I_\beta$. Induction on the number of indices supplies an upper member for any finite list of covering members. Its index belongs to the intersection of their tails. Hence these tails have the finite intersection property and generate a proper filter, which extends to an ultrafilter $\mathcal U$.

For any finite tuple $\mathbf a$ in $A$, choose a covering member containing each entry and then a common upper member $A_\gamma$. The set $D_{\mathbf a}=\{i:\mathbf a\in A_i^{|\mathbf a|}\}$ contains $I_\gamma$, hence belongs to $\mathcal U$. This is the property needed in the limit-predicate construction.
