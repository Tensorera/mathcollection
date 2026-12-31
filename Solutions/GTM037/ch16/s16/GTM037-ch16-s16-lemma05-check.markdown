# Lemma 16.5. — Four squares for every prime

**Label:** Lemma 16.5.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L86)

**Status:** Solved

For $p=2$ use $1^2+1^2+0^2+0^2$. For an odd prime choose the least positive $m$ with $mp=\sum_{i=1}^4x_i^2$. By 16.4, $m<p$. Suppose $m>1$.

If $m$ is even, the number of odd $x_i$ is even. Pair the four entries so that each pair has equal parity. Replace each pair $(a,b)$ by $((a+b)/2,(a-b)/2)$. The new entries are integers and the squared sum of each pair is halved. This represents $(m/2)p$ and contradicts minimality. Hence $m$ is odd.

Choose $y_i\equiv x_i\pmod m$ with $|y_i|\le(m-1)/2$. Then $\sum y_i^2=mn$ for some $n\ge0$, and $mn\le(m-1)^2<m^2$. If $n=0$, all $x_i$ are divisible by $m$, so $m^2\mid mp$ and $m\mid p$, impossible since $1<m<p$. Thus $0<n<m$.

Apply 16.3 to $x$ and $y$. The product is $m^2pn$. Its first squared expression is divisible by $m$ because $\sum x_i y_i\equiv\sum x_i^2\equiv0\pmod m$. Each remaining expression is divisible by $m$ because substituting $y_i\equiv x_i$ makes its alternating products cancel. Divide the identity by $m^2$. This represents $np$ by four integer squares, contradicting the minimality of $m$. Therefore $m=1$.
