# Appendix B, Exercise 7

**Label:** Appendix B, Exercise 7

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-ex01-exercises.tex#L85)

**Status:** Solved

Write $aFbGc$ for a witness to $a(GF)c$. Allowing arbitrary $c$ gives $\operatorname{Dom}(GF)=F^{-1}(\operatorname{Dom}G)$. Requiring $c=0$ gives $\ker(GF)=F^{-1}(\ker G)$. Allowing arbitrary $a$ gives $\operatorname{Im}(GF)=G(\operatorname{Im}F)$, and requiring $a=0$ gives $\operatorname{Ind}(GF)=G(\operatorname{Ind}F)$.

Suppose the composite has full domain. Then $F$ has full domain. Given $b\in\operatorname{Im}F$, choose $aFb$. The full-domain assumption gives another output $b'$ of $a$ lying in $\operatorname{Dom}G$. Since $b-b'\in\operatorname{Ind}F$, the asserted inclusion follows. Conversely, if $F$ has full domain and every output $b$ decomposes as $b=d+j$ with $d\in\operatorname{Dom}G$ and $j\in\operatorname{Ind}F$, subtraction gives $aFd$ whenever $aFb$. This supplies a witness for every input of $GF$.

Finally, $G(\operatorname{Ind}F)$ contains $G(0)=\operatorname{Ind}G$. If this image is zero, then $\operatorname{Ind}G=0$ and every element of $\operatorname{Dom}G\cap\operatorname{Ind}F$ has output zero, hence lies in $\ker G$. Conversely, under those two conditions, any witness $b\in\operatorname{Ind}F$ for an output $bGc$ also has $bG0$. Subtracting gives $c\in\operatorname{Ind}G=0$. This proves the second equivalence.
