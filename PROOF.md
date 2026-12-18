# A unified witness of mediator incompatibility from spatial entanglement and temporal correlations

## Abstract

A probe experiment can implement a measurement on a mediator without a detector on the mediator. This measurement consists of the rest of the experiment, with its other inputs fixed. We identify such a test incompatible with a sharp mediator variable by bounding what is achievable after reading the variable and forgetting the result. In the two-contact spatial experiment a fully resolving sharp readout puts the resulting data in the separable set. In time, conservation puts the output from definite charge in the convex hull of charge sectors and bounds the aligned temporal Bell score by two. For a binary probe we characterize exactly which functions of the probe charge and mediator variable give both temporal guarantees uniformly over preparations and dynamics. They must separate the probe labels at every fixed mediator label. Counterexamples delineate the roles of sharpness, alignment and the number of spatial contacts.

## 1. Operational content

The spatial witness of [5] and the spatial no-go result of [6] concern information exchanged between separate probes. In the temporal tests [3,4] the probe itself persists. Our question is which statistics of that surviving probe can still certify incompatibility on the mediator. We use an operational meaning of a physical variable, specified by its possible tests. The conclusion concerns such tests, without a claim about the unique microscopic realization of a variable.

Incompatibility means absence of a joint measurement with the specified marginals on every preparation. A physical variable can be read indirectly. In particular, preparing an auxiliary probe, interacting it with \(M\), then reading only the probe is a measurement whose sole incoming system is \(M\).

The theorem uses the following operational conventions and protocol hypotheses.

* Preparations admit external randomization and all devices respect such mixing. Outcomes on one part leave conditional preparations of the rest. Ignoring a record recovers the corresponding mixture. Independent devices compose, tests on disjoint systems interchange without changing joint data, and discarding the results of a local test cannot signal to a disjoint system. Allowed tests include composed experiments with fixed auxiliary inputs, classical processing of outcomes and discarding. Preparations agreeing on all tests can be substituted as inputs to such tests.
* A **sharp** variable \(T\) admits a repeatable readout that leaves every compatible measurement statistically unchanged when its record is ignored. Repeatability means that conditional on reading \(t\), the resulting preparation gives \(t\) with certainty on immediate retest. Fix one such readout and denote its action with the record forgotten by \(D\). This is the operational definition of sharpness of Chiribella and Yuan [1]. A classical register with unrestricted reading satisfies it by copying. Sharpness concerns a variable independently of the interaction to be tested. We do not assume that \(D\) leaves arbitrary tests unchanged.
* For spatial mediation take a **nondegenerate** sharp variable of \(M\). This means all preparations giving \(t\) with certainty agree on every test of \(M\). Write \(m_t\) for this preparation. This specifies the sense of fully resolved classical information used here. Maximal cardinality of a distinguishable set alone need not imply this condition. For temporal mediation the sharp variable appearing in the total conserved quantity may be degenerate.
* The initial preparations are independent except for explicitly allowed classical mixtures. No other system carries information between the probes or participates in the isolated temporal interaction. Measurement choices and first outcomes have no side channel to the interaction. Probe calibration holds on conditional preparations as well.

We use ordinary probabilities for experimental records and mixtures. There is no quantum representation postulate for states, effects, composites, probabilities or transformations. No equation of motion, reversibility or dimension bound on \(M\) enters. Formulas use discrete notation. For general labels take standard Borel spaces with measurable kernels and conditional preparations having the stated properties. Sums over labels then denote integrals against outcome laws, convex hulls include all such barycenters, and repeatability means sharpness of the conditional preparation at the recorded label almost surely. Take measurable charges and, where needed, measurable decoding of a unique possible label. This idealization requires sharp preparations for the proposed readout. Finite accuracy would require a separate error budget.

## 2. The witness theorem

Cut an experiment where a sharp variable \(T\) could be read. For each setting take the rest of the experiment as a measurement \(F\) at the cut. Condition on any earlier record and fix all independent inputs. A disjoint test that can be moved before the cut may be included in that earlier record.

**Theorem (spatial and temporal witnesses).** Under the operational conditions of Section 1, if every continuation test at the indicated mediator input is compatible with \(T\), the data admit a common refinement by a classical record \(t\) of definite \(T\). Its distribution may depend on the preparation at that input, but is independent of the choice of continuation. This imposes the following constraints.

