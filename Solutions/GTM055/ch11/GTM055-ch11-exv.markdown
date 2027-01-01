# Chapter 11 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L217-L265)

**Status:** Solved

(i) For each multi-index $\alpha$ with $|\alpha|\le m$, the map $f\mapsto D^\alpha f$ is linear and $D^\alpha f$ is continuous on $U$ for $f\in C^{(p)}(U)$, $p\ge m$. Its supremum modulus on a compact $K$ is finite and defines a pseudonorm. The maximum of these finitely many pseudonorms is again a pseudonorm, giving $\sigma_{K,m}$. On $C^\infty(U)$ the family separates points by taking singleton sets and order zero. The pair $(K\cup L,\max(m,j))$ dominates $(K,m)$ and $(L,j)$, proving saturation.

Choose an increasing compact exhaustion $K_n$ whose interiors cover $U$, for example the points with $|x|\le n$ and distance at least $1/n$ from $U^c$, taking just closed balls if $U=\mathbb R^n$ and omitting empty initial sets. Every compact subset lies in some $K_n$ by a finite subcover. Thus $\sigma_{K_n,n}$ form a countable cofinal family. The topology is separated and quasinormable by Proposition 11.32, explicitly by $Q(f)=\sum_{n\ge1}2^{-n}\sigma_{K_n,n}(f)/(1+\sigma_{K_n,n}(f))$. The basic neighborhoods require each finite-order maximum of supremum errors to tend to zero. This is equivalent to uniform convergence on every compact set of each specified derivative, since only finitely many derivatives enter a fixed maximum.

(ii) For $t<0$ write $\psi_r^{(k)}(t)=P_k(1/t)e^{r/t}$, starting with $P_0=1$. Differentiation gives $P_{k+1}(s)=-s^2(P_k'(s)+rP_k(s))$, a polynomial. With $u=-1/t\to\infty$, every polynomial in $u$ times $e^{-ru}$ tends to zero. Thus each displayed derivative and its quotient by $t$ tend to zero from the left at zero. Inductively the extensions by zero are continuous and have derivative zero at the joining point, proving smoothness of $\psi_r$ on the line.

The intended exponential in the source is $\varphi_a(t)=\psi_1(t^2-a^2)$. It is positive for $|t|<a$, zero elsewhere, and has support $[-a,a]$. Its positive power of order $r$ equals $\psi_r(t^2-a^2)$ and is smooth as well. For the cell take the product over $i$ of $\varphi_{(b_i-a_i)/2}(x_i-(a_i+b_i)/2)$. It is smooth, positive precisely in the interior, supported on the closed cell, and its positive powers are products of the corresponding smooth powers. For the ball use $h(x)=\psi_1(|x-x_0|^2-r^2)$. It has exactly the required closed support and is positive on the open ball. Its integral is positive and finite by continuity and compact support. The function $h/\int h\,d\mu_n$ has integral one. Such a ball contained compactly in $U$ also gives a nonzero test function on $U$.
