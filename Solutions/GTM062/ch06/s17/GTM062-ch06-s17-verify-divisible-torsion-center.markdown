# Torsion elements of a divisible nilpotent group are central.

**Label:** Torsion elements of a divisible nilpotent group are central.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss03-torsion-free-nilpotent-groups.tex#L102)

**Status:** Solved

Induct on the nilpotency class of the divisible group $G$. The abelian case is immediate. Let $g^m=1$ with $m>0$. The quotient $G/Z(G)$ is divisible because roots can be lifted and then projected. It has smaller class. By induction the image of $g$ is central there, so $g\in\zeta_2G$.

Consequently $[g,x]$ is central for every $x\in G$. The commutator product identities now give $[g,x^m]=[g,x]^m=[g^m,x]=1$. Since every element of $G$ is an $m$th power, $g$ commutes with all of $G$. Thus every torsion element is central.

For an explicit obstruction to embedding, the dihedral group of order eight is a nilpotent group because it is a finite $2$-group. It has noncentral elements of finite order. An embedding into a divisible nilpotent group would make their images central, forcing those elements to commute with the entire original group. This is impossible.
