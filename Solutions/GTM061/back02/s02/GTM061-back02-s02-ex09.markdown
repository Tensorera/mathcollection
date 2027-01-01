# Appendix B, Exercise 9

**Label:** Appendix B, Exercise 9

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-ex01-exercises.tex#L125)

**Status:** Solved

Suppose $GF$ is null. For $b\in\operatorname{Im}F\cap\operatorname{Dom}G$ choose $aFbGc$. Then $a\in\operatorname{Dom}(GF)=\ker(GF)$, so some $b'$ satisfies $aFb'G0$. Subtracting the two $F$-pairs gives $b-b'\in\operatorname{Ind}F$, and $b'\in\ker G$. Thus $b\in\operatorname{Ind}F+\ker G$.

Conversely suppose the inclusion holds. For a witness $aFbGc$ write $b=j+k$ with $j\in\operatorname{Ind}F$ and $k\in\ker G$. Subtracting $(0,j)$ from $(a,b)$ gives $aFk$, and $kG0$. Thus every input in the composite domain is in the composite kernel. Exercise 8 proves that the composite is null.

If $F$ is null then $\operatorname{Im}F=\operatorname{Ind}F$, making the inclusion automatic. If $G$ is null then $\operatorname{Dom}G=\ker G$, with the same conclusion.
