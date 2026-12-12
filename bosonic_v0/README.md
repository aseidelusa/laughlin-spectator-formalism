# Bosonic V0 materials: reading guide and AI assistance

## Current analytic proof

Start with [analytic/bosonic_laughlin_gap.pdf](analytic/bosonic_laughlin_gap.pdf) and its [guide](analytic/README.md). The current source/PDF pair includes a disclosure cover followed by the original scientific text. The draft supplied was developed with substantial AI assistance. The model used was **Astra 6.2 Ultra**. ChatGPT (OpenAI) separately assisted the associated research, reviews, companion derivation, and archive preparation.

This proof gives $0.0843823861\ldots>1/12$ on the plane and the same coefficient in the spherical thermodynamic lower limit. It is presented for direct human verification and remains separate from the stronger computational certificates below.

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
