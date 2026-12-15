# Proposal 2: Invoice Data Extraction

| Numeric target | Build time | Business value |
|---|---|---|
| **Field-level F1 ≥ 0.90** | 6 weeks | Medium: Saves typing, but only for one team. |

## Problem
The finance team types invoice number, date, vendor, tax and total into the accounting system by hand. It is slow and typing errors can cause wrong payments.

## Approach
OCR followed by a pre-trained layout-aware extraction model, with arithmetic validation rules.

**Why:** Vendor layouts differ, so fixed templates break often. A pre-trained layout model reads position and text together and needs far fewer labelled pages than training from scratch.

## Data needed
1,000 invoices from at least 50 vendors, with the 5 fields labelled. About 800 for training and validation, 200 for testing.

## Success metric
Field-level F1 ≥ 0.90. 200 held-out invoices, including vendors never seen in training. Exact match per field.

## Build plan
- Weeks 1-2: collect and label invoices
- Weeks 3-4: OCR, model fine-tuning
- Week 5: validation rules, review screen
- Week 6: pilot with finance

## Trade-offs
- Poor scans and handwriting will lower accuracy
- Line items are out of scope for version 1
- Human review reduces the time saved

## Biggest risk
Low-quality scans. Mitigation: Reject unreadable pages and route them to manual entry.

## Human in the loop
Mandatory: A finance user approves every invoice before payment, because one wrong digit can cause a wrong payment.

## Assumptions
- Past invoices and their entered values are available
- Mostly printed, English invoices
- A finance user gives 2 hours a week for labelling checks
- GPU access for fine-tuning
