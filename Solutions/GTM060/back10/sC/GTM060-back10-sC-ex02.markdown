# GTM060 · App. 10 C, 2

- **Statement:** [back10-ss03-c-the-effect-of-symmetries-on-the-multiplicity-of-the-spectrum.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back10-ss03-c-the-effect-of-symmetries-on-the-multiplicity-of-the-spectrum.tex)
- **Status:** Solved
- **Statement issue:** the printed numbers 8, 6, 4, 2, 1 of independent oscillations are wrong: the five types give systems of 3, 3, 2, 1 and 1 independent oscillations, the dimensions of the irreducible representations of the group; 8, 6, 4 may be numbers of (dependent) oscillations obtained by rotations

Let $G$ be the group of 24 rotations of the cube. It acts orthogonally on the configuration space, and each eigenspace of the potential energy is invariant. An invariant space is the orthogonal sum of irreducible ones (spaces without proper invariant subspaces), and for a system in general position with the symmetry $G$ each eigenspace is irreducible. So the types of characteristic oscillations correspond to the irreducible real representations of $G$.

**The group.** $G$ is isomorphic to the group $S_4$ of permutations of the four diagonals of the cube. It has five classes of conjugate elements: the identity (1), rotations by $\pm90^\circ$ about the axes through the centres of faces (6), by $180^\circ$ about the same axes (3), by $\pm120^\circ$ about the diagonals (8), by $180^\circ$ about the axes through the midpoints of edges (6).

**Five irreducible representations.**
1. $E_1$, dimension 1: all rotations act as $+1$. The oscillation is completely symmetric.
2. $E_1'$, dimension 1: the sign of the permutation of the diagonals. The rotations by $\pm90^\circ$ and by $180^\circ$ about the edge axes act as $-1$, the others as $+1$.
3. $E_2$, dimension 2: $G$ permutes the three axes of the cube through the centres of faces; this gives a homomorphism onto $S_3$, the group of the regular triangle, acting on the plane $\lbrace \sum x_i=0\rbrace$ in $\mathbb R^3$. The rotations by $180^\circ$ about the face axes act as the identity. From one oscillation of a suitable form one obtains three, with zero sum, two of them independent.
4. $E_3$, dimension 3: $G$ acts on $\mathbb R^3$ by the rotations of the cube themselves (the oscillations behave as vectors).
5. $E_3'=E_3\otimes E_1'$, dimension 3: the same operators multiplied by the sign. It is the action of $S_4$ on $\lbrace \sum x_i=0\rbrace \subset\mathbb R^4$ by permutations (up to equivalence), i.e. the action by permutations of the diagonals.

*Irreducibility.* The characters on the classes (in the above order) are

```math
\begin{array}{c|ccccc}&1&6&3&8&6\\\hline E_1&1&1&1&1&1\\E_1'&1&-1&1&1&-1\\E_2&2&0&2&-1&0\\E_3&3&1&-1&0&-1\\E_3'&3&-1&-1&0&1\end{array}
```

For each row the sum of (number of elements)·(character)$^2$ is $24$: $24$; $24$; $4+12+8=24$; $9+6+3+6=24$; the same. So each is irreducible over $\mathbb C$, and different rows are inequivalent. The sum of the squares of the dimensions is $1+1+4+9+9=24$, the order of the group, so there are no others. All are real.

**Answer.** The characteristic oscillations are of five types, with multiplicities of the frequency (numbers of independent oscillations obtained from one by rotations, in a system of general form) equal to $1,1,2,3,3$. An oscillation of the first type is entirely symmetric; one of the second type changes sign under the rotations by $90^\circ$. Rotations of one oscillation cannot give more than three independent ones, since they all lie in an irreducible eigenspace of dimension at most $3$. For example for type $E_3$ an oscillation directed along a face axis gives $6$ vectors ($\pm$ along three axes), one directed along a diagonal gives $8$, but only $3$ of them are independent. So the numbers in the printed answer cannot be numbers of independent oscillations. $\blacksquare$
