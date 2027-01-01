# Lemma 13.48

**Label:** Lemma 13.48, verification of the power series action

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s07-logarithmic-derivatives.tex#L586)

## Solution

For $a\in\mathbb Z_p^\times$, the coefficients $\binom ak$ lie in $\mathbb Z_p$ by approximation by nonnegative integers. Thus $S_a(T)=(1+T)^a-1$ belongs to $T\Lambda$, and substitution of $S_a$ into $f_u$ is well-defined in the formal power series ring.

The interpolation formula at $\pi_n=\zeta_{p^{n+1}}-1$ gives $f_u(0)\equiv1\pmod p$, since $f_u(\pi_n)=u_n\equiv1\pmod{\pi_n}$. Therefore $f_u(S_a)-1\in(p,T)\Lambda$. For $b\in\mathbb Z_p$ the series $\sum_{k\ge0}\binom bk(f_u(S_a)-1)^k$ converges in the complete $(p,T)$-adic topology and defines $f_u(S_a)^b$. In the ordinary group ring the support of $x=\sum b_a\sigma_a$ is finite, so the indicated product is well-defined.

At each interpolation point $S_a(\pi_n)=\zeta_{p^{n+1}}^a-1=\sigma_a(\pi_n)$. The coefficients of $f_u$ are fixed by $\sigma_a$, so $f_u(S_a(\pi_n))=\sigma_a(u_n)$. Evaluation of the binomial power agrees with the continuous exponentiation of principal units. The product therefore evaluates to $\prod_a\sigma_a(u_n)^{b_a}=(u^x)_n$. Uniqueness in Theorem 13.38 proves $f_{u^x}(T)=\prod_a f_u((1+T)^a-1)^{b_a}$.
