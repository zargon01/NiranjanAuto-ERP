# NIRANJAN AUTO
# Manufacturing Management & CRM System

**Document Type:** Project Requirements Document (PRD)  
**Project Name:** Niranjan Auto Manufacturing Management System  
**Version:** 1.0  
**Status:** Requirements Gathering  
**Last Updated:** November 2026

---

# 1. PROJECT OVERVIEW

## 1.1 Introduction

Niranjan Auto is an automobile parts manufacturing company.

The objective of this project is to develop a comprehensive Manufacturing Management System with CRM capabilities to digitize and manage the company's entire manufacturing lifecycle.

The system will manage:

- Product management.
- Manufacturing workflow creation.
- Production planning.
- Raw material management.
- Inventory management.
- Machine management.
- Operator management.
- Workforce and wage tracking.
- Production scheduling.
- Production execution.
- Quality control.
- Scrap and byproduct management.
- Batch tracking.
- Production monitoring.
- Gantt chart visualization.
- Business analytics.
- Customer and order management.

The system should be configurable so that different products can have different manufacturing processes.

It should not be restricted to one manufacturing method.

## 1.2 Primary Objective

Create a centralized system where administrators and managers can configure manufacturing processes, allocate resources, execute production orders, monitor progress and maintain complete traceability of materials, machines, operators and finished products.

## 1.3 Core Concept

The system revolves around five primary entities:

1. Products
2. Manufacturing Workflows
3. Production Orders
4. Resources
5. Production Batches

### Product

Defines WHAT the company manufactures.

### Manufacturing Workflow

Defines HOW a particular product is manufactured.

### Production Order

Defines HOW MUCH needs to be manufactured and WHEN.

### Resources

Defines WHICH materials, machines and operators are required.

### Production Batch

Tracks the actual quantities manufactured during production.

---

# 2. USER ROLES AND PERMISSIONS

The application will have three primary login roles:

1. Admin
2. Manager
3. Operator

## 2.1 Admin

Admin is the master controller of the entire system.

Admin should have complete CRUD access across all modules.

### Admin capabilities

- Create, edit and archive products.
- Manage product specifications.
- Create and manage manufacturing workflows.
- Manage workflow versions.
- Manage manufacturing operations.
- Manage raw materials.
- Manage inventory.
- Manage byproducts.
- Manage scrap categories.
- Manage machines.
- Manage machine maintenance.
- Manage operators.
- Manage operator wages.
- Manage managers.
- Manage user accounts.
- Manage suppliers.
- Manage customers.
- Create and modify production orders.
- Configure material calculation formulas.
- Configure recommendation rules.
- Override system calculations.
- Modify production schedules.
- Manage resource allocations.
- Access all reports.
- Access all audit logs.
- Configure system settings.
- Manage permissions.

Admin has complete system-level control.

### Important rule

Records that have already been used in production should generally be archived or deactivated instead of permanently deleted.

Historical manufacturing records must remain accessible.

Examples:

- Machines used in previous production orders.
- Operators who have left the company.
- Previously used workflow versions.
- Completed production orders.
- Inventory transactions.

Inventory transaction history should not be silently overwritten or deleted.

## 2.2 Manager

Manager is responsible for day-to-day manufacturing operations.

### Manager capabilities

- Create production orders.
- Select products.
- Select manufacturing workflows.
- Define production quantities.
- Define required completion dates.
- Create manufacturing workflows, subject to permissions.
- Configure manufacturing operations.
- Assign machines.
- Assign operators.
- Allocate raw materials.
- Review material calculations.
- Override calculated material requirements.
- Approve material allocation.
- Manage production schedules.
- Monitor production progress.
- Classify scrap.
- Classify byproducts.
- Review production deviations.
- Approve production reports.
- Handle defective production.
- Create supplementary production batches.
- Manage partial production.
- View Gantt charts.
- Monitor machine utilization.
- Monitor operator performance.
- View production reports.

Managers should have configurable permissions.

## 2.3 Operator

Operators should have a simplified interface designed specifically for manufacturing execution.

Operators should only see the information required to perform their assigned tasks.

### Operator capabilities

- Login.
- View assigned tasks.
- View assigned machines.
- View operation instructions.
- View required production quantities.
- View material requirements.
- Start assigned operations.
- Pause operations.
- Resume operations.
- Complete operations.
- Enter actual production quantities.
- Enter defective quantities.
- Enter material consumption.
- Report scrap.
- Report byproducts.
- Report machine breakdowns.
- Report material shortages.
- Upload photographs where required.
- Submit production remarks.

