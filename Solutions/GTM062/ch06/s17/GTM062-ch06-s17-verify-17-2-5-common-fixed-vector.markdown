# 17.2.5. Theorem. (ii) Common fixed vectors and the invariant flag.

**Label:** 17.2.5. Theorem. (ii) Common fixed vectors and the invariant flag.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L88)

**Status:** Solved

Let $H$ be a nilpotent group of unipotent rational matrices on a finite-dimensional rational vector space. Any invariant subspace or quotient again has unipotent action, since $(h-I)^n=0$ passes to restrictions and quotients.

Consider a nonzero irreducible factor $U$ in an unrefinable invariant chain. We show its action is trivial. Let $K$ be the image of $H$ on $U$. For any $z\in Z(K)$ the kernel of $z-I$ is nonzero by unipotence and invariant under $K$ by centrality. Irreducibility makes this kernel all of $U$, so $z=I$. Thus $Z(K)=1$. But $K$ is nilpotent as a quotient of $H$, and a nontrivial nilpotent group has nontrivial center. Therefore $K=1$. An irreducible nonzero space with trivial action has dimension one.

For the fixed-space step in the source's alternative induction, normality of $H'$ implies that if $u$ is fixed by $H'$, then $(uh)h'=u(hh'h^{-1})h=uh$ for $h\in H$, $h'\in H'$. Hence the fixed space is invariant under $H$. For commuting unipotent operators a common fixed vector can also be found by restricting successively to the nonzero kernel of a nonidentity operator minus $I$. Each such restriction reduces dimension and preserves the other operators until all act trivially.

An adapted rational basis for the invariant chain now makes the matrices upper triangular with all diagonal entries one, proving simultaneous rational unitriangularization.
