# XVIII.2, exceptional Lie algebra automorphisms

**Label:** XVIII.2, exceptional Lie algebra automorphisms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch18-from-lie-algebras-to-groups.tex#L62-L70)

Line 66 uses $\mathcal L(H)$ both for the whole Lie algebra and for a centralizer. Distinguish $\mathfrak h=\mathcal L(H)$ from $C=Z(\mathfrak h)\cap\mathcal L(H_u)$. The intended map is $s:\mathfrak h\to C$ annihilating $\mathcal J(H)=\mathcal L(H_u[H,H])$. Without the restriction on its image the assertion need not hold.

Since $C\subseteq\mathcal J(H)$, $s^2=0$. Thus $I+s$ is invertible with inverse $I-s$. Centrality of the image gives $[x+s(x),y+s(y)]=[x,y]$, while $s([x,y])=0$. Therefore $I+s$ preserves the bracket.

Suppose the automorphism is the differential of an algebraic group automorphism $\tau$. Let $Z=Z(H)\cap H_u$. In characteristic zero, connectedness of $H$ identifies $\mathcal L(Z)$ with $C$. The maps $H\to H/Z$ obtained by projecting $\tau$ and the identity have equal differentials, hence coincide. Indeed their equalizer is a closed subgroup with full Lie algebra, hence equals the connected group $H$. Thus $r(h)=h^{-1}\tau(h)$ lies in $Z$ and is a polynomial homomorphism by centrality. Its differential is $s$, which vanishes on $\mathcal L(H_u)$. Connectedness of the characteristic-zero unipotent group $H_u$ gives $r(H_u)=1$. The induced map from the linearly reductive group $H/H_u$ to a unipotent group is trivial. Consequently $\tau=I$ and $s=0$. This proves the claimed obstruction.
