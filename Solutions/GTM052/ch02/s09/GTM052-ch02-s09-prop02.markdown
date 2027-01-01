# Proposition 9.2.

**Label:** Proposition 9.2.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s11-inverse-limits-of-sheaves.tex#L8-L12)

**Status:** Solved

Define $F(U)$ as the group of tuples $(s_n)$ with $s_n\in F_n(U)$ and $\varphi_{mn}(s_m)=s_n$ whenever $m\ge n$. Restrictions act coordinatewise and preserve compatibility by naturality. For an open cover $U=\bigcup U_i$, compatible tuples on the $U_i$ give, in each fixed degree $n$, compatible sections of $F_n$. Glue them uniquely to $s_n\in F_n(U)$. The sections $\varphi_{mn}(s_m)$ and $s_n$ agree on every $U_i$ and hence globally. Thus the glued tuple lies in $F(U)$ and is unique by coordinatewise uniqueness. This proves the sheaf axiom.

The coordinate projections are morphisms of sheaves. Given compatible morphisms $G\to F_n$, the map on $U$ sending $s$ to the tuple of its images commutes with restriction and has those projections. Uniqueness follows coordinatewise. Hence $F$ is the categorical inverse limit, and by construction $\Gamma(U,F)=\varprojlim_n\Gamma(U,F_n)$ for every open $U$.
