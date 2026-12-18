# Clarifications to ask Amit

## 1. Scope of class-linked tests and documents

The Track B schema contains `applies_to_component_class` for tests and `linked_component_class` for documents, but these fields do not identify a specific assembly. The wording says class-based tests apply "on an affected assembly", while the schema does not encode that assembly relationship.

**Question:** Should class-linked tests and documents be included globally whenever the changed component class appears in at least one affected assembly, or does the real client system have an additional assembly-to-class association that we should model?

This is the highest-impact assumption because it can change the number of tests and documents returned. The current prototype uses the global interpretation and states it clearly in the UI, README and memo.

## 2. Replacement-part equivalence

The brief gives a component class field and says to analyze a part replacement, but it does not define the equivalence checks needed to approve the replacement itself. The synthetic generator uses same-class substitutes for realistic sample data, while the pasted-request API only verifies that the replacement component exists in the catalogue and warns that equivalence is not assessed. Confirm whether the client expects same-class validation, electrical/mechanical specification checks, footprint/package checks, supplier qualification or a separate approved-alternate record.
