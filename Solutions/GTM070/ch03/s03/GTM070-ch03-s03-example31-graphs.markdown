# Example 3.1. Further graph diagrams and cycle bases

**Label:** Example 3.1. Further graph diagrams and cycle bases

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s03-homology-of-finite-graphs.tex#L186)

Use $[ab]$ for the edge from $a$ to $b$, with $[ba]=-[ab]$. Three examples are

```text
    b             a-----b            b     d
   / \            |\    |           / \   / \
  a---c           |  \  |          a---c---e
                  |    \|
                  d-----c
```

For the triangle the basis is $[ab]+[bc]+[ca]$. For the square with diagonal $ac$ take $[ab]+[bc]+[ca]$ and $[ac]+[cd]+[da]$. For the two triangles meeting at $c$ take $[ab]+[bc]+[ca]$ and $[cd]+[de]+[ec]$.

In the first graph remove $ab$, in the second remove $ab,cd$, and in the third remove $ab,de$. Each remaining graph is a tree. Each displayed cycle has coefficient one on its own removed edge and zero on the other removed edges. Thus their coefficients detect independence, and subtracting the appropriate multiples from any cycle leaves a cycle supported on a tree. Such a cycle vanishes by removing leaves successively. This establishes spanning over the integers as well as independence.