Operators should not have access to administrative functions.

---

# 3. PRODUCT MANAGEMENT

Product management will be the starting point of the manufacturing system.

Admin creates products before attaching manufacturing workflows.

## 3.1 Product Creation

Every product should have configurable information.

### Product fields

- Product name.
- Product code.
- Product category.
- Product description.
- Product dimensions.
- Product weight.
- Material specifications.
- Thickness.
- Length.
- Width.
- Height.
- Unit of measurement.
- Technical drawings.
- Product images.
- Quality requirements.
- Manufacturing notes.
- Status.

Additional fields should be configurable.

## 3.2 Example

Product: Metal Bowl

| Field | Value |
|---|---|
| Product Name | Metal Bowl |
| Product Code | NB-001 |
| Category | Metal Components |
| Material | Stainless Steel |
| Thickness | 2 mm |
| Length | 1000 mm |
| Width | 1000 mm |
| Unit | Pieces |

## 3.3 Product Specifications

The system should support different specifications for different products.

Not every product will have the same dimensions or technical requirements.

Product specifications should be configurable rather than hardcoded.

---

# 4. MANUFACTURING WORKFLOW MANAGEMENT

This is one of the most important modules.

The system must provide a configurable manufacturing workflow designer.

A workflow defines the operations required to manufacture a product.

## 4.1 Product and Workflow Relationship

We have established a product-first approach.

The process is:

1. Admin creates a product.
2. Admin creates manufacturing workflows.
3. Workflows are associated with products.
4. Multiple workflows can belong to the same product.
5. Manager selects an appropriate workflow when creating a production order.

## 4.2 Multiple Workflows Per Product

Example:

Product: Metal Bowl

| Workflow | Manufacturing Process | Estimated Time |
|---|---|---|
| Workflow V1 | Cutting → Pressing → Moulding → Polishing | 6 hours |
| Workflow V2 | Laser Cutting → Hydraulic Forming → Polishing | 4 hours |
| Workflow V3 | Outsourced Cutting → Pressing → Polishing | 5 hours |

The same product can be manufactured using different workflows.

## 4.3 Workflow Versioning

Workflows must support version control.

Example:

- Metal Bowl Workflow V1
- Metal Bowl Workflow V2
- Metal Bowl Workflow V3

When a workflow is modified, existing production orders must not be affected.

Each production order must retain the exact workflow version used when it was created.

## 4.4 Workflow Designer

The workflow designer should support:

- Adding operations.
- Removing operations.
- Editing operations.
- Arranging operations.
- Defining dependencies.
- Configuring machines.
- Defining operator requirements.
- Defining material requirements.
- Defining expected processing times.
- Defining expected outputs.
- Defining scrap requirements.
- Defining byproduct requirements.
- Defining quality checks.
- Configuring reporting fields.

## 4.5 Sequential Operations

The system must support sequential manufacturing.

Example:

Cutting
   |
Pressing
   |
Moulding
   |
Polishing
   |
Quality Inspection
   |
Finished Product

An operation starts only after its required predecessor operations are completed.

## 4.6 Parallel Operations

The system must support parallel manufacturing.

Example:

              Cutting
                 |
          +------+------+
          |             |
       Drilling       Pressing
          |             |
       Polishing      Welding
          |             |
          +------+------+
                 |
           Final Assembly
                 |
           Quality Check

Parallel operations can execute independently.

An operation that depends on multiple branches must wait until all required dependencies are satisfied.

## 4.7 Workflow Architecture

Workflows should be represented internally as a Directed Acyclic Graph (DAG).

This supports:

- Sequential execution.
- Parallel execution.
- Multiple dependencies.
- Branch synchronization.
- Dependency validation.

Circular dependencies must be prevented.

Conditional branches can be introduced as a future extension.

## 4.8 Operation Configuration

Every operation should contain configurable properties.

| Property | Description |
|---|---|
| Operation Name | Cutting, pressing, welding, etc. |
| Description | Instructions for the operator |
| Dependencies | Previous operations |
| Machine Requirements | Required machine type |
| Operator Requirements | Required operator skills |
| Material Requirements | Required raw materials |
| Expected Duration | Estimated processing time |
| Expected Input | Expected incoming quantity |
| Expected Output | Expected produced quantity |
| Expected Waste | Expected scrap and byproducts |
| Quality Checks | Required inspection parameters |
| Reporting Fields | Information operator must submit |

