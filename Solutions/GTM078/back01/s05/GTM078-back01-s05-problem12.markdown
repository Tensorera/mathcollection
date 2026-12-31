# Recent Developments and Open Problems §5 Problem 12 (Krauss and Clark)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s05-structure-theory.tex#L19)

**Label:** Recent Developments and Open Problems §5 Problem 12 (Krauss and Clark)

**Status:** Solved

An internal congruence criterion answers the three versions uniformly. For each version let $C$ denote the required kind of quotient, respectively directly indecomposable, subdirectly irreducible, or simple, using the book's conventions on trivial factors. The varieties sought are precisely those for which every $A\in V$ admits a nonempty family $X\subseteq\operatorname{Con}A$ satisfying the following four conditions.

1. $\bigcap X=\Delta$ and $A/\theta$ has property $C$ for every $\theta\in X$.
2. Regard $X$ as a subset of the cube $2^{A\times A}$ by characteristic functions of congruences. It is closed in that cube.
3. For $a,b\in A$ put $E(a,b)=\{\theta\in X:(a,b)\in\theta\}$. For every finite Boolean combination $N$ of such sets and all $u,v\in A$, some $w\in A$ satisfies $(w,u)\in\bigcap N$ and $(w,v)\in\bigcap(X\setminus N)$, with empty intersection understood as $\nabla$.
4. The quotient condition in (1) can be tested entirely in intervals $[\theta,\nabla]$. For the simple version there is no element strictly between the endpoints. For the nontrivial subdirectly irreducible version the interval has a least element strictly above $\theta$. For the directly indecomposable version there are no $\alpha,\beta>\theta$ with $\alpha\cap\beta=\theta$ and $\alpha\circ\beta=\nabla$. This last reformulation follows from congruence correspondence and the direct-product criterion. Include the singleton case whenever admitted in $C$.

To prove necessity, take a Boolean product representation on a Boolean space $Y$, and map $y$ to the kernel $\theta_y$ of its coordinate projection. The inverse image of each coordinate cylinder in $2^{A\times A}$ is an equalizer or its complement and is clopen. The kernel map is therefore continuous. Its image $X$ is compact, hence closed in the Hausdorff cube. The projections are onto, so $A/\theta_y$ is the corresponding factor. Their kernels intersect in equality. The preimage of any $N$ in (3) is clopen in $Y$, and patching there supplies $w$. Repeated kernels cause no problem because these preimages are unions of entire fibers of the kernel map.

Conversely a closed $X$ is a compact zero-dimensional Hausdorff space. The natural map $A\to\prod_{\theta\in X}A/\theta$ is injective and subdirect by (1). Its equalizers are the clopen sets $E(a,b)$. Every clopen subset of $X$ is a finite Boolean combination of these sets, since the finite coordinate cylinders form a basis and a clopen is compact. Condition (3) is exactly the required patching assertion for this embedding. Thus it is a Boolean product of the prescribed factors. This gives necessary and sufficient tests using only the congruences of each member, without requiring a prior Boolean product representation.
