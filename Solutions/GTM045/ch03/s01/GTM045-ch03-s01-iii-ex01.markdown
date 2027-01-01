# III. Random walk. 1. Game of "heads or tails" and combinatorial method.

**Label:** III. Random walk. 1. Game of "heads or tails" and combinatorial method.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L216)

**Status:** Solved

**(a)** Condition on the vote totals and assume a uniform ordering. Every path starting with B must meet the diagonal again. Reflection of the initial segment up to the first positive-time tie bijects these paths with those starting with A that subsequently tie. Thus the failure probability is $2\binom{a+b-1}{b-1}/\binom{a+b}b=2b/(a+b)$, giving $(a-b)/(a+b)$ for success, also valid for $b=0$.

**(b)** The printed expression describes a *first* return at $2n$, $n\ge1$. For a positive excursion the first $2n-1$ steps end at $(n,n-1)$ with strict lead. By (a) their count is $\binom{2n-1}{n-1}/(2n-1)$. Append the forced last step and double for negative excursions. The probability is $\binom{2n}n/[4^n(2n-1)]$, which cancels to the displayed odd/even product and is asymptotic to $1/(2n\sqrt{\pi n})$ by Stirling's formula. If earlier ties are permitted, the answer is instead $\binom{2n}n/4^n$.

**(c)** For first ruin at $T=m+2n$ there must be $m+n$ losses and $n$ wins. Read the sequence backwards with losses counted positively. Strictly positive reversed partial sums are exactly the original positive capitals before ruin. By (a) the probability is $2^{-T}(m/T)\binom Tn$, giving the source product for $n\ge1$. For $n=0$ this is $2^{-m}$, with all tosses losses.
