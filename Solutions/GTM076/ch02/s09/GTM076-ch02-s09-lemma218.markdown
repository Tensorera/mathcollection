# Lemma 2.18

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s09-linear-systems.tex#L50)

**Label:** Lemma 2.18

**Status:** Solved

Suppose first that the common linear system is nonempty. Choose $a\in M\setminus\{0\}$ and $b\in M_1\setminus\{0\}$ giving the same member. Then $D=D_1-\operatorname{div}(a/b)$. Set $\varphi=a/b$. For each nonzero $u\in M$ there is a nonzero $v\in M_1$ with $D+\operatorname{div}u=D_1+\operatorname{div}v$. Thus $u/(\varphi v)$ has zero divisor. On a normal variety a rational function without divisorial poles is regular, and the same applies to its inverse here. Completeness and algebraic closedness of $k$ make every such function a nonzero constant. Hence $u\in\varphi M_1$. The reverse inclusion follows by interchanging the systems. Conversely, substitution of $M=\varphi M_1$ and $D=D_1-\operatorname{div}\varphi$ gives equality member by member.

**Source defect.** The definition at line 46 permits the zero subspace. For $M=M_1=0$ both systems are empty irrespective of the divisors. On $\mathbf P^1$ take $D=0$ and $D_1$ a single rational point. Their degrees differ, so they are not linearly equivalent. Thus the forward implication needs the nonempty hypothesis, or the equality criterion must also allow both spaces to be zero.
