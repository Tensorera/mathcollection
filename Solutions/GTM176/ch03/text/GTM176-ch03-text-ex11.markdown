# GTM176 · Exercise 3.11

- **Statement:** [ch03-s05-invariant-metrics-on-lie-groups.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s05-invariant-metrics-on-lie-groups.tex)
- **Status:** Solved

**(a)** Let $g$ be left-invariant, $X,Y\in\mathfrak g$. Then $g_\varphi(X_\varphi,Y_\varphi)=g_\varphi(d(L_\varphi)_ eX_e,d(L_\varphi)_ eY_e)=(L_\varphi^\ast g)_ e(X_e,Y_e)=g_e(X_e,Y_e)$, a constant. Conversely, suppose that $g(X,Y)$ is constant for all $X,Y\in\mathfrak g$. For $\varphi,\psi\in G$, $(L_\varphi^\ast g)_ \psi(X_\psi,Y_\psi)=g_{\varphi\psi}(X_{\varphi\psi},Y_{\varphi\psi})=g_\psi(X_\psi,Y_\psi)$. As every vector at $\psi$ is the value of a left-invariant field, $L_\varphi^\ast g=g$.

**(b)** *Injective:* a left-invariant metric satisfies $g_\varphi=(L_{\varphi^{-1}})^\ast g_e$, so it is determined by $g_e$. *Surjective:* given an inner product $\langle\cdot,\cdot\rangle$ on $\mathfrak g\cong T_eG$, define $g_\varphi(v,w)=\langle d(L_{\varphi^{-1}})v,d(L_{\varphi^{-1}})w\rangle$. It is an inner product at each point. For a basis $(X_i)$ of $\mathfrak g$, a smooth global frame, $g(X_i,X_j)=\langle X_i,X_j\rangle$ are constants, so $g$ is smooth, and by (a) it is left-invariant; and $g_e=\langle\cdot,\cdot\rangle$. $\blacksquare$