## 4.9 Resource Assignment

The workflow defines resource requirements.

Actual machine and operator assignments can happen during production scheduling.

This allows workflows to remain reusable.

---

# 5. PRODUCTION ORDER MANAGEMENT

A production order represents an actual manufacturing requirement.

## 5.1 Production Order Creation

The manager should be able to create a production order.

Required information:

- Production order number.
- Product.
- Selected workflow.
- Workflow version.
- Required quantity.
- Priority.
- Required completion date.
- Customer, if applicable.
- Production instructions.
- Additional remarks.

## 5.2 Example

Production Order #102

| Field | Value |
|---|---|
| Product | Metal Bowl |
| Workflow | Metal Bowl V2 |
| Quantity | 500 |
| Priority | High |
| Deadline | Configurable |
| Created By | Manager A |

## 5.3 Production Planning

After creating a production order, the system should:

1. Identify the selected workflow.
2. Calculate required raw materials.
3. Check inventory availability.
4. Identify suitable machines.
5. Identify suitable operators.
6. Check resource availability.
7. Generate recommendations.
8. Calculate estimated production time.
9. Generate a proposed schedule.
10. Present the plan to the manager.

The manager reviews and approves the plan.

The system must not assume that its calculations are always correct.

---

# 6. MATERIAL CALCULATION ENGINE

The application must contain a configurable material calculation engine.

The calculation engine determines how much raw material is required to manufacture a given quantity.

## 6.1 Calculation Inputs

The calculation engine can consider:

- Product dimensions.
- Product weight.
- Material specifications.
- Raw material dimensions.
- Material thickness.
- Manufacturing workflow.
- Operation-specific material requirements.
- Expected production yield.
- Expected scrap.
- Historical consumption data.

## 6.2 Example

Product: Metal Bowl

Required production: 100 pieces.

One sheet can produce 60 bowls.

Therefore:

100 / 60 = 1.67 sheets.

Required sheets = 2.

Theoretical production capacity = 120 bowls.

Remaining theoretical capacity = 20 bowls.

The actual physical leftover must be evaluated before it is classified as reusable material.

The system must distinguish between:

- Reusable physical leftover.
- Unusable material.
- Scrap.
- Finished products.

## 6.3 Configurable Formulas

Different manufacturing operations require different calculation formulas.

Examples:

- Sheet metal cutting.
- Welding.
- Moulding.
- Casting.
- Machining.
- Polishing.

The calculation engine should allow administrators to configure different formulas.

Dimensions alone should not be assumed sufficient for every manufacturing calculation.

For sheet metal operations, calculations may need to consider:

- Cutting patterns.
- Nesting efficiency.
- Kerf.
- Material thickness.
- Manufacturing tolerances.
- Actual leftover dimensions.

## 6.4 Manual Override

Managers and admins must be able to override calculated quantities.

Example:

System calculates: 10 sheets.

Manager determines: 11 sheets are required.

The manager can update the quantity.

However, the original calculation must be preserved.

### Override history

The system must record:

- Original calculated quantity.
- Final approved quantity.
- User who modified it.
- Modification timestamp.
- Reason for modification.

Significant adjustments can require additional approval.

## 6.5 Recalculation

The system should support recalculating material requirements.

Recalculation must not silently overwrite previously approved values or actual consumption records.

---

# 7. INVENTORY MANAGEMENT

Inventory management must distinguish between different inventory states.

## 7.1 Inventory Categories

The system should support:

1. Raw Materials
2. Byproducts
3. Scrap
4. Work in Progress
5. Finished Goods

## 7.2 Raw Material Inventory

Track:

- Material name.
- Material code.
- Material type.
- Material grade.
- Dimensions.
- Thickness.
- Weight.
- Unit of measurement.
- Available quantity.
- Reserved quantity.
- Issued quantity.
- Actual consumed quantity.
- Supplier.
- Purchase information.
- Storage location.
- Stock history.

## 7.3 Inventory States

Inventory should support the following states:

### Available Stock

Material available for new production orders.

### Reserved Stock

Material allocated to an approved production order.

### Issued Stock

Material physically issued for production.

### Consumed Stock

Material actually consumed during manufacturing.

### Returned Stock

Material returned after production.

These states must be tracked separately.

## 7.4 Inventory Reservation Example

Available SS304 stock: 100 kg.

Production order requires: 30 kg.

After reservation:

