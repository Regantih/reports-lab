"""Learning data for Course 4 (Airbnb) modules added 2026-12-06. Same format as learn_data.py."""

L = {}

L["4-14"] = dict(
    obj=["Compute a short DCF value per share from the Base case, with SBC treated as a cost.",
         "Derive the revenue growth and the margin that today's price implies with a reverse DCF.",
         "Contrast the EPS growth effect and the multiple effect in a P/E bridge."],
    map=["WACC 10.07%", "owner FCF = FCF − SBC − net interest", "terminal value 73% of EV", "DCF $99 vs price $180",
         "reverse DCF: 27.6% growth", "value-driver formula", "P/E bridge", "normalized earnings"],
    one="A reverse DCF turns today's price into the growth and margin you must believe, so you can test the price against the KPI model.",
    heur="Keep the multiple as the price target and use the DCF to name the risk; never tune the DCF until it matches your target.",
    limits=["Beta (1.15), the fade path and terminal growth are assumptions; the DCF value moves a lot with them.",
            "The DCF is a cross-check; it does not feed the course price target."],
    predict=("With SBC treated as a cost and WACC at 10.07%, where does the Base DCF value per share land against the $180.46 price?",
             "SBC is about 12.5% of revenue, and owner FCF margin is near 18.5%.",
             ["Well above the price, near $250", "About equal to the price", "Well below the price, near $99", "No value: the terminal value formula breaks"],
             "c", "About $99.23, 45% below the price. Treating SBC as non-cash gives $151.95. The price fits a WACC near 7% with 3–4% terminal growth, or 27.6% revenue growth a year."),
)

L["4-15"] = dict(
    obj=["Train a gradient-boosted tree model on public listing data and validate it with folds grouped by district.",
         "Explain how a tabular foundation model such as TabPFN differs from gradient-boosted trees.",
         "Trace every path from an assumption to the price target in the KPI driver graph."],
    map=["Inside Airbnb Dallas, 5,939 listings", "GroupKFold by district", "MAE $76 vs $97 naive", "calibration and residuals",
         "mix vs like-for-like price", "TabPFN: in-context learning", "KPI driver graph", "SBC has no path to the PT"],
    one="A tabular model learns ADR's drivers from many listings, and a graph model shows which assumption reaches which output in the workbook.",
    heur="Debate the inputs with high impact on the price target; audit the nodes with high reach and betweenness.",
    limits=["One city and one snapshot: the listing model says nothing about price changes over time.",
            "Listed price is not realized ADR; TabPFN was not run (licence key needed)."],
    predict=("In the KPI driver graph, which assumption has no path to the Base price target but does reach the DCF value?",
             "The price target multiplies Adj. EBITDA.",
             ["Nights growth", "Take-rate change", "SBC as % of revenue", "Target multiple"],
             "c", "SBC as % of revenue. Adj. EBITDA excludes SBC, so the multiple-based target cannot see it. The DCF does: $151.95 a share before SBC, $99.23 after."),
)
