# Chapter 11 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L87-L93)

**Status:** Solved

Translation of the indexing manifold proves independence of the representative. Negation gives symmetry of $v'$, and the infimum is the distance from $x$ to $M$, hence vanishes precisely on $M$ by closedness. Applying subadditivity to $(x+u)+(y+w)$ and taking the independent infima over $u,w\in M$ proves subadditivity of $v'$. Thus $v'$ is a value and the projection is contractive.

If $E$ is complete then the closed manifold $M$ is complete. From any Cauchy sequence of quotient classes select a subsequence $c_j$ with $v'(c_{j+1}-c_j)<2^{-j}$. Choose representatives $d_j$ of these differences with $v(d_j)<2^{-j}$. Starting with a representative $y_1$ of $c_1$, put $y_{j+1}=y_j+d_j$. The tail estimate of G shows $y_j$ is Cauchy. Its limit projects to the limit of $c_j$, and the original Cauchy sequence converges to that same class.

Conversely let $M$ and the quotient be complete and $x_n$ Cauchy in $E$. Then $[x_n]\to[y]$ for some $y$. Choose $z_n\in M$ with $v(x_n-y-z_n)<v'([x_n-y])+1/n$. The errors $e_n=x_n-y-z_n$ tend to zero, so $v(z_n-z_m)\le v(x_n-x_m)+v(e_n)+v(e_m)$ tends to zero. Thus $z_n\to z\in M$ and $x_n\to y+z$.

For a quasinorm $v$, if $|a|\le1$ then $v'([ax])\le v(a(x+z))\le v(x+z)$ for every $z\in M$. Taking the infimum gives contraction. For $a_n\to0$, $v'([a_nx])\le v(a_nx)\to0$. This proves the additional quasinorm axioms.
