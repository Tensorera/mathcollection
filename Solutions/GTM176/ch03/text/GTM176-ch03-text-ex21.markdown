# GTM176 · Exercise 3.21

- **Statement:** [ch03-s07-locally-homogeneous-riemannian-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s07-locally-homogeneous-riemannian-manifolds.tex)
- **Status:** Solved

Let $\widetilde M$ be homogeneous, $\pi:\widetilde M\to M$ a Riemannian covering, $p,q\in M$. Choose $\widetilde p\in\pi^{-1}(p)$, $\widetilde q\in\pi^{-1}(q)$, and an isometry $\varphi$ of $\widetilde M$ with $\varphi(\widetilde p)=\widetilde q$. There are neighborhoods $\widetilde U$ of $\widetilde p$ and $\widetilde V$ of $\widetilde q$ on which $\pi$ is an isometry onto open sets; shrinking $\widetilde U$ we may assume $\varphi(\widetilde U)\subseteq\widetilde V$. Then $\pi|_ {\widetilde V}\circ\varphi\circ(\pi|_ {\widetilde U})^{-1}$ is an isometry from the neighborhood $\pi(\widetilde U)$ of $p$ onto the neighborhood $\pi(\varphi(\widetilde U))$ of $q$, taking $p$ to $q$. So $M$ is locally homogeneous.

If $\widetilde M$ is frame-homogeneous and orthonormal bases $(b_i)$ of $T_pM$, $(c_i)$ of $T_qM$ are given, choose $\varphi$ so that $d\varphi$ takes the basis $(d\pi_{\widetilde p}^{-1}b_i)$ to $(d\pi_{\widetilde q}^{-1}c_i)$; both are orthonormal. Then the local isometry above takes $(b_i)$ to $(c_i)$. So $M$ is locally frame-homogeneous. $\blacksquare$
