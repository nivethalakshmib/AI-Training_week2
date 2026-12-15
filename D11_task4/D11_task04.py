import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def set_cell_background(cell, fill_hex):
    """Apply solid background shading to a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    """Set internal padding (in dxa) for a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def add_callout_box(doc, title, paragraphs_list, bg_hex="EFF6FF", border_hex="2563EB"):
    """Render a left-accented callout box."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_background(cell, bg_hex)
    set_cell_margins(cell, top=140, bottom=140, left=200, right=180)

    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    left = OxmlElement('w:left')
    left.set(qn('w:val'), 'single')
    left.set(qn('w:sz'), '24')
    left.set(qn('w:space'), '0')
    left.set(qn('w:color'), border_hex)
    tcBorders.append(left)
    for side in ['top', 'right', 'bottom']:
        b = OxmlElement(f'w:{side}')
        b.set(qn('w:val'), 'none')
        tcBorders.append(b)
    tcPr.append(tcBorders)

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(4)
    r_title = p0.add_run(title)
    r_title.bold = True
    r_title.font.size = Pt(11)
    r_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    for idx, text in enumerate(paragraphs_list):
        p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2 if idx < len(paragraphs_list) - 1 else 0)
        r = p.add_run(text)
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)


def build_peer_review_doc(filename="Task_2_Peer_Review_and_Final_Proposals.docx"):
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(10.5)
    style.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # Document Header
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_after = Pt(2)
    r_sub = title_p.add_run("TASK - 2 | PEER REVIEW, FEEDBACK INTEGRATION & FINAL PROPOSALS")
    r_sub.bold = True
    r_sub.font.size = Pt(9.5)
    r_sub.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(6)
    r_h1 = h1.add_run("ML Project Proposals — Peer Review & Final Submission Package")
    r_h1.bold = True
    r_h1.font.size = Pt(20)
    r_h1.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    meta_p = doc.add_paragraph()
    meta_p.paragraph_format.space_after = Pt(12)
    r_meta = meta_p.add_run(
        "Concepts: Peer Review, Giving & Receiving Constructive Feedback, Iterative Proposal Refinement  |  "
        "Deliverables: 2 Peer Review Forms, Feedback Change Log, Bonus Evaluation & Final 5 Proposals"
    )
    r_meta.italic = True
    r_meta.font.size = Pt(9.5)
    r_meta.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

    # Section 1: Peer Review Forms
    s1 = doc.add_paragraph()
    s1.paragraph_format.space_before = Pt(8)
    s1.paragraph_format.space_after = Pt(6)
    r_s1 = s1.add_run("1. Peer Review Forms (2 Peer Proposals Evaluated)")
    r_s1.bold = True
    r_s1.font.size = Pt(14)
    r_s1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    reviews = [
        {
            "title": "Peer Review Form #1 — Proposal Evaluated: Support Ticket Triage",
            "checklist": "Checklist Status: Problem Statement [Pass] | Numeric Target [Pass] | Baseline & Metric [Pass] | Data & Split Strategy [Pass] | Risk & HITL [Pass]",
            "strengths": [
                "Pragmatic Model & Baseline Selection: Choosing TF-IDF + Logistic Regression before jumping to expensive transformers keeps latency, training cost, and explainability optimal for an 8-class routing problem.",
                "Leakage-Free Validation Design: Holding out the newest 20% of tickets by timestamp accurately simulates production drift and prevents future-to-past data leakage.",
                "Actionable Human-in-the-Loop (HITL) Threshold: Routing predictions below a 0.60 confidence score to a human dispatcher protects customer experience while automating high-certainty tickets."
            ],
            "improvements": [
                "Define Explicit Handling for Multi-Intent Tickets: Add a multi-label fallback or secondary routing tag rule so tickets spanning two departments (e.g., billing + technical bug) are not misrouted.",
                "Specify Confidence Calibration & Threshold Tuning: Clarify using Platt scaling or isotonic regression on validation data so the 0.60 probability cutoff reflects true empirical accuracy.",
                "Add Post-Deployment Drift Monitoring: Include a weekly label-distribution and confidence-score drift check to trigger retraining when new product features launch."
            ]
        },
        {
            "title": "Peer Review Form #2 — Proposal Evaluated: Card Fraud Detection",
            "checklist": "Checklist Status: Problem Statement [Pass] | Numeric Target [Pass] | Baseline & Metric [Pass] | Data & Split Strategy [Pass] | Risk & HITL [Pass]",
            "strengths": [
                "Realistic Chargeback-Aware Evaluation: Holding out the final 2 months only after chargeback labels have matured prevents false-negative label noise during backtesting.",
                "Strict Latency & Fallback Architecture: Enforcing a p95 scoring SLA under 100 ms alongside existing deterministic rules guarantees safe payment processing without checkout friction.",
                "Precision-Constrained Recall Metric: Optimizing Recall at 50% Precision (>= 0.75) directly aligns model thresholds with analyst review capacity and customer false-positive costs."
            ],
            "improvements": [
                "Include Cost-Weighted Loss / Dollar-Volume Metric: Supplement transaction-count recall with a dollar-weighted fraud capture metric so high-value transactions are prioritized.",
                "Clarify Cold-Start Handling for New Cards/Accounts: Specify fallback features (device fingerprint, IP velocity, merchant category risk) when customer transaction history is empty.",
                "Define Shadow-Run Exit Criteria: State concrete KPIs (e.g., alert volume <= X/day, p99 latency < 120 ms, zero rule-engine regressions) required to graduate from shadow mode to live decisioning."
            ]
        }
    ]

    for rev in reviews:
        p_rt = doc.add_paragraph()
        p_rt.paragraph_format.space_before = Pt(8)
        p_rt.paragraph_format.space_after = Pt(2)
        r_rt = p_rt.add_run(rev["title"])
        r_rt.bold = True
        r_rt.font.size = Pt(11.5)
        r_rt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

        p_chk = doc.add_paragraph()
        p_chk.paragraph_format.space_after = Pt(4)
        r_chk = p_chk.add_run(rev["checklist"])
        r_chk.font.size = Pt(9.5)
        r_chk.font.color.rgb = RGBColor(0x05, 0x96, 0x69)
        r_chk.bold = True

        tbl = doc.add_table(rows=4, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        headers = ["3 Key Strengths", "3 Actionable Improvement Points"]
        for c_idx, h_text in enumerate(headers):
            cell = tbl.cell(0, c_idx)
            set_cell_background(cell, "1E3A8A" if c_idx == 0 else "0F766E")
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            r = p.add_run(h_text)
            r.bold = True
            r.font.size = Pt(10)
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

        for r_idx in range(3):
            for c_idx, key in enumerate(["strengths", "improvements"]):
                cell = tbl.cell(r_idx + 1, c_idx)
                set_cell_background(cell, "F8FAFC" if r_idx % 2 == 0 else "FFFFFF")
                set_cell_margins(cell, top=70, bottom=70, left=120, right=120)
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                r = p.add_run(f"{r_idx + 1}. {rev[key][r_idx]}")
                r.font.size = Pt(9.5)

    # Section 2: Bonus Challenge
    s2 = doc.add_paragraph()
    s2.paragraph_format.space_before = Pt(14)
    s2.paragraph_format.space_after = Pt(6)
    r_s2 = s2.add_run("2. Bonus Challenge — Best Peer Proposal Selection")
    r_s2.bold = True
    r_s2.font.size = Pt(14)
    r_s2.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    add_callout_box(
        doc,
        "Selected Strongest Proposal: Proposal 1 — Support Ticket Triage",
        [
            "Why It Is the Strongest Overall Proposal:",
            "1. Highest ROI-to-Complexity Ratio: Delivers High business value in just 3 weeks using an interpretable, low-cost linear baseline (TF-IDF + Logistic Regression) rather than over-engineering with deep learning.",
            "2. Production-Ready Data & Leakage Discipline: Leverages 10,000 existing resolved tickets (>=500 per class) with PII stripping and a strict chronological 80/20 holdout split.",
            "3. Complete Operational Safety Net: Combines a concrete numeric target (Macro-F1 >= 0.85), upfront label-noise mitigation (manual audit of 300 tickets), and a clear 0.60 confidence threshold for human dispatcher fallback."
        ],
        bg_hex="EFF6FF",
        border_hex="2563EB"
    )

    # Section 3: Feedback Change Log
    s3 = doc.add_paragraph()
    s3.paragraph_format.space_before = Pt(14)
    s3.paragraph_format.space_after = Pt(6)
    r_s3 = s3.add_run("3. Peer Feedback Collected & Updates Applied (Change Log)")
    r_s3.bold = True
    r_s3.font.size = Pt(14)
    r_s3.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    changelog_data = [
        ("1. Support Ticket Triage", "Clarify multi-issue handling & probability calibration", "Added probability calibration on validation set for the 0.60 cutoff and a secondary tag/dispatcher escalation rule for multi-department tickets."),
        ("2. Invoice Data Extraction", "Define unreadable scan rejection criteria & field-level error checks", "Added DPI/OCR confidence threshold (<0.75) for automatic manual-entry routing plus cross-field subtotal + tax = total arithmetic checks."),
        ("3. Product Demand Forecasting", "Address new-SKU cold start & stock-out imputation", "Specified category-level average fallback for new products (<30 days history) and explicit stock-out indicator flags in training."),
        ("4. HR Policy Q&A Assistant", "Prevent stale policy citations & quantify refusal rate", "Added document version/effective-date metadata filtering and a target refusal precision metric on out-of-scope test queries."),
        ("5. Card Fraud Detection", "Specify cold-start features & shadow-run graduation KPIs", "Added device/IP velocity features for new accounts and explicit shadow-run exit criteria (p95 < 100 ms, alert cap <= analyst SLA).")
    ]

    cl_tbl = doc.add_table(rows=len(changelog_data) + 1, cols=3)
    cl_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cl_headers = ["Proposal", "Peer Feedback Received", "Final Update Incorporated"]
    for idx, text in enumerate(cl_headers):
        cell = cl_tbl.cell(0, idx)
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        r = p.add_run(text)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for row_idx, row_vals in enumerate(changelog_data, start=1):
        for col_idx, val in enumerate(row_vals):
            cell = cl_tbl.cell(row_idx, col_idx)
            set_cell_background(cell, "F8FAFC" if row_idx % 2 == 1 else "FFFFFF")
            set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(9)
            if col_idx == 0:
                r.bold = True

    doc.add_page_break()

    # Section 4: Final Updated Versions of All 5 Proposals
    s4 = doc.add_paragraph()
    s4.paragraph_format.space_before = Pt(0)
    s4.paragraph_format.space_after = Pt(8)
    r_s4 = s4.add_run("4. Final Updated Versions of All 5 Project Proposals")
    r_s4.bold = True
    r_s4.font.size = Pt(15)
    r_s4.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    proposals = [
        {
            "header": "PROPOSAL 1 OF 5 (FINAL): Support Ticket Triage",
            "meta": "Numeric Target: Macro-F1 >= 0.85  |  Build Time: 3 Weeks  |  Business Value: High",
            "fields": [
                ("Problem", "Support agents manually read and route every incoming ticket, delaying first response and causing misroutes. The system must route each ticket to 1 of 8 teams upon arrival."),
                ("Approach", "TF-IDF features with calibrated Logistic Regression. Fast, interpretable, and low-cost baseline; transformer explored only if Macro-F1 < 0.85."),
                ("Data Needed", "10,000 historical resolved tickets (>=500 per team), stripped of PII."),
                ("Success Metric", "Macro-F1 >= 0.85 on the newest 20% chronological holdout split, outperforming the keyword-rule baseline."),
                ("Build Plan", "Wk 1: Export, clean & PII scrub | Wk 2: Baseline, calibrated model & error analysis | Wk 3: REST API, 0.60 threshold & pilot."),
                ("Trade-offs & Risk", "Misses sarcasm/word order; requires retraining on team changes. Biggest Risk: Inconsistent historical labels -> Mitigated by auditing 300 tickets upfront and merging overlapping queues."),
                ("Human in the Loop", "Exceptions Only: Tickets with calibrated confidence < 0.60 or multi-department flags route to a human dispatcher.")
            ]
        },
        {
            "header": "PROPOSAL 2 OF 5 (FINAL): Invoice Data Extraction",
            "meta": "Numeric Target: Field-Level F1 >= 0.90  |  Build Time: 6 Weeks  |  Business Value: Medium",
            "fields": [
                ("Problem", "Finance manually keys invoice number, date, vendor, tax, and total into accounting software, risking slow throughput and payment errors."),
                ("Approach", "OCR + pre-trained layout-aware extraction model (e.g., LayoutLM) with deterministic arithmetic validation (subtotal + tax = total)."),
                ("Data Needed", "1,000 labelled invoices across >=50 vendors (800 train/val, 200 unseen-vendor test set)."),
                ("Success Metric", "Exact-match Field-Level F1 >= 0.90 across 200 held-out invoices including unseen vendors."),
                ("Build Plan", "Wks 1-2: Collect & label | Wks 3-4: OCR & model fine-tuning | Wk 5: Arithmetic rules & review UI | Wk 6: Finance pilot."),
                ("Trade-offs & Risk", "Line items out of scope for v1; handwriting lowers accuracy. Biggest Risk: Low-quality scans -> Mitigated by rejecting pages with OCR confidence < 0.75 directly to manual entry."),
                ("Human in the Loop", "Mandatory: Finance reviewer approves every extracted invoice prior to payment release.")
            ]
        },
        {
            "header": "PROPOSAL 3 OF 5 (FINAL): Product Demand Forecasting",
            "meta": "Numeric Target: WAPE <= 20%  |  Build Time: 5 Weeks  |  Business Value: High",
            "fields": [
                ("Problem", "Experience-based store ordering causes stock-outs and perishables waste. Forecast daily unit sales per product-store for a 14-day horizon."),
                ("Approach", "Global LightGBM regression using lag, rolling-window, calendar, price, and promotion features."),
                ("Data Needed", ">=2 years daily sales per SKU-store (top 200 SKUs across 10 stores), plus promo, holiday, and daily stock-out logs."),
                ("Success Metric", "WAPE <= 20% across a 6-period rolling 14-day backtest, beating the same-day-last-week naive baseline."),
                ("Build Plan", "Wk 1: Data audit & stock-out flags | Wk 2: Baselines | Wks 3-4: Feature engineering, LightGBM & backtest | Wk 5: Daily batch job & dashboard."),
                ("Trade-offs & Risk", "New SKUs use category-average fallback; cannot predict black-swan shocks. Biggest Risk: Censored demand during stock-outs -> Mitigated by flagging and excluding stock-out days from training."),
                ("Human in the Loop", "Exceptions Only: Supply planners approve orders exceeding historical upper bounds to prevent over-stocking.")
            ]
        },
        {
            "header": "PROPOSAL 4 OF 5 (FINAL): HR Policy Q&A Assistant",
            "meta": "Numeric Target: Correct, Cited Answers >= 90%  |  Build Time: 4 Weeks  |  Business Value: Low",
            "fields": [
                ("Problem", "HR spends repetitive hours answering standard leave, benefits, and travel policy questions already documented internally."),
                ("Approach", "Retrieval-Augmented Generation (RAG) with metadata version filtering; LLM answers strictly from retrieved passages with mandatory section citations."),
                ("Data Needed", "~50 approved, up-to-date HR policy documents + 200 HR-verified Q&A pairs (including out-of-scope refusal tests)."),
                ("Success Metric", ">=90% accuracy with exact section citations scored by HR on the 200-question benchmark, plus >=95% refusal accuracy on unanswerable queries."),
                ("Build Plan", "Wk 1: Document ingestion & test set | Wk 2: Chunking, indexing & retrieval | Wk 3: Grounded generation & refusal guardrails | Wk 4: HR audit & pilot."),
                ("Trade-offs & Risk", "Per-query LLM API cost; requires index sync on policy updates. Biggest Risk: Confident hallucinations -> Mitigated via strict citation grounding and automatic refusal below similarity threshold."),
                ("Human in the Loop", "Exceptions Only: Sensitive employee relations queries or low-retrieval refusals escalate directly to HR.")
            ]
        },
        {
            "header": "PROPOSAL 5 OF 5 (FINAL): Card Fraud Detection",
            "meta": "Numeric Target: Recall @ 50% Precision >= 0.75  |  Build Time: 8 Weeks  |  Business Value: High",
            "fields": [
                ("Problem", "Card fraud drives direct financial loss while static rules block legitimate customers. Score each payment in real time before authorization."),
                ("Approach", "Gradient Boosted Decision Trees (XGBoost/LightGBM) on transaction, device/IP velocity, and customer-history features running alongside legacy rules."),
                ("Data Needed", "12 months of transactions with matured chargeback labels (>=1,000 confirmed fraud cases)."),
                ("Success Metric", "Recall >= 0.75 at >= 50% Precision on the newest 2 months (post-chargeback maturation), with p95 inference latency < 100 ms."),
                ("Build Plan", "Wks 1-2: Data & security sign-off | Wks 3-4: Real-time & historical features | Wks 5-6: Model & threshold tuning | Wks 7-8: Low-latency API & shadow run."),
                ("Trade-offs & Risk", "~1 in 2 alerts is a false positive; requires monthly retraining for concept drift. Biggest Risk: Severe class imbalance & delayed chargeback labels -> Mitigated via class weighting, temporal splits, and monthly retraining."),
                ("Human in the Loop", "Mandatory: Fraud analysts review flagged alerts; the model never auto-declines solo during initial rollout.")
            ]
        }
    ]

    for idx, prop in enumerate(proposals):
        p_hdr = doc.add_paragraph()
        p_hdr.paragraph_format.space_before = Pt(10 if idx > 0 else 2)
        p_hdr.paragraph_format.space_after = Pt(2)
        r_ph = p_hdr.add_run(prop["header"])
        r_ph.bold = True
        r_ph.font.size = Pt(11.5)
        r_ph.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

        p_m = doc.add_paragraph()
        p_m.paragraph_format.space_after = Pt(4)
        r_pm = p_m.add_run(prop["meta"])
        r_pm.bold = True
        r_pm.font.size = Pt(9.5)
        r_pm.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

        ptbl = doc.add_table(rows=len(prop["fields"]), cols=2)
        ptbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        for r_i, (k, v) in enumerate(prop["fields"]):
            c0 = ptbl.cell(r_i, 0)
            c1 = ptbl.cell(r_i, 1)
            c0.width = Inches(1.55)
            c1.width = Inches(5.35)
            set_cell_background(c0, "F1F5F9")
            set_cell_background(c1, "FFFFFF" if r_i % 2 == 0 else "F8FAFC")
            set_cell_margins(c0, top=55, bottom=55, left=100, right=100)
            set_cell_margins(c1, top=55, bottom=55, left=100, right=100)

            p0 = c0.paragraphs[0]
            p0.paragraph_format.space_after = Pt(0)
            rk = p0.add_run(k)
            rk.bold = True
            rk.font.size = Pt(9)
            rk.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

            p1 = c1.paragraphs[0]
            p1.paragraph_format.space_after = Pt(0)
            rv = p1.add_run(v)
            rv.font.size = Pt(9)

    doc.save(filename)
    print(f"Successfully generated {filename}")


if __name__ == "__main__":
    build_peer_review_doc()