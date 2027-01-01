# 15.

**Label:** 15.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex08-exercises.tex#L99)

Write $a=(1234567)$ and $b=(26)(34)$. Consider the following seven triples of letters, obtained by cyclically shifting $\{1,5,7\}$ under $a$:

$$157,\quad126,\quad237,\quad134,\quad245,\quad356,\quad467.$$

Here a string denotes the unordered triple of its digits. The permutation $a$ preserves this family. The permutation $b$ fixes $157,126,134$ and interchanges $237$ with $467$ and $245$ with $356$. Thus $G$ preserves the family.

To bound its order, identify the letters with the nonzero vectors of $\mathbf F_2^3$ by choosing $1=u$, $2=v$, $3=w$ as a basis and assigning $6=u+v$, $7=v+w$, $4=u+w$, $5=u+v+w$. The seven triples are exactly the triples $\{x,y,x+y\}$ of distinct nonzero vectors. Any permutation preserving the family extends by fixing zero to an additive bijection, since for distinct nonzero $x,y$ their sum is the unique third member of their triple. Equal vectors and zero satisfy additivity automatically. Therefore $G\le L=\operatorname{GL}_3(\mathbf F_2)$, whose order by counting ordered bases is $(8-1)(8-2)(8-4)=168$.

The element $a$ has order seven. With rightmost permutations applied first, $ab=(127)(356)$ has order three and $a^3b=(1465)(37)$ has order four. Thus $84=\operatorname{lcm}(7,3,4)$ divides $|G|$, leaving only $84$ and $168$.

We exclude index two in $L$. For distinct indices $i,j$, let $T_{ij}=I+E_{ij}$ be the elementary row-addition matrix. These matrices generate $L$ by Gaussian elimination, since over $\mathbf F_2$ a row interchange is a product of three row additions and no nontrivial row scaling is needed. For the third index $k$ distinct from $i,j$, direct multiplication gives $[T_{ik},T_{kj}]=T_{ij}$. Hence every generator belongs to $L'$, so $L'=L$. An index-two subgroup would give a nontrivial abelian quotient of $L$, which is impossible. Consequently $G=L$ and $|G|=\boxed{168}$.
