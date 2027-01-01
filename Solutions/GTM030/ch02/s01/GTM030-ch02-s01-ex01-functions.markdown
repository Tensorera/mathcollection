# Chapter II §1 — Exercise 1. Real-valued functions

**Label:** 1.

[Source, line 5](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-ex01-exercises.tex#L5)

**Status:** Solved

Pointwise addition is associative and commutative because real addition is. The zero function is the identity, and $x\mapsto-f(x)$ is the inverse of $f$. Thus $A$ is an abelian group under addition.

Composition is closed on functions $\mathbb R\to\mathbb R$, and both associations of three functions send $x$ to $f(g(h(x)))$. Hence it defines a semi-group.

The identity $(f+g)\circ h=f\circ h+g\circ h$ holds pointwise. The other distributive law fails. Take $f(x)=x^2$ and $g(x)=h(x)=1$. Then $f\circ(g+h)$ is constantly $4$, whereas $f\circ g+f\circ h$ is constantly $2$. These operations therefore do not make $A$ a ring.
