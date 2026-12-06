"""Learning data for Course 2 (Private Equity, Syneos LBO) modules added 2026-12-06. Same format as learn_data.py.

New modules: 14 (first-round mini model), 15 (lower-middle-market buyout), 16 (tabular and graph models).
New sections in existing modules (4.7, 6.8, 9.6) are covered by the existing "2-04", "2-06" and "2-09" entries in learn_data.py.
"""

L = {}

L["2-14"] = dict(
    obj=["Compute a five-input paper LBO for Syneos and its MOIC and IRR in under 30 minutes.",
         "Derive the maximum price per share that still gives a target IRR.",
         "Contrast the mini model with the full model and state where it is wrong."],
    map=["EBITDA $731mm x 9.8x = EV $7,164mm", "debt 5.0x = $3,655mm", "equity $4,010mm", "exit EBITDA $1,426mm",
         "paydown 20% of cumulative EBITDA", "2.57x / 20.7%", "back-solve: $37.30-$43.98 per share", "IOI letter"],
    one="A paper LBO uses five inputs to find the most you can pay for a target IRR, which becomes the price range in a first-round IOI.",
    heur="Hold debt at a multiple of EBITDA; then exit equity is fixed and the price you can pay falls straight out of the target IRR.",
    limits=["It hides year-by-year cash flow, tax and the option pool; it ran 0.9 points below the full model's all-equity IRR.",
            "Its two calibration inputs came from the full model; in a real round one they come from peers or lenders."],
    predict=("A sponsor needs a 25% IRR on the Syneos mini model (5.0x debt, 9.0x exit). About what is the most it can pay per share?",
             "Discount exit equity of about $10.3bn at 25% for 5 years, add debt, divide by 1.07, subtract $2.58bn of net debt, divide by 107mm shares.",
             ["About $32", "About $37", "About $43", "About $47"],
             "b", "About $37.30 per share (8.98x EBITDA). At a 20% target it is about $43.98, close to the $43.00 Syneos price."),
)

L["2-15"] = dict(
    obj=["Derive adjusted EBITDA from reported EBITDA with a quality-of-earnings bridge.",
         "Compute the NWC peg and the price adjustment in a cash-free, debt-free deal.",
         "Compute maintenance covenant tests and their headroom on a monthly model."],
    map=["QofE: $10.25mm seller vs $8.70mm", "6.5x = EV $56.55mm", "NWC peg $6.375mm", "price adjustment -$0.675mm",
         "seller note $5.66mm", "monthly model 2027", "leverage <= 3.50x, FCC >= 1.25x", "earn-out $1.62mm"],
    one="In a founder-owned deal, the QofE sets the EBITDA, the peg sets the working capital, and the seller note and earn-out bridge the price gap.",
    heur="Accept add-backs that are documented and non-recurring; pay for the future with an earn-out, not with price.",
    limits=["The company and every number are fictional and illustrative.",
            "It models year one only; it does not cover tax structure, escrows or R&W insurance."],
    predict=("Bluebonnet's EBITDA falls 25% short of plan. Which covenant breaks first?",
             "Leverage uses LTM EBITDA, which still holds three good quarters of 2026; fixed charge cover uses only the latest quarter.",
             ["Senior leverage in Q1", "Fixed charge cover in Q1", "Senior leverage in Q4", "Neither covenant breaks"],
             "b", "Fixed charge cover falls to 1.22x in Q1 against a 1.25x minimum. Senior leverage still passes all year, but with only 1% headroom at Q4 (3.47x vs 3.50x)."),
)

L["2-16"] = dict(
    obj=["Compute an honest rolling-origin back-test of next-year EV/EBITDA forecasts against a no-change baseline.",
         "Explain how a tabular foundation model (TabPFN) differs from gradient-boosted trees.",
         "Trace who is paid at exit on the deal graph and explain why an input's reach is not its effect."],
    map=["Damodaran industries 2011-2026", "1,324 rows, 727 back-test rows", "persistence MAE 2.80 turns",
         "trees 3.13, TabPFN 3.21 (2018-24)", "80% range coverage 67% vs 76%", "deal map: lenders 2 steps, sponsors 3",
         "2,446 formula cells", "exit multiple: least reach, most effect"],
    one="ML did not beat 'no change' at forecasting exit multiples, so use it to size the sensitivity range; graphs show who is paid first and where each input travels.",
    heur="Check reach in the graph and size in the sensitivity table; a long path is not a big effect, and a path can carry no effect at all.",
    limits=["Industry averages for U.S. public companies, not single private deals; renamed industries drop out.",
            "TabPFN ran only for test years 2018-2024 on a shared CPU."],
    predict=("Over 2018-2026, which forecast of next year's industry EV/EBITDA had the lowest mean absolute error?",
             "Market-wide shifts in 2021 and 2023 moved every industry together.",
             ["Gradient-boosted trees", "TabPFN", "Persistence (no change)", "All were within 0.05 turns"],
             "c", "Persistence: 2.80 turns, against 3.13 for gradient-boosted trees. On 2018-2024, TabPFN scored 3.21 but gave better-calibrated 80% ranges (76% coverage vs 61%)."),
)
