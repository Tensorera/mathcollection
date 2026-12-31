# I§3 Theorem 3.5, Figure 6 verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s03-distributive-and-modular-lattices.tex#L78-L97) · [Misprint](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s03-distributive-and-modular-lattices.tex#L82)

**Label:** I§3 Theorem 3.5, Figure 6 verification

**Status:** Solved

**Source correction.** Line 82 begins with $c\vee b_1$ but expands it as $c\wedge[b\wedge(a\vee c)]$. The expression being computed must be $c\wedge b_1$, as used on line 91.

Put $u=b\wedge c$, $v=a\vee c$, $p=a\vee u$ and $q=b\wedge v$. The failure of modularity gives $u\le p<q\le v$. Since $c\le v$, we have $c\wedge q=c\wedge b=u$. Since $u\le c$, we have $c\vee p=c\vee a=v$. Monotonicity now yields $c\wedge p=u$ and $c\vee q=v$.

If $p=u$, then $p\le c$ gives $v=c$, whence $q=b\wedge c=u$, impossible. If $q=v$, then $c\le q$ gives $u=c$, whence $p=a\vee c=v$, also impossible. Thus $u<p<q<v$. The displayed meets and joins force $c$ incomparable with both $p,q$, with $u<c<v$. All other pairs are comparable. These five elements are closed under both operations and form $N_5$.
