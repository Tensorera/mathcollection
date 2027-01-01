# Free objects as universal objects

**Label:** Free objects as universal objects

**Status:** Solved

[Source and diagram](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss07-categories-products-coproducts-and-free-objects.tex#L151-L157)

Regard an object as a pair $(A,f)$ with $f:X\to A$ a set map to the underlying set. A morphism $h:(A,f)\to(B,g)$ satisfies $hf=g$. For another morphism $k:(B,g)\to(C,u)$, one has $(kh)f=kg=u$, proving closure under composition. Associativity is inherited from the original category.

Since $1_Af=f$, the arrow $1_A$ is a morphism at $(A,f)$ and satisfies both identity laws there. If $h$ has an inverse in the new category, forgetting the equations with the structure maps leaves an inverse in the original category. Conversely, if $h$ is invertible in the original category, $hf=g$ implies $h^{-1}g=f$, making its inverse a morphism in the new category as well.

Finally, the free-object property of $i:X\to F$ says that for every $(A,f)$ there is exactly one morphism $u:F\to A$ with $ui=f$. This is exactly initiality of $(F,i)$.
