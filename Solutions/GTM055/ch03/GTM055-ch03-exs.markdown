# Chapter 3 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L181-L185)

**Status:** Solved

**(i)** First let $E_1,\ldots,E_n\in\mathcal U$ and put $D=\bigcap_i E_i$. Adjoining $D$ preserves the finite intersection property because every new finite intersection involving $D$ is already a finite intersection of original members. By maximality $D\in\mathcal U$. Also $X\in\mathcal U$ by the same adjoining argument. Now if $A$ meets every member, it meets every finite intersection of members by the closure just proved. Thus $\mathcal U\cup\{A\}$ has the finite intersection property, forcing $A\in\mathcal U$. In particular every superset of a member is a member.

**(ii)** In a compact space each ultrafilter has an adherent point by [Problem Q(iii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L169). Conversely suppose all ultrafilters have adherent points. Given any nonempty family $\mathcal F$ with the finite intersection property, partially order the families with that property containing $\mathcal F$ by inclusion. The set is nonempty, and the union of any nonempty chain still has the property because each finite selection belongs to one chain member. The empty chain is bounded by $\mathcal F$. Zorn's lemma supplies a maximal extension $\mathcal U$, an ultrafilter. Its adherent point belongs to the closure of every member of $\mathcal F$. Problem Q(iii) now yields compactness.
