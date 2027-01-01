# 11.4.1(1)

**Label:** 11.4.1(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s04-banach-algebras-and-their-applications.tex#L33-L43)

The sum norm on $\mathbb C\oplus E$ is complete because a Cauchy sequence is Cauchy in each coordinate and the coordinate limits give convergence in the sum norm. The displayed product is bilinear and commutative. With three factors $(a,f),(b,g),(c,h)$ either association has scalar part $abc$ and function part

```math
ab h+ac g+bc f+a(g*h)+b(f*h)+c(f*g)+f*g*h,
```

by associativity of convolution. The element $(1,0)$ acts as an identity and has norm one. The product norm is bounded by $|ab|+|a|\|g\|+|b|\|f\|+\|f\|\|g\|=(|a|+\|f\|)(|b|+\|g\|)$ using the given convolution bound in $E$. Finally $f\mapsto(0,f)$ preserves the norm, addition, scalar multiplication and product, and its image is an ideal by the product formula.
