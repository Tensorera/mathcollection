# Theorem 30.3 — Downward Löwenheim–Skolem in weak second-order logic

**Label:** Theorem 30.3

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-weak-second-order-logic.tex#L45)

**Status:** Solved

Choose $X_0\subseteq B$ of size $\mathfrak m$ containing $C$. At stage $n+1$ retain $X_n$, add all basic operation values on its tuples including constants, and consider every true existential formula in $B$ with parameters from $X_n$ and its finite subsets. Add a chosen individual witness or all members of a chosen finite-set witness, as appropriate. The number of requests is at most $\mathfrak m$ because the cardinal is infinite, only finitely many parameters occur in each formula, and $|[X_n]^{<\omega}|=\mathfrak m$. Adding finitely many elements per request preserves this bound.

The union $A=\bigcup_n X_n$ has size $\mathfrak m$ and is closed under operations. Each finite list of parameters, including all members of its finite-set parameters, lies in a common stage. The next stage supplies the appropriate witnesses in Lemma 30.2, so the induced substructure is weakly elementary.
