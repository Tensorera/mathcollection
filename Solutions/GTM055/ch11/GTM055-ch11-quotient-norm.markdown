# Chapter 11 · Quotient norm

**Label:** To check that the function defined in (7) has the other properties required of a norm is equally easy, and will be left as an exercise.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L305-L315)

**Status:** Solved

Put $q([x])=\inf_{z\in M}\|x+z\|$. Negation and translation by any member of $M$ permute $M$, proving equality of the two infima in (7) and independence of the representative. This is the distance to $M$, so its zero set is precisely the zero coset because $M$ is closed.

For $\lambda\ne0$, substitution $z=\lambda w$ gives $q([\lambda x])=\inf_{w\in M}|\lambda|\|x+w\|=|\lambda|q([x])$. The zero scalar case is immediate. For $u,v\in M$, $q([x+y])\le\|x+u+y+v\|\le\|x+u\|+\|y+v\|$. Taking the two independent infima proves the triangle inequality. Thus $q$ is a norm. Taking $z=0$ gives $q([x])\le\|x\|$, so the quotient projection is contractive.
