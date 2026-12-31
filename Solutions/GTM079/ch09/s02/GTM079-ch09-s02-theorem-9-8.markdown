# Theorem 9.8

**Label:** Theorem 9.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s02-properties-of-pressure.tex#L106-L174)

(i) For $k\geq1$ the $n$-term sum of $S_kf$ under $T^k$ is $S_{nk}f$. Every $(nk,\varepsilon)$-spanning set for $T$ is $(n,\varepsilon)$-spanning for $T^k$. This gives $P(T^k,S_kf)\leq kP(T,f)$ by the spanning formula. Conversely choose $r>0$ so that $d(x,y)\leq r$ implies $d(T^jx,T^jy)\leq\varepsilon$ for $0\leq j<k$. An $(n,r)$-spanning set for $T^k$ spans at $(nk,\varepsilon)$ for $T$. Hence $Q_n(T^k,S_kf,r)\geq Q_{nk}(T,f,\varepsilon)$. The upper rate of the left is bounded below by $k$ times the lower rate over all lengths on the right. Let $\varepsilon\downarrow0$ and apply the logarithmic liminf formula of Theorem 9.4(vii) to obtain the reverse inequality.

(ii) The bijection $x\mapsto T^{n-1}x$ reverses the order of the first $n$ observations under $T$ when observed under $T^{-1}$. It preserves the orbit distance and the total weight. Hence all separated suprema coincide and so do the pressures.

(iii) Every separated set in a closed forward invariant subsystem remains separated in the ambient system with exactly the same weights. Take suprema and rates.

(iv) Given $\varepsilon>0$ choose $r>0$ by uniform continuity of $\phi$ so that distance at most $r$ upstairs implies distance at most $\varepsilon$ downstairs. A spanning set upstairs maps onto a spanning set downstairs because $\phi$ is surjective and intertwines the maps. Weights agree before duplicate images are discarded. Thus $Q_n(T_2,f,\varepsilon)\leq Q_n(T_1,f\circ\phi,r)$. Passage to pressure gives the required inequality. For a conjugacy apply it also to $\phi^{-1}$.

(v) Use the maximum metric. Products of spanning sets span the product system and their weights multiply for the specified sum potential. Thus the product pressure is at most the sum. Conversely the product of two separated sets is separated at the same scale, giving $P_n(T_1\times T_2,f_1\times f_2,\varepsilon)\geq P_n(T_1,f_1,\varepsilon)P_n(T_2,f_2,\varepsilon)$. The lower rate of the product is at least the sum of the lower rates. Let the scale decrease to zero and use Theorem 9.4(viii) on all three systems. This gives the reverse inequality, including infinite pressures.
