# Lemma 16.43. — Extending the multiplication graph

**Label:** Lemma 16.43.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L548)

**Status:** Solved

Suppose $f$ witnesses $\pi(x,y,z)$. Define $g=\operatorname{Op}(f,(Uy,z+x))$. By 16.20, $\Omega Uy$. In particular $Uy\notin Uy$, so $Uy$ is outside the old domain $Uy$. The new pair therefore creates no conflict with functionality and changes the domain to $U(Uy)$. The initial pair $(0,0)$ remains in the graph and the new terminal pair is $(Uy,z+x)$.

If $r\in Uy$, either $r\in y$ and the required successor pair already belongs to $f$, or $r=y$. In the latter case the old output is $z$ and the required successor pair is precisely the newly adjoined $(Uy,z+x)$. These are all recursion inputs. By 16.30, $Bg\wedge Dg$ follows from $Bf\wedge Df$. Hence $g$ satisfies every witness requirement of $\pi(x,Uy,z+x)$.
