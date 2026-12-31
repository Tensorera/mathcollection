# Theorem 4.20

**Label:** Theorem 4.20

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L128-L136) · [Generator entropy formula](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L56-L66)

Use Krieger's finite generator theorem in its cardinality form: an aperiodic ergodic invertible transformation of a standard nonatomic probability space has a generating partition with at most $k$ cells whenever $k\ge2$ and $h(T)<\log k$.

For an ergodic system that is not finite modulo zero, aperiodicity follows from line 118 and the space is nonatomic by the finite-orbit argument for atoms. Take $k=\lfloor e^{h(T)}\rfloor+1$. Then $h(T)<\log k$ and $k\le e^{h(T)}+1$. The theorem provides a generator with $n\le k$ cells. The Kolmogorov–Sinai formula and the uniform entropy bound give $h(T)=h(T,\xi)\le H(\xi)\le\log n$, so $n\ge e^{h(T)}$.

For a finite ergodic system the positive atoms form one cycle and $h(T)=0$. A single-point system has a one-cell generator. Otherwise distinguishing one atom from the remaining atoms gives a two-cell generator, since translates distinguish every member of the cycle. In both cases $1\le n\le2$, the required bound. Null exceptional sets can be absorbed into a cell without affecting generation modulo zero.

The existence input is the named deep finite generator theorem. The argument establishes its stated cardinality consequence and handles the periodic exceptions separately.
