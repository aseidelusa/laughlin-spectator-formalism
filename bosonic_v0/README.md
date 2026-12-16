# Bosonic V0 materials: reading guide and AI assistance

## Planar and spherical analytic proof

Start with [analytic/bosonic_laughlin_gap.pdf](analytic/bosonic_laughlin_gap.pdf) and its [guide](analytic/README.md). The current source/PDF pair includes a disclosure cover followed by the original scientific text. The draft supplied was developed with substantial AI assistance. The model used was **Astra 6.2 Ultra**. ChatGPT (OpenAI) separately assisted the associated research, reviews, companion derivation, and archive preparation.

This proof gives $0.0843823861\ldots>1/12$ on the plane and the same coefficient in the spherical thermodynamic lower limit. It is presented for direct human verification and remains separate from the stronger computational certificates below.

## Full infinite-cylinder contact interaction

The [cylinder package](cylinder/README.md) contains a hand-checkable proof for every circumference $2\pi/\kappa$, $\kappa>0$, and every finite $N\ge2$ on the full orbital lattice $\mathbb Z$. The physical contact interaction, normalized to unit planar two-particle energy, obeys

$$
H^2\succeq\frac{\Lambda_B(\kappa)}{1000}H,
\qquad
\widehat H^2\succeq\frac1{1000}\widehat H.
$$

Here $\Lambda_B$ is the exact cylinder two-particle gap, defined in the [supplied report](cylinder/REPORT.md) and [result index](../RESULTS.md#cylinder-normalization-and-scope). The Hamiltonian $\widehat H$ assigns coefficient one to each unordered-pair range projector, rescaling the two pair-momentum parities separately. The bounds hold above the entire zero-mode space and in every total momentum sector, with no occupation cap. They concern the infinite axis; finite orbital cuts and a particular infinite-particle representation are outside the theorem.

Read [cylinder.pdf](cylinder/cylinder.pdf) or its matching [LaTeX source](cylinder/cylinder.tex). All arithmetic is printed in the proof. The seven supplied files, including the optional standard-library checker, original report, journal, transcript, and checksum manifest, are preserved unchanged. The [fresh arithmetic replay](../verification/cylinder/README.md) passed and is recorded separately from the supplied log. This is an AI-assisted research argument presented for direct human verification; that description does not assert completed independent human review.

## Physical half-gap on the plane and sphere

The [planar half-gap package](physical_half_gap/README.md) proves the uniform physical bound $0.534751907789950963953\ldots$ for all particle numbers and angular momenta. A single witness already gives $0.534341161156462585\ldots$.

The new [spherical half-gap package](spherical_half_gap/README.md) transfers the same exact two-witness coefficient to every flux $Q\ge10^8$ and every $N\ge2$. At the smaller threshold $Q\ge10^4$, its first witness proves $0.5273669007338577889\ldots>1/2$ and retains a positive disjoint-contact term. The thresholds are independent of particle number. The proof PDF, LaTeX source, frozen witnesses, standard-library verifier, and exact replay records are included.

These are AI-assisted computer-assisted proofs for the physical Hamiltonians. Their disclosures and review status are recorded in the package guides, [AI_ASSISTANCE.md](../AI_ASSISTANCE.md), and [PROVENANCE.md](../PROVENANCE.md). The source material and internal checksums of the supplied spherical package are preserved.

The whole-space auxiliary bound $G_n(1,1)>I/16$ has its own [companion note](../spectator_formalism/whole_space_corollary/README.md). The physical half-gap does not imply $G_n(1,1)\succeq I/2$ on the full auxiliary space. Positivity of the bare $G_n(1,0)$ for every spectator number also remains open.

## Preserved computational package

The [computational guide](computational/README.md) describes the earlier $0.273929630203939\ldots$ planar certificate. Its rederivation, code, verification, and exposition belong to the AI-assisted research workflow acknowledged in [AI_ASSISTANCE.md](../AI_ASSISTANCE.md). This parent guide supplies the disclosure without changing the imported package.

The following PDFs are preserved historical research materials:

- [Two-tag rederivation report](computational/bosonic_v0_two_tag_gap_rederivation.pdf), with its source in the same directory.
- [Gap_of_gaps-7.pdf](computational/input/Gap_of_gaps-7.pdf).
- [uniform_two_tag_contact_gap.pdf](computational/input/uniform_two_tag_contact_gap.pdf).

The two input PDFs contain the tables used to reconstruct the certificate record. All 18 original files in `computational/`, including these PDFs, are retained byte for byte with their internal checksum manifest. A missing AI notice in an imported PDF is not a claim that it was produced without AI. Read or redistribute these historical files with this guide and the root disclosure.

The exact tools/models used for every historical document are not fully reconstructed. The component-level record does not assign all of them to a single ChatGPT model.

## Scope of the evidence

[RESULTS.md](../RESULTS.md) gives the current statements and normalization; [PROVENANCE.md](../PROVENANCE.md) identifies the sources. The analytic proof is presented for direct human verification. The computational results additionally use exact certificate checks. AI-assisted review, exact arithmetic, formal proof-assistant certification, and independent human peer review are distinct; only the checks described in the [verification guide](../verification/README.md) are claimed here.
