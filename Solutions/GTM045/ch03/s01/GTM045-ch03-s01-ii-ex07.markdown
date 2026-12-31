# II. The method of indicators. 7. The classical problem of matching.

**Label:** II. The method of indicators. 7. The classical problem of matching.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L192)

**Status:** Solved

**(a)** Prescribing $r$ fixed positions leaves $(m-r)!$ permutations out of $m!$, so $S_r=\binom mr(m-r)!/m!=1/r!$.

**(b)** Expanding $u^R=\prod_j(1+(u-1)I_j)$ and averaging gives $G(u)=\sum_{k=0}^m(u-1)^k/k!$. Its coefficient of $u^r$ is $P_{[r]}=(1/r!)\sum_{s=0}^{m-r}(-1)^s/s!$.

**(c)** For fixed $r$ the limit is $e^{-1}/r!$, the mass of a Poisson variable of mean one. These limiting masses sum to one. Exactly $m-1$ matches are impossible because the remaining symbol is forced into its own place.

**(d)** For $m\ge1$, $G'(1)=1$. For $m\ge2$, $G''(1)=1$, hence $\operatorname{Var}R=G''(1)+G'(1)-G'(1)^2=1$. The stated variance needs $m\ge2$ since for $m=1$ there is always exactly one match.
