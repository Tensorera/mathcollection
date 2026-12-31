# GTM023 · Chapter VI · §3 · 6.8. The exact triangle.

[Source, lines 48–125](../../../../ConvertedLatex%28EN%29/GTM023/chapters/ch06-s03-centering-3-differential-spaces-and-differential-algebras.tex#L48) · [Embedded verification, line 125](../../../../ConvertedLatex%28EN%29/GTM023/chapters/ch06-s03-centering-3-differential-spaces-and-differential-algebras.tex#L125)

**Status:** Solved

Write the short exact sequence as $0\to F\xrightarrow{i}E\xrightarrow{p}G\to0$ and the differentials as $d$. The construction at lines 112–125 uses a changed symbol for the differential. For a cycle $z\in G$ choose $y\in E$ with $py=z$. Then $pdy=0$, so $dy=ix$ for a unique $x\in F$. Since $idx=d^2y=0$, injectivity gives $dx=0$. Define $\chi[z]=[x]$.

Replacing $y$ by $y+iu$ replaces $x$ by $x+du$. If $z$ is replaced by $z+dv$, choose a lift $w$ of $v$ and use $y+dw$ as the new lift. Its differential is unchanged. This proves independence of both choices. Taking linear combinations of lifts proves linearity.

At $H(G)$, a cycle lifted from a cycle has connecting class zero. Conversely if $x=du$, then $y-iu$ is a cycle lifting $z$, so $\ker\chi=\operatorname{Im}p_\#$. At $H(F)$, $ix=dy$ gives $i_\#\chi=0$. Conversely if $x$ is a cycle with $ix=dy$, then $py$ is a cycle and $\chi[py]=[x]$. Thus $\ker i_\#=\operatorname{Im}\chi$.

For completeness, at $H(E)$ we have $p_\#i_\#=0$. If $y$ is a cycle with $py=dv$, lift $v$ to $w$. Then $y-dw=iu$ for some $u$, and $idu=d(y-dw)=0$ implies $du=0$. Hence $[y]=i_\#[u]$, completing exactness.
