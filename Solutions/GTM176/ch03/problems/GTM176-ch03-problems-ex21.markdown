# GTM176 · Problem 3-21

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** "$M$" in "acting on $M$" should be $\widetilde M$

$\pi_i$ is a Riemannian covering, $\widetilde M$ is simply connected, and by Proposition 2.32 it is normal with covering automorphism group $\Gamma_i$: the fibers of $\pi_i$ are the $\Gamma_i$-orbits, and a covering automorphism is determined by the image of one point.

**If $\Gamma_2=\varphi\Gamma_1\varphi^{-1}$** with $\varphi\in\mathop{\mathrm{Iso}}(\widetilde M,\widetilde g)$: $\varphi$ takes the orbit $\Gamma_1x$ to $\varphi\Gamma_1x=\Gamma_2\varphi(x)$. So it induces a bijection $\Phi:M_1\to M_2$ with $\Phi\circ\pi_1=\pi_2\circ\varphi$. As $\pi_1,\pi_2$ are local isometries and $\varphi$ is an isometry, $\Phi$ and $\Phi^{-1}$ are local isometries. So $\Phi$ is an isometry.

**If $\Phi:M_1\to M_2$ is an isometry:** $\Phi\circ\pi_1:\widetilde M\to M_2$ is a covering map by a simply connected space. By the lifting criterion there is a lift $\varphi:\widetilde M\to\widetilde M$ with $\pi_2\circ\varphi=\Phi\circ\pi_1$, and similarly a lift $\psi$ of $\Phi^{-1}\circ\pi_2$ with $\pi_1\circ\psi=\Phi^{-1}\circ\pi_2$, chosen so that $\psi(\varphi(x_0))=x_0$. Then $\psi\circ\varphi$ is a lift of $\pi_1$ through $\pi_1$ fixing $x_0$, so it is the identity; similarly $\varphi\circ\psi=\mathrm{Id}$. So $\varphi$ is a homeomorphism, and as $\pi_2\circ\varphi=\Phi\circ\pi_1$ with local isometries, $\varphi$ is a local isometry, hence an isometry of $\widetilde M$.

For $\gamma\in\Gamma_1$: $\pi_2\circ(\varphi\gamma\varphi^{-1})=\Phi\pi_1\gamma\varphi^{-1}=\Phi\pi_1\varphi^{-1}=\pi_2$. So $\varphi\gamma\varphi^{-1}$ is an automorphism of $\pi_2$, i.e. an element of $\Gamma_2$. So $\varphi\Gamma_1\varphi^{-1}\subseteq\Gamma_2$, and by symmetry $\varphi^{-1}\Gamma_2\varphi\subseteq\Gamma_1$. So $\Gamma_2=\varphi\Gamma_1\varphi^{-1}$. $\blacksquare$