1. After a local interaction of \(A\) with \(M\) followed by one of \(M\) with \(B\), the product-test data of \(A,B\) are separable. Use the mediator input between the interactions, moving the local test of \(A\) before that input.
2. For \(Q\) interacting with \(M\), use the mediator input at the start of the interaction. Suppose the total \(c(Z,T)\) is conserved as in (1) and separates the probe labels at each fixed mediator label. The output from a definite probe charge belongs to the convex hull of definite-charge preparations. Moreover, in the calibrated binary protocol of Section 4 with the same two settings at the two times,
\[
               |E_{ZZ}-E_{ZX}+E_{XZ}+E_{XX}|\le 2 .
\]
For binary charge, separation is necessary for either temporal guarantee to hold uniformly over all such interactions and preparations.

Thus violation in any of these experiments certifies a pair of incompatible physical variables on \(M\) alone. One is \(T\), the other a measurement implemented by fixing the remaining inputs and reading the probe. Section 3 extends the spatial conclusion to repetitions with tomography across the mediator cut. Sections 5 and 6 show why an unspecified conserved scalar or arbitrary repeated mediation without a condition on composite systems cannot give the same universal inference.

**Common argument.** For any preparation \(s\) at the mediator input let \(m_{s,t}\) be the preparation left on reading \(t\). It is definite in \(T\) by repeatability. Sharpness gives, simultaneously for all compatible continuations \(F\) and outcome events \(b\),
\[
        F(b\mid s)=F(b\mid Ds)
        =\int F(b\mid m_{s,t})\,P_T(dt\mid s).
\]
This is a single refinement across settings. No joint distribution for their counterfactual outcomes is needed. In the spatial experiment \(m_{s,t}=m_t\). In the temporal experiment the same ensemble works for each supplied probe pole.

More generally, let \(K\) be any constraint on the data after a finite sequence of such readouts is inserted and its results forgotten. Data outside \(K\) imply incompatibility at some insertion. Insert the readouts one at a time in temporal order. At each insertion the earlier data are unchanged. On a conditional preparation \(s\) at the cut the continuation probabilities change from \(F(s)\) to \(F(Ds)\). Compatibility of \(F,T\) implies equality by sharpness. Averaging over earlier records preserves equality. Equality at every insertion would give identical original and fully modified data, contradicting exclusion from \(K\). In particular, an excess of \(\epsilon>0\) in a linear score over its upper bound on \(K\) implies that at least one of \(n\) insertions changes the score by at least \(\epsilon/n\) in magnitude, by telescoping. \(\square\)

In space the readout intercepts the only route from one probe to the other. In time the probe itself continues through the experiment, so spatial separability across the times would be unjustified. Conservation constrains the records available after the same insertion. We now derive the constraints on the refined data.

## 3. Spatial bound

Take independent initial \(A,M,B\). Let \(A\) interact with \(M\), then \(M\) with \(B\). The data are product-test statistics on \(A,B\). Entanglement is certified when these exclude every mixture of product preparations, including limits in the topology of the tested probabilities. This includes all entanglement detectable by tomography of the controlled probes, without requiring a spatial Bell violation.

For settings \(i,j\) and outcomes \(a,b\), move the test of \(A\) just after the first interaction. Write \(p(a|i)\) for its outcome law and \(s_{a|i}\) for the conditional mediator preparation. Fix the initial \(B\), perform the second interaction and read \(B\) at setting \(j\). This is a measurement \(F_j\) on \(M\). The actual probability is \(p(a|i)F_j(b|s_{a|i})\). Inserting the readout at the remaining mediator port gives
\[
\begin{aligned}
P_D(a,b|i,j)
&=\sum_t p(a|i)P(t|s_{a|i}) F_j(b|m_t)\\
&=\sum_t w_t P(a|i,\alpha_t)P(b|j,\beta_t).
\end{aligned}
\]
Indeed, read \(T\) before testing \(A\). Then \(w_t,\alpha_t\) are the probability of \(t\) and conditional preparation of \(A\), independent of \(i,j\). Interchange of disjoint tests proves equality of the first two factors after this reordering. For continuous readouts this is equality of measures on events \((a,dt)\). Repeatability and nondegeneracy give \(m_t\) even when \(a,i\) are known. The preparation \(\beta_t\) results from \(m_t\) and the fixed \(B\) by the second interaction and discarding \(M\). Null events contribute zero. Thus the inserted data are separable. Classical mixtures of initial products simply enlarge the mixing label. Entanglement forces incompatibility between \(T\) and some \(F_j\). No tomography of a composite involving \(M\) was used.

