# GTM176 · Problem 5-11

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

Let $(M,g)$ be one of the three spaces and $G$ the corresponding group. $G$ acts isometrically and effectively (an element of $E(n)$ acting trivially is the identity; a linear map which is the identity on $\mathbb S^n(R)$ or $\mathbb H^n(R)$ is the identity, because these sets span). So $G\subseteq\mathop{\mathrm{Iso}}(M,g)$. And $G$ is transitive on orthonormal frames (Problem 3-1, Propositions 3.2 and 3.9).

**(a)** Let $\varphi\in\mathop{\mathrm{Iso}}(M,g)$, let $p\in M$ and $(b_i)$ an orthonormal basis of $T_pM$. $(d\varphi_pb_i)$ is an orthonormal basis of $T_{\varphi(p)}M$, so there is $\psi\in G$ with $\psi(p)=\varphi(p)$ and $d\psi_pb_i=d\varphi_pb_i$. By Proposition 5.22, $\varphi=\psi$ ($M$ is connected for $n\ge1$, except that $\mathbb S^0$ is excluded). So $\mathop{\mathrm{Iso}}(M,g)=G$.

**(b)** The map $\mathop{\mathrm{Iso}}_ p(M,g)\to O(T_pM)\cong O(n)$, $\varphi\mapsto d\varphi_p$, is a homomorphism; it is injective by Proposition 5.22, and surjective by the frame-homogeneity: for $A\in O(T_pM)$ there is $\varphi\in G$ taking $(b_i)$ at $p$ to $(Ab_i)$ at $p$.

**(c)** Let $\varphi:U\to M$ be a local isometry, $p\in U$. As in (a) there is $\psi\in\mathop{\mathrm{Iso}}(M,g)$ with $\psi(p)=\varphi(p)$, $d\psi_p=d\varphi_p$. Proposition 5.22 for the local isometries $\varphi$ and $\psi|_ U$ of the connected Riemannian manifold $U$ gives $\varphi=\psi|_ U$. $\blacksquare$
