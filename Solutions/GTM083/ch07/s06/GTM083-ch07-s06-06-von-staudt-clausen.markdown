# 7.6

**Label:** 7.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch07-s06-ex01-exercises.tex#L56)

## Solution

Use $q=p$ for odd $p$ and $q=4$ at two. Here $h(T,1)=1-(1+q)/(1+T)$ and $g=hf$.

**(a)** At $s=0$, interpolation gives $f(0,1)=-B_{1,\omega^{-1}}=-q^{-1}\sum_{1\le a\le q,\ p\nmid a}a\omega^{-1}(a)$. Each summand is one modulo $q$, so $f(0,1)\equiv-\phi(q)/q\equiv1/p\pmod{\mathbb Z_p}$. Multiplying by $h(0,1)=-q$ gives $g(0,1)\equiv-q/p\pmod q$, which is $-1$ modulo $p$ for odd $p$ and $2$ modulo four at two.

**(b)** For $j\ge2$, $\binom nj q^j=nq\binom{n-1}{j-1}q^{j-1}/j$. The latter quotient $q^{j-1}/j$ is divisible by $p$ because $(j-1)v_p(q)-v_p(j)\ge1$. The binomial expansion gives $1-(1+q)^n\equiv-nq\pmod{nqp\mathbb Z_p}$.

**(d)** Put $T=(1+q)^{1-n}-1$, so $T\in q\mathbb Z_p$, $h(T,1)=1-(1+q)^n$ and $g(T,1)\equiv-q/p\pmod q$ by integrality. Parts (a) and (b) give

$$nL_p(1-n,1)=\frac{ng(T,1)}{1-(1+q)^n}\equiv1/p\pmod{\mathbb Z_p}.$$

By interpolation this equals $-(1-\omega^{-n}(p)p^{n-1})B_{n,\omega^{-n}}$. For $n=1$ the character $\omega^{-1}$ is ramified, so the Euler factor is one. For $n\ge2$ the factor is a unit congruent to one modulo $p$, and division by it preserves the congruence with $-1/p$. This proves (d).

**(c)** When $p$ is odd and $p-1\mid n$, the character in (d) is trivial and $n$ is even, giving the classical congruence. The same conclusion holds for even $n$ at $p=2$, and directly for $n=1$ at two.

## Source note

Part (c) needs the usual positive even $n$ restriction at $p=2$ apart from $n=1$. For example $2-1\mid3$ but $B_3=0$ is not congruent to $-1/2$ modulo $\mathbb Z_2$.
