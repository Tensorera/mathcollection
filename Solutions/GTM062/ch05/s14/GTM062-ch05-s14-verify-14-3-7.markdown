# 14.3.7. Theorem.

**Label:** 14.3.7. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss03-subgroups.tex#L128)

**Status:** Solved

A formal expression $s(t,x)=tx\overline{tx}^{-1}$ is trivial exactly when the reduced form of $tx$ is itself the representative $\overline{tx}$. There are two possibilities.

If no cancellation occurs, $tx$ is a nonempty member of $T$ ending with the positive letter $x$. Its image under $\tau$ is precisely $s(t,x)$. If cancellation occurs, $t$ ends in $x^{-1}$, say $t=t'x^{-1}$. Its prefix $t'$ belongs to $T$ and $\overline{tx}=t'$, so the source of this expression under $\tau$ is $t$.

Conversely, either rule defining $\tau$ gives a trivial expression by prefix closure. The formal pair $(t,x)$ determines whether $t$ ends in $x^{-1}$ and therefore determines uniquely which of the two preimages just described applies. Thus $\tau$ is a bijection from $T\setminus\{1\}$ onto the trivial formal expressions.

There are $nj$ expressions altogether and $j-1$ trivial ones. Nielsen–Schreier makes the remaining ones a free basis, so the rank is $nj-(j-1)=1+(n-1)j$.