| Category | Quantity |
|---|---:|
| Total Stock | 100 kg |
| Reserved | 30 kg |
| Available | 70 kg |

When production starts, the material is issued.

Actual consumption is recorded during production.

Unused material can be returned to inventory after verification.

## 7.5 Inventory Transactions

Every stock movement must create an inventory transaction.

Examples:

- Purchase receipt.
- Material reservation.
- Material issue.
- Material consumption.
- Material return.
- Byproduct creation.
- Scrap generation.
- Stock adjustment.
- Finished goods receipt.

Inventory history must remain auditable.

---

# 8. BYPRODUCT AND SCRAP MANAGEMENT

The system must distinguish between reusable material and unusable waste.

## 8.1 Byproducts

Byproducts are leftover materials that can be reused.

Example:

Two sheets provide capacity for 120 bowls.

Only 100 bowls are required.

A physical leftover section may be reusable.

The system should record:

- Material type.
- Material grade.
- Dimensions.
- Weight.
- Quantity.
- Source production order.
- Source operation.
- Reusability status.
- Storage location.

Byproducts should enter a separate reusable inventory category.

They can be considered for future production orders if technically compatible.

## 8.2 Scrap

Scrap represents material that cannot be reused for manufacturing.

The system should record:

- Scrap category.
- Material type.
- Quantity.
- Weight.
- Source operation.
- Production order.
- Reason.
- Classification user.
- Timestamp.
- Disposal status.

## 8.3 Manager Classification

Managers should be able to classify leftover material as:

- Reusable byproduct.
- Scrap.

The classification should update inventory accordingly.

Classification changes must be recorded in the audit trail.

---

# 9. MACHINE MANAGEMENT

The system must maintain a centralized machine database.

## 9.1 Machine Information

Track:

- Machine name.
- Machine code.
- Machine type.
- Manufacturer.
- Model.
- Serial number.
- Manufacturing capacity.
- Supported operations.
- Technical specifications.
- Current status.
- Maintenance history.
- Location.
- Availability.

## 9.2 Machine Status

Possible statuses:

- Available.
- Reserved.
- Running.
- Idle.
- Under Maintenance.
- Breakdown.
- Inactive.

## 9.3 Machine Assignment

Managers should be able to assign machines to workflow operations.

If an operation requires multiple machines, the manager should be able to add multiple machine assignments.

Each assignment must be associated with the appropriate operation.

## 9.4 Machine Tracking

The system should track:

- Assigned production orders.
- Current operation.
- Operating duration.
- Idle duration.
- Downtime.
- Breakdown history.
- Maintenance schedules.
- Machine utilization.

---

# 10. OPERATOR AND WORKFORCE MANAGEMENT

The system must maintain detailed operator information.

## 10.1 Operator Profile

Track:

- Full name.
- Employee ID.
- Contact information.
- Address.
- Emergency contact.
- Joining date.
- Employment status.
- Skills.
- Qualifications.
- Experience.
- Assigned departments.
- Wage structure.
- Attendance information.
- Work history.

Sensitive personal information should only be accessible to authorized users.

## 10.2 Wage Management

The system should support configurable wage structures.

Examples:

- Hourly wages.
- Daily wages.
- Monthly salary.
- Overtime rates.
- Shift-based payments.

Actual payroll calculations can be developed as a separate module.

## 10.3 Operator Skills

Operators should have configurable skills and qualifications.

Example:

| Operator | Skill | Experience |
|---|---|---|
| Operator A | Hydraulic Press | 5 years |
| Operator B | Welding | 3 years |
| Operator C | Polishing | 4 years |

## 10.4 Operator Assignment

Managers should be able to assign operators to specific workflow operations.

Assignments must consider:

- Required skills.
- Availability.
- Workload.
- Machine compatibility.
- Qualifications.

## 10.5 Operator Performance

The system should eventually track:

- Production quantity.
- Defect quantity.
- Operation completion time.
- Productivity.
- Attendance.
- Machine utilization.
- Historical performance.

Performance comparisons should account for differences in task complexity and working conditions.

---

# 11. INTELLIGENT RESOURCE RECOMMENDATION ENGINE

The system should recommend suitable resources during production planning.

The recommendation engine should be configurable.

## 11.1 Material Recommendations

Example:

Product requires SS304.

| Material | Classification |
|---|---|
| SS304 | Preferred |
| SS316 | Alternative |
| Aluminium | Incompatible |

The system should distinguish between:

