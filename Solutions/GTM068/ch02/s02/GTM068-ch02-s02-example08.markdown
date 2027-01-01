# Section 2.2, Example 8

**Label:** Section 2.2, Example 8

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch02-s02-topological-notions.tex#L166) · [Support definition and formula](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch02-s02-topological-notions.tex#L154)

For $\epsilon>0$ put $F(t)=e^{-1/t}$ for $t>0$ and zero otherwise. On the positive half-line each derivative has form $P(1/t)e^{-1/t}$ with $P$ polynomial, by differentiation. Each such expression divided by $t$ still tends to zero as $t\downarrow0$, since exponential decay dominates powers. Induction using the difference quotient at zero therefore gives smoothness and vanishing of every derivative there. Composing with $\epsilon^2-|x|^2$ gives the unnormalized bump. Its integral is positive and finite by positivity on the open ball and boundedness with compact support, so normalization preserves smoothness.

The support assertion on line 166 has a strict inequality error. The nonzero set is the open ball, but every compact set outside which the function vanishes is closed and must contain its closure. The smallest such compact set is $\{x:|x|\le\epsilon\}$. Thus the function indeed belongs to $C_0^\infty$.
