# Lemma 7.2. Boundary formula for φ_n

**Label:** Lemma 7.2. Boundary formula for φ_n

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s07-the-relation-between-the-fundamental-group-and-the-first-homology-group.tex#L183-L196)

For a 1-cube the chosen faces give

```math
\partial\varphi_1T=T-A_1\varphi_1T+\varphi_0A_1T-\varphi_0B_1T=T-A_1\varphi_1T-\varphi_0\partial T.
```

For a 2-cube the same expansion gives

```math
\partial\varphi_2T=T-A_1\varphi_2T+\varphi_1(A_1T-B_1T)-\varphi_1(A_2T-B_2T)=T-A_1\varphi_2T-\varphi_1\partial T.
```

Generally the first face pair contributes the terminal cube minus the initial face. Each original face indexed by $j$ now has index $j+1$, reversing its boundary sign. This proves $\partial\varphi_nT=T-A_1\varphi_nT-\varphi_{n-1}\partial T$ for all $n>0$. In degree zero the chosen path has boundary $x-x_0$. The identities pass to normalized chains because the construction preserves degeneracies.
