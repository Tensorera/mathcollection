# Chapter 2 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L195) · [Tensor product universal property](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L467)

**Status:** Solved

For coordinate columns $x,y$ the map $(x,y)\mapsto xy^{\mathsf T}$ is complex bilinear, since its entries are $x_i y_j$ with no conjugation. It therefore induces a unique linear map $L:\mathbb C^m\otimes\mathbb C^n\to\mathbb C_{m,n}$ with $L(x\otimes y)=xy^{\mathsf T}$.

Let $e_i,f_j$ be the respective standard basis vectors. Define $R(A)=\sum_{i,j}a_{ij}e_i\otimes f_j$. Since $L(e_i\otimes f_j)$ is the matrix unit $E_{ij}$, we have $LR(A)=A$. Conversely $RL(x\otimes y)=\sum_{i,j}x_i y_j e_i\otimes f_j=x\otimes y$ by bilinearity. Simple tensors span, so $RL$ is the identity. This identifies the two coordinate spaces by the stated natural map.
