"""Learning data for Course 06 (project finance) modules added on 2026-12-06.
Same format as learn_data.py. Keys "6-14" and "6-15". Merged by the coordinator; do not edit learn_data.py."""

L = {}

L["6-14"] = dict(
    map=["why refinance after COD", "lower DSCR, margin, longer tenor", "re-sculpt from refi date", "cash released", "swap breakage", "shareholder loan rank", "capitalized interest", "split check"],
    obj=["Explain why a sponsor refinances a project loan after COD and what it pays to do so.",
         "Compute the cash released by a re-sculpted refinancing and its effect on equity IRR.",
         "Trace a shareholder loan from drawdown through capitalized interest to repayment and state its rank in the waterfall."],
    one="After COD the same CFADS supports a larger, cheaper loan, so a refinancing pulls cash forward to the sponsor, while a shareholder loan only splits the sponsor's cash by rank.",
    heur="New loan = PV of (CFADS ÷ new DSCR) from the refi date at the new rate; cash released = new loan − old balance − fees − breakage − extra DSRA.",
    limits=["Refinancing terms (1.25x, 1.50% margin, zero breakage) are assumptions, not market quotes.",
            "The overlay does not re-run the waterfall, so it ignores new lock-ups.",
            "In the pass-through case the shareholder loan has no tax effect."],
    predict=("The case refinances a $144.9mm balance on 2030-12-31 at 1.25x and 5.60% to 2046. Roughly how much cash reaches the sponsor?",
             "New loan $158.5mm; subtract the old balance, a 1% fee and a small DSRA top-up.",
             ["About $1.6mm", "About $11.7mm", "About $13.6mm", "About $26.2mm"],
             "b", "158.5 − 144.9 − 1.6 (fee) − 0.3 (extra DSRA) = $11.7mm. After-tax equity IRR rises from 8.50% to 9.05%."),
)

L["6-15"] = dict(
    map=["P50 needs an outside check", "EIA-860/923 table", "GroupKFold by state", "GBM vs ridge vs mean", "interval calibration", "case plant 25.4% vs 28.3%", "tabular foundation model", "contract and cash graph"],
    obj=["Build a capacity-factor table from EIA data and validate a gradient-boosted model by state and by build year.",
         "Contrast a tabular foundation model with gradient-boosted trees in plain words.",
         "Compute betweenness, dominator and cut-point results on the SPV contract graph and explain what each means for risk."],
    one="A model trained on 1,793 operating plants puts the case plant at about 25.4% capacity factor, below the 28.3% input, and the contract graph shows every lender dollar passes through the accounts bank.",
    heur="Validate plant models with whole states held out; a random split lets neighbours leak shared weather into the test score.",
    limits=["One year (2023) of data; a fleet prediction is not a 30-year P50.",
            "No curtailment, availability or irradiance features; R² is only 0.38.",
            "TabPFN was not run (licence token required); the opex split in the graph is illustrative."],
    predict=("The GBM's 10–90% band covers only 63% of plants in states it never saw. What does that mean?",
             "A calibrated 10–90% band should hold 80%.",
             ["The model is biased upward", "The band is too narrow and over-confident", "The band is too wide", "The data has errors"],
             "b", "Coverage below 80% means the band is too narrow. Widen it, for example with conformal prediction on held-out states, before using it as a P90 range."),
)
