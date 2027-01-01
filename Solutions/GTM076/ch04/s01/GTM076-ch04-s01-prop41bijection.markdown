# Proposition 4.1, bijectivity of F

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch04-s01-injective-sheaves.tex#L38)

**Label:** Proposition 4.1, bijectivity of F

**Status:** Solved

Given a family $u_x:\mathcal G_x\to I_x$ of $\mathcal O_{X,x}$-linear maps, define $\theta_U(s)=(u_x(s_x))_{x\in U}$ for every open $U$. This is $\mathcal O_X(U)$-linear by the coordinatewise scalar action. The formulas commute with restriction, so they give a sheaf morphism. Projecting the germ of $\theta_U(s)$ at $x$ to its $x$-coordinate gives $u_x(s_x)$. Every germ has a representative, so $F(\theta)=(u_x)_x$.

Conversely, for a given sheaf morphism $\theta$, applying the construction to $p_{\langle x\rangle}\theta_x$ recovers the $x$-coordinate of $\theta_U(s)$ for every $x\in U$. All coordinates agree, so it recovers $\theta$. This gives the desired inverse and preserves addition. In particular taking the individual inclusions $\mathcal F_x\hookrightarrow I_x$ produces a monomorphism of sheaves, since a section whose every germ is zero vanishes.
