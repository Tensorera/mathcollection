# IV§1 Theorem 1.8, homomorphism verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s01-boolean-algebras.tex#L210-L228) · [Interval operations](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s01-boolean-algebras.tex#L142-L152)

**Label:** IV§1 Theorem 1.8, homomorphism verification

**Status:** Solved

For $d=a$ or $a'$, the map $h_d(x)=x\wedge d$ preserves meets by associativity and idempotence, and joins by distributivity. It sends $0,1$ to $0,d$, the bounds of the interval. The relative complement of $h_d(x)$ there is $d\wedge(x\wedge d)'=d\wedge(x'\vee d')=d\wedge x'=h_d(x')$. Thus each coordinate is a Boolean homomorphism. Since product operations are coordinatewise, $\alpha(x)=(h_a(x),h_{a'}(x))$ is also a homomorphism.

Its inverse sends $(u,v)$ to $u\vee v$. Indeed $u\le a$ and $v\le a'$ imply $(u\vee v)\wedge a=u$ and $(u\vee v)\wedge a'=v$. Conversely $(x\wedge a)\vee(x\wedge a')=x$. This verifies the full decomposition, including either trivial interval.
