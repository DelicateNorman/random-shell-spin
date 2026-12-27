# Four fermions and the one-third prediction

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A large-shell question from the empirical fit in [1, Eq. (36)]. Supporting results for review.

## 1. What fraction of ground states have spin zero?

Place four identical fermions in one degenerate half-integer $j$ shell, with one independent standard Gaussian interaction per allowed pair spin. Let $m=j+1/2$ be the number of independent interactions. Does the probability of a spin-zero ground state tend to $1/3$ as $m\to\infty$?

The empirical formula of Zhao, Arima and Yoshinaga [1] predicts this limit, with finite-size staggering. The question concerns the actual ensemble, not the frequency of wins in a list of $m$ isolated attractive channels.

**Our results for review.** The lowest spin-zero energy comes within $O_{\mathbb P}(1/\sqrt{\log m})$ of the absolute ground energy. This is a *vanishing absolute* gap in units of the input standard deviation. It does not settle the probability of exact equality.

As a test of the counting argument, we also obtain, for the highest possible spin,
$$
 \Pr(I_{\rm gs}=I_{\max})=
 \Theta\left(m^{-\alpha}(\log m)^{(\alpha-1)/2}\right),
 \qquad
 \alpha=\begin{cases}
 8/45&\text{three fermions},\\
 128/531&\text{four fermions}.
 \end{cases}
$$
This differs even in the power of $m$ from the empirical $1/m$ prediction [1,2]. The comparison needs control over the whole spin spectrum. In particular a three-particle cluster close to alignment can be exceptional even when the total four-particle spin is not close to its maximum.

The proof uses angular momentum recoupling, concentration on a sparse random set of channels and Gaussian tail estimates. All asymptotics are at fixed particle number.

\newpage

## 2. Conventions and precise claims

Let $V_j$ be the spin-$j$ irreducible representation, $j=m-1/2$, $m$ an integer. Write $P_\ell^{ab}$ for the orthogonal projector onto pair spin $\ell$ on factors $a,b$ of the tensor product. Use the **score**, the negative of the energy,
$$
 S_n=\sum_{a<b}\sum_{\ell=0,2,\ldots,2j-1} X_\ell P_\ell^{ab},
 \qquad X_\ell\ \text{independent }N(0,1).
$$
Restrict to $\bigwedge^n V_j$, $n=3,4$. The exchange parity $(-1)^{2j-\ell}$ gives precisely the displayed channels. The sign convention leaves the law unchanged. The same $X$ is used for all spins and both particle numbers. There is no degeneracy weight in the probability.

Write $Z_n$ for the largest score, $Z_{n,I}$ for the largest score at total spin $I$, and $W=\max_\ell X_\ell$. Ties between different total spins have probability zero. Indeed adding a multiple of $a_\ell=\ell(\ell+1)$ to $X_\ell$ shifts each block by that multiple of
$$
 a_I+n(n-2)a_j ,
$$
by expanding the sum of the squared pair spins. Condition on the Gaussian coordinates orthogonal to this direction. The remaining continuous scalar avoids the finitely many intersections.

Let $m\overline\Phi(b)=1$ for the standard Gaussian upper tail. In particular $b\sim\sqrt{2\log m}$. We prove
$$
 Z_3=W+O_{\mathbb P}(1/b),\qquad
 Z_{4,0}=2W+O_{\mathbb P}(1/b),\qquad
 Z_4=2W+O_{\mathbb P}(1/b).
$$
The notation means tightness after multiplying the errors by $b$. Sections 19–25 also treat the rare event in Section 1, which requires more than typical estimates.

\newpage

## 3. A frame for a triple

Consider a single spin-$T$ multiplicity space in $V_j^{\otimes3}$, suppressing magnetic degeneracy. Start with the basis coupling particles 1 and 2 first. There is one vector per integer label
$$
 |T-j|\le\ell\le\min(2j,T+j).
$$
Use the orthogonal projection $P$ onto complete antisymmetry and denote transposition of particles 2 and 3 by $U$. For even admissible labels let $f_\ell=\sqrt3 P|\ell\rangle$, and set all other channel vectors to zero.

On the antisymmetric space,
$$
 S_3=\sum_\ell X_\ell f_\ell f_\ell^*,\qquad
 \sum_\ell f_\ell f_\ell^*=3\,\mathrm{Id}.
$$
Indeed the three compressed pair projectors for a given label coincide by permutation and the resolution of the identity uses only even labels on that space. On the even admissible labels the Gram matrix is
$$
 \mathcal G_{\ell k}=\langle f_\ell,f_k\rangle
   =\delta_{\ell k}-2U_{\ell k}.
$$
To see this, expand the six signed permutations in $P$ and use that transposition of 1 and 2 acts as minus one on both outside vectors. The other transpositions have the same compression as $U$, and the two cycles its negative. This also gives the rank-one result for a single channel [3].

In particular the norm of the frame synthesis matrix is at most $\sqrt3$. If a few columns have small mutual overlaps and squared lengths near one, large positive $X_\ell$ there can produce scores near the largest coefficient itself. We need this mechanism for a random subset, uniformly in a growing family of multiplicity spaces. A pointwise limit of a fixed six-$j$ symbol would not suffice.

\newpage

## 4. Why the four-body singlet is special

Couple the first three spins to $T$, then to the fourth spin $j$ to make zero. This requires $T=j$, with a unique final coupling. It identifies the four-body singlets antisymmetric in 1,2,3 with the triple multiplicity space at $T=j$ after antisymmetrization.

