# Chapter 4, Section 3, 3.31 Example. Minimality

**Label:** 3.31 Example.

[Source, lines 519–529](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch04-s03-nondeterminism.tex#L519)

**Status:** Solved

In a realization with at most four generating states, the first four singleton outputs $a,b,c,d$ each require some generator with exactly that singleton output, since every reached element is a nonempty union of generators and output preserves joins. Thus there are exactly four generators, one of each kind. At times 0 through 3 the reached elements must be those individual generators $A,B,C,D$. For the transition $t$ we therefore have $tA=B$, $tB=C$, $tC=D$. The output at time 4 forces $tD=A\vee B$, since these are the only generators with output contained in $ab$, and both are needed. Then time 5 gives $t(A\vee B)=B\vee C$, emitting $bc$ instead of $ac$. This contradiction also applies to an implicit extremal-state realization because its isolated generators generate by nonempty joins and its transition preserves joins. The exhibited five-state machine attains the lower bound.
