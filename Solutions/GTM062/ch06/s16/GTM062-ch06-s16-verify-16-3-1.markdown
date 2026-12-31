# 16.3.1. Theorem (Kalužnin).

**Label:** 16.3.1. Theorem (Kalužnin).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L8)

**Status:** Solved

Write $G=G_0\ge\cdots\ge G_r=1$ for the normal series, where $r\ge1$, and let $\Phi$ be its stabilizer acting trivially on successive factors. Extend the notation by $G_i=1$ for $i\ge r$. Work in the semidirect product $G\rtimes\Phi$ inside the holomorph. Each $G_i$ is normal there because it is normal in $G$ and invariant under $\Phi$.

For $j\ge1$ put $\Phi_j=\{\alpha\in\Phi:[G_i,\alpha]\le G_{i+j}\text{ for every }i\ge0\}$. These are intersections of kernels of actions on the quotients $G_i/G_{i+j}$, hence normal subgroups of $\Phi$. We have $\Phi_1=\Phi$, $\Phi_{j+1}\le\Phi_j$ and $\Phi_r=1$, the last equality following from the action on $G_0/G_r=G$.

For $j,k\ge1$ and every $i$, the defining inclusions give

$$[[G_i,\Phi_j],\Phi_k]\le[G_{i+j},\Phi_k]\le G_{i+j+k},$$

$$[[\Phi_k,G_i],\Phi_j]\le[G_{i+k},\Phi_j]\le G_{i+j+k}.$$

The three-subgroup lemma modulo $G_{i+j+k}$ now gives $[[\Phi_j,\Phi_k],G_i]\le G_{i+j+k}$. Thus $[\Phi_j,\Phi_k]\le\Phi_{j+k}$. In particular $\gamma_j\Phi\le\Phi_j$ by induction, so $\gamma_r\Phi=1$ and $\Phi$ has class less than $r$.

For the second assertion set $D=[G,\Phi]$. Because $[G_i,G]\le G_i$ and $[G_i,\Phi]\le G_{i+1}$, we have

$$[[G_i,G],\Phi]\le G_{i+1},\qquad [[\Phi,G_i],G]\le G_{i+1}.$$

The three-subgroup lemma modulo $G_{i+1}$ yields $[G_i,D]\le G_{i+1}$. Also $D\le G_1$ by the defining action on $G/G_1$. Induction therefore gives $\gamma_jD\le G_j$ for all positive $j$. In particular $\gamma_rD=1$, proving the same class bound for $[G,\Phi]$.