- Preferred materials.
- Compatible alternatives.
- Incompatible materials.

Technical compatibility must take priority over preferences.

## 11.2 Machine Recommendations

Example:

| Machine | Classification |
|---|---|
| Hydraulic Press A | Preferred |
| Hydraulic Press B | Suitable |
| Hydraulic Press C | Incompatible |

Recommendations should consider:

- Machine capabilities.
- Capacity.
- Availability.
- Maintenance status.
- Technical compatibility.

## 11.3 Operator Recommendations

Recommendations should consider:

- Skills.
- Experience.
- Qualifications.
- Availability.
- Workload.
- Machine familiarity.
- Historical performance.

## 11.4 Recommendation Rules

Admin should be able to configure:

- Preferred materials.
- Alternative materials.
- Preferred machines.
- Preferred operators.
- Machine compatibility.
- Operator-machine compatibility.
- Product-specific preferences.

Managers retain final assignment control.

Recommendations should not automatically become assignments unless explicitly configured.

---

# 12. PRODUCTION EXECUTION

Once a production order is approved and scheduled, manufacturing begins.

Each workflow operation must maintain its own execution record.

## 12.1 Operation Execution

Every operation should track:

- Planned start time.
- Planned end time.
- Actual start time.
- Actual end time.
- Planned input quantity.
- Actual input quantity.
- Planned output quantity.
- Actual output quantity.
- Good quantity.
- Defective quantity.
- Material consumption.
- Scrap quantity.
- Byproduct quantity.
- Assigned machine.
- Assigned operator.
- Operation status.
- Remarks.

## 12.2 Operation Status

Possible statuses:

- Pending.
- Ready.
- Assigned.
- In Progress.
- Paused.
- Completed.
- On Hold.
- Delayed.
- Failed.
- Cancelled.

## 12.3 Planned Versus Actual Tracking

Every operation must maintain planned and actual values separately.

Example:

Operation: Cutting

| Parameter | Planned | Actual |
|---|---:|---:|
| Raw Material | 2 sheets | 3 sheets |
| Parts Produced | 100 | 100 |
| Defective Parts | 0 | 2 |
| Good Parts | 100 | 98 |

The system must preserve the original plan.

Actual production records must never silently overwrite planned values.

---

# 13. QUALITY CONTROL AND DEFECT MANAGEMENT

Quality control must be integrated into every manufacturing operation.

## 13.1 Defect Recording

Operators should be able to report:

- Defective quantity.
- Defect category.
- Defect description.
- Defect photographs.
- Defect timestamp.
- Related operation.
- Related machine.
- Related production batch.

## 13.2 Quality Inspection

Managers should be able to configure quality checks for each operation.

Examples:

- Dimensional inspection.
- Surface quality.
- Weight verification.
- Thickness verification.
- Welding inspection.
- Visual inspection.

## 13.3 Production Deviations

When actual production differs from planned production:

1. Record the deviation.
2. Notify the manager.
3. Verify the reported information.
4. Approve or reject the deviation.
5. Update actual inventory consumption.
6. Recalculate downstream production requirements.
7. Update scheduling.
8. Record the complete audit history.

---

# 14. BATCH MANAGEMENT SYSTEM

The system must support production batches.

Batch management is important when actual production differs from planned production.

## 14.1 Example

Production Order #102:

Required quantity: 100 Metal Bowls.

Operation A produces:

- Good parts: 98
- Defective parts: 2

The remaining requirement is 2 good parts.

A supplementary batch can be created.

## 14.2 Example Batch Structure

| Batch | Quantity | Good | Defective | Status |
|---|---:|---:|---:|---|
| Batch A | 100 | 98 | 2 | In Progress |
| Batch B | 2 | 2 | 0 | Completed |

## 14.3 Batch Relationships

Supplementary batches must be linked to their original production order.

The system should maintain traceability between:

- Original production order.
- Original batch.
- Supplementary batches.
- Manufacturing operations.
- Material consumption.
- Defective quantities.
- Finished goods.

## 14.4 Partial Production

The system must support partial production.

If an operation produces fewer good parts than expected, the manager can choose how production proceeds.

Possible approaches:

1. Continue with available good parts.
2. Hold downstream operations.
3. Create supplementary batches.
4. Merge batches at a suitable downstream operation.

The manager makes the final decision.

## 14.5 Batch Traceability

The system should know:

- Which materials were used.
- Which machines processed the batch.
- Which operators handled it.
- Which operations were completed.
- Which defects occurred.
- Which supplementary batches were created.

