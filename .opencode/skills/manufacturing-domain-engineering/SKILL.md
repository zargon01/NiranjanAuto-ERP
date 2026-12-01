---
name: manufacturing-domain-engineering
description: Apply approved manufacturing domain rules when designing and implementing production workflows, material calculations, inventory consumption, quality and traceability in Niranjan Auto ERP.
---

# Manufacturing Domain Engineering

## Purpose

Ensure that manufacturing functionality reflects real production operations
rather than generic CRUD application behaviour.

Manufacturing logic must follow the authoritative PRD, approved clarification
records and accepted decisions.

Never invent physical, mathematical or operational rules to make an
implementation appear complete.

## 1. Core Principles

- Manufacturing processes must be configurable.
- Do not hardcode one manufacturing workflow for every product.
- Preserve workflow and calculation versions.
- Maintain traceability from orders to production and inventory transactions.
- Use actual approved inputs for calculations.
- Make assumptions explicit.
- Never silently substitute materials.
- Preserve original calculations and historical records.
- Distinguish estimates from committed actual values.
- Respect physical manufacturing constraints.

## 2. Manufacturing Domain Concepts

Understand the relationships between:

- Products.
- Materials.
- Units of measurement.
- Manufacturing workflows.
- Workflow operations.
- Workflow versions.
- Production orders.
- Planned resources.
- Machines.
- Operators.
- Material reservations.
- Material consumption.
- Production execution.
- Batches.
- Byproducts and scrap.
- Quality inspections.
- Rework.
- Finished inventory.

Maintain clear ownership of each concept within its module.

Do not create duplicate sources of truth for the same business entity.

## 3. Configurable Manufacturing Workflows

Manufacturing workflows must support the approved configuration model.

Consider:

- Sequential operations.
- Parallel operations where approved.
- Operation-specific inputs.
- Operation-specific material requirements.
- Machine and operator requirements.
- Workflow versioning.
- Workflow activation.
- Order-specific snapshots.
- Execution progress.

Do not hardcode operation sequences into frontend screens or backend endpoints.

A production order must use the appropriate approved workflow version and
preserve the relevant snapshot according to the approved lifecycle.

## 4. Material Master

Material calculations must use the authoritative shared material master.

Respect:

- Base units of measurement.
- Material-specific conversion factors.
- Versioned material properties.
- Density configuration.
- Material-specific dimensions.
- Approved material availability information.

Do not assume all materials use the same unit or conversion rule.

Do not invent missing density, thickness or other physical properties.

If required data is missing, follow the approved blocking and validation rules.

## 5. Material Calculation Lifecycle

Respect the approved candidate-stage and final-stage calculation mechanism.

The calculation process must:

1. Identify the relevant workflow operation.
2. Identify the product and material.
3. Collect the required inputs.
4. Validate input completeness.
5. Apply the approved calculation rules.
6. Preserve calculation precision.
7. Identify missing inputs.
8. Produce an explainable estimate.
9. Apply permitted overrides where authorised.
10. Preserve the committed calculation snapshot.

Do not introduce an expression language, script engine or general-purpose
formula builder unless explicitly approved.

Calculation configuration belongs in the approved workflow configuration model.

## 6. Simple-Shape Material Calculations

Use simple geometric shapes as calculation proxies when approved.

Do not unnecessarily calculate complex physical part geometry when the
approved method uses simpler shapes.

For rectangular parts:
- Use relevant length and width dimensions.
- Account for approved kerf and edge-trim allowances.
- Apply the approved sheet-fit rules.

For circular disks:
- A square bounding rectangle with side equal to the disk diameter may be
  used for fit calculations.
- Use actual circular area for material utilisation calculations.
- Do not confuse bounding-rectangle area with physical disk area.

For other non-rectangular parts:
- Use approved configured yield or proxy shapes.
- Identify the difference between proxy allowance and physical scrap.

Do not implement full nesting optimisation unless approved.

## 7. Stock Selection and Fit

Follow the approved manual stock-selection model.

- The user selects the stock material.
- The system evaluates whether it fits the required dimensions.
- Explain why stock is unsuitable.
- Present useful alternatives when available.
- Do not silently substitute another stock item.
- Do not automatically overproduce.

Where approved, a Manager may override a conservative proxy-based rejection
with a reason and confirmation of physical producibility.

An override must never bypass an actual physical manufacturing constraint.

## 8. Material Calculation Precision

Use Decimal-compatible arithmetic.

Follow approved precision:

| Quantity | Precision |
|---|---:|
| Pieces and sheets | Whole number |
| Mass | 3 decimal places |
| Length and area | 2 decimal places |
| Percentages | 2 decimal places |
| Money | 2 decimal places |
| Kerf and trim | 2 decimal places |

Apply rounding once at the approved commitment boundary using the approved
round-half-up rule.

Avoid intermediate rounding.

