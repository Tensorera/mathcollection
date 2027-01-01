# 16.3.10 (local integrability and the endpoint estimates)

**Label:** 16.3.10 (local integrability and the endpoint estimates)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L380)

Use left Haar measure and $(k*f)(x)=\int k(y)f(y^{-1}x)\,dy$. For $f\in C_c(G)$, on each compact set of $x$ the integration is confined to a compact set of $y$. Local integrability gives absolute convergence and continuity by uniform continuity on these compact sets.

For $q=\infty$, evaluating at the identity gives $|\int k(y)f(y^{-1})\,dy|\leq C\|f\|_\infty$. Inversion permutes $C_c(G)$ isometrically. Thus integration against $k$ extends to a bounded functional on $C_0(G)$, whose representing measure has variation at most $C$. Local uniqueness identifies it with $k\,dy$, giving $\|k\|_1\leq C$.

For $q=1$, choose nonnegative $v_i\in C_c(G)$ of integral one supported in neighborhoods shrinking to the identity. Then $\|k*v_i\|_1\leq C$. For $g\in C_c(G)$, Fubini and left invariance give $\int(k*v_i)(x)g(x)\,dx=\int k(y)\int v_i(z)g(yz)\,dz\,dy$. The inner averages converge uniformly to $g(y)$ on a common compact support, so the limit is $\int kg$. Hence $|\int kg|\leq C\|g\|_\infty$, and the same measure argument proves $k\in L^1$. A neighborhood-directed net covers groups lacking a countable neighborhood base.
