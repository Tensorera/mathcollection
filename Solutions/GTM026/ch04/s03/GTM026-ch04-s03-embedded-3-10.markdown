# Chapter 4, Section 3, 3.10 A Probabilistic System.

**Label:** 3.10 A Probabilistic System.

[Source, lines 146–172](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch04-s03-nondeterminism.tex#L146)

**Status:** Solved

For input $x$ and distribution $p$, the strength puts weight $p_i$ at $(q_i,x)$. The extension gives weight $\sum_i p_i\delta(q_i,x)_j$ at $j$, ordinary row-vector multiplication by the transition matrix. The printed first nickel row $(0,1-n',1,0,n')$ sums to two and is not stochastic. The stated model requires $(0,1-n',0,0,n')$. All other displayed rows assign the complementary failure probability to the absorbing overflow state or go there with certainty.

With this explicit correction, $dn$ follows $q_0,q_2,s$ and $nd$ follows $q_0,q_1,s$ on success. Both give $(0,0,0,a,1-a)$ for $a=(1-d')(1-n')$. Three nickels follow $q_0,q_1,q_2,s$ and give $(0,0,0,b,1-b)$ with $b=(1-n')^3$. The reachability carrier is $QT$, not $Q$ as printed. Extending the indicator of $s$ by convex combination extracts exactly its probability, giving the asserted outputs.