These singlets are already completely antisymmetric. Indeed a singlet in the pair basis $(12)(34)$ must have equal intermediate spins. Antisymmetry in 1 and 2 forces that label even, so the state is antisymmetric in 3 and 4 as well. The adjacent transpositions now generate the full permutation group. The converse is immediate.

All six pair terms have identical compressions by permutation. The three terms on 1,2,3 act on the coupled multiplicity space exactly as in Section 3. Thus, as operators under this identification,
$$
 S_4\big|_{I=0}\simeq 2S_3\big|_{T=j}.
$$
This is an identity of entire spectra on multiplicity spaces, not an independence approximation. In particular $Z_{4,0}=2Z_{3,j}$ for the same sample.

In every four-body sector we also have
$$
 S_4=\tfrac12\sum_{a=1}^4 S_3^{(\widehat a)}
$$
on the tensor space, where the superscript omits particle $a$. Every pair occurs twice. Individual triple terms need not preserve the fully antisymmetric space; we use their quadratic forms on it. This gives $Z_4\le2Z_3$.

The last bound and the singlet identity will suffice for the typical energy gap. For the stretched-spin probabilities the upper comparison requires special care because one triple score can be anomalously large under the conditioning that favours alignment.

\newpage

## 5. A tridiagonal recoupling matrix

Consider spins $j,j,k$ at total spin $T$, with $k=j$ for now or $k=2j-1,2j-3$ later. Let $A,B$ be the squared angular momenta of pairs 12 and 13, respectively, in that multiplicity space. Use all labels, including odd ones. With
$$
 L=|T-k|,\quad U=\min(2j,T+k),\quad V=\max(2j,T+k),
$$
$A$ has simple eigenvalues $a_\ell=\ell(\ell+1)$, $L\le\ell\le U$. Recoupling columns are unit eigenvectors of $B$ in this basis. In the equal case they agree up to column phases with the columns of the exchange in Section 3.

Write $C=a_T+a_k+2a_j$. Then $B$ is tridiagonal with diagonal $d_\ell=(C-a_\ell)/2$. Its off-diagonal magnitudes between $\ell-1,\ell$ satisfy
$$
 b_\ell^2=\frac{((U+1)^2-\ell^2)((V+1)^2-\ell^2)(\ell^2-L^2)}
                 {4(4\ell^2-1)}. \tag{1}
$$
Set $b_L=b_{U+1}=0$ and choose phases making interior entries positive.

Indeed exchanging 1 and 2 exchanges the two cross-pair Casimirs, whose sum is $C-A$, giving the diagonal. Tridiagonality follows because the spin of particle 1 transforms as a vector under rotations of pair 12: a vector connects only labels differing by at most one, by the spin-one tensor product rule. The same tridiagonality applies to $A$ in the $B$ basis.

We derive (1) on the next page, including the unequal-spin term needed when coupling the spectator to a triple. The estimates will use only coarse powers of logarithms, not sharp semiclassical asymptotics of recoupling symbols.

\newpage

## 6. Checking the coefficients and a small-label bound

Write $u=a_j$, $v=a_k$. On a $B$-eigenspace with eigenvalue $q>0$, the diagonal of $A$ equals
$$
 2u+\frac{q+u-v}{2q}(a_T-q-u)
 =\frac{C-q}{2}+\frac{(u-v)(a_T-u)}{2q}.
$$
Indeed projected onto a fixed pair-13 spin, the vector of particle 1 is proportional to the pair vector by multiplicity one for a vector operator. Dotting with that vector gives the proportionality displayed. For $q=0$ we necessarily have $u=v$, $T=j$.

For consecutive pair spins the square of the difference of their Casimirs equals twice their sum. By the preceding diagonal and tridiagonality,
$$
 [B,[B,A]]=2(BA+AB)+2B^2-2CB-2(u-v)(a_T-u)\mathrm{Id}.
$$
Check this first in the $B$ basis, including $q=0$. In the $A$ basis its diagonal gives
$$
 (4\ell-2)b_\ell^2-(4\ell+6)b_{\ell+1}^2
 =4a_\ell d_\ell+2d_\ell^2-2C d_\ell-2(u-v)(a_T-u).
$$
Equation (1) satisfies this identity by substitution and is determined by $b_L=0$.

For an overlap $R_{\ell s}$ with pair-13 spin $s$ there is also a useful bound
$$
 (2T+1)|R_{\ell s}|^2\le (2\ell+1)(2s+1)/(2j+1).
$$
The left side is one nonnegative term in the full trace of the product of the two pair projections. To compute the trace, trace out particles 2 and 3 separately. Both reduced operators on particle 1 are scalar by rotation invariance, with traces $2\ell+1$ and $2s+1$.

\newpage

## 7. Small overlaps away from both endpoints

Set $h=(\log m)^{200}$, $H=h^3$. We need two cases:

* Equal spins $k=j$, $D=U-L=\min(2T,3j-T)\ge H$.
* Spectator case $k=2j-1$ or $2j-3$, $2j-3\le T\le4j-2H$, and only column $s=3j-3$. Here $U=2j$ and $D\ge H$ for large $m$.

In both, $U,V\asymp j$ and $V\ge U$. We prove all required overlaps are at most $(\log m)^{-20}$ in modulus for sufficiently large $m$.

