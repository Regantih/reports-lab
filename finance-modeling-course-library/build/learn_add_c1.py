"""Learning data for the modules added to Course 1 (Hertz) on 2026-12-06.

Same format as learn_data.py. Keys "1-14" ... "1-17". The coordinator merges this into L.
Module files: courses/01-distressed-investing/modules/14-... to 17-...
PDF order: 00, 01, 02, 14, 15, 16, 03 ... 10, 17, 11, 12, 13.
"""

L = {}

L["1-14"] = dict(
    map=["amend-and-extend", "distressed exchange", "drop-down", "non-pro-rata uptier", "co-operation agreement", "Serta 2020 / Fifth Circuit 2024-12-31", "LME vs Chapter 11"],
    obj=["Trace value from non-participating lenders to participants in an uptier and a drop-down.",
         "Compute a non-participating lender's recovery before and after an uptier.",
         "Explain when a co-operation agreement blocks a non-pro-rata deal."],
    one="A liability management exercise lets a majority of creditors change the debt out of court, and the minority pays for it by dropping in rank.",
    heur="Before you buy a loan, check whether a bare majority can amend it to allow new debt ahead of you.",
    limits=["Every number on the LME tab except the loan size scale and the Serta facts is illustrative.",
            "It does not cover the legal tests in every jurisdiction; the Serta ruling binds only the Fifth Circuit."],
    predict=("Lenders holding 60% of a $1,272mm loan swap into $887mm of new super-priority debt. Enterprise value at default is $1,000mm. What do the other 40% recover?",
             "Pay the super-priority debt first, then share what is left.",
             ["78.6%", "60.0%", "22.2%", "0%"],
             "c", "22.2%. The super-priority debt takes $887mm, leaving $113mm for the $509mm of non-participating claims. Before the deal they would have recovered 78.6%."),
)

L["1-15"] = dict(
    map=["receipts", "disbursements", "liquidity = cash + undrawn revolver", "minimum liquidity", "runway", "variance report", "Hertz April 2020 rent"],
    obj=["Compute weekly receipts, disbursements and closing cash for a 13-week forecast.",
         "Derive liquidity headroom and the runway in weeks.",
         "Contrast actual with forecast receipts in a lender variance report."],
    one="A distressed company lives week to week on cash, so forecast 13 weeks of receipts and payments and find the one payment that decides the outcome.",
    heur="Once the revolver is fully drawn, liquidity is just cash; watch the largest scheduled payment.",
    limits=["Hertz did not publish weekly cash flows; the weekly path is a calibrated teaching reconstruction.",
            "It does not model the fleet ABS cash flows inside the silo."],
    predict=("In the model, Hertz has about $1,038mm of cash before the 2020-04-27 rent date. If it pays $350mm of rent in April and again in May, where does week-13 cash land against a $500mm minimum?",
             "Subtract both rents from the week-13 cash of $947mm and add back the $30mm partial payment it would not then make.",
             ["About $947mm, well above", "About $627mm, above", "About $277mm, below", "Below zero"],
             "c", "About $277mm, below the $500mm minimum. Skipping the rent kept about $670mm more cash, at the cost of an amortization event on the fleet ABS."),
)

L["1-16"] = dict(
    map=["automatic stay", "first-day motions", "DIP sizing and roll-ups", "classes and impairment", "2/3 amount and 1/2 number", "cramdown", "best interests, feasibility, absolute priority", "lease rejection cap"],
    obj=["Trace a Chapter 11 case from petition to effective date with the Hertz dates.",
         "Compute whether a class accepts a plan under the amount and number tests.",
         "Compute a lease-rejection claim under the Section 502(b)(6) cap."],
    one="Chapter 11 trades a stay on creditors for a court process in which classes vote and the plan must pass tests that protect dissenters.",
    heur="A class accepts only with two-thirds of the amount and more than half of the holders who vote; one large holder can block on amount.",
    limits=["It summarises the statute; it is not legal advice.",
            "The DIP sizing, voting and lease examples are illustrative; Hertz's creditor classes were unimpaired and did not vote."],
    predict=("A class has $500mm voting; $300mm accepts. 30 of the 40 holders who vote accept. Does the class accept?",
             "Test amount and number separately.",
             ["Yes, both tests pass", "No, it fails the amount test", "No, it fails the number test", "Yes, the number test is enough"],
             "b", "No. 60% in amount is below two-thirds, even though 75% in number is above one-half. The plan needs cramdown for this class."),
)

L["1-17"] = dict(
    map=["ratios table", "gradient-boosted trees", "group-aware validation", "ROC AUC, PR AUC, Brier", "calibration", "TabPFN", "claims-flow graph", "betweenness and paths"],
    obj=["Compute and explain ROC AUC, PR AUC and the Brier score for a bankruptcy model.",
         "Contrast a tabular foundation model with gradient-boosted trees.",
         "Trace who is paid through which Hertz entity using graph paths and centrality."],
    one="A table of ratios ranks which borrowers may fail, and a graph of entities and claims shows who gets paid from which pot of value.",
    heur="Split by group or time, never at random, before you trust a credit model's score.",
    limits=["The bankruptcy data are small Polish firms with no firm ID, so firm-level leakage across files cannot be ruled out.",
            "TabPFN did not run (licence token needed); the graph shows who can be paid, not how much."],
    predict=("A bankruptcy model is tested on a file where 6.9% of firms fail. What PR AUC would a useless model score?",
             "PR AUC's floor is not 0.5.",
             ["0.500", "0.069", "0.000", "0.931"],
             "b", "About 0.069, the base rate. The course's GBM scores 0.885 on the forward test (0.781 inside file 5 only), far above that floor."),
)
