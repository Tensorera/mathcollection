# Recent Developments and Open Problems §7 Problem 15

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s07-applications-to-model-theory.tex#L6-L21)

**Label:** Recent Developments and Open Problems §7 Problem 15

**Status:** Solved

A finite algebra $A$ has a discriminator formula exactly when every homomorphism $h:A^{|A|^3}\to A$ commutes with the discriminator, using the coordinatewise discriminator on the power. Thus for finite type this is a finite test on operation tables.

Let $D=\{(x,y,u,t(x,y,u)):x,y,u\in A\}$ be the discriminator graph, of size $m=|A|^3$. An existential conjunction of equations is preserved under products and homomorphisms. If it defines $D$, any homomorphism from $A^m$ into $A$ therefore takes a coordinatewise tuple in $D$ to one in $D$. This is the stated commutation condition.

Conversely enumerate $D$ as the rows of an $m$-by-four array, and let $c_1,\ldots,c_4\in A^m$ be the columns. Introduce one variable $z_b$ for each $b\in A^m$. Impose the operation-table equations $f(z_{b_1},\ldots,z_{b_k})=z_{f^{A^m}(b_1,\ldots,b_k)}$ for every fundamental operation and input tuple, including nullary operations. Add $x_j=z_{c_j}$ for $1\le j\le4$ and existentially quantify the $z_b$. For finite type this is already a single finite formula. For infinite type there are still finitely many assignments $b\mapsto z_b$ into $A$. For each assignment that fails to be a homomorphism retain one failed table equation, obtaining a finite equivalent test on $A$.

The resulting formula defines precisely the four-tuples $(h(c_1),\ldots,h(c_4))$ for homomorphisms $h:A^m\to A$. Each coordinate projection gives a row of $D$, so all of $D$ occurs. The commutation hypothesis excludes any tuple outside $D$. The formula therefore defines exactly the discriminator graph.
