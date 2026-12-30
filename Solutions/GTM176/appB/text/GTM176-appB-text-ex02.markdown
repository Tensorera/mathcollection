# GTM176 · Exercise B.2

- **Statement:** [ch12-s20-tensor-products.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s20-tensor-products.tex)
- **Status:** Solved

Let $\mathcal M$ be the space of multilinear maps $A:(V^\ast )^k\times V^l\to V$. Define $\Phi:\mathcal M\to T^{(k+1,l)}(V)$ by

```math
(\Phi A)(\omega^1,\dots,\omega^k,\omega^{k+1},v_1,\dots,v_l)=\omega^{k+1}\big(A(\omega^1,\dots,\omega^k,v_1,\dots,v_l)\big).
```

$\Phi A$ is multilinear, and $\Phi$ is linear. No basis is used in the definition.

*Injective:* if $\Phi A=0$, then for all arguments $\omega(A(\dots))=0$ for all $\omega\in V^\ast$, so $A(\dots)=0$.

*Surjective:* let $F\in T^{(k+1,l)}(V)$. For fixed $\omega^1,\dots,\omega^k,v_1,\dots,v_l$ the map $\omega\mapsto F(\omega^1,\dots,\omega^k,\omega,v_1,\dots,v_l)$ is an element of $V^{\ast \ast }$. $V$ is finite-dimensional, so there is a unique vector $A(\omega^1,\dots,v_l)\in V$ with $F(\dots,\omega,\dots)=\omega(A(\dots))$. By uniqueness $A$ is multilinear, and $\Phi A=F$. (Alternatively, the dimensions agree: both spaces have dimension $n^{k+l+1}$.) $\blacksquare$