First take $\ell$ at distance at least $h$ from both endpoints. On the window $|\ell'-\ell|\le q+1$ with $q=\lfloor h^{1/4}\rfloor$, (1) gives
$$
 b_{\ell'}^2\asymp j^2\,
 \frac{(\ell'-L)(U+1-\ell')(V+1-\ell')}{\ell'}.
$$
In particular $b_\ell\ge c j h$: both $\ell-L$ and $V+1-\ell$ are at least $h$, and their sum is $V+1-L$. If this sum is below order $j$, the claim needs care. In the equal case $V-U=L$, so the sum is $U+1$; in the spectator case $V=T+k$ and $V-L=2\min(T,k)$. Both are of order $j$.

Each factor in (1) changes by relative $O(q/h)$ across the window, by factoring differences of squares. Also $|d_{\ell'}-d_\ell|\le Cjq$. Freezing the coefficients at $\ell$ now gives a constant-coefficient recurrence with small absolute error, uniformly in the spectral parameter.

\newpage

## 8. A local recurrence estimate

Let $z_i$ be the component of a unit column at row $\ell+i$ in the phase convention of Section 5. With $\lambda$ its eigenvalue, put $y=(\lambda-d_\ell)/b_\ell$. For $|i|<q$ we have
$$
 z_{i+1}+z_{i-1}=y z_i+e_i,\qquad |e_i|\le Cq/h .
$$
This uses $|z_i|\le1$ and does not multiply the error by $|y|$.

If $|y|\le2$ write $y=2\cos\theta$. Adding the two recurrences for opposite indices gives, for $1\le i\le q$,
$$
 z_i+z_{-i}=2\cos(i\theta)z_0+O(q^3/h).
$$
Indeed the initial error at $i=1$ is $e_0$, and propagating each forcing term over $r$ steps has multiplier bounded by $r+1$, by the sine quotient or its limiting value. The sum of $\cos^2(i\theta)$ through $q$ is at least $c q$ by pairing $i$ and $2i$ up to $\lfloor q/2\rfloor$ and using $\cos^2 x+\cos^2(2x)\ge7/16$. Each term is used at most twice.

If $|y|>2$, absolute values give
$$
 |z_{i-1}|+|z_{i+1}|\ge 2|z_i|-Cq/h.
$$
Adding a suitable multiple of $(q/h)i^2$ makes the sequence convex, hence $|z_i|+|z_{-i}|\ge2|z_0|-Cq^3/h$.

In either case the unit norm implies $|z_0|\le C(q^{-1/2}+q^3/h)=O(h^{-1/8})$. This proves the interior estimate. For equal spins the exchange matrix is symmetric in modulus, so one interior index suffices.

\newpage

## 9. Endpoints of the recoupling interval

When $\ell$ lies within $h$ of $L$ or $U$, discard first $\ell< H$. This forces $T\asymp j$ since $|T-k|\le\ell$; Section 6 gives $|R_{\ell s}|\le C\sqrt{H/j}$. In the equal case do the same for $s$ by symmetry.

For all remaining endpoint rows, $b_\ell+b_{\ell+1}\le C j D\sqrt{h/H}$. At the top this follows from (1) with $\ell\asymp j$ and $U+1-\ell\le h+1$. At the bottom use the bound $C j^2 h D j/\ell$ for each squared entry, with $D+\ell\ge U$ and $\min(D,\ell)\ge H$.

In the equal case both indices may now be assumed within $h$ of endpoints. For a mixed pair take the lower row by symmetry. Replacing the Casimirs in $2(d_\ell-a_s)$ by leading squares at the endpoints gives:
$$
\begin{array}{c|cc}
 (\ell,s)&T\le j&T\ge j\\\hline
 (L,L)&2T(3j-T)&2T(3j-T)\\
 (U,U)&-2T(T+3j)&-(3j-T)(T+3j)\\
 (L,U)&-2T(T+j)&-2j(3j-T)
\end{array}
$$
All have magnitude at least $c jD$. In the spectator case replace $s$ by $k+j$ to leading order. The corresponding bottom and top expressions are
$$
 -2k(2j+k-T),\qquad -(2j+k-T)(T+2j+k).
$$
Again the magnitudes are at least $c jD$ since $2j+k-T$ is comparable to $D$. Errors $O(jh)$ are negligible. The eigenvector equation bounds the overlap by $(b_\ell+b_{\ell+1})/|a_s-d_\ell|=O(\sqrt{h/H})$. This completes Section 7.

\newpage

## 10. Large channels and sparse restrictions

For the equal-spin blocks with $D\ge H$, the admissible Gram matrix is $\mathrm{Id}+R$ where $\|R\|\le2$ and $|R_{ij}|\le\mu=2(\log m)^{-20}$. Here $R$ now denotes the correction, not a recoupling column. Put $l=\log m$.

Allow up to three **fixed** labels to be included irrespective of their coefficients. Among the other labels select $|X_i|>b/20$ independently. The probability $p$ is at most $m^{-\eta}$ for some fixed $\eta>0$ by Gaussian tails. Let $A$ denote the selected or fixed labels, restricted to each admissible list. We claim with probability tending to one, simultaneously over the blocks,
$$
 \|R_{A,A}\|\le l^{-5},\qquad
 \max_i\sum_{k\in A}|R_{ik}|^2\le l^{-16}. \tag{2}
$$
The fixed labels can have arbitrary prescribed values; the claims are about the remaining independent inputs.

We use matrix Bernstein [4, Theorem 1.4]. For independent centred self-adjoint summands of norm at most $M$, variance parameter $v$ (norm of sum of expected squares), dimension $d$, the two-sided bound at $t$ is
$$
 2d\exp[-t^2/(2v+2Mt/3)].
$$
Call a failure negligible if its probability is $O(m^{-A_0})$ for every fixed $A_0>0$. Such failures can be combined over polynomially many blocks or rows.

In each row the random sum in (2) has mean at most $4p$, summand bound $\mu^2$ and variance at most $4p\mu^2$. Scalar Bernstein gives even the bound $l^{-16}/2$ with negligible failure. Fixed labels add at most $3\mu^2$. The same reasoning applies to columns and to restrictions to deterministic sublists.

\newpage

## 11. Taking the same random set on both sides

First omit the fixed labels. Split the remaining indices into two deterministic groups. The selected rows in the first group and selected columns in the second are independent. Expose the rows first. With negligible failure, each column restricted to these rows is a vector $v_k$ with $\|v_k\|^2\le l^{-16}$. Also $\|\sum v_k v_k^*\|\le4$.

The selected rectangular block times its adjoint is a sum of independent selections of $v_k v_k^*$. Its mean has norm at most $4p$. The centred summands have norm at most $l^{-16}$, with variance parameter at most $4p l^{-16}$. Conditional Bernstein at $l^{-12}/2$ thus gives rectangular norm at most $l^{-6}$ except for negligible failure. This is uniform in the deterministic split.

For the selected principal matrix remove its diagonal, leaving $M$. Now choose a random fair split independent of everything else. If $D_1,D_2$ are its coordinate projections, then
$$
 M=4\,\mathbb E_{\rm split}(D_1 M D_2).
$$
With probability tending to one over the selection, the conditional probability of a bad split is at most $l^{-7}$ in every block, by the preceding uniform failure estimate, Markov's inequality and a union bound. Since every rectangular norm is at most two, $\|M\|\le4(l^{-6}+2l^{-7})$ there.

The diagonal contributes at most $\mu$. Restoring the fixed rows and columns contributes $O(l^{-8})$ by the row bound and their bounded count. This proves (2) for large $m$. The argument does not need independence between different total spins: all of them use the same random interaction.

\newpage

## 12. Eliminating the weak background

Let $F$ have the selected frame vectors as columns, and $B=\sum_{i\notin A}X_i f_i f_i^*$ be the weak part of the triple score in the block. We have
$$
 \|F^*F-\mathrm{Id}\|\le l^{-5},\qquad \|B\|\le 3b/20.
$$
We also claim, with probability tending to one over all blocks with $D\ge H$,
$$
 \|F^*BF\|\le l^{-2},\qquad \|BF\|\le C . \tag{3}
$$

Condition on the selected labels. The other variables are independent centred Gaussians truncated symmetrically at $b/20$, with bounded second and fourth moments. The vectors $v_i=F^* f_i$ for $i\notin A$ satisfy $\|v_i\|^2\le l^{-16}$ by (2) and $\|\sum v_i v_i^*\|\le3\|F\|^2\le4$. Thus $\sum X_i v_i v_i^*$ has summand bound $O(b l^{-16})$ and variance parameter $O(l^{-16})$. Bernstein proves the first estimate at $l^{-2}$.

For $\sum X_i^2 v_i v_i^*$ the mean is bounded, centred summands have bound $O(b^2 l^{-16})$, and the variance parameter remains $O(l^{-16})$ by the fourth moment. Bernstein at one bounds this sum uniformly. Multiplying by the synthesis matrix of the weak vectors, whose norm is at most $\sqrt3$, gives $\|BF\|^2\le3\|\sum X_i^2 v_i v_i^*\|$ and proves (3).

These estimates hold conditional on any values of the fixed labels. All conditional arguments can be made with the single global selection before restricting to individual spin blocks. The bounded second estimate, rather than a bound of order $b$, is what permits a score error of order $1/b$.

\newpage

## 13. A uniform score comparison

Assume (2)–(3) and suppose every selected coefficient is at most $M$, where $b/2\le M\le2b$. The largest score in every bulk triple block ($D\ge H$) is at most
$$
 M+C/b. \tag{4}
$$
Indeed decompose by the range of $F$ and its orthogonal complement. On the range the selected contribution is at most $M(1+l^{-5})$, and the weak compression is $O(l^{-2})$ by (3) and the least singular value of $F$. The cross-block norm is $O(1)$ by (3), while the complementary block is at most $3b/20$. Comparing with the corresponding two-by-two matrix gives (4) from the separation of at least $b/4$ between the two diagonal bounds. An empty selected set is immediate.

We also need a lower comparison with extremely small failure probability. Use the $T=j$ block and let
$$
 \mathcal B=\{\ell\text{ even}:j/2\le\ell\le3j/2\},\qquad
 W_{\mathcal B}=\max_{\ell\in\mathcal B} X_\ell.
$$
Test the score on each normalized $f_i$. It is
$$
 \mathcal G_{ii}X_i+
 \sum_{k\ne i}X_k|\mathcal G_{ki}|^2/\mathcal G_{ii}.
$$
The remainder is a centred Gaussian of variance at most $3\mu^2/\mathcal G_{ii}$ by the frame identity. Uniformly in $i$ it is smaller in modulus than $b^{-2}/2$ except for negligible failure. Also $\max |X_i|\le l^2$ except for negligible failure. Thus for ordinary unconditioned samples,
$$
 Z_{3,j}\ge W-b^{-2}\ge W_{\mathcal B}-b^{-2} . \tag{5}
$$
This argument uses all allowed labels at $T=j$. The sublist will be useful because it is independent of the stretched score for large $j$.

\newpage

## 14. Typical scores and the unresolved tie

Without any fixed labels, a triple block with $D<H$ uses only channels within $O(H)$ of $j$ or $2j$. Since $H$ is a fixed power of $\log m$, the largest absolute coefficient in these windows is $o_{\mathbb P}(b)$ by Gaussian tails. The frame bound gives a score of at most three times this maximum.

Also $W=b+O_{\mathbb P}(1/b)$: the ratio $\overline\Phi(b+x/b)/\overline\Phi(b)$ tends to $e^{-x}$ for fixed real $x$, and the independent maximum has distribution $(1-\overline\Phi(\cdot))^m$. Use (4) with $M=W$ on $b/2\le W\le2b$. Together with (5) this gives
$$
 W-b^{-2}\le Z_{3,j}\le Z_3\le W+C/b
$$
with probability tending to one. The operator comparisons in Section 4 show
$$
 2W-2b^{-2}\le Z_{4,0}\le Z_4\le2W+2C/b
$$
on the same event. In particular $0\le Z_4-Z_{4,0}\le C'/b$ with high probability. The constant is independent of $m$.

This brings the singlet close to the top even on the absolute energy scale. It leaves open the probability of **zero** gap, the quantity in the question. The two events “within a shrinking tolerance” and “the winner” need not have the same limiting probability.

We now give a more stringent comparison to the empirical procedure, on an event whose probability itself vanishes. For that purpose the stretched sector forces some of the very coefficients we could ignore in this argument to be unusually large. We keep their conditioning separate from all remaining channels.

\newpage

## 15. The stretched Gaussian

The highest possible spin is $I_n=nj-n(n-1)/2$, with a unique highest-weight determinant occupying magnetic deficits $0,\ldots,n-1$ below $j$. Denote the three edge coefficients by
$$
 X_*=(X_{2j-1},X_{2j-3},X_{2j-5}).
$$
The stretched score is $q_n(j)\cdot X_*$, where the entries are expected pair counts. Larger odd pair deficits cannot occur because the occupied pairs have total deficit at most $2n-3$.

With $h=2j$ locally, the exact rows are
$$
 q_3=\left(\frac{3(3h-4)}{2(2h-3)},\
 \frac{3(h-2)}{2(2h-3)},\ 0\right),
$$
$$
 q_4=\left(
 \frac{29h^2-107h+90}{2(2h-5)(2h-3)},\
 \frac{7h^2-37h+45}{(2h-7)(2h-3)},\
 \frac{5(h-4)(h-3)}{2(2h-7)(2h-5)}
 \right).
$$
Section 25 gives a small spectral projector computation deriving them. The first entry of $q_3$ agrees with [3]. In particular $q_n(j)=q_n^\infty+O(1/j)$, with
$$
 q_3^\infty=(9/4,3/4,0),\qquad q_4^\infty=(29/8,7/4,5/8).
$$
Their squared norms are $v_3=45/8$ and $v_4=531/32$. The natural score targets are $p_n b$, $p_3=1$, $p_4=2$. Thus $\alpha_n=p_n^2/v_n$ gives the two exponents of Section 1, provided other sectors do not impose a larger Gaussian cost.

\newpage

## 16. The probability upper bound

By (5) and the singlet comparison, a stretched win requires
$$
 q_n(j)\cdot X_*\ge p_n(W_{\mathcal B}-b^{-2})
$$
except for a negligible event. No conditioning is needed in deriving this implication. The variables on opposite sides are independent since the labels in $\mathcal B$ are disjoint from the edge labels. The sublist has size at least $c m$.

Write $\rho=p_n/\|q_n(j)\|=\sqrt{\alpha_n}+O(1/j)$. We claim
$$
 \mathbb E\,\overline\Phi(\rho(W_{\mathcal B}-b^{-2}))
 \le C\overline\Phi(\rho b).
$$
Above $b$ this follows by the Gaussian tail ratio. Below $b/2$ the probability is at most $\exp(-m^{c'})$ by independence and Mills' bounds. Between those values divide into bins $[b-(i+1)/b,b-i/b]$.

For $0\le i\le b^2/2$, the probability of being below the upper edge of the bin is at most $\exp(-c\exp(i/2))$. Indeed $m\overline\Phi(b)=1$ and the density ratio at $b-i/b$ is $\exp(i-i^2/(2b^2))$; Mills' bounds give the stated lower growth of the tail. The integrand divided by $\overline\Phi(\rho b)$ is at most $C\exp(C(i+1))$ on that bin by the same estimates. The products are summable uniformly.

Since $e^{-b^2/2}\asymp b/m$ and $b^2/j\to0$,
$$
 \overline\Phi(\rho b)\asymp m^{-\alpha_n} b^{\alpha_n-1}.
$$
This proves the required upper bounds. The lower bounds must show the stretched state can win while paying just this cost, not simply that its score has the right marginal tail.

\newpage

## 17. Conditioning the three edge channels

Fix a positive constant $K$ to be chosen large at the end. Impose
$$
 p_n b+K/b\le q_n(j)\cdot X_*
 \le p_n b+(K+1)/b,
$$
and require the norm of the projection of $X_*$ perpendicular to the row to be at most one. By independence of orthogonal Gaussian components and integration of the density over an interval of length comparable to $1/b$, the cost is
$$
 \Theta_K(m^{-\alpha_n} b^{\alpha_n-1}).
$$
Uniformly on that event $X_*/b$ tends to the vector $w_n=p_n q_n^\infty/v_n$, namely
$$
 w_3=(2/5,2/15,0),\qquad w_4=(232,112,40)/531.
$$

The other channels are unchanged. Require them all to be at most $b$ (one-sided); this has probability tending to $e^{-1}$. We intersect with the high-probability estimates in Sections 10–13 treating the three edge channels as fixed. This still gives conditional probability bounded away from zero. With $M=b$ we therefore have (4) on all bulk blocks. We may also require that all remaining coefficients in any specified polylogarithmic windows about $j$ or $2j$ are $o(b)$, for instance bounded by $\sqrt b$. The union bound suffices.

In what follows we compare triple blocks near spin $3j$ under this conditioning. Triple spin within $H$ of the low end has score $o(b)$ by its labels. Near the high end some coefficients are of order $b$, and their directions matter. For four fermions these exceptional triples may couple to the remaining particle over a wide range of total spins.

All constants used in the score comparisons can be chosen independently of fixed $K$, with the threshold in $m$ allowed to depend on $K$.

\newpage

## 18. Fixed deficits: a polynomial limit

For triple spin $T=3j-d$ at fixed integer $d$, use normalized magnetic deficits $r_i\ge0$ with sum $d$. Identify this basis with the orthonormal monomials $\prod z_i^{r_i}/\sqrt{r_i!}$ in the oscillator inner product. Dividing the total raising operator by $\sqrt{2j}$ gives in the limit $\sum\partial_{z_i}$, since the single-site coefficient is $\sqrt{r_i(2j-r_i+1)/(2j)}$.

The highest-weight kernels converge as subspaces: the limiting derivative is onto degree $d-1$ (integrate in the centre coordinate), so the kernel projectors converge by full row rank. The limiting kernel consists of homogeneous polynomials in
$$
 x=(z_1-z_2)/\sqrt2,\qquad y=(z_1+z_2-2z_3)/\sqrt6 .
$$
The basis with pair-12 spin $2j-r$ converges, up to phases, to $x^r y^{d-r}/\sqrt{r!(d-r)!}$. To see the label, use the operator
$$
 \frac{a_{2j}-({\bf J}_1+{\bf J}_2)^2}{4j}.
$$
At fixed total degree it tends to $x\partial_x$: the magnetic term gives $r_1+r_2$, and the lowering-times-raising term subtracts $(z_1+z_2)(\partial_1+\partial_2)/2$. Its eigenvalues on the highest-weight kernel tend to the distinct integers $r=0,\ldots,d$.

Permutation of 2 and 3 acts by
$$
 (x,y)\mapsto\left((x+\sqrt3 y)/2,\ (\sqrt3 x-y)/2\right).
$$
Thus all limiting exchange entries can be read off by binomial expansion. Antisymmetric triples use odd $r$. There is a single copy at $d=3$ and none at 4: the alternating polynomial is divisible by the degree-three Vandermonde and there is no symmetric relative linear polynomial.

\newpage

## 19. Uniform bounds near triple alignment

Divide scores by $b$. For the fixed-deficit limit restrict the matrix of the preceding exchange to $r=1,3,5$ not exceeding $d$; call it $U_d$. The limiting largest nonnegative edge contribution is the top eigenvalue of
$$
 \operatorname{diag}(\sqrt w)(\mathrm{Id}-2U_d)\operatorname{diag}(\sqrt w),
$$
by the Gram formula with $w=w_3$ or $w_4$. Other channels in the window contribute $o(1)$ after division by $b$. We obtain:
$$
 \begin{array}{c|ccc}
 &d=3&d=5&d\ge6\\ \hline
 w_3&1&\le0.85&\le0.85\\
 w_4&606/531&<0.89&<0.71
 \end{array}
$$
For $w_3$ use the bound $27/16$ on the top pair count at $d\ge5$ and total count three. For $w_4$ the checks of Section 24 suffice. These entries bound the limiting matrices, not the finite-$j$ corrections.

For $d\to\infty$ but $d\le 2H$, the edge exchange entries tend to zero. Indeed apply the endpoint argument of Section 9 with $D=d$, both labels within five of $2j$, diagonal gap of order $jd$ and off-diagonal sizes $O(j\sqrt d)$. The scaled edge norm then tends to $\max w_i$ by the Gram formula. Together with the fixed-$d$ calculation, this proves the displayed upper bounds with uniform additive $o(1)$ through $2H$, by subsequences.

For three fermions the stretched block is $d=3$ itself. All competitors are therefore below $b+C/b$ by (4), the low-end estimate and the first row. Taking $K>C$ in Section 17 proves the three-particle lower bound. In the second row the triple at $d=3$ can exceed one, and cannot just be dropped.

\newpage

## 20. Four particles near alignment

We now work under the $n=4$ conditioning of Section 17. Let total spin be $I=4j-d$ with $d\le 2H$. The stretched state has deficit 6. There is no spin of deficit 7: the weight spaces at deficits 6 and 7 are both one dimensional, by counting sets of four distinct nonnegative deficits with those sums. Consider $d\ge8$.

On any normalized fully antisymmetric state of this spin, choose particles 123 and denote their random spin deficit by $t=3j-T$, using the spectral weights of their Casimir. We have $3\le t\le d$ by antisymmetry and the spin triangle rule. The mean is constrained by
$$
 \mathbb E_\psi a_T=\tfrac12 a_I+2a_j.
$$
Indeed the sum of the four triple Casimirs equals twice the total Casimir plus twice the sum of individual Casimirs. Each triple has the same expectation. Expanding gives
$$
 \mathbb E_\psi t=2d/3+O((d+1)^2/j),
$$
uniformly through the given window. This expectation is in a quantum state, not over the random Hamiltonian.

Section 19 bounds the corresponding triple score divided by $b$ by the following affine majorant, up to uniform $o(1)$:
$$
 0.71+0.44\,\frac{d-t}{d-3}.
$$
It is 1.15 at $t=3$, at least $1.15-0.44(2/5)>0.89$ at $t=5$, and at least 0.71 for $t\ge6$. The missing $t=4$ has no states. Its expectation is at most
$$
 0.71+0.44\,\frac{8}{15}+o(1)<0.95
$$
for large $j$. Thus the four-body score is at most $1.9 b$ by Section 4. This removes the entire near-alignment window except the target itself.

\newpage

## 21. Separating the exceptional triple from its spectator

Suppose $I<4j-2H$. On the spin-$I$ sector let $P$ project onto the fully antisymmetric **triple** 123 of spin $s=3j-3$, coupled to particle 4. If $I<2j-3$ the projector is zero. Otherwise this is one multiplicity line, repeated over magnetic substates.

Let $V_{a4}=\sum_{\ell\ {\rm even}} X_\ell P_\ell^{a4}$, extended by zero on odd labels. We claim, with conditional probability tending to one, uniformly in these $I$,
$$
 \|V_{a4}P\|\le C,\qquad a=1,2,3. \tag{6}
$$
By symmetry consider $a=3$. Resolve the spin $k$ of pair 12 in the triple. The triangle condition $k+j\ge3j-3$ and antisymmetry force $k=2j-1,2j-3$. These sectors remain orthogonal after applying $V_{34}$.

In each sector we are coupling three objects of spins $j,j,k$, namely particles 3 and 4 and the pair 12. Recouple from spin $s$ of 3 with pair 12 to spin $\ell$ of 34. This is exactly the spectator column of Section 7 with total spin $I$. Its squared amplitudes $p_\ell$ sum to one and each is at most $(\log m)^{-40}$.

The squared norm after applying $V_{34}$ is therefore controlled by $\sum_{\ell\ {\rm even}}p_\ell X_\ell^2$. The three fixed edge terms contribute $o(1)$ since they are $O(b^2)$ before weighting. The remaining weighted sum has mean at most one. Section 22 checks a uniform tail bound. This estimate concerns a triple plus a spectator in the tensor product, so it does not assume that $P$ preserves four-body antisymmetry.

\newpage

## 22. Completing the stretched lower bound

For standard Gaussian $X$, $\log\mathbb E e^{t(X^2-1)}\le C t^2$ on $0\le t\le1/4$, by expansion of $-t-\frac12\log(1-2t)$. For the sum of Section 21 the centred log moment generating function is at most $C t^2\max p_\ell$ for $t\max p_\ell\le1/4$. Take $t$ a sufficiently small constant times $(\log m)^{40}$. Exceeding the mean by one has negligible probability. This proves (6) by a union bound, before intersecting with the one-sided cap of Section 17.

Take a fully antisymmetric unit eigenvector $\psi$ of score $\lambda>2b$. On the larger tensor space the same eigen-equation holds by permutation invariance. Project it onto the line of Section 21:
$$
 (\lambda-Z_{3,3j-3})P\psi
 =\sum_{a=1}^3 P V_{a4}\psi.
$$
The exceptional triple score is at most $1.2 b$ by Section 19. By adjoints and (6), $\|P\psi\|=O(1/b)$. The rest of the triple spectrum on antisymmetric triples has upper bound $b+C/b$ by Sections 13, 17 and 19. Thus the expectation of the full triple score is at most $b+C'/b$, since the exceptional weight is $O(b^{-2})$. All four triples have identical expectations.

Consequently every such eigenvalue is at most $2b+C''/b$. Scores below $2b$ need no estimate. Combining with Section 20, choose fixed $K>C''$ in Section 17. The stretched score then strictly wins on an event of the asserted order. All probability-one limits used in this conditioning concern only the remaining independent channels, and intersect the cap with probability bounded below. Together with Section 16 this proves both stretched probability estimates.

\newpage

## 23. What is missing for spin zero?

The question can be written without any orientation degeneracy:
$$
 \Pr\{Z_4-2Z_{3,j}=0\}\ \stackrel{?}{\longrightarrow}\ 1/3 .
$$
Section 4 proves the identity behind this expression. The gap is nonnegative. Section 14 places it in $[0,C/b]$ with probability tending to one. It does not determine the mass at the left endpoint. Even weak convergence of a rescaled gap need not suffice if arbitrarily small positive gaps can accumulate at zero.

The highest-spin probabilities are a warning against estimating this mass from the number of single-channel wins alone. The most attractive bulk channel can make two pairs at nearly its full energy, while a stretched determinant samples a **linear combination** of three edge channels. With Gaussian inputs, a rare joint fluctuation of those channels can beat the bulk more cheaply than asking for one specified coefficient to be the largest. The calculation does not imply that the singlet fraction must differ from the empirical prediction.

An answer should use the same interaction in all spin sectors. For example, one could establish an asymptotic comparison of the singlet score with every other block maximum at the scale at which their ordering is decided. A counterexample to convergence to $1/3$ could instead give a subsequence whose probability stays separated from that fraction. The question takes all half-integer shells, not just a fixed residue class of $2j$.

A finite-shell calculation can decompose antisymmetric Slater determinants by magnetic weight and then restrict to the kernel of total raising. Each channel can be implemented by a polynomial in the squared pair spin. This produces a reproducible check at any supplied finite $j$ within computational reach. A fitted trend or treating the sector extrema as independent is insufficient for the asymptotic assertion.

\newpage

## 24. Exact checks for the small edge matrices

For odd $r,s$ in $\{1,3,5\}$ not exceeding $d$, the entry at row $r$, column $s$ of the exchange in Section 18 is
$$
 2^{-d}\sqrt{\binom ds/\binom dr}
 \sum_u\binom su\binom{d-s}{r-u}
 (-1)^{d-s-r+u}3^{(r+s-2u)/2}.
$$
The sum runs over feasible binomial indices. This follows by collecting powers of $x$ after the substitution. A diagonal similarity removes the square-root factor and changes the exponent of 3 to $s-u$. This is the rational matrix used in **checks.py**.

For $3\le d\le80$ the script forms $\mathrm{Id}-2U_d$ in this rational basis. For example its diagonals at 3 and 5 are $(9/4,3/4)$ and $(27/16,3/8,15/16)$. At 3 the multiplicity is one, so the weighted top eigenvalue is the trace. For the four-particle weights at $d\ge5$ check positivity of leading principal minors of the proposed bound times identity minus the Gram matrix times the diagonal weights. The latter product is diagonally similar to the symmetric weighted matrix, preserving principal minors.

For $d\ge80$ the normalized exchange entries have absolute value at most $6\cdot3^5 d^5/2^d$. Indeed by symmetry take $r\le s$; the sum of the binomial products is $\binom dr$ and the square-root factor gives at most $\sqrt{\binom ds\binom dr}\le d^5$ after multiplication. The stated bound is below $10^{-3}$ at 80 and decreasing. Row sums bound the weighted norm by $(232/531)(1+6\cdot10^{-3})<0.71$ and the first diagonal of the Gram matrix by $1.002$.

The script also checks (1) symbolically, the two spectral costs and the affine majorant inequalities. No Monte Carlo cutoff enters the argument.

\newpage

## 25. Independent magnetic-basis calculations

For the stretched counts use an unnormalized spin basis labelled by deficits $r=0,\ldots,h=2j$ with
$$
 J_z|r\rangle=(j-r)|r\rangle,\quad
 J_+|r\rangle=r|r-1\rangle,\quad
 J_-|r\rangle=(h-r)|r+1\rangle .
$$
This is a diagonal rescaling of the orthonormal basis. The stretched determinant's two-particle counts are sums over its occupied pairs $r<t$ of expectations in the corresponding antisymmetric two-site states. This follows by tracing out the other occupied sites.

On total pair deficit $d=r+t$, build the matrix $C$ of squared pair spin in the ordered basis $|i,d-i\rangle$. Its diagonal is $2a_j+(h-2i)(h-2d+2i)/2$ and its adjacent entries in column $i$ are $i(h-d+i)$ above and $(h-i)(d-i)$ below. For $h\ge d$ the polynomial projector for deficit $s$ is
$$
 M_s=\prod_{k=0,\ k\ne s}^d
 \frac{C-a_{h-k}\mathrm{Id}}{a_{h-s}-a_{h-k}}.
$$
The pair expectation is $(M_s)_{rr}-(M_s)_{rt}$, since the two reversed basis states have equal norms. Summing in **stretched.py** gives Section 15.

As an independent limit calculation expand $(y+x)^r(y-x)^t/2^{d/2}$ in centre and relative coordinates. For odd $s$ the antisymmetric pair has weight
$$
 2^{1-d}\frac{\binom dr}{\binom ds}
 \left(\sum_i(-1)^{s-i}\binom ri\binom t{s-i}\right)^2.
$$
The summed limits agree with the rational functions. The script also checks total pair count and the exact weighted Casimir sum of Section 2.

\newpage

## 26. Reproducibility and sources

**finite.py** builds exterior-power highest-weight spaces directly. For $2j=7,9,11,13,15$ it checks stretched counts and compares singlet characteristic polynomials with those of twice the $T=j$ triple operator at three test interactions. **angular.py** uses exact Wigner six-$j$ values instead of the commutator derivation. It checks row normalization, first and second Casimir moments and the trace bound for $j=5/2,9/2,13/2$ and $k=j,2j-1,2j-3$ across allowed totals. Finite examples are diagnostics, not extrapolations.

[1] Y. M. Zhao, A. Arima and N. Yoshinaga, [Regularities of Many-body Systems Interacting by a Two-body Random Ensemble](https://arxiv.org/abs/nucl-th/0311050v4), [Physics Reports (2004)](https://doi.org/10.1016/j.physrep.2004.07.004). Sections 2.3, 3.1, 5.1 and 5.5. Equation (36) gives the empirical four-body expression $(\lfloor m/3\rfloor+k)/m$, $|k|\le1$. It is its limiting prediction we ask to test.

[2] The same authors, [A simple approach to the angular momentum distribution in the ground states of many-body systems](https://arxiv.org/abs/nucl-th/0112075v1), pp. 3–4: empirical inverse-channel-count prediction for stretched spin.

[3] Y. M. Zhao and A. Arima, [Classification of states of single-j fermions with J-pairing interaction](https://arxiv.org/abs/nucl-th/0404042v2), Eqs. (9)–(11) and following discussion: rank one and the exceptional aligned triples.

[4] J. A. Tropp, [User-Friendly Tail Bounds for Sums of Random Matrices](https://arxiv.org/abs/1004.4389v7), Theorem 1.4.

[5] D. Liu et al., [Neural network study on nuclear ground-state spin distribution within random interaction ensemble](https://arxiv.org/abs/2402.11278v1), 2024. Finite-space predictions and discussion of the empirical approach. See also T. Papenbrock and H. A. Weidenmüller, [spectral widths and their correlations](https://arxiv.org/abs/nucl-th/0404022), which discusses approximate proportionality to spectral radii.
