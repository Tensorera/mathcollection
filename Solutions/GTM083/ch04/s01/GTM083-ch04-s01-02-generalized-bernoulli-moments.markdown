# 4.2

**Label:** 4.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch04-s01-ex01-exercises.tex#L12)

## Solution

Put $S_j=\sum_{a=1}^f\chi(a)a^j$. Both cases have $S_0=0$ by character orthogonality. The generating function gives $B_{r,\chi}=f^{r-1}\sum_a\chi(a)B_r(a/f)$.

**(a)** For even $\chi$, replacing $a$ by $f-a$ gives $S_1=fS_0-S_1$, hence $S_1=0$. Since $B_2(x)=x^2-x+1/6$, we obtain $B_{2,\chi}=S_2/f-S_1+fS_0/6=S_2/f$.

**(b)** For odd $\chi$ the same substitution gives $S_2=-f^2S_0+2fS_1-S_2$, hence $S_2=fS_1$. Using $B_3(x)=x^3-3x^2/2+x/2$ yields

$$B_{3,\chi}=S_3/f-3S_2/2+fS_1/2=S_3/f-fS_1.$$

Finally $S_1/f=B_{1,\chi}=-L(0,\chi)$. The functional equation for an odd primitive character relates $L(0,\chi)$ to $L(1,\overline\chi)$ by a nonzero factor, since both completed gamma factors are finite and nonzero at these arguments. Dirichlet nonvanishing therefore gives $S_1\ne0$, proving the strict inequality of the two expressions.
