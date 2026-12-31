# GTM027 · Chapter 4 · I

- **Statement:** [ch04-ex01-problems.tex, I](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch04-ex01-problems.tex)
- **Status:** Solved

(a) Basic intervals are clopen by 1.K, giving closed neighborhood bases.

(b) For disjoint closed $A,B$ cover $A$ by countably many opens $U_n$ whose closures avoid $B$ by regularity and hereditary Lindelöfness (1.K). Similarly cover $B$ by $V_n$ with closures missing $A$, padding by empty sets. Take unions of

```math
U_n\setminus\bigcup_{j\le n}\overline{V_j},\qquad V_n\setminus\bigcup_{j\le n}\overline{U_j} .
```

They are open, retain the respective sets and are disjoint by comparing indices.

(c) The antidiagonal is closed discrete by 1.L, so all its subsets are closed. If the square were normal, Urysohn's lemma would realize every binary assignment there by a continuous real function. But the square has countable dense rational pairs, so by 3.C there are at most continuum many such functions, whereas Cantor gives strictly more assignments. This proves nonnormality independently of the suggested width formula.
