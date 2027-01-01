# Theorem 3.11(c)(1)–(2) — connecting homomorphism

**Label:** Theorem 3.11(c)(1)–(2) — connecting homomorphism

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch02-s03-cohomology-theory.tex#L330)

Write $0\to A^*\xrightarrow{i}B^*\xrightarrow{v}C^*\to0$ for the induced sequence of canonical section complexes. It is degreewise exact. Indeed the discontinuous-section functor takes a stalkwise short exact sequence to a product of short exact sequences on every open set. The induced quotient sequence for $F^1$ is exact by the snake lemma applied to the germ injections, and induction repeats this argument.

For $dc=0$ lift $c=vb$ and define $ia=db$. Then $i(da)=d^2b=0$, so $a$ is closed. Changing $b$ by $it$ changes $a$ by $dt$. Changing $c$ by $du$ permits changing $b$ by $dw$ for any lift $vw=u$, leaving $a$ unchanged. Thus $\delta[c]=[a]$ is well defined and additive by adding lifts.

For exactness at $H^q(B)$, if $vb=du$ with $db=0$, subtract $dw$ for a lift of $u$. The result is $ia$ with $da=0$. At $H^q(C)$, $\delta[c]=0$ means $a=dt$, so $b-it$ is a closed lift of $c$. At $H^{q+1}(A)$, if $ia=db$ then $vb$ is closed and $\delta[vb]=[a]$. In each case the reverse inclusion follows from the defining formulas. At degree zero use zero groups in negative degrees.

For a morphism of short exact sequences with vertical maps $r,s,t$, a lift of $tc$ is $sb$ and its differential is $sdb=i'ra$. Therefore $\delta'[tc]=r_*\delta[c]$. The other squares commute by functoriality, proving (2). The isolated bar on $H^q$ in the source's displayed domain is interpreted as the ordinary cohomology group appearing in its subsequent exact sequence.
