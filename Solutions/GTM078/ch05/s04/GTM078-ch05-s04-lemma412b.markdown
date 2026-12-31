# V§4 Lemma 4.12(b)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s04-three-finite-basis-theorems.tex#L360-L386) · [Proof prompt](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s04-three-finite-basis-theorems.tex#L488-L494)

**Label:** V§4 Lemma 4.12(b)

**Status:** Solved

Assume $A\models\delta_m^*$ and $A\models\delta_k(a,b,c,d)$. By part (a), induction on $j\ge m$ gives $A\models\delta_j^*$ for every such $j$. If $k>m$, apply these universal implications at the fixed quadruple for $j=k-1,k-2,\ldots,m$. They reduce $\delta_k$ successively to $\delta_m$.

If $k\le m$, the term sets are nested, $T_k^*\subseteq T_m^*$ up to renaming parameter variables. Every witness to $\delta_k$ is therefore a witness to $\delta_m$, with unused parameters chosen arbitrarily. This covers all $k,m$.
