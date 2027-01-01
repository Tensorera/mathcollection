# Chapter III, §7, matrix of the new generators relative to the new basis

**Label:** Chapter III, §7, matrix of the new generators relative to the new basis

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-ex02-exercises.tex#L156)

**Status:** Solved

Arrange the original generators and basis elements as formal columns $v$ and $t$. Their defining coordinate relation is $v=\sigma t$. The replacements satisfy $v'=\nu v$ and $t'=\mu t$. Since $\mu$ is invertible, $t=\mu^{-1}t'$, giving

```math
 v'=\nu\sigma\mu^{-1}t'.
```

Uniqueness of coordinates in the new basis proves that the new matrix is $\tau=\nu\sigma\mu^{-1}$. Entrywise, $\tau_{pj}=\sum_{q,i}\nu_{pq}\sigma_{qi}(\mu^{-1})_{ij}$. The inverse on the right occurs because the old basis must be expressed in terms of the new one.