For example, take two binary variables \(X,Z\) on each probe with no preparation definite in both. Perfect correlation or anticorrelation of both matching pairs is impossible after insertion. Independent binary outcomes constrained to agree or disagree with certainty must each be definite. Both constraints would hold in almost every product component. If each probe satisfies \(x^2+z^2\le1\) on the means, a quantitative version is
\[
|\langle X_A X_B\rangle|+|\langle Z_A Z_B\rangle|\le 1
\]
on separable data by Cauchy's inequality and averaging. The perfect target gives two.

**Repeated mediation.** Allow any finite sequence of operations on \(AM\) or \(BM\), with local laboratories including their own retained systems. Suppose product tests across \(M\) and the rest determine joint states at intervening cuts. If all measurements of \(M\) were compatible with \(T\), condition on each outcome of any test of the rest. Inserting \(D\) would preserve all such product data, hence the joint state. After insertion the state is a mixture of products of \(m_t\) with the conditional rest. Indeed, conditional also on any test outcome of the rest, the mediator state is still \(m_t\), and tomography identifies the joint state from these product statistics. Starting from a product, each interaction acts on two factors while the other laboratory stays independent. The readout restores a mixture of threefold products. Induction and final discarding give separability. Hence entanglement implies an incompatible pair on \(M\). Limits of these protocols obey the same closed separability bound.

A distinct conclusion is available without tomography at repeated cuts. Suppose the local readout is sharp also on \(MR\) with any spectator \(R\) at a cut, and every joint state sharp in \(T\) factors as \(m_t\) and a state of \(R\). Then the product induction applies after insertion, and Section 2 gives incompatibility of reading \(T\) on \(M\) with a continuation on \(MR\). The latter can involve relational information. Inferring two standalone measurements of \(M\) from this last argument alone would be incorrect in theories with degrees of freedom invisible in local statistics [2]. Neither extra condition for repetitions enters the two-step proof.

## 4. Temporal bounds

Let \(Z,T\) have labels \(z,t\) on \(Q,M\). Use the following consequence of exact conservation of a function \(c\) of these local results. Whenever both input labels \(z,t\) are sharp, the final joint charge test is supported on
\[
                         c(z',t')=c(z,t).                        \tag{1}
\]
This statement about allowed and forbidden transformations follows from conservation of the full distribution of the total for all inputs. It does not require assigning initial values to unmeasured superpositions. The structural condition is
\[
      z\longmapsto c(z,t)\text{ is injective for every }t .        \tag{2}
\]
In particular \(c(z,t)=e(z)+h(t)\) works for distinct probe energies \(e(z)\), with arbitrary degeneracies in \(h\).

### Coherence generation

