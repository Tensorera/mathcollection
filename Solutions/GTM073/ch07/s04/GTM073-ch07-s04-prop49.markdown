# Proposition 4.9.

**Label:** Proposition 4.9.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch07-s02-ss04-decomposition-of-a-single-linear-transformation-and-similarity.tex#L182-L222)

Let $R=K[x]$ and $F=\bigoplus_i Ru_i$. Give $K^n$ the action of $x$ by row multiplication by $A$. The map $\pi:F\to K^n$ taking $u_i$ to the standard vector $e_i$ is $R$-linear and onto. Define $\psi(u_i)=xu_i-\sum_j a_{ij}u_j$. Its matrix is $xI-A$ and $\pi\psi=0$.

Modulo $\operatorname{im}\psi$, one has $xu_i\equiv\sum_j a_{ij}u_j$. Iteration gives $x^tu_i\equiv\sum_j(A^t)_{ij}u_j$ for every integer $t\ge0$, where here $A^t$ denotes a power. Thus every class has a constant-coefficient representative $\sum_j k_ju_j$. If its image under $\pi$ vanishes, independence of the $e_j$ forces every $k_j=0$. Hence $\ker\pi=\operatorname{im}\psi$ and $\operatorname{coker}\psi\cong K^n$.

Smith reduction over $R$ gives monic diagonal factors in divisibility order. The determinant of $xI-A$ has leading term $x^n$, so none is zero. Writing the factors as $f_i$ gives $K^n\cong\bigoplus_i R/(f_i)$. Unit factors contribute zero. For each remaining summand the class of $1$ is a generator with annihilator $(f_i)$, so its restricted minimal polynomial is $f_i$. Uniqueness in Theorem 4.2 identifies these nonconstant factors as the invariant factors of $A$.

The induction display in the source should have $k_{jr}$ in the coefficient of $u_r$, and the first image summand should be $K[x]f_1w_1$.
