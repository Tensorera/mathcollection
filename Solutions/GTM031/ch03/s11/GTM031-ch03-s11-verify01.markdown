# Chapter III, §11, verification of the displayed Jordan matrix

**Label:** Chapter III, §11, verification of the displayed Jordan matrix

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-ex03-exercises.tex#L386)

**Status:** Solved

Let $P$ be the displayed change-of-basis matrix with rows $p_1=(0,-1,1)$, $p_2=(0,-1,0)$ and $p_3=(1,0,-3)$. Its determinant is $1$. For the displayed matrix $A$, direct multiplication gives

```math
 p_1A=(0,-1,1)=p_1,\quad p_2A=(1,0,-3)=p_3,\quad p_3A=(2,1,-6)=-p_2+2p_3.
```

Hence $PA=JP$ for $J=\begin{pmatrix}1&0&0\\0&0&1\\0&-1&2\end{pmatrix}$. Since $P$ is invertible, $PAP^{-1}=J$, establishing the displayed identity.
