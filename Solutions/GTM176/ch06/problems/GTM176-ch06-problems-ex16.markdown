# GTM176 · Problem 6-16

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**(a)** $E$ is defined on all of $T^\rho M$, as $M$ is complete, and smooth. For $(x,v)\in T^\rho M$, $|v|\lt \rho\le\mathop{\mathrm{inj}}(x)$, so $\exp_x$ is a diffeomorphism from $B_\rho(0)\subseteq T_xM$ onto the geodesic ball $B_\rho(x)$ and $d_g(x,\exp_xv)=|v|\lt \rho$. So $E$ maps into $D^\rho$.

*Injective:* $E(x,v)=E(x',v')$ implies $x=x'$ and $\exp_xv=\exp_xv'$, so $v=v'$. *Surjective:* if $d_g(p,q)\lt \rho$, then $q$ is in the geodesic ball $B_\rho(p)$, so $q=\exp_pv$ with $|v|\lt \rho$. *Local diffeomorphism:* in a local trivialization $dE_{(x,v)}$ has the form $\begin{pmatrix}\mathrm{Id}&0\cr  \ast &d(\exp_x)_ v\end{pmatrix}$, and $d(\exp_x)_ v$ is invertible. So $E$ is a bijective local diffeomorphism from the open set $T^\rho M$ onto the open set $D^\rho$, a diffeomorphism.

**(b)** For $b\in B$, $(F(b),G(b))\in D^\rho$. Let $(F(b),V(b))=E^{-1}(F(b),G(b))$; $V(b)\in T_{F(b)}M$ depends continuously on $b$ and $\exp_{F(b)}V(b)=G(b)$. Define $H:B\times[0,1]\to M$, $H(b,t)=\exp_{F(b)}(tV(b))$. It is continuous, $H(b,0)=F(b)$, $H(b,1)=G(b)$. $\blacksquare$
