# Theorem 28.6. — A bounded construction of saturated reducts

**Label:** Theorem 28.6.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L79)

**Status:** Solved

Write $m=\mathfrak m$ and $n=\mathfrak n$. Hypothesis (iv) implies $m\le\operatorname{cf}n$, since $n^{\operatorname{cf}n}>n$ by König's theorem. In particular $m\le n$. By downward Löwenheim–Skolem choose $A_0\models\Gamma'$ of size at most $n$.

Given $A_i$, consider all $X\subseteq A_i$ of size below $m$ and all complete unary types over $\operatorname{Th}(A_i|_L,x)_{x\in X}$. There are at most $n$ choices of $X$ by (iv) and $m\le n$. After renaming the parameters by distinct members of $C$, the types for each $X$ are among those counted in (vi), since $A_i|_L\models\Gamma$. Thus at most $n$ pairs occur. Add one new witness constant per pair to the full elementary diagram of $A_i$ in $L'$ and impose every formula of the corresponding type on that constant. A finite list is realized in $A_i$ because each finite type fragment has existential closure true in its complete parameter theory, and different witnesses may be chosen independently. Compactness and downward Löwenheim–Skolem give an elementary extension $A_{i+1}$ of size at most $n$ realizing all these types. At limits take elementary unions.

Continue for $\operatorname{cf}n$ stages. The union $A$ has size at most $n$ and models $\Gamma'$. Any set of fewer than $m$ parameters is contained in some stage by regularity of $\operatorname{cf}n$. A finitely realizable unary set over those parameters extends to a complete type by compactness. Elementarity identifies the parameter theory of that stage with the final one, so the next stage realizes the type. Thus $A|_L$ is $m$-saturated. This construction keeps $\Gamma'$ throughout, avoiding the source proof's shift between $\Gamma$ and $\Gamma'$.
