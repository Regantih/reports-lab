"""Learning data for NEW Course 3 (Colgate) modules added on 2026-12-06.

Same format as learn_data.py. Key = "<course>-<module>".
Only Module 14 is a new file. The other 2026-12-06 additions are sections inside
existing modules (2.10, 5.9, 8.10, 11.6-11.7) and keep their modules' existing entries.
"""

L = {}

# ---------------------------------------------------------------- Course 3 Colgate, new module
L["3-14"] = dict(
    map=["model as a table", "persistence baseline", "rolling-origin backtest", "gradient-boosted trees",
         "TabPFN vs GBM", "model as a graph", "reach vs impact"],
    obj=["Compute a rolling-origin backtest of next-year operating margin and compare it with a persistence baseline.",
         "Contrast gradient-boosted trees with a tabular foundation model such as TabPFN.",
         "Trace which Colgate inputs reach DCF value per share and explain why reach differs from impact."],
    one="A tabular model gives a base rate for a driver and a graph shows which inputs move value, but neither replaces reading the footnotes.",
    heur="Spend research time on the inputs with the largest measured impact on value (discount rate, terminal value), not on the inputs that touch the most cells.",
    limits=["The margin model sees GAAP numbers only, so one-time items such as Colgate's 2025 impairment mislead it.",
            "The driver graph shows formula links, not economic causes, and tests one shock at a time."],
    predict=("Buybacks touch 97 lines of the Colgate workbook. How much does a 10% increase in buybacks move DCF value per share?",
             "Ask what the DCF discounts: unlevered free cash flow.",
             ["About +$5", "About +$1", "$0.00", "About -$3"],
             "c", "$0.00. Buybacks change cash, debt, share count and EPS, but no formula path reaches unlevered free cash flow or DCF value per share."),
)
