# Chapter IV, §1, embedded verification of the largest disc of logarithmic injectivity

**Label:** Chapter IV, §1, embedded verification of the largest disc of logarithmic injectivity

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s01-elementary-functions.tex#L210) · [Roots of unity](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s04-ex01-exercises.tex#L41)

**Status:** Solved

Set $R=p^{-1/(p-1)}$. If $|t|_p<R$, write $v=v_p(t)>1/(p-1)$ for $t\ne0$. For $n\ge2$, $v_p(n)\le(n-1)/(p-1)$, since $p^j\mid n$ implies $n\ge p^j\ge1+j(p-1)$. Consequently $v_p(t^n/n)=nv-v_p(n)>v$, and these valuations tend to infinity. The first term of the logarithm dominates, so $|\log_p(1+t)|_p=|t|_p$.

For $x,y$ in the open disc of radius $R$ about one, both are units and $|x/y-1|_p=|x-y|_p<R$. The logarithm product law gives $|\log_p x-\log_p y|_p=|x-y|_p$, proving injectivity.

A primitive $p$th root of unity $\zeta$ has $|\zeta-1|_p=R$ by Chapter III, §4, Exercise 7. Also $p\log_p\zeta=\log_p(\zeta^p)=0$, so $\log_p\zeta=\log_p1=0$. Any strictly larger disc about one includes both points, as does the closed disc of radius $R$. Thus the stated open disc is maximal among discs centered at one in the logarithm's domain.
