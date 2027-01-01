# 7.7

**Label:** 7.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch07-s06-ex01-exercises.tex#L78)

## Solution

With $\zeta=\chi(1+q)$ as printed, Theorem 7.10 uses $\zeta_\chi=\zeta^{-1}$. Put $T=\zeta^{-1}(1+q)^{1-n}-1$ and $D=1-\zeta$. The character $\chi\omega^{-n}$ is ramified at $p$, since its nontrivial second-kind component cannot be canceled by $\omega^{-n}$. Thus

$$\frac{B_{n,\chi\omega^{-n}}}{n}=-\frac{g(T,1)}{1-\zeta(1+q)^n}.$$

Let $v=v_p(D)$. Then $v\le1/(p-1)$ for odd $p$ and $v\le1$ at two. In particular $v_p(q)\ge2v$ except potentially for odd $p=3$, where equality at the largest $v$ still suffices. The denominator differs from $D$ by an element of valuation at least $v_p(q)$, so the difference of its reciprocal and $1/D$ is integral. Also $v_p(T)=v$. By Lemma 7.12, $g(T,1)/(q/p)$ is an integral series, and Exercise 7.6 gives $g(0,1)/(q/p)\equiv-1\pmod p$. Hence $-g(T,1)/(q/p)\equiv1\pmod D$. Combining the two estimates gives the corrected congruence

$$\frac{B_{n,\chi\omega^{-n}}}{n}\equiv\frac{q}{p}\frac1{1-\zeta}\pmod{(q/p)\mathcal O_{\mathbb C_p}}.$$

## Source note

The printed denominator $1-\zeta^{-1}$ is correct if $\zeta$ is defined as $\chi(1+q)^{-1}$, the convention of Theorem 7.10. With the printed definition it is generally false. For $p=3$, take the even character of conductor nine with $\chi(4)=\zeta$ of order three and $n=1$. Direct summation gives $B_{1,\chi\omega^{-1}}=-2(2+\zeta)/3$. This is congruent to $(2+\zeta)/3=1/(1-\zeta)$ modulo integral elements, whereas the two candidate reciprocals differ by an element of valuation $-1/2$.
