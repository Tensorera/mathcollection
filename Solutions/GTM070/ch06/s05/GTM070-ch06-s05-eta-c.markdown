# §5. Verification of η, (c)

**Label:** §5. Verification of η, (c)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L75-L96)

Apply the formula to $\zeta(S\otimes T)$ with $S$ an $m$-cube and $T$ an $n$-cube. Its first projection ignores the last $n$ coordinates and its second projection ignores the first $m$. For $A_H$ of the first projection to survive normalization, $H$ must contain all the last $n$ coordinates. For $B_K$ of the second to survive, $K$ must contain all the first $m$ coordinates. Complementarity leaves just $K=\{1,\ldots,m\}$ and $H=\{m+1,\ldots,m+n\}$. The surviving tensor is $S\otimes T$ apart from its sign.

**Source defect.** The signature of $HK$ printed on line 82 is $(-1)^{mn}$ for this partition. Thus literally $\eta\zeta(S\otimes T)=(-1)^{mn}S\otimes T$. Two nondegenerate interval identity cubes give a counterexample. The signature of $KH$ is positive for this partition and gives exactly the claimed identity in every bidegree, agreeing with the corrected chain-map computation in (b).
