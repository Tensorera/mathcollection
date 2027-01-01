# 4.2.10

**Label:** 4.2.10 — verification that H is a subgroup

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s07-structure-of-finitely-generated-abelian-groups.tex#L20-L22)

Let $H=\{x\in G:ax\in\langle g_1\rangle\text{ for some integer }a>0\}$. It contains zero. For $x,y\in H$ choose positive integers $a,b$ witnessing their membership. Then $ab(x-y)=b(ax)-a(by)\in\langle g_1\rangle$, proving closure under subtraction and hence the subgroup property.

If $m\ne0$ and $mx\in H$, some $a>0$ satisfies $amx\in\langle g_1\rangle$. Taking the negative when necessary gives $a|m|x\in\langle g_1\rangle$, whence $x\in H$. Thus $m(x+H)=0$ implies $x+H=0$, so $G/H$ is torsion-free.
