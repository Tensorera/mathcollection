# Chapter III, §2, embedded verification that A is a ring and M is an ideal

**Label:** Chapter III, §2, embedded verification that A is a ring and M is an ideal

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s02-extension-of-norms.tex#L267) · [Definitions](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s02-extension-of-norms.tex#L256)

**Status:** Solved

The set $A=\{x:|x|_p\le1\}$ contains zero and one. For $x,y\in A$, the strong triangle inequality gives $|x-y|_p\le\max(|x|_p,|y|_p)\le1$, while multiplicativity gives $|xy|_p\le1$. Hence $A$ is a subring of $K$.

The set $M=\{x:|x|_p<1\}$ contains zero and is closed under subtraction by the same inequality with strict bounds. If $a\in A$ and $x\in M$, then $|ax|_p\le|x|_p<1$, proving absorption. As $1\notin M$, this ideal is proper.

Every element of $A\setminus M$ has norm one and its inverse has norm one, so it is a unit in $A$. Hence every proper ideal is contained in $M$, proving that $M$ is the unique maximal ideal.