Do not use binary floating-point arithmetic for business-critical material,
mass or cost calculations.

## 9. Calculation Overrides

Overrides must follow approved significance and approval rules.

- Preserve the original calculated values.
- Record the overridden values.
- Require a reason where required.
- Record the responsible user.
- Preserve relevant history.
- Require independent approval for significant overrides.
- Never permit prohibited self-approval.

Do not allow an override to bypass a hard physical constraint.

Do not create additional override permissions without approval.

## 10. Production Orders

A production order must preserve its relevant approved planning information.

Consider:

- Product and quantity.
- Workflow version.
- Planned operations.
- Material requirements.
- Resource requirements.
- Calculation snapshots.
- Approval history.
- Revisions.
- Execution status.

Respect the approved distinction between mutable drafts and committed or
approved records.

Do not silently alter an approved plan when master data changes.

## 11. Inventory and Material Consumption

Production must interact with inventory through authoritative inventory
transactions.

Distinguish:

- Available stock.
- Reserved stock.
- Consumed stock.
- Returned material.
- Scrap.
- Byproducts.
- Finished output.

Every relevant movement must preserve traceability.

Do not directly overwrite inventory balances.

Prevent duplicate consumption and unsafe concurrent allocations.

Follow the approved ledger and immutability model.

## 12. Production Execution

Execution should reflect actual shop-floor activities.

Track relevant information such as:

- Production order.
- Operation.
- Assigned machine.
- Assigned operator.
- Start and completion.
- Planned and actual quantities.
- Material consumption.
- Production output.
- Deviations.
- Quality results.
- Supporting attachments.

Only collect information required by approved workflows.

Do not expose unnecessary technical complexity to operators.

## 13. Quality and Rework

Quality functionality must preserve historical inspection and production records.

Consider:

- Inspection requirements.
- Accepted quantities.
- Rejected quantities.
- Defect information.
- Quality decisions.
- Rework instructions.
- Rework traceability.
- Final disposition.

Do not silently modify original production results after a quality decision.

Corrections and rework must follow approved record and transaction rules.

## 14. Traceability

Maintain traceability between relevant business records.

Where applicable, trace:

- Customer order to production order.
- Production order to workflow version.
- Production order to material reservations.
- Material lots or stock records to consumption.
- Operations to machines and operators.
- Execution to batches.
- Batches to finished output.
- Quality results to affected production.
- Rework to original production.
- Inventory movements to source transactions.

Use explicit relationships and references.

Do not rely exclusively on free-text descriptions for traceability.

## 15. Resource Planning

Respect configurable resource requirements.

Consider:

- Machine capability.
- Machine availability.
- Operator skills.
- Operator availability.
- Scheduling constraints.
- Resource conflicts.
- Production sequence.
- Estimated completion.

Recommendations must be explainable.

Do not automatically assign or substitute resources where the approved
workflow requires a user decision.

## 16. Testing Manufacturing Logic

Test manufacturing logic independently of the UI.

Include:

- Normal calculation cases.
- Boundary dimensions.
- Invalid dimensions.
- Missing material properties.
- Unit conversions.
- Circular and non-rectangular proxy calculations.
- Sheet-fit rejection.
- Permitted overrides.
- Prohibited overrides.
- Decimal precision and rounding.
- Inventory reservations.
- Concurrent consumption.
- Production state transitions.
- Traceability.
- Rework and quality scenarios.

Use realistic test data.

Do not treat a successful API response as proof that the physical calculation
is correct.

## 17. Documentation

Update relevant:

- Module specifications.
- Manufacturing calculation documentation.
- Workflow documentation.
- Database documentation.
- API contracts.
- Approved decision references.
- Test scenarios.
- Engineering lessons.

Document formulas with:

- Inputs.
- Units.
- Assumptions.
- Calculation method.
- Precision.
- Rounding boundary.
- Expected output.
- Limitations.

Documentation must distinguish approved rules from assumptions and
unresolved requirements.

## 18. Completion Checklist

- [ ] Approved requirements reviewed.
- [ ] Relevant decisions reviewed.
- [ ] Workflow configuration respected.
- [ ] Material master rules respected.
- [ ] Calculation inputs validated.
- [ ] Precision and rounding respected.
- [ ] Overrides follow approval rules.
- [ ] Inventory uses authoritative transactions.
- [ ] Historical records preserved.
- [ ] Traceability maintained.
- [ ] Physical constraints respected.
- [ ] Manufacturing tests pass.
- [ ] Documentation updated.

## 19. Boundaries

This skill governs manufacturing-domain engineering.

It does not authorise:
- Inventing manufacturing rules.
- Changing approved calculation methods.
- Introducing full nesting optimisation.
- Automatically substituting stock.
- Bypassing physical constraints.
- Weakening inventory integrity.
- Changing approved workflow behaviour.
- Treating missing physical properties as zero.
- Declaring unverified calculations correct.
