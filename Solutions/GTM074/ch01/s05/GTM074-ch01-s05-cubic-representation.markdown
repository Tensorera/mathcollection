# KUMMER'S PROBLEM

**Label:** Kummer's problem — Existence, uniqueness and sign in 4q = a² + 27b²

**Status:** Solved

[Source, lines 90–192](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch01-s05-kummer-s-problem.tex#L90-L192)

Let $J=\sum_x\chi(x)\chi(1-x)=A+B\omega$ in $R=\mathbb Z[\omega]$, with $\omega=e^{2\pi i/3}$. Group the terms of $\tau^2$ by $x+y=t$. The $t=0$ contribution is zero since $\sum_x\chi^2(x)=0$. For $t\ne0$ scale by $t$ to obtain $\tau^2=J\bar\tau$, hence $\tau^3=qJ$ and $J\bar J=q$.

Modulo 3 in the ring of algebraic integers containing the sums, cubing gives $\tau^3\equiv\sum_{x\ne0}e_q(3x)=-1$, and likewise for $\bar\tau^3$. Thus $qB\sqrt{-3}/3$ is an algebraic integer. Its square $-q^2B^2/3$ is rational and therefore integral. Since $q\ne3$, $3\mid B$. Set $a=2A-B$, $b=B/3$. Taking norms and real parts gives $4q=a^2+27b^2$ and $\cos3\theta=a/(2\sqrt q)$.

For uniqueness, $R$ is Euclidean for its norm because rounding both coordinates in the basis $1,\omega$ gives a remainder of squared modulus at most $3/4$ after division. Every representation gives $\alpha=(a+3b\sqrt{-3})/2\in R$ since $a,b$ have the same parity. Its norm is $q$, so unique factorization of $q=J\bar J$ makes $\alpha$ associate to $J$ or $\bar J$. Both have coefficient of $\omega$ divisible by 3 and constant coefficient prime to 3. Multiplication by $\omega$ or $\omega^2$ makes the new coefficient of $\omega$ nonzero modulo 3. Thus only units $\pm1$ remain, giving precisely the possible changes of signs.

Finally count $v^3=u(u+1)$ over the field. There are two singleton fibers at $0,-1$, and all other fibers have size 0 or 3. The count is also $q+J+\bar J=q+a$ by substituting $x=-u$ and using $\chi(-1)=1$. Hence $a\equiv2-q\equiv1\pmod3$, fixing its sign.