---

# 15. CONFIGURABLE OPERATOR INTERFACE

The operator interface must be configurable.

Different manufacturing operations require different reporting information.

Therefore, reporting fields should not be hardcoded.

## 15.1 Configurable Reporting Fields

Managers should be able to define which fields operators must submit for each operation.

Examples:

### Cutting Operation

Possible fields:

- Material consumed.
- Sheet dimensions.
- Number of pieces cut.
- Defective pieces.
- Scrap quantity.
- Leftover dimensions.
- Machine status.
- Remarks.
- Photographs.

### Polishing Operation

Possible fields:

- Quantity processed.
- Surface quality.
- Defective quantity.
- Inspection result.
- Material consumed.
- Processing time.
- Remarks.

## 15.2 Field Configuration

Each reporting field should support:

- Field name.
- Field type.
- Description.
- Required or optional.
- Default value.
- Validation rules.
- Unit of measurement.
- Minimum value.
- Maximum value.
- Visibility conditions.

Possible field types:

- Text.
- Number.
- Decimal.
- Dropdown.
- Checkbox.
- Date.
- Time.
- Photograph.
- File upload.
- Measurement.

## 15.3 Operator Workflow

The operator should:

1. Login.
2. View assigned operations.
3. Select an assigned task.
4. View machine details.
5. View manufacturing instructions.
6. Start the operation.
7. Submit configured reporting fields.
8. Pause or resume if necessary.
9. Complete the operation.
10. Submit the production report.

---

# 16. PRODUCTION SCHEDULING

The system must provide production scheduling capabilities.

Scheduling should consider:

- Workflow dependencies.
- Machine availability.
- Operator availability.
- Production priorities.
- Processing durations.
- Material availability.
- Shift timings.
- Maintenance schedules.
- Existing production orders.

## 16.1 Scheduling Recommendations

The system should suggest suitable production schedules.

Managers should be able to modify them.

## 16.2 Resource Conflicts

The system should identify:

- Machine double-booking.
- Operator double-booking.
- Insufficient material.
- Machine maintenance conflicts.
- Dependency conflicts.

---

# 17. GANTT CHART AND PRODUCTION MONITORING

The application must provide a Gantt chart.

The Gantt chart will help managers understand production progress.

## 17.1 Gantt Chart Information

Display:

- Production orders.
- Workflow operations.
- Planned start times.
- Planned end times.
- Actual start times.
- Actual end times.
- Operation progress.
- Assigned machines.
- Assigned operators.
- Dependencies.
- Delayed operations.
- Estimated completion time.

## 17.2 Example

| Operation | Start | End | Status |
|---|---|---|---|
| Cutting | 09:00 | 10:00 | Completed |
| Pressing | 10:00 | 12:00 | Completed |
| Moulding | 12:00 | 14:00 | In Progress |
| Polishing | 14:00 | 15:30 | Pending |

## 17.3 ETA Calculation

The system should calculate estimated completion times.

ETA should consider:

- Remaining operation durations.
- Operation dependencies.
- Machine availability.
- Operator availability.
- Production delays.
- Material shortages.
- Supplementary production batches.

When actual production differs from planned production, the ETA should be recalculated.

## 17.4 Production Monitoring Dashboard

Managers should be able to see:

- Total active production orders.
- Completed orders.
- Pending orders.
- Delayed orders.
- Current machine utilization.
- Operator workload.
- Production efficiency.
- Scrap generated.
- Byproducts generated.
- Estimated completion dates.

---

# 18. AUDIT TRAIL

The application must maintain a centralized audit trail.

Every important action should be traceable.

## 18.1 Audit Information

Record:

- User.
- Action.
- Entity.
- Previous value.
- Updated value.
- Timestamp.
- Reason.
- Related production order.

## 18.2 Example

| User | Action | Entity | Time |
|---|---|---|---|
| Manager A | Reserved material | SS304 | 09:15 |
| Manager B | Changed operator | Production #102 | 10:30 |
| Admin | Modified workflow | Metal Bowl V2 | 11:45 |
| Operator A | Completed operation | Pressing | 12:20 |

## 18.3 Audit Requirements

The system should maintain history for:

- Inventory adjustments.
- Material allocation.
- Production deviations.
- Workflow modifications.
- Operator assignments.
- Machine assignments.
- Scrap classification.
- Byproduct classification.
- Manual overrides.
- Production approvals.

