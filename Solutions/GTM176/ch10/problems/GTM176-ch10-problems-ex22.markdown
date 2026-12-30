# GTM176 · Problem 10-22

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $\dim M\ge1$

$M$ is compact, so $t_{\rm cut}(p,v)\le\mathop{\mathrm{diam}}M\lt \infty$ for all unit $v\in T_pM$, and $v\mapsto t_{\rm cut}(p,v)=:c(v)$ is continuous and positive (Theorem 10.33). Let $D=\lbrace tv:|v|=1,0\le t\le c(v)\rbrace =\overline{\mathrm{ID}(p)}$, a compact set. By Theorem 10.34 $\exp_p:D\to M$ is surjective, it is injective on $\mathrm{ID}(p)=\lbrace t\lt c(v)\rbrace$ with image $M\setminus C$, and it takes $\partial D=\lbrace t=c(v)\rbrace$ onto $C$. As $D$ is compact and $M$ Hausdorff, $\exp_p|_ D$ is a quotient map, and so is its restriction $\pi:D\setminus\lbrace 0\rbrace \to M\setminus\lbrace p\rbrace$ to the open saturated set $D\setminus\lbrace 0\rbrace$ ($p\notin C$).

Define $h:(D\setminus\lbrace 0\rbrace )\times[0,1]\to D\setminus\lbrace 0\rbrace$, $h(tv,s)=\big((1-s)t+s\thinspace c(v)\big)v$. It is continuous, $h(\cdot,0)=\mathrm{Id}$, $h(\cdot,1)$ has values in $\partial D$, and $h(\cdot,s)$ is the identity on $\partial D$. If $\pi(x)=\pi(y)$ with $x\neq y$, then $x,y\in\partial D$, so $\pi(h(x,s))=\pi(x)=\pi(y)=\pi(h(y,s))$. So there is a map $H:(M\setminus\lbrace p\rbrace )\times[0,1]\to M\setminus\lbrace p\rbrace$ with $H(\pi(x),s)=\pi(h(x,s))$. It is continuous, because $\pi\times\mathrm{Id}_ {[0,1]}$ is a quotient map ($[0,1]$ is compact Hausdorff). $H(\cdot,0)=\mathrm{Id}$, $H(\cdot,1)$ maps into $C$, and $H(y,s)=y$ for $y\in C$. So $C$ is a strong deformation retract of $M\setminus\lbrace p\rbrace$; in particular the inclusion $C\hookrightarrow M\setminus\lbrace p\rbrace$ is a homotopy equivalence. $\blacksquare$
