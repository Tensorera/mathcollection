# 3.

**Label:** 3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex07-exercises.tex#L19-L27)

(a) Put $D=(H,K)$. For $a,h\in H$ and $k\in K$, Exercise 2 gives $a[h,k]a^{-1}=[ah,k][a,k]^{-1}\in D$. Thus conjugation by $H$ preserves $D$, with equality by applying the same inclusion to inverses. Since $[k,h]=[h,k]^{-1}$, we have $(K,H)=D$. Interchanging $H,K$ shows that $K$ also normalizes $D$. Their join therefore normalizes $D$.

(b) Assume every element of $H$ centralizes $G'$. Fix $g\in G$ and write $ghg^{-1}=d_hh$ for $h\in H$, where $d_h=[g,h]\in G'$. Each $d_h$ centralizes $H$. Moreover, conjugation by $g$ preserves $G'$, so $gHg^{-1}$ also centralizes $G'$. Since $d_h=(ghg^{-1})h^{-1}$, it follows that $d_h$ centralizes $G'$ as well. In particular the $d_h$ commute with one another. Hence for $h,k\in H$,

$$g[h,k]g^{-1}=[d_hh,d_kk]=[h,k].$$

Every generator of $H'$ is consequently central in $G$, proving $(H',G)=1$.

(c) If $H\triangleleft G$, then $[h,g]=h(gh^{-1}g^{-1})\in H$ for all $h\in H,g\in G$, so $(H,G)\le H$. Conversely this inclusion gives $ghg^{-1}=[g,h]h\in H$, since $[g,h]=[h,g]^{-1}$. Applying this to $g^{-1}$ as well gives normality.

(d) In $G/K$ the commutator of $hK$ and $gK$ equals $[h,g]K$. Thus every member of $H/K$ is central precisely when each $[h,g]$ belongs to $K$, equivalently when $(H,G)\le K$.
