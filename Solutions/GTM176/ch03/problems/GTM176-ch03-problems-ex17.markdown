# GTM176 · Problem 3-17

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

**Action.** $(\varphi_1,\varphi_2)\cdot((\varphi_1',\varphi_2')\cdot\psi)=\varphi_1\varphi_1'\psi\varphi_2'^{-1}\varphi_2^{-1}=(\varphi_1\varphi_1',\varphi_2\varphi_2')\cdot\psi$. It is smooth. *Transitive:* $(\varphi,e)\cdot e=\varphi$. *Isotropy group of $e$:* $\varphi_1\varphi_2^{-1}=e$ if and only if $\varphi_1=\varphi_2$; this is $\Delta$.

**Diagram.** The upper isomorphism is $(\varphi,\varphi)\leftrightarrow\varphi$, the lower one is induced by $T_eG\cong\mathfrak g$. The element $(\varphi,\varphi)$ acts on $G$ by the conjugation $C_\varphi(\psi)=\varphi\psi\varphi^{-1}$. So $I_e(\varphi,\varphi)=d(C_\varphi)_ e$, which under $T_eG\cong\mathfrak g$ is $\mathrm{Ad}(\varphi)$ by definition. So the diagram commutes.

**Theorem 3.14.** A Riemannian metric on $G$ is invariant under the action of $G\times G$ if and only if it is invariant under all $L_{\varphi_1}\circ R_{\varphi_2^{-1}}$, i.e. bi-invariant. By Theorem 3.17 for the homogeneous $(G\times G)$-space $G$, such a metric exists if and only if $I_e(\Delta)$ has compact closure in $GL(T_eG)$. By the diagram this means that $\mathrm{Ad}(G)$ has compact closure in $GL(\mathfrak g)$. $\blacksquare$