Insert the sharp readout on \(M\) before the interaction, and fix an input probe preparation definite in \(Z\). For each branch \(t\), read \(T\) again at the output for the argument. By (1) and (2) the conditional final probe preparation for \(t'\) is definite in \(Z\), since at most one \(z'\) is allowed. Forgetting the final readout on \(M\) leaves every probe statistic unchanged. Forgetting both records therefore yields a mixture of definite-\(Z\) preparations. For continuous outcomes the conditional law is concentrated on a singleton for almost every occupied \(t'\).

Thus an output outside that hull, certified by probe tests, witnesses incompatibility between \(T\) and one of those tests pulled back through the interaction with fixed probe input. In particular if on every definite-\(Z\) state a binary \(X\) is unbiased, any nonzero output \(X\) mean suffices. The task of evolving from definite \(Z\) to definite \(X\) is included. Population changes alone do not certify coherence.

**Possibility formulation.** For the definite-to-definite test one may replace probabilities by sets of possible records. Require the same readout rule for compatible tests with equality of possible outcomes, compositional branching by union over records, repeatability and local discarding. A sharp output \(X\) requires the same sole result in every possible branch. Every branch above is sharp in \(Z\), a contradiction if \(Z,X\) cannot both be sharp. Likewise in Section 3 the inserted spatial records form a union of Cartesian products of possible records, one for each classical branch. The two perfect matching constraints force both labels to be definite in every nonempty branch. These certainty arguments require neither numerical probabilities nor probe geometry.

### Aligned temporal Bell test

Use two binary tests \(Z,X\), values \(+1,-1\), at each of two times. Let \(E_{UV}\) be the mean product when the first test is \(U\) and the second \(V\). The score of [3] is
\[
      \mathcal B=|E_{ZZ}-E_{ZX}+E_{XZ}+E_{XX}|.                  \tag{3}
\]
These are four separate sequential tests. No noninvasiveness of the first probe measurement is imposed. Use the following calibration.

* The means \(z,x\) on every preparation satisfy \(z^2+x^2\le1\). A first test with result \(a\) leaves the corresponding pole \(Z_a\) or \(X_a\), of coordinates \((a,0)\) or \((0,a)\).
* There are probe preparations \(\rho(z,x)\) on the unit disk, containing the four poles, for which ordinary mixing agrees with mixing of the coordinates. Other states and other coordinates are allowed. In fact it suffices to have the following property of the poles. For any test event \(f\) impossible on one \(Z\) pole,
\[
        f(X_+)=f(X_-)=\tfrac12(f(Z_+)+f(Z_-)).                  \tag{4}
\]

To derive (4), write \(f=A+Bz+Cx\) on the calibrated disk. Indeed every point sufficiently near the center is a mixture of the four poles, whose opposite midpoints agree. This gives the affine expression there, and mixing any point with the center extends it to the disk. At the pole \((\sigma,0)\) where \(f=0\), \(B=-\sigma A\). At \(z=\sigma(1-u^2)/(1+u^2)\), \(x=\pm2u/(1+u^2)\), nonnegativity gives \(|C|\le A u\) for every positive \(u\), so \(C=0\). Only operational mixing relationships and an uncertainty inequality enter. For example, the inequality follows if the linear combinations \(az+bx\) of means with \(a^2+b^2=1\) are binary-test means, by choosing the direction of the mean vector.

Fix the initial probe with arbitrary means \(z,x\). Work first with independent inputs, so the incoming mediator preparation is independent of the first outcome. A setting-independent mixture of products is covered by applying the signed bound to each product before averaging. The continuation tests on \(M\) supply the indicated pole, apply the common interaction and read the second probe observable. Insert \(D\) on \(M\). The conditional mediator preparations form the same ensemble for all settings and first results. Fix such a preparation with sharp \(t\). Put
\[
 p=P(Z'=-\mid Z_+),\quad q=P(Z'=+\mid Z_-),\quad
 s=1-p-q,\quad d=q-p ,
\]
where \(Z'\) denotes the final charge test.

For each possible output \(t'\) the relation between input and output signs given by (1) is a partial one-to-one map by (2). All its edges therefore either preserve sign or reverse it. Group the \(t'\)'s into corresponding classes \(S,R\), putting empty relations in \(S\). Test the class and final sign jointly. Each of the four events is impossible on at least one input \(Z\) pole. From their probabilities on \(Z_+,Z_-\) and (4) we obtain
\[
\begin{array}{c|rrrr}
      & (S,+)&(S,-)&(R,+)&(R,-)\\\hline
 Z_+ &1-p&0&0&p\\
 Z_- &0&1-q&q&0\\
 X_+\text{ or }X_- &(1-p)/2&(1-q)/2&q/2&p/2 .
\end{array}                                                        \tag{5}
\]
For each row, testing the class alone leaves a conditional probe preparation in each occupied class, independent of the final probe test chosen. If the two cells of a class have weights \(A,B\), its contribution \(y\) to the unconditioned final \(X\) mean obeys
\[
                 y^2+(A-B)^2\le (A+B)^2.                         \tag{6}
\]
Divide by the squared class probability and use the disk bound, or take \(y=0\) at zero weight.

The first two rows have zero final \(X\) mean by (6). Their final \(Z\) means are \(s+d,-s+d\). The last row gives final \(Z\) mean \(d\) and bounds the absolute final \(X\) mean by \(\sqrt{(1-p)(1-q)}+\sqrt{pq}\). Multiplying by the first sign and averaging with the actual first-test probabilities gives
\[
 E_{ZZ}=s+dz,\quad E_{ZX}=0,\quad E_{XZ}=dx,\quad
 |E_{XX}|\le\sqrt{(1-p)(1-q)}+\sqrt{pq}.                          \tag{7}
\]
In particular the cross term \(dx\) cannot generally be discarded.

Put \(r=\min(p+q,2-p-q)\). Then \(|s|=1-r,\ |d|\le r\). Of \((p,q)\) and \((1-p,1-q)\), the pair with smaller sum has geometric mean \(\sqrt{r^2-d^2}/2\). The other has geometric mean at most its arithmetic mean \(1-r/2\). As \(|z+x|\le\sqrt2\), (7) yields
\[
\mathcal B\le2-\tfrac32r+\sqrt2\,|d|+\tfrac12\sqrt{r^2-d^2}
             \le 2 .                                             \tag{8}
\]
Indeed the last two positive terms are the inner product of \((\sqrt2,1/2)\) with \((|d|,\sqrt{r^2-d^2})\), at most \(3r/2\). This includes \(r=0\). The signed expression in (3) averages linearly over the inserted record, so its absolute value after averaging is at most two. A violation therefore identifies an incompatible pair by Section 2. This completes the bounds in the theorem. \(\square\)

## 5. Necessity of resolving the probe and limits of the inference

For binary \(Z\), if (2) fails at \(t_*\), both signs give the same total there. Take \(M\) a classical register, initially \(t_*\), unchanged by the interaction. At other labels do nothing. At \(t_*\), rotate a probe disk by
\[
               (z,x)\longmapsto (az+bx,-bz+ax),\quad a^2+b^2=1.
\]
This preserves the distribution of the total for every input, including mixtures correlated with the register. It can equally be performed by a continuous rotation in that sector, conserving the total throughout. With \(a=0,b=-1\) it sends \(Z_+\) to \(X_+\). With \(a=4/5,b=3/5\), the correlations in the order of (3) are \(a,-b,b,a\) for any initial probe, giving \(14/5\). These are two choices of interaction. A classical register carries no incompatible pair. Thus (2) is necessary and sufficient for each of the two uniform temporal exclusions under the other stated hypotheses. Specifically the total \(z+t+zt\) from [4], on signs, is constant at \(-1\) for \(t=-1\). Its conservation alone does not give the proposed inference for unrestricted mediator preparation.

Two other distinctions are important.

* Mean conservation is weaker. For total \(z+t\) take a classical register with labels \(-1,0,1\). At input \(0\), read \(Z\), write its result into the register, and prepare \(X_+\). Act identically elsewhere. This preserves the mean for every input yet creates coherence from \(Z_+\). Similarly a classical exchange of sharp charges can change populations while obeying exact conservation.
* Alignment and the specified choice of transverse test matter. To illustrate, replace \(X\) in (3) by a test \(Y\) with mean \(3z/5+4x/5\) and first-test outputs at its two antipodal unit vectors. Use a classical register with charges \(0,-2\) and total \(z+t\). At \(-2\) do nothing. At \(0\), write \(u=(1+z)/2,\ v=1-u\). In a branch remaining at \(0\) output unnormalized sign weights \(u,16v/25\) and unnormalized \(X\) mean \(4x/5\). In the other branch of weight \(9v/25\) output \(Z_+\) and set the register to \(-2\). The first branch satisfies (6) because \(x^2\le4uv\). Both input total weights are preserved. Starting at register \(0\), the resulting probe means are \(z'=16z/25+9/25,\ x'=4x/5\). For initial \((z,x)=(4/5,3/5)\), writing \(a=3/5,\ b=4/5\), the signed score is
\[
 \frac{16}{25}(1+a^2)+\frac9{25}\big((1+a^2)z+b(1+a)x\big)
        +\frac45 b^2=\frac{6408}{3125}>2 .
\]
Thus taking an arbitrary incompatible second observable in place of the orthogonal one can invalidate the inference for general irreversible dynamics even with exact additive conservation. The aligned protocol in (3) uses the actual pair in Lemma 1 of [3].

## 6. Attainability without quantum postulates

Here are explicit operational models showing that the excluded data can occur. A disk system admits the means \((z,x)\) in the unit disk, binary tests with mean any unit directional projection, and readouts leaving the indicated pole. All test events are affine and nonnegative. A joint refinement of \(Z\) has each cell vanishing on one pole, hence proportional to one sign probability by the argument for (4). Every compatible test is consequently preserved by reading \(Z\) and forgetting the sign. The readout is repeatable and sharp, and \(X\) is incompatible with it. This argument also applies to either axis after rotation.

**Spatial example.** Permit the two-disk preparation giving for directional tests \(u,v\) the probabilities
\[
                 P(a,b|u,v)=(1+ab\,u\cdot v)/4 .
\]
They are nonnegative with uniform marginals. Conditioning gives the disk point \(a u\) on the other system after reading \(u\), or \(b v\) after reading \(v\). One consistent collection of devices uses mixtures of independent blocks of singles and such pairs, single-site pole readouts, discarding, wire exchanges and replacement of any two sites by a fresh pair. These operations preserve this class, including upon conditioning. One can represent each block by its product-test table and compose disjoint blocks by multiplying probabilities. Discarding sums an index, conditioning selects a slice, and replacement tensors the remaining table with a fresh block. Thus the rules agree on different decompositions of the same data. Prepare this pair on \(AM\) in the first interaction and exchange \(M,B\) in the second. The final \(AB\) violates the bound of Section 3 by a factor of two.

**Temporal examples.** Instead permit mixtures of products of disks, with independent composition and the following operations. Exchanging identical disks conserves the additive total, and sends a probe prepared at \(Z_+\) to \(X_+\) if the mediator starts at \(X_+\). To attain a Bell violation we give a second operation. Write the probe's sign probabilities as \(u,1-u\), the mediator's as \(v,1-v\), and their \(X\) means as \(2h,2k\). Thus \(h^2\le u(1-u)\), \(k^2\le v(1-v)\). Put
\[
 A=uv,\quad B=u(1-v),\quad C=(1-u)v,\quad D=(1-u)(1-v).
\]
With \(a=4/5,\ b=3/5\), form
\[
 B'=a^2 B+b^2 C+2ab hk,\qquad C'=b^2 B+a^2 C-2ab hk.
\]
Output a mixture with sharp mediator sign. For sign \(+\), give the probe unnormalized \(Z\) weights \(A,C'\) and \(X\) mean contribution \(2(ahv-buk)\). For sign \(-\), use weights \(B',D\) and contribution \(2(ah(1-v)+b(1-u)k)\).

Both new weights are nonnegative since \(|hk|\le\sqrt{BC}\). The sums \(A,B'+C',D\) preserve the three total-charge probabilities. The output states are valid, since
\[
\begin{aligned}
 AC'-(ahv-buk)^2
 &=a^2 v^2[u(1-u)-h^2]+b^2 u^2[v(1-v)-k^2],\\
 B'D-(ah(1-v)+b(1-u)k)^2
 &=a^2(1-v)^2[u(1-u)-h^2]+b^2(1-u)^2[v(1-v)-k^2].
\end{aligned}
\]
Both are nonnegative, precisely the disk inequalities in the two branches. All unnormalized coordinates are separately affine on product inputs. They are linear combinations of joint test probabilities, so extending by mixing is well defined even if product decompositions are nonunique. Acting on two factors of a mixture of products leaves the same class on any number of systems. For mediator \(X_+\), the probe output means are
\[
                 z'=a^2 z+ab x,\qquad x'=a x-b z .
\]
Hence the score is \(a^2+b+ab+a=63/25\). This realizes the temporal test even in a model with no entangled preparations. The common witness concerns incompatibility of mediator variables, with no requirement that a two-time distribution be a spatial state.

### What fails for a merely repeatable charge

Keep the disk probe. Give a completely classical register three values \(+,-,*\). Its test \(T\) returns the indicated sign on \(+,-\), and tosses a fair coin on \(*\). The result can be repeated with certainty by writing its answer into the register. Every register measurement is compatible with \(T\) since the register value can be copied before sampling any responses. No repeatable readout of \(T\) preserves the test for \(*\) on input \(*\), since it must leave a definite sign. Thus this \(T\) fails precisely the minimal disturbance requirement.

Use the exact additive total \(Z+T\). On input \(+,-\) do nothing. On \(*\), apply the two-branch probe rule just proved with the **numerical constants** \(v=k=1/2\), writing the branch sign into the register. This is an allowed affine instrument on the disk by the two slack identities. It needs no second disk. The input and output total probabilities at \(2,0,-2\) are both \(u/2,1/2,(1-u)/2\), including when conservation is tested on arbitrary mixtures by conditioning on the classical register. Starting at \(*\) gives exactly \(63/25\) and creates a nonzero transverse mean from a pole. Even the exact \(Z_+\) to \(X_+\) task can be faked by another instrument. At \(*\) measure \(Z\), write the result into the register and prepare \(X_+\). The same three total probabilities follow directly. These examples distinguish conservation of the entire observable distribution from an assumption that a noisy observable was a resolved classical charge all along.

### Why the location of the incompatible pair matters

Here is a finite example of the obstruction in [2] to dropping the repeated-cut qualification in Section 3. We use a restriction on allowed preparations in binary phase space, in the spirit of [8]. The construction uses only uniform distributions, mixtures and operations on bits. On \(n\) wires take two binary strings \(q,p\). Allow mixtures of preparations with \(q,p\) independent and uniform respectively on
\[
     q_0+U,\qquad p_0+U^\perp,
\]
where \(U\) is any subspace of even-weight strings over the field of two elements. Orthogonality uses the binary dot product. Independent products use direct sums. To discard all but the wires \(J\), let \(V\) consist of restrictions of members of \(U\) supported in \(J\). The projection of \(U^\perp\) onto \(J\) is \(V^\perp\) by taking perpendiculars. The projected position coset is a disjoint union of cosets of \(V\). This proves closure under discarding.

Allow invertible parity-preserving linear gates \(q\mapsto Gq,\ p\mapsto G^{-\mathsf T}p\) and translations. These take the two subspaces to \(GU,(GU)^\perp\). To read \(c\cdot q\), report the bit and add a uniform random multiple of \(c\) to \(p\). On each nonempty branch the new subspace is \(U\cap c^\perp\), since its perpendicular is \(U^\perp+\operatorname{span}(c)\). To read \(d\cdot p\) for even \(d\), add a uniform random multiple of \(d\) to \(q\) after reporting the bit. The new subspace is \(U+\operatorname{span}(d)\). In both cases independence within each initial component persists. Use compositions, mixtures and classical processing of these operations. Disjoint operations commute and the local randomization does not signal. On a single wire \(M\), \(U=0\), so \(p\) is uniform independent of \(q\). Even with independent auxiliary inputs every measurement of \(M\) is a stochastic function of the one bit \(T=q\). In fact its local response is independent of the incoming momentum bit even conditional on its value. Flipping all momentum bits preserves each independent auxiliary distribution because the all-ones vector belongs to every \(U^\perp\). The flip commutes with each gate since parity preservation gives \(G^{-\mathsf T}\mathbf 1=\mathbf 1\), and it leaves every allowed readout unchanged since each momentum test has even weight. This symmetry persists under discarding, appending independent inputs and conditioning on classical records. The readout of \(q\) is sharp and nondegenerate. Its bit can also be copied to two blank wires by adding it to both positions, a parity-preserving gate.

Each laboratory holds two wires. Test \(Z\) by reading the first position and \(X\) by reading the sum of the two momentum bits, with bit \(j\) reported as \((-1)^j\). For a two-wire component, \(U\) is either zero or the span of \(11\). In the first case \(X\) is unbiased, in the second \(Z\) is unbiased. In particular \(|z|+|x|\le1\) on all laboratory preparations.

Start with zero offsets, \(U_A=\operatorname{span}(11)\), \(U_B=U_M=0\). Exchange the second wire of \(A\) with \(M\), add the position of \(M\) to both positions of \(B\), then undo the exchange, always using the specified inverse transpose on momenta. Each gate is local to one laboratory and \(M\). The initial position generator \(11,0,00\) in order \(A,M,B\) becomes \(10,1,00\), then \(10,1,11\), finally \(11,0,11\). Thus \(Z_A=Z_B\) with certainty and \(X_A=X_B\) with certainty by orthogonality of the final momenta to this generator. The data exclude all mixtures of product preparations. Yet all tests on \(M\) alone remain compatible. The phase information is accessible only in joint tests. For example, after the first exchange the sum of the momentum bits on the first wire of \(A\) and on \(M\) is zero. Reading \(T\) makes this sum uniform without changing any product-test statistics across that cut, since local tests on \(M\) cannot sense its momentum. This example concerns repeated mediation and leaves the two-contact argument intact.

## 7. An alternative to postulating a sharp mediator readout

Here is an independent route in finite dimension. Suppose the mediator state set is compact, finite dimensional and convex, described by its measurement statistics. Allow every finite list of nonnegative affine functions summing to one as a measurement, and ordinary preparation conditional on its result. For the temporal case take the finite-outcome mediator charge to be extreme among measurements with its outcome set, meaning that it admits no nontrivial convex decomposition into two such measurements. Under these alternative conditions the two-contact spatial experiment and both temporal experiments imply existence of two incompatible mediator measurements when the corresponding bound fails. The extension to repeated spatial contacts still requires the tomography condition in Section 3 for this conclusion. We need neither specify a sharp readout nor assume a classical decomposition. This version need not identify the charge as one of the incompatible pair.

We include the proof of the needed simplex fact [7]. Assume all measurement pairs are compatible. Write the unit function as \(1=\sum_i e_i\) for nonzero nonnegative affine functions on distinct extreme rays of the positive cone. An extreme ray means that both parts in any positive splitting of its generator are nonnegative multiples of the generator. To justify this finite decomposition, normalize the cone by value one at a relative interior state. Such a state exists by taking the centroid of an affinely spanning simplex of preparations. A nonnegative affine function vanishing there vanishes identically by considering opposite directions from the point. The normalized section is compact since it is closed and slopes are bounded by positivity on a ball about this state. Every point of this section is a finite convex combination of extreme points. Indeed in positive dimension extend a line through any relative interior point to its two boundary endpoints. Each boundary point lies on a supporting hyperplane in the affine hull. To see this, approximate it by exterior points, take a nearest point in the section for each, and pass to a convergent subsequence of the unit directions from nearest to exterior point. The nearest points tend to the boundary point, and the limiting direction supports the section by the inequality obtained by differentiating squared distance along each segment from a nearest point. A supporting face has smaller dimension and its extreme points are extreme in the section. Induction starting with singleton sections proves the assertion. The extreme points correspond to extreme rays by normalization of any positive splitting. Rescale and combine proportional generators to obtain the displayed decomposition.

Every binary effect \(f\) is compatible with the measurement \((e_i)_i\). Its cells in a joint test split each \(e_i\), so \(f=\sum_i \lambda_i e_i\) with \(0\le\lambda_i\le1\). Apply this to \(f=e_j/\max e_j\). Extremality and distinct rays force all coefficients except the \(j\)th to vanish. Thus \(\max e_j=1\). At a maximizing state \(m_j\) all other \(e_i\) vanish. Consequently every effect on any state \(s\) agrees with its value on \(\sum_i e_i(s)m_i\), proving equality of those states. The \(m_i\) are distinguished by the \(e_i\). Reading \(i\) and preparing \(m_i\) now gives a repeatable, statistically invisible nondegenerate readout.

For the temporal case the charge is a deterministic function of \(i\). Otherwise at some \(m_i\) there are two outcomes of positive probability. Transfer a sufficiently small multiple of \(e_i\) between those two effects with either sign. The resulting lists remain nonnegative on every \(m_j\) and hence everywhere, giving a forbidden convex decomposition. Therefore the finer readout just constructed prepares states of definite charge. For Section 4 use this finer readout at the input and the original charge at the output. Among repeated spatial protocols the extra condition is needed even here, since a single wire in the preceding example has the full binary simplex and admits all its stochastic tests. Sections 3 and 4 therefore apply within the specified scopes under the supposition of universal compatibility, proving it impossible whenever a witness fires. This alternative uses a richness assumption on static measurements, without placing a further restriction on interactions.

## References

1. G. Chiribella and X. Yuan, [Bridging the gap between general probabilistic theories and the device-independent framework for nonlocality and contextuality](https://arxiv.org/abs/1504.02395), Definition 29 for the sharpness convention.
2. N. Tibau Vidal, C. Marletto, V. Vedral and G. Chiribella, [Bose-Marletto-Vedral experiment without observable spacetime superpositions](https://arxiv.org/abs/2506.21122).
3. G. Di Pietra et al., [Temporal Entanglement and Witnesses of Non-Classicality](https://arxiv.org/abs/2506.15474v2), Eq. (1) and Lemma 1.
4. G. Di Pietra and C. Marletto, [Temporal witnesses of non-classicality and conservation laws](https://arxiv.org/abs/2205.00198), Eq. (2).
5. C. Marletto and V. Vedral, [Witnessing non-classicality beyond quantum theory](https://arxiv.org/abs/2003.07974), Theorem 1.
6. T. D. Galley, F. Giacomini and J. H. Selby, [A no-go theorem on the nature of the gravitational field beyond quantum theory](https://arxiv.org/abs/2012.01441).
7. M. Plávala, [All measurements in a probabilistic theory are compatible if and only if the state space is a simplex](https://arxiv.org/abs/1608.05614).
8. R. W. Spekkens, [Quasi-quantization: classical statistical theories with an epistemic restriction](https://arxiv.org/abs/1409.5041).