Important historical records should be immutable through normal application operations.

---

# 19. CUSTOMER RELATIONSHIP MANAGEMENT

CRM capabilities are part of the broader project.

The detailed customer and order management requirements are still pending clarification.

Potential modules include:

- Customer management.
- Customer contact information.
- Customer-specific products.
- Customer purchase orders.
- Order quantities.
- Delivery deadlines.
- Production order association.
- Delivery tracking.
- Customer order history.
- Customer communication history.

The system should eventually support both:

1. Customer-driven production.
2. Internal production.

The exact business process is yet to be finalized.

---

# 20. FUTURE MANUFACTURING MODELS

The system architecture should be flexible enough to support different manufacturing models.

## 20.1 In-house Manufacturing

All manufacturing operations happen internally.

## 20.2 Semi-finished Processing

Existing components undergo additional manufacturing operations.

## 20.3 Hybrid Manufacturing

Some operations are performed internally and others externally.

Future external processing capabilities may include:

- Supplier management.
- Subcontractor management.
- Material dispatch.
- Outsourced operation tracking.
- Received goods inspection.

These capabilities can be introduced in later development phases.

---

# 21. HIGH-LEVEL SYSTEM ARCHITECTURE

The application will contain the following major modules.

                         NIRANJAN AUTO
                               |
                  MANUFACTURING MANAGEMENT
                               |
       +-----------------------+-----------------------+
       |                       |                       |
   MASTER DATA             PRODUCTION              MANAGEMENT
       |                       |                       |
   Products                Workflows               Employees
   Materials               Production Orders        Machines
   Machines                Scheduling               Suppliers
   Operations              Execution                Customers
   Operators               Batch Tracking           Permissions
       |                       |
       +-----------------------+
                   |
             INVENTORY ENGINE
                   |
       +-----------+-----------+
       |           |           |
     Raw       Byproducts     Scrap
   Materials
                   |
             FINISHED GOODS
                   |
             ANALYTICS
                   |
              GANTT CHART

Additional centralized services:

- Authentication.
- Authorization.
- Recommendation Engine.
- Calculation Engine.
- Audit Trail.
- Notification System.
- Reporting Engine.

---

# 22. IMPORTANT ARCHITECTURAL PRINCIPLES

The following principles should guide application development.

## 22.1 Product and Workflow Separation

Products and workflows must be separate entities.

A product can have multiple workflows.

## 22.2 Workflow Versioning

Production orders must preserve the workflow version used during their creation.

## 22.3 Planned and Actual Separation

Planned values and actual values must always be stored separately.

## 22.4 Inventory Transaction History

Every inventory movement must be recorded.

## 22.5 Resource Allocation

Machine and operator assignments must be associated with specific production operations.

## 22.6 Batch Traceability

Every batch must be traceable to its original production order.

## 22.7 Configurable Business Rules

Manufacturing formulas, reporting fields and recommendation preferences should be configurable.

## 22.8 Role-Based Access Control

Permissions should be managed centrally.

## 22.9 Auditability

Important manufacturing and inventory actions must be auditable.

## 22.10 Scalability

The architecture must support additional manufacturing processes without requiring major structural changes.

---

# 23. CONFIRMED BUSINESS DECISIONS

The following decisions have been established during requirements gathering.

| No. | Requirement | Decision |
|---|---|---|
| 1 | Product creation | Product-first approach |
| 2 | Multiple workflows per product | Supported |
| 3 | Workflow versioning | Required |
| 4 | Sequential operations | Supported |
| 5 | Parallel operations | Supported |
| 6 | Workflow architecture | DAG |
| 7 | Material calculation | Automatic |
| 8 | Manual calculation override | Supported |
| 9 | Resource recommendations | Supported |
| 10 | Manager approval | Required for resource planning |
| 11 | Inventory reservation | Supported |
| 12 | Inventory transaction history | Required |
| 13 | Byproduct management | Supported |
| 14 | Scrap management | Supported |
| 15 | Machine management | Required |
| 16 | Operator management | Required |
| 17 | Wage tracking | Required |
| 18 | Admin access | Complete system control |
| 19 | Manager access | Manufacturing management |
| 20 | Operator access | Assigned tasks only |
| 21 | Planned vs actual tracking | Required |
| 22 | Production deviation handling | Required |
| 23 | Supplementary production batches | Supported |
| 24 | Partial production | Supported |
| 25 | Manager decision on partial production | Required |
| 26 | Gantt chart | Required |
| 27 | ETA recalculation | Required |
| 28 | Audit trail | Required |
| 29 | Operator reporting interface | Configurable |
| 30 | Quality control | Integrated into operations |

