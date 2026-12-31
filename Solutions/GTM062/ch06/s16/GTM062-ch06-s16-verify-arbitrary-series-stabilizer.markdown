# Stabilizer of an arbitrary series of subgroups.

**Label:** Stabilizer of an arbitrary series of subgroups.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L70)

**Status:** Solved

Even when the $G_i$ are not normal in $G$, the specified stabilizer is a group. For $g\in G_i$, express the condition on $\alpha$ as $g^\alpha=g u$ for some $u\in G_{i+1}$. If $g^\beta=gv$ with $v\in G_{i+1}$, then $g^{\alpha\beta}=gvu^\beta\in gG_{i+1}$ because $\beta$ preserves $G_{i+1}$. Each composite preserves every $G_i$ as well.

For inverses put $h=g^{\alpha^{-1}}\in G_i$. Since $g=h^\alpha=hu$ with $u\in G_{i+1}$, we get $g^{\alpha^{-1}}=h=gu^{-1}\in gG_{i+1}$. The identity satisfies all conditions. Thus the automorphisms form a subgroup without requiring a quotient group $G_i/G_{i+1}$ to exist.

The answer to the source's question is affirmative by the subsequent Hall argument, which bounds the class by $r(r-1)/2$.
