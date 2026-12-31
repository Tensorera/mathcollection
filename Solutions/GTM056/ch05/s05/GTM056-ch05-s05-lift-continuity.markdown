# Theorem 5.1, continuity of the constructed lifting

**Label:** Theorem 5.1, continuity of the constructed lifting

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s05-lifting-of-arbitrary-maps-to-a-covering-space.tex#L48)

**Status:** Solved

Let $W$ be the sheet over $U'$ containing $\tilde\varphi(y)$, and choose the elementary neighborhood $U''\subseteq p(U\cap W)$ as in the proof. Since $p|_W$ is a homeomorphism onto $U'$, the set $W''=(p|_W)^{-1}(U'')$ is arcwise connected and lies in $U\cap W$. It is exactly the sheet over $U''$ containing $\tilde\varphi(y)$, because distinct sheets over $U'$ are disjoint and relatively clopen.

For $z\in V$ choose a path $b$ in $V$ from $y$ to $z$. In the construction of $\tilde\varphi(z)$ use a path from the original base point to $y$, followed by $b$. The first lifted part ends at $\tilde\varphi(y)$. The second projects to $\varphi b$, entirely inside $U''$, so uniqueness of path lifting identifies it with $(p|_{W''})^{-1}\varphi b$. Its endpoint lies in $W''\subseteq U$. By the already established independence of path choice, this endpoint is $\tilde\varphi(z)$. Therefore $\tilde\varphi(V)\subseteq U$, proving continuity.
