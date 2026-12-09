# Test Datasets & Data Governance

Repeatable test execution requires deterministic, rich data structures that accurately represent real-world brewing recipes, multi-judge sensory feedback, and BJCP competition scoring.

* [Canonical Dataset A Reference](./dataset_a_reference.md) — Specification of Dataset A ("Ben", UUID `fc7645e7-e8ab-4c93-bba3-a13ced7af08d`), comprising 64 beers (including Czech Trail Boss with 10+ reviewer consensus), 132 evaluations, and Steve Sarkisian Pro scoresheets
* [Test Data Portability Architecture](./data_portability.md) — Packaging, version-controlling, and seeding Dataset A across remote staging, local Supabase Docker, and offline mock runners
