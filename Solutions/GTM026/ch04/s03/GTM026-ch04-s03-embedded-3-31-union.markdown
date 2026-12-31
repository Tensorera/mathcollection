# Chapter 4, Section 3, 3.31 Example. Union calculation

**Label:** 3.31 Example.

[Source, lines 475–509](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch04-s03-nondeterminism.tex#L475)

**Status:** Solved

Write $f_i(n)=f(n+i)$. The first four entries of $f_0\cup f_3$ are $ad,ab,ac,ad$. From $n=4$ onward the two sequences agree by period three, and their common value is $f_6(n)$. Thus $f_6=f_0\cup f_3$ pointwise.

For $i=0,1,2,3$ the initial output of $f_i$ is a distinct singleton, so none of the other six sequences can be a subset of it. For $f_4$ the only other candidates by initial output are $f_0,f_1$. But $f_0(1)=b$ is not contained in $f_4(1)=ac$, leaving only $f_1$, which is strictly smaller. For $f_5$ the candidates are $f_0,f_2$, and $f_0(1)=b$ is not contained in $f_5(1)=ad$. Again only a strictly smaller candidate remains. Consequently $f_0,\ldots,f_5$ cannot be unions of other generators. Every element is a nonempty finite union of generators, so this list gives exactly the join-irreducibles.
