# GTM176 · Problem 4-11

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** in (b) $G$ must be connected. For the nonabelian group $G=\mathbb R\times S_3$ (or any nonabelian finite group) the torsion is zero

**(a)** Let $(E_i)$ be a basis of the Lie algebra $\mathfrak g$ of left-invariant fields, a smooth global frame for $TG$. By Lemma 4.10 there is a unique connection with $\Gamma_{ij}^k\equiv0$ in this frame, i.e. $\nabla_{E_i}E_j=0$ for all $i,j$: $\nabla_XY=X(Y^k)E_k$. A left-invariant field is $Y=Y^kE_k$ with constants $Y^k$, so $\nabla_XY=0$ for all $X$, i.e. $Y$ is parallel. Conversely a connection for which all left-invariant fields are parallel satisfies $\nabla_{E_i}E_j=0$. So it is unique.

**(b)** For $X,Y\in\mathfrak g$, $\tau(X,Y)=-[X,Y]$. As $\tau$ is a tensor and left-invariant fields span the tangent spaces, $\tau\equiv0$ if and only if $\mathfrak g$ is abelian. If $G$ is abelian, then $\mathfrak g$ is abelian ($\mathrm{Ad}$ is trivial, so $\mathrm{ad}=0$). If $G$ is connected and $\mathfrak g$ is abelian, then $\mathrm{Ad}(\exp X)=e^{\mathrm{ad}X}=\mathrm{Id}$, so $\exp X\exp Y\exp(-X)=\exp(\mathrm{Ad}(\exp X)Y)=\exp Y$; since $\exp(\mathfrak g)$ generates the connected group $G$, $G$ is abelian. $\blacksquare$
