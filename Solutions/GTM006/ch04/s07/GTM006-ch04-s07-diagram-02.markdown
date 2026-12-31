# Unnumbered diagram, Chapter IV §7, line 48

[Source and Theorem 4.28](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch04-s07-desargues-configuration.tex#L40-L52)

**Status:** Solved

The construction is a chain of projections. The label above each arrow denotes the projection centre and the label beneath the point denotes its supporting line.

```text
                A                B
       X ──────────────→ X₂ ──────────────→ X₃
       │                 │                  │
       l₁                l₂                 l₃
        ╲                │                 ╱
         ╲               V                ╱

       X ─────────────── X₃ ────────────── C(X)
                                           │
       l ───── A ───────── B ───────────── C(X)
```

Here $l_1,l_2,l_3$ are concurrent at $V$. The last two rows show separately the lines $XX_3$ and $l$, meeting at $C(X)$. Explicitly $X_2=AX\cap l_2$, $X_3=BX_2\cap l_3$, $C(X)=XX_3\cap l$. The source's exclusion of $l_1$ as though it were a point in line 48 is read using line 46 as exclusion of $l\cap l_1$.

The first two projections are bijective on the eligible parts of their lines, because projection back from the same centre is inverse. The last point cannot be $A$ or $B$, as either coincidence would force $X,X_2,X_3$ onto a line containing both $A,B$, namely $l$. It cannot be $l\cap l_1$ or $l\cap l_3$, since $XX_3$ would then equal a pencil line and force one of the vertices to be $V$. Thus $n-1$ inputs give at most $n-3$ outputs. Two distinct inputs with a common output give corresponding side intersections $A,B,C(X)$ on $l$, and corresponding vertices on the pencil at $V$.
