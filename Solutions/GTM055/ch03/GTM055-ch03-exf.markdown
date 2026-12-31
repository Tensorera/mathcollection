# Chapter 3 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L66) · [Proposition 3.14](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L421)

**Status:** Solved

Let $D$ be the intersection of all clopen neighborhoods of $x$. Whenever an open set $U$ contains $D$, the complements of these neighborhoods cover the compact set $X\setminus U$. Finitely many suffice, so the intersection $E$ of the corresponding clopen neighborhoods satisfies $D\subseteq E\subseteq U$. For empty complement use $E=X$.

The component $C$ containing $x$ lies in every clopen neighborhood of $x$, since otherwise such a neighborhood and its complement separate $C$. Thus $C\subseteq D$. Suppose $D=D_1\sqcup D_2$ is a separation into nonempty relatively closed sets with $x\in D_1$. Since $D$ is closed, both sets are closed in $X$. Normality of compact Hausdorff spaces gives disjoint open neighborhoods $U_1,U_2$ of them. Choose the clopen $E$ above inside $U_1\cup U_2$. Then $E\cap U_1$ is open and is also closed, since its complement is $(X\setminus E)\cup(E\cap U_2)$. It contains $x$ but misses $D_2$, contrary to the definition of $D$. Hence $D$ is connected, giving $D=C$.

The first paragraph now supplies the clopen intermediate set for every open neighborhood of $C$, as Proposition 3.14 requires. If the space is totally disconnected, each component is a singleton, so every open neighborhood of every point contains a clopen neighborhood of it. Those sets form a base.
