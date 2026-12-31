# Chapter 17 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L5-L23)

**Status:** Solved

(i) If either norm vanishes, the corresponding function is zero almost everywhere and the result follows. Otherwise set $u=|f|/\|f\|_p$ and $v=|g|/\|g\|_q$. Young's inequality $uv\le u^p/p+v^q/q$ gives $\int uv\,d\mu\le1/p+1/q=1$. Hence $fg$ is integrable and $|\int fg\,d\mu|\le\int|fg|\,d\mu\le\|f\|_p\|g\|_q$.

(ii) Let $h=f+g$. The elementary bound $|h|^p\le2^p(|f|^p+|g|^p)$ gives $h\in L_p$. Since $(p-1)q=p$, the function $|h|^{p-1}$ has $L_q$ norm $\|h\|_p^{p-1}$. Applying (i) twice gives

$$\|h\|_p^p\le\int(|f|+|g|)|h|^{p-1}\,d\mu\le(\|f\|_p+\|g\|_p)\|h\|_p^{p-1}.$$

If $\|h\|_p>0$, divide by its $(p-1)$st power. For zero norm the inequality is immediate.
