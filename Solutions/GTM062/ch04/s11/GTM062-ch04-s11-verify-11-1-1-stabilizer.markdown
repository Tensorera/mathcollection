# 11.1.1. Theorem (Sylow). Stabilizer and right cosets

**Label:** 11.1.1. Theorem (Sylow). Stabilizer and right cosets

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s11-ss01-sylow-s-theorem.tex#L20)

**Status:** Solved

By definition $G_1=\{g:M_1g=M_1\}$. The identity belongs to it, and $M_1g=M_1h=M_1$ gives $M_1gh^{-1}=M_1$, proving the subgroup criterion. Choose $g_i$ with $M_1g_i=M_i$. Then $M_1g=M_i$ exactly when $M_1gg_i^{-1}=M_1$, equivalently $g\in G_1g_i$. Thus $G_i=G_1g_i$, and these are all the distinct right cosets because the $M_i$ exhaust the orbit.

Writing $s$ for the orbit size and $t=|G_1|$ gives $st=p^r l$. The selected orbit satisfies $p^{r-\alpha+1}\nmid s$, so $v_p(s)\le r-\alpha$ and $p^\alpha\mid t$. For $x\in M_1$ the map $h\mapsto xh$ injects $G_1$ into $M_1$. Hence $t\le p^\alpha$, forcing equality.

**Source defect.** Line 20 reverses the divisibility condition as $s\nmid p^{r-\alpha+1}$. The condition established at line 14 and needed here is $p^{r-\alpha+1}\nmid s$.
