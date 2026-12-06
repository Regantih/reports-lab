"""Learning data for Course 5 (Kestrel, fictional) modules added 2026-12-06. Same format as learn_data.py.

Module 03 also gained section 3.10 (founder vesting and acceleration); its existing entry "5-03" is unchanged.
"""

L = {}

L["5-14"] = dict(
    obj=["Compute a bottom-up TAM, SAM and SOM from Census plant counts and a price per plant.",
         "Contrast the top-down and bottom-up estimates and explain the gap between them.",
         "Explain network effects and switching costs as reasons a market is winnable."],
    map=["TAM, SAM, SOM", "SUSB 2022: 44,091 plants", "$25,000 per plant", "SAM $466.5m", "ARR needed = 19.2% of SAM",
         "top-down cross-check 0.76x", "four defensibilities", "moat test"],
    one="Count the customers, multiply by the price, and ask what share of that market the valuation needs; then ask why customers will stay.",
    heur="If the price needs more than about a tenth of SAM, name the expansion path before you invest.",
    limits=["The price, plants per customer and penetration are assumptions for a fictional company.",
            "Census subsector counts can overlap; the top-down share of spend is a guess."],
    predict=("Kestrel's Series A price needs $89.5m of ARR at exit. SAM is 18,661 plants at $25,000. What share of SAM is that?",
             "Multiply plants by price first.",
             ["About 5%", "About 10%", "About 19%", "About 40%"],
             "c", "SAM = 18,661 × $25,000 = $466.5m. $89.5m ÷ $466.5m = 19.2%. One vendor rarely takes a fifth of a fragmented market, so the plan needs price expansion or new segments."),
)

L["5-15"] = dict(
    obj=["Compute the opportunities a fund must see to close its planned number of deals.",
         "Contrast inbound and outbound sourcing using the survey's deal-source mix.",
         "Apply a founder, market, product and reference checklist and write an IC memo with a price test."],
    map=["101 opportunities per close", "28 meetings, 10 partner reviews", "1.7 term sheets per close", "deal sources: network 31%, outbound 28%",
         "team ranked first (47%)", "diligence checklist", "IC memo: 12 parts", "Kestrel scorecard 3.55"],
    one="A fund closes about one deal per hundred it sees, so sourcing sets the pipeline and the IC memo must turn diligence into a price test and a decision.",
    heur="Every risk in the memo needs a line that says what evidence would prove the fund wrong.",
    limits=["Survey figures describe 2015-2016 and averages across firms.",
            "The Kestrel memo, scores and weights are fictional teaching assumptions."],
    predict=("The course fund makes 30 initial investments over 3 years. On survey averages, how many opportunities must it consider each year?",
             "About 101 opportunities are considered for each closed deal.",
             ["About 300", "About 1,000", "About 3,000", "About 10,000"],
             "b", "30 ÷ 3 = 10 closes a year; 10 × 101 = 1,010 opportunities a year (3,030 over three years)."),
)

L["5-16"] = dict(
    obj=["Explain the board's four jobs and run a board meeting in numbered steps.",
         "Trace where founder and investor payouts split between a sale and an IPO at the same value.",
         "Compute the equity value an IPO needs to pass the Qualified IPO price test."],
    map=["board: hire, approve, monitor, advise", "board meeting cycle", "preference overhang", "sale vs IPO split",
         "Series C +$20.7m in a sale at $250m", "Qualified IPO ≥ $483.0m", "M&A process", "lock-up 180 days"],
    one="Preferences pay in a sale but vanish in a Qualified IPO, so the same company value can split founders and late investors on which exit to take.",
    heur="Before a board votes on an exit, put the sale and IPO payout per class side by side.",
    limits=["The board duty statement is a general principle; the standard depends on state law.",
            "The IPO split ignores IPO dilution, fees and the price discount on day one."],
    predict=("At a $250m value, how does the Series C lead's payout compare between a sale (1x preference) and an IPO split?",
             "In a sale, Series C can take its $75m preference; in a Qualified IPO all preferred converts.",
             ["Same in both", "About $20.7m more in a sale", "About $20.7m more in an IPO", "Series C gets nothing in an IPO"],
             "b", "Sale: $42.8m (the class takes its $75m preference). IPO split: $22.2m (2.83m of 31.89m shares). The Series C lead gets $20.7m more in a sale, and below $483.0m it can block the IPO."),
)

L["5-17"] = dict(
    obj=["Explain why a time-ordered, issuer-aware split is the honest test for a model trained on filings.",
         "Contrast a gradient-boosted tree with a tabular foundation model such as TabPFN.",
         "Trace money paths through the cap-table graph and state which investor is most central."],
    map=["SEC Form D, 26,178 rounds", "train 2023-25, test 2026", "MAE 0.489 log10 (~3x)", "80% interval covers 71.9%",
         "investor count drives the prediction", "TabPFN: in-context learning", "cap-table graph", "Seed lead betweenness 0.571"],
    one="A tabular model benchmarks round size across thousands of filings, and a graph model shows who is connected to whom and which path money takes at exit.",
    heur="Split by time and by issuer before you trust a score; read a graph by its paths, not its picture.",
    limits=["Form D amounts are self-reported and include many non-venture companies; the model cannot price a round.",
            "TabPFN was not run (licence acceptance needed); the graph uses the fictional Kestrel cap table."],
    predict=("On the 2026 test quarters, what is the gradient-boosted model's typical error in round size?",
             "Its MAE is 0.489 in log10 units.",
             ["Within 10%", "About 1.5x", "About 3x", "About 10x"],
             "c", "10^0.489 ≈ 3.1, so a typical miss is about 3x. Only 41% of predictions fall within 2x of the actual round, and the 80% interval covers just 71.9%."),
)