---

# 24. REQUIREMENTS STILL TO BE CLARIFIED

The following areas require further discussion before finalizing the complete requirements.

## 24.1 Customer Management

- How are customer orders received?
- Can production orders exist without customers?
- Should customers have login access?
- Is customer delivery tracking required?

## 24.2 Procurement

- How are raw materials purchased?
- Should purchase orders be generated?
- Should suppliers have accounts?
- Should the system track material purchase costs?

## 24.3 Inventory Operations

- Who can approve stock adjustments?
- Should stock transfers between warehouses be supported?
- Is barcode or QR code tracking required?
- Should physical stock audits be supported?

## 24.4 Operator Attendance

- Should operators clock in and clock out?
- Should attendance affect scheduling?
- Should shift management be included?

## 24.5 Machine Maintenance

- Should preventive maintenance be scheduled?
- Should operators report breakdowns?
- Should maintenance downtime automatically affect scheduling?

## 24.6 Quality Management

- Should defective products be reworked?
- Should quality inspection be required after every operation?
- Should rejected products be automatically moved to scrap?
- Should quality approval be mandatory before finished goods enter inventory?

## 24.7 Financial Management

- Should the system calculate production costs?
- Should material costs be tracked?
- Should machine operating costs be calculated?
- Should operator wages contribute to production costing?
- Should cost-per-product reports be available?

## 24.8 Notifications

- Should managers receive notifications for production delays?
- Should operators receive task assignment notifications?
- Should admins receive low-stock alerts?
- Should machine breakdowns trigger notifications?

## 24.9 Reporting and Analytics

- Production efficiency.
- Material consumption.
- Scrap percentage.
- Byproduct recovery.
- Machine utilization.
- Operator productivity.
- Production cost.
- Order completion performance.

## 24.10 Technology and Deployment

- Web application or desktop application.
- Mobile application requirements.
- Database selection.
- Hosting infrastructure.
- Backup and recovery.
- Authentication mechanism.
- Integration requirements.

---

# 25. PROJECT DEVELOPMENT APPROACH

The project should be developed in phases.

## Phase 1: Foundation

- Authentication.
- Role-based permissions.
- Admin dashboard.
- Product management.
- Machine management.
- Operator management.
- Material master data.

## Phase 2: Manufacturing Workflow

- Workflow designer.
- Workflow versioning.
- Sequential operations.
- Parallel operations.
- Operation configuration.
- Machine requirements.
- Operator requirements.

## Phase 3: Inventory and Planning

- Inventory management.
- Material calculation engine.
- Material reservation.
- Material allocation.
- Byproduct management.
- Scrap management.
- Resource recommendations.

## Phase 4: Production Execution

- Production order creation.
- Resource allocation.
- Operator dashboard.
- Configurable reporting forms.
- Production execution.
- Planned versus actual tracking.
- Defect reporting.

## Phase 5: Advanced Production

- Batch management.
- Supplementary batches.
- Partial production.
- Production deviations.
- Quality management.
- Machine breakdown tracking.

## Phase 6: Scheduling and Analytics

- Production scheduling.
- Gantt charts.
- ETA calculations.
- Machine utilization.
- Operator workload.
- Production reports.
- Analytics dashboard.

## Phase 7: CRM and Extended Modules

- Customer management.
- Supplier management.
- Procurement.
- Purchase orders.
- Delivery tracking.
- Financial reporting.

---

# 26. FINAL PROJECT VISION

The ultimate objective is to build a centralized manufacturing management platform for Niranjan Auto.

The system should provide complete visibility into the manufacturing lifecycle.

From the moment a product is configured and a production order is created, the system should manage the complete process:

1. Product selection.
2. Workflow selection.
3. Material calculation.
4. Inventory availability checking.
5. Machine recommendations.
6. Operator recommendations.
7. Resource allocation.
8. Production scheduling.
9. Manufacturing execution.
10. Quality inspection.
11. Scrap classification.
12. Byproduct recovery.
13. Batch tracking.
14. Production monitoring.
15. Finished goods management.
16. Production reporting.

The system must be configurable, auditable and scalable.

The most important design principle is:

**The application should adapt to Niranjan Auto's manufacturing processes rather than forcing the company to adapt its manufacturing processes to the application.**

---

# END OF DOCUMENT
