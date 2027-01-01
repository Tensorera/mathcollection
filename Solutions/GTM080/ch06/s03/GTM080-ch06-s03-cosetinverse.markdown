# 6.3.2(ii)

**Label:** 6.3.2(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch06-s04-subgroups-of-free-products-of-free-groups.tex#L86-L116)

Write $R_C(u)=u^C$ for the coset map starting at a right coset $C$. For a letter $a$ the definition gives $R_{Ca}(a^{-1})=R_C(a)^{-1}$, including inverse letters. When reading a reduced word from $C$, each letter contributes its indicated letter value at the current coset. At a transition from factor $\lambda$ to factor $\mu$ at coset $W_j$, the inserted factor is $z_{j\lambda}z_{j\mu}^{-1}$.

Reading the inverse word from the terminal coset traverses the same cosets in reverse order. Each letter contributes the inverse of its previous value, and every transition contributes $z_{j\mu}z_{j\lambda}^{-1}$, the inverse of the earlier transition. Thus $R_{Cu}(u^{-1})=R_C(u)^{-1}$. Substituting $C=W_i u^{-1}$ gives $(u^{-1})^{W_i}=(u^{W_i u^{-1}})^{-1}$, also valid for the empty word.
