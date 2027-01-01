# Theorem 14.19. — Inclusion of the number theories

**Label:** Theorem 14.19.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L469) · [Multiplication check](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L477)

**Status:** Solved

The standard model satisfies the axioms of $P$, so $P\subseteq N$. For $Q\subseteq P$ the only additional axiom to derive is that every nonzero element has a predecessor. Apply induction in $P$ to $A(x):=(x=0\vee\exists y(sy=x))$. The base follows from reflexivity. The successor case uses $x$ itself as the predecessor of $sx$, independently of the induction hypothesis. Thus $P$ proves the required sentence.

For $R\subseteq Q$ work in an arbitrary model of $Q$. External induction on standard $n$ gives $\mathbf m+\mathbf n=\overline{m+n}$ from (d),(e). Similarly $\mathbf m\cdot\mathbf0=\mathbf0$ by (f), and if $\mathbf m\cdot\mathbf n=\overline{mn}$, (g) and the addition computation give $\mathbf m\cdot\overline{n+1}=\overline{mn}+\mathbf m=\overline{m(n+1)}$. Distinct numeral inequalities follow by cancellation of successors and the assertion that zero is not a successor.

For the bounded initial segments, recall $x\le\mathbf n$ means $u+x=\mathbf n$ for some $u$. Induct externally on $n$. For $n=0$, a nonzero $x=sy$ would give $u+x=s(u+y)\ne0$. At $n+1$, either $x=0$ or $x=sy$, and in the latter case $u+y=\mathbf n$ by cancellation. Induction bounds $y$ by the listed numerals and therefore $x$ by the next list.

Finally for every element $x$, repeated application of the predecessor axiom a fixed standard $n$ times shows that either $x$ is one of $0,\ldots,n-1$ or $x=s^n u$ for some $u$. In the first case the ground addition equations give $x\le\mathbf n$. In the second case $u+\mathbf n=s^n u=x$ by the addition recursion, so $\mathbf n\le x$. Thus all five families of 14.9 hold in every model of $Q$. The inclusions follow.
