# 1.

**Label:** 1.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ex02-exercises.tex#L5-L11) · [Embedded references](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L13-L43)

**(a)** We prove by induction that every injection $I_n\to I_n$ is onto. This holds for $n=0$. Given an injection on $I_{n+1}$, compose it with the transposition exchanging the image of $n+1$ with $n+1$, using the identity if they coincide. The resulting injection fixes $n+1$, so it restricts to an injection on $I_n$. Induction makes this restriction onto, hence the entire composite and the original map are onto. A bijection to a proper subset would contradict this after inclusion.

**(b)** Equality gives the identity bijection. If $m<n$, a bijection $I_n\to I_m$ would contradict (a), and if $m>n$ its inverse would do so.

**(c)** For $m<n$ inclusion embeds $I_m$ into $I_n$. An injection in reverse, followed by inclusion, would inject $I_n$ into a proper subset of itself. Conversely, when $m\ge n$, inclusion already embeds $I_n$ into $I_m$, contradicting the asserted absence of such an embedding.
