# Chapter 17 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L248-L258)

**Status:** Solved

(i) Submultiplicativity gives $\|L_{(a)}x\|,\|R_{(a)}x\|\le\|a\|\|x\|$, and both maps are linear. Associativity gives $L_{(a)}R_{(b)}=R_{(b)}L_{(a)}$. In a unital algebra, if $T$ commutes with all left multiplications then $Tx=TL_{(x)}1=L_{(x)}T1=xT1$. Thus $T=R_{(T1)}$, and evaluation at one proves uniqueness. If it commutes with all right multiplications, $Tx=TR_{(x)}1=R_{(x)}T1=(T1)x$, giving the converse commutant description.

(ii) The map $a\mapsto L_{(a)}$ is linear, sends one to the identity and satisfies $L_{(a)}L_{(b)}=L_{(ab)}$. With the book's normalized unit, testing on $1$ gives $\|L_{(a)}\|\ge\|a\|$, so equality holds. If $L_{(a)}$ is invertible, its inverse commutes with all right multiplications, hence is $L_{(b)}$ by (i). The two inverse equations give $ab=ba=1$. The converse follows by using $L_{(a^{-1})}$. Apply this to $z1-a$ to get exact equality of spectra. Problem T now gives $f(L_{(a)})=L_{(f(a))}$.

Right multiplication is likewise an isometric unital linear embedding, with $R_{(a)}R_{(b)}=R_{(ba)}$, so it is an algebra anti-isomorphism onto its image. Its inverse and spectrum assertions follow by the interchanged commutant argument. In particular $R_{R_{(a)}}(z)=R_{(R_a(z))}$, where the outer resolvent is that of the operator. Moving the bounded linear right-multiplication embedding through the contour integral yields $f(R_{(a)})=R_{(f(a))}$. The phrase about a neighborhood of $a$ in the question must refer to an open complex neighborhood of $\sigma(a)$, as required for the functional calculus.
