"""Per-chapter learning data for the Finance Modeling Course Library.

Key = "<course number>-<module number>", e.g. "1-05".
Fields written by hand from each module's text:
  map      memory-map nodes (5-8)
  obj      objectives (3, behavioral verbs). If absent, the generator takes the
           first three items of the module's "What you will learn" list.
  one      the chapter in one sentence
  heur     a rule of thumb
  limits   what the chapter does not tell you
  predict  (question, hint, [a, b, c, d], answer_key, answer)
Retrieval questions and drill cards come from each module's quiz and answer key.
"""

L = {}

# ---------------------------------------------------------------- Course 1 Hertz
L["1-01"] = dict(
    map=["operating signal", "liquidity signal", "contractual signal", "market signal", "distress screen", "Hertz, 2020-05-22"],
    one="A company fails when its cash runs out before its lenders stop waiting, so watch liquidity and contract deadlines as closely as profit.",
    heur="When a borrower draws its whole revolver, assume it expects lenders to stop lending.",
    limits=["It does not predict the date of a filing from the signals.", "It does not value the claims; Modules 03 and 05 do that."],
    predict=("Hertz had about $1.0bn of cash in early 2020. Which signal pushed it into Chapter 11 fastest?",
             "Think about what the fleet lenders could do on a fixed date.",
             ["Falling revenue on the income statement", "The expiry of forbearance and waivers on its fleet debt", "A credit-rating downgrade", "A fall in the share price"],
             "b", "The contractual signal. The forbearance on the fleet ABS expired on 2020-05-22, and noteholders could then direct a sale of the cars. Cash on hand did not matter once the contract deadline passed."),
)
L["1-02"] = dict(
    map=["which entity owes it", "collateral", "guarantees", "fleet ABS silo", "structural seniority (HHN)", "plan classes"],
    one="A claim's recovery depends on which legal entity owes it, what secures it and who guarantees it, not on its name.",
    heur="Ask three questions of every claim: who owes it, what secures it, who guarantees it.",
    limits=["It does not compute recoveries; Module 05 runs the waterfall.", "It reads only the clauses that matter most to a bond buyer, not the full indentures."],
    predict=("The Hertz Netherlands (HHN) euro notes sat at a non-debtor subsidiary. How were they paid relative to U.S. unsecured creditors?",
             "Think about where the European value sits.",
             ["After U.S. unsecured creditors", "Pari passu with U.S. unsecured creditors", "Before any European value reached the U.S. parent", "Only if old equity recovered"],
             "c", "HHN creditors had a direct claim on HHN. The parent held only HHN's equity, which ranks after HHN's creditors. This is structural seniority."),
)
L["1-03"] = dict(
    map=["YTM breaks at default", "claim size", "implied recovery", "yield-to-recovery", "target-return price", "CDS auction"],
    one="After default, price a bond as a claim: expected recovery, received on the plan date, divided by today's price.",
    heur="Divide price by the allowed claim, not by face, before you call it an implied recovery.",
    limits=["It does not forecast the plan value; it takes a recovery as an input.", "It ignores the form of consideration (cash vs. new equity), which Module 08 covers."],
    predict=("A defaulted bond with an allowed claim of 102.97 trades at 42. What recovery does the price imply?",
             "Divide by the claim, not by 100.",
             ["About 30%", "About 41%", "About 42%", "About 58%"],
             "b", "42 ÷ 102.97 = 40.8%. The claim includes pre-petition interest, so the implied recovery is a little lower than the price."),
)
L["1-04"] = dict(
    map=["bonds, loans, trade claims", "par vs distressed trades", "assignment vs participation", "Rule 3001(e)", "blocking position", "record dates"],
    one="Each kind of claim changes hands through its own paperwork, and the paperwork decides who holds the vote and the risk.",
    heur="A participation buys economics but not the vote; buy by assignment when the vote matters.",
    limits=["It is not legal advice on any trade document.", "It does not price claims; Module 03 does."],
    predict=("A plan class accepts when two-thirds in amount vote yes. How much of a class must you hold to block it?",
             "Invert the acceptance test.",
             ["More than one-quarter", "More than one-third", "More than one-half", "Two-thirds"],
             "b", "More than one-third in amount. Acceptance under §1126(c) needs two-thirds in amount, so anything above one-third blocks it."),
)
L["1-05"] = dict(
    map=["plan TEV", "+ excess cash", "− structurally senior claims", "distributable value", "absolute priority", "fulcrum", "break-even TEV"],
    one="The fulcrum is the most senior class not paid in full, and it moves as the enterprise value moves.",
    heur="Always state the fulcrum together with the TEV that produces it.",
    limits=["It leaves out post-petition interest, the form of consideration, and fees and timing.", "The excess-cash input is calibrated, not filed."],
    predict=("At a plan TEV of $3.5bn, about what did the Hertz unsecured pool recover in the model?",
             "The CDS auction settled near this level in June 2020.",
             ["About 10%", "About 25%", "About 64%", "100%"],
             "b", "About 24.7%. That is close to the CDS final price of 26.375, so the market priced roughly the mid-$3bn outcome."),
)
L["1-06"] = dict(
    map=["buy the fulcrum", "control the vote", "provide new money", "influence plan value", "outside bid", "stalking-horse fee"],
    one="Loan-to-own works only while you hold the fulcrum; a higher outside bid can turn your equity option into a cash payoff.",
    heur="Before a loan-to-own trade, find the TEV above which an outsider can pay your class in full in cash.",
    limits=["It does not model the bidders' own returns.", "It uses public bid history only; private negotiations are not visible."],
    predict=("Above about what TEV could an outside bidder pay the Hertz notes in full in cash, ending the noteholders' loan-to-own route?",
             "This is the unsecured par break-even from Module 05.",
             ["About $3.5bn", "About $4.8bn", "About $6.0bn", "About $8.0bn"],
             "c", "About $6.0bn. Above that TEV, the notes are paid in full and the equity option moves to old shareholders."),
)
L["1-07"] = dict(
    map=["§363 sale", "stalking horse", "§363(k) credit bid", "minimum winning bid", "cash still needed", "break-even asset value"],
    one="A secured lender can bid its claim instead of cash, but it must still bring cash for every item that ranks ahead of it.",
    heur="A credit bid is cheap only up to the claim; senior liens, carve-outs and break-up fees are paid in cash.",
    limits=["No lender credit bid in the Hertz case; the numbers are ILLUSTRATIVE, anchored to the Donlen price.", "It does not cover court limits on credit bidding 'for cause' in depth."],
    predict=("Donlen sold for about $891mm. With a $26.7mm break-up fee and a $10mm minimum overbid, what is the minimum topping bid?",
             "Add the costs the estate must cover.",
             ["$891.0mm", "$901.0mm", "$917.7mm", "$927.7mm"],
             "d", "$891mm + $26.7mm + $10mm = $927.7mm. The topping bid must cover the fee owed to the losing stalking horse plus the overbid step."),
)
L["1-08"] = dict(
    map=["rights at a discount", "backstop parties", "subscription rate", "backstop fee", "direct purchase", "ownership at emergence"],
    one="A backstopped rights offering guarantees the plan's cash, and the backstop fee is the price of that guarantee.",
    heur="Measure a backstop fee against the money the backstop actually funded, not the headline size.",
    limits=["It values shares at plan value and at one market date only.", "It does not model trading restrictions on unregistered shares."],
    predict=("Hertz holders subscribed for 78% of the rights shares. What share of the money the backstop actually funded was the 10% backstop fee?",
             "The fee was $163.5mm; the backstop funded only the unsubscribed part.",
             ["About 10%", "About 22%", "About 45%", "About 78%"],
             "c", "About 45%. The backstop funded only about $361mm, so a $163.5mm fee was a large return on the money at risk."),
)
L["1-09"] = dict(
    map=["plan value", "market value", "treasury-stock warrants", "old-equity package", "solvent debtor", "make-whole"],
    one="Plan value is a negotiated number; the market can price the same shares at three times it, and solvency changes what creditors are owed.",
    heur="When the debtor is solvent, check for contract-rate post-petition interest before you give equity anything.",
    limits=["It does not forecast the remaining make-whole litigation.", "Market values are at one date and move."],
    predict=("Post-reorg Hertz TEV was about $5.96bn at the $10 plan price. About what was it at the $26.99 first close?",
             "The market price was 2.7x the plan price.",
             ["About $6bn", "About $9bn", "About $15bn", "About $27bn"],
             "c", "About $15.1bn. Rising rental rates, used-car prices, low exit leverage and a thin float pushed the market far above plan value."),
)
L["1-10"] = dict(
    map=["cash flows per 100 face", "MOIC", "IRR", "XIRR", "entry × outcome grid", "bond vs old stock"],
    one="The same distressed bond can return 3x or lose 70%, because the outcome and the holding period both drive the result.",
    heur="Use XIRR whenever proceeds arrive on more than one date.",
    limits=["Outcomes are scenarios, not forecasts.", "The 2026 make-whole payment is allocated pro rata by face, which understates the 2028 notes' share."],
    predict=("Hertz 2028 notes bought at 33 on 2020-06-18 returned what MOIC in the actual outcome, including the 2026 payment?",
             "The allowed claim was 102.97, plus later make-whole cash.",
             ["About 1.8x", "About 2.5x", "About 3.5x", "About 5.0x"],
             "c", "About 3.51x MOIC and about 202% XIRR. The late make-whole cash adds to MOIC but less to IRR, because it arrives years later."),
)

# ---------------------------------------------------------------- Course 2 Syneos
L["2-01"] = dict(
    map=["GP and LPs", "commitments and calls", "management fees", "8% pref", "catch-up", "80/20 carry", "J-curve"],
    one="Fees and carry sit between gross deal returns and what LPs keep, and the waterfall decides the order of payment.",
    heur="Net IRR is about 4-5 points below gross IRR in a standard 2-and-20 fund; check the gap before you compare funds.",
    limits=["It uses one illustrative fund, not a benchmark sample.", "It does not cover tax or fund-of-fund layers."],
    predict=("In the course's illustrative fund, gross IRR is 16.1%. About what is the LP net IRR?",
             "Subtract fees and carry.",
             ["About 15.5%", "About 13.5%", "About 11.4%", "About 8.0%"],
             "c", "LP net IRR is 11.4%. Management fees and carried interest take about 4.7 points."),
)
L["2-02"] = dict(
    map=["teaser and NDA", "CIM", "process letter", "IOI", "final bids", "merger agreement", "consortium consent"],
    one="A two-round auction narrows many bidders to one signed deal, and the proxy's Background section records every step.",
    heur="Read the 'Background of the Merger' first; it shows price, certainty and who dropped out.",
    limits=["It reconstructs the process from the proxy only.", "It does not show bidders' internal models."],
    predict=("How many private investment firms did Syneos contact in its sale process (besides a strategic party)?",
             "The proxy lists the outreach.",
             ["4", "9", "19", "40"],
             "c", "19 private investment firms, plus Strategic Party A. The final consortium was Elliott, Patient Square and Veritas."),
)
L["2-03"] = dict(
    map=["reverse triangular merger", "vote vs tender", "no-shop and fiduciary out", "termination fees", "committed financing", "awards at close"],
    one="A take-private contract trades price for certainty, and the two termination fees put a price on each side's walk-away.",
    heur="The reverse termination fee caps the sponsor's downside; judge the lenders behind it, not only the headline price.",
    limits=["It is not legal advice.", "It covers the Syneos contract, not every market variant."],
    predict=("Syneos would pay $115mm if it walked away. What did Parent owe Syneos if Parent failed to close?",
             "The reverse fee is usually larger.",
             ["$57mm", "$115mm", "$275mm", "$500mm"],
             "c", "The Parent Termination Fee was $275mm. It is often the seller's main remedy if the buyer's debt does not fund."),
)
L["2-04"] = dict(
    map=["price per share", "diluted shares", "equity purchase price", "purchase EV", "sources = uses", "sponsor equity plug", "opening balance sheet"],
    one="Lenders set the debt, the seller sets the price, advisers set the costs, and sponsor equity fills the gap.",
    heur="If sources do not equal uses, look for a missing fee, OID or cash-to-balance-sheet line.",
    limits=["Purchase accounting is simplified; real ASC 805 writes up intangibles and records deferred tax.", "The diluted share count is derived from a rounded fee percentage."],
    predict=("Syneos' purchase EV was about $7.18bn on 2023P EBITDA of $731mm. About what multiple is that?",
             "Divide EV by EBITDA.",
             ["About 6.8x", "About 8.2x", "About 9.8x", "About 12.5x"],
             "c", "About 9.82x 2023P EBITDA (and 9.67x LTM)."),
)
L["2-05"] = dict(
    map=["proxy forecasts", "EBITDA ≠ cash", "UFCF calibration", "income statement", "163(j) cap", "cash flow statement", "balance sheet ties"],
    one="An LBO model starts from management's forecast but must show that EBITDA becomes much less cash.",
    heur="If the balance sheet does not balance, find the cash flow line that has no matching balance sheet change.",
    limits=["The calibrated 'other cash costs' line is a plug that mixes several items.", "Tax is simplified to one rate plus the 163(j) cap."],
    predict=("In a high-rate LBO, the 163(j) cap limits deductible interest to what share of adjusted taxable income?",
             "It is a fixed percentage.",
             ["10%", "20%", "30%", "50%"],
             "c", "30% of ATI. In the Syneos model, $355.1mm of interest is capped at $126.7mm deductible, so leverage saves less tax."),
)
L["2-06"] = dict(
    map=["revolver", "Term Loan B", "secured notes", "mandatory amortisation", "cash sweep", "interest without circularity", "credit stats"],
    one="Each year, cash goes first to required payments, then the revolver, then the sweep, and the order decides how fast debt falls.",
    heur="Interest coverage near 1.2x makes the undrawn revolver part of the plan, not a spare.",
    limits=["SOFR is held flat.", "It does not model covenant tests in detail."],
    predict=("What share of remaining excess cash went to the Syneos term loan sweep in the model?",
             "A common TLB sweep percentage.",
             ["25%", "50%", "75%", "100%"],
             "c", "75% of remaining excess cash, after mandatory amortisation and the revolver."),
)
L["2-07"] = dict(
    map=["exit EBITDA × multiple", "− net debt", "exit equity", "management and option pool", "MOIC", "IRR", "sensitivity grids"],
    one="In this deal, one turn of entry price moves IRR more than two turns of leverage.",
    heur="IRR = MOIC^(1/years) − 1; 2.5x over five years is about 20%.",
    limits=["It assumes a single exit date.", "Sensitivity grids use live formulas, not Excel data tables, so very large grids are slow."],
    predict=("The Syneos management case returns 2.53x over five years. About what IRR is that?",
             "Use MOIC^(1/5) − 1.",
             ["About 12%", "About 16%", "About 20%", "About 25%"],
             "c", "2.53^(0.2) − 1 ≈ 20.4%."),
)
L["2-08"] = dict(
    map=["EBITDA growth", "multiple change", "deleveraging", "leakage", "bridge ties", "add-on arbitrage", "management equity"],
    one="The value bridge shows which lever a deal depends on; here it is EBITDA growth, not multiple expansion.",
    heur="If the bridge needs multiple expansion to work, treat the plan as a market bet.",
    limits=["Add-on arbitrage is shown with illustrative numbers.", "The deal disclosed no management rollover agreement."],
    predict=("In the Syneos management case, about what share of the equity gain comes from EBITDA growth?",
             "Exit is at a lower multiple than entry.",
             ["About 40%", "About 70%", "About 100%", "About 105%"],
             "d", "About 104.7%. Multiple contraction (9.82x in, 9.0x out) takes value away, so EBITDA growth carries more than the whole gain."),
)
L["2-09"] = dict(
    map=["strategic sale", "secondary buyout", "IPO", "dividend recap", "continuation fund", "IC memo", "downside case"],
    one="An IC memo states the decision, the price, the return and the downside in two pages, so the committee can say yes or no.",
    heur="Put the recommendation and the downside return in the first paragraph.",
    limits=["The memo is a teaching reconstruction, not the sponsors' memo.", "Some data shown was published after the memo date."],
    predict=("What is the main conflict in a continuation fund?",
             "Think about who sets the price.",
             ["LPs cannot sell", "The GP sits on both sides of the price", "Debt cannot be refinanced", "The asset must be sold at a discount"],
             "b", "The same GP manages both the selling fund and the buying vehicle, so it sits on both sides of the price."),
)

# ---------------------------------------------------------------- Course 3 Colgate
L["3-01"] = dict(
    map=["10-K and 10-Q", "three statements link", "normalize earnings", "LTM build", "ratios", "ROIC not ROE"],
    one="Before you model, find each number in the filings, strip one-time items and build LTM figures that tie.",
    heur="If you cannot explain a balance sheet change with a cash flow or income statement line, the model will not balance.",
    limits=["It does not forecast; Module 02 does.", "Normalizing is judgement; the course lists each adjustment."],
    predict=("Colgate's book equity was about $54mm at 2025-12-31. Why is ROE meaningless for Colgate?",
             "Think about what reduced equity.",
             ["Colgate lost money", "Decades of buybacks recorded as treasury stock", "A large goodwill impairment", "Foreign-currency losses"],
             "b", "Buybacks recorded as treasury stock ($28,450mm) left book equity tiny. Use ROIC, compared over time."),
)
L["3-02"] = dict(
    map=["layout and colors", "drivers from history", "income statement", "balance sheet", "cash flow from the other two", "balance check"],
    one="Give every line one driver, build the cash flow statement from the other two, and the balance sheet balances by design.",
    heur="A constant balance gap that starts in one year means one item was booked on one side only.",
    limits=["Drivers are assumptions anchored on history, not forecasts of the company's plan.", "It does not model debt; Module 03 does."],
    predict=("Which flow should drive inventory days for Colgate?",
             "Inventory is carried at cost.",
             ["Revenue", "Cost of sales", "Operating expenses", "Capex"],
             "b", "Cost of sales. Inventory is carried at cost, so cost of sales is the matching flow."),
)
L["3-03"] = dict(
    map=["debt note", "maturities", "refinancing rate", "revolver as plug", "minimum cash", "circularity switch"],
    one="The revolver keeps cash at a minimum, and interest on average balances creates a loop you must control with a switch.",
    heur="Borrow just enough to get back to minimum cash; repay the revolver first, but never more than you owe.",
    limits=["The minimum cash level is an assumption.", "Refinancing spreads are assumptions."],
    predict=("Maturing Colgate 2.9% notes are refinanced at Treasury 5.08% plus 0.70%. What is the new rate?",
             "Add the spread.",
             ["2.90%", "5.08%", "5.78%", "6.40%"],
             "c", "5.78%. Refinancing at today's rates raises interest cost as old cheap debt matures."),
)
L["3-04"] = dict(
    map=["WACC idea", "CAPM", "four betas", "unlever / relever", "cost of debt", "market-value weights", "value sensitivity"],
    one="WACC is the blended return lenders and shareholders require, and the beta choice can move value per share a lot.",
    heur="Use today's marginal cost of debt and market-value weights, never historical coupons or book equity.",
    limits=["Beta estimates for Colgate are statistically weak (R² about 6%).", "The equity risk premium is one source's estimate."],
    predict=("Colgate's raw regression beta is 0.267. What is the Blume-adjusted beta?",
             "Adjusted = 0.67 × raw + 0.33.",
             ["0.27", "0.42", "0.51", "0.80"],
             "c", "0.67 × 0.267 + 0.33 = 0.509."),
)
L["3-05"] = dict(
    map=["UFCF", "mid-year discounting", "perpetuity TV", "exit-multiple TV", "EV to equity", "TSM shares", "sensitivity grids"],
    one="A DCF values unlevered cash flow at WACC, and most of the value sits in the terminal value.",
    heur="Cross-check the perpetuity and exit-multiple terminal values; a big gap means the WACC or the multiple is wrong.",
    limits=["It uses one base case.", "SBC treatment changes value; the course states its choice."],
    predict=("About what share of Colgate's DCF enterprise value comes from the terminal value?",
             "Five forecast years, then forever.",
             ["About 25%", "About 50%", "About 75-79%", "About 95%"],
             "c", "About 75% (perpetuity method) to 79% (exit method). Small changes in terminal assumptions dominate value."),
)
L["3-06"] = dict(
    map=["peer selection", "enterprise value", "LTM and NTM", "calendarization", "multiples", "apply to target", "traps"],
    one="Trading comps price the target off peers' multiples, but only after you align periods, share counts and one-time items.",
    heur="Check every peer for a recent acquisition; EV may hold all the new debt while LTM EBITDA holds only part of the target.",
    limits=["Prices are at one date.", "Peer choice is judgement and is defended in the text."],
    predict=("Peer EV = equity 13,701 + debt 5,158 − cash 184 + NCI 160. What is EV ($mm)?",
             "Add debt and NCI, subtract cash.",
             ["$13,701mm", "$18,675mm", "$18,835mm", "$19,203mm"],
             "c", "13,701 + 5,158 − 184 + 160 = $18,835mm."),
)
L["3-07"] = dict(
    map=["control premium", "deal set", "deal terms", "earn-outs and tax benefits", "synergies", "range with caution"],
    one="Precedent multiples include a control premium and deal-specific items, so apply them to a target with care.",
    heur="Adjust a precedent multiple for earn-outs and tax benefits before you put it in a range.",
    limits=["Some deal EBITDA figures were not confirmed from primary sources.", "Targets are much smaller than Colgate."],
    predict=("Why does a precedent multiple usually sit above a trading multiple for the same sector?",
             "Think about what a buyer of the whole company gets.",
             ["Lower interest rates at the time", "A control premium for running the company and capturing synergies", "Different accounting rules", "Smaller targets grow slower"],
             "b", "Precedents include a control premium: the right to run the company and capture synergies."),
)
L["3-08"] = dict(
    map=["offer price and premium", "sources and uses", "PPA and goodwill", "new D&A", "pro forma EPS", "break-even synergies"],
    one="A deal dilutes EPS when the buyer gives up more earnings per share issued, or per dollar of debt, than it buys.",
    heur="Compare the acquirer's P/E with the target's P/E at the offer, and the after-tax cost of debt with the target's earnings yield.",
    limits=["The Colgate-Church & Dwight deal is a teaching construct; neither company proposed it.", "Accretion says nothing about returns above the cost of capital."],
    predict=("Colgate issues shares at about 23.7x earnings to buy Church & Dwight at about 43.8x. What happens to EPS before synergies?",
             "Compare the two P/E ratios.",
             ["Accretive", "Neutral", "Dilutive", "Cannot tell"],
             "c", "Dilutive. Colgate gives up more earnings per share issued than it acquires."),
)
L["3-09"] = dict(
    map=["entry price", "debt from EBITDA", "equity plug", "cash sweep", "MOIC and IRR", "max price for target IRR"],
    one="An LBO feasibility check asks one question: could a sponsor pay today's price and still earn its target return?",
    heur="Max sponsor equity = exit equity ÷ (1 + target IRR)^years; work back to a price per share.",
    limits=["A compact check, not a full LBO model.", "Debt sizing at 6.0x is an assumption."],
    predict=("A sponsor pays a 25% premium for Colgate at about 20.5x EBITDA and exits at 15.0x. About what MOIC results?",
             "Multiple contraction is large.",
             ["About 0.97x", "About 1.5x", "About 2.0x", "About 2.5x"],
             "a", "About 0.97x. Equity takes about 70% of sources, and multiple contraction wipes out the gains. No sponsor could pay today's price."),
)
L["3-10"] = dict(
    map=["every method as a bar", "bar widths", "gaps between methods", "labels and basis", "conclusion"],
    one="A football field puts every valuation method on one chart so the gaps, not the bars, tell the story.",
    heur="Label each bar's basis; precedents include a control premium and comps do not.",
    limits=["Ranges depend on the sensitivity steps chosen.", "A shared flawed input moves all bars together."],
    predict=("On the course's base case, how does Colgate's DCF range compare with the $99.08 share price?",
             "The course's WACC is about 8.4%.",
             ["Well above", "About equal", "Below", "No DCF was built"],
             "c", "Below: about $76-$91 per share. The market appears to use a lower discount rate (about 7%) or higher growth."),
)

# ---------------------------------------------------------------- Course 4 Airbnb
L["4-01"] = dict(
    obj=["State Airbnb's revenue as nights × ADR × implied take rate.", "Explain why the implied take rate mixes booking and check-in timing.", "Compute one quarter's revenue by hand from the three drivers."],
    map=["volume × price × monetization", "nights", "ADR", "GBV", "implied take rate", "seasonality", "guided margins"],
    one="A KPI-first model builds revenue from the drivers the market debates, so you can test your view each quarter.",
    heur="Forecast each quarter off the same quarter one year earlier, never off the prior quarter.",
    limits=["It does not forecast costs line by line; margins follow guidance.", "Take rate is a derived ratio, not a contractual fee."],
    predict=("In which quarter is Airbnb's implied take rate lowest?",
             "Guests book summer trips early.",
             ["Q1", "Q2", "Q3", "Q4"],
             "a", "Q1 (9.2% in Q1 2026). GBV is booked in Q1 for summer, but few stays, and little revenue, happen in Q1."),
)
L["4-02"] = dict(
    obj=["Build a quarterly historical data layer from filings, with Q4 derived from the 10-K.", "Rebuild GBV and Adj. EBITDA from their parts and explain any tie-out gap.", "Contrast the three share counts and state which one each use needs."],
    map=["reported series", "Q4 = FY − 9M", "GBV tie-out", "Adj. EBITDA tie-out", "statement checks", "cash items", "three share counts"],
    one="Tie out the history before you forecast, because data errors flow through growth rates into the price target.",
    heur="Derive Q4 as the full year minus nine months year-to-date.",
    limits=["Rounding in reported GBV allows about ±$60mm of tie-out noise.", "It does not adjust for every non-GAAP item."],
    predict=("Which share count do you use for equity value today?",
             "Include all awards.",
             ["Class A + B outstanding", "Diluted weighted average", "Fully diluted including awards", "Basic weighted average"],
             "c", "Fully diluted including awards (about 628mm). The diluted weighted average (597mm) is for EPS."),
)
L["4-03"] = dict(
    obj=["Explain how regional mix moves blended ADR even when no region's price changes.", "Build regional driver forecasts and reconcile them to the top-down model.", "Use the reconciliation gap as information in a debate."],
    map=["regions", "regional ADR and stay length", "mix effect", "bottom-up drivers", "top-down reconciliation", "debate"],
    one="A segment build checks the top-down model, and the gap between the two is the information.",
    heur="Never force the two models to agree with a plug.",
    limits=["Regional nights and GBV are annual only.", "Regions are modelled as operating segments; Airbnb reports one segment."],
    predict=("Low-ADR regions grow faster than North America. What happens to blended ADR if no region raises prices?",
             "Think about weights.",
             ["Rises", "Stays flat", "Falls", "Cannot change"],
             "c", "Blended ADR falls, because low-ADR regions gain weight in the blend."),
)
L["4-04"] = dict(
    obj=["Build a quarterly model from five drivers and roll it up to annual totals.", "Compute the annual take rate as total revenue over total GBV.", "Explain why FCF in a booking business peaks in Q1."],
    map=["Model_Q layout", "five drivers", "Base Q4 2026E", "three scenarios", "annual roll-up", "FY2028E extension", "FCF timing"],
    one="The quarterly model keeps quarters and years consistent, because the stock reacts to quarters and is valued on years.",
    heur="Never average quarterly take rates; divide total revenue by total GBV.",
    limits=["FY2028E is an annual extension, not quarterly.", "Share count path is the same in all scenarios."],
    predict=("Base Q4 2026E: nights 136.5mm, ADR $172.54, take rate 13.75%. About what revenue?",
             "Nights × ADR × take rate.",
             ["About $2.4bn", "About $3.2bn", "About $4.0bn", "About $23.6bn"],
             "b", "GBV ≈ $23,556mm × 13.75% ≈ $3,240mm."),
)
L["4-05"] = dict(
    obj=["Contrast guidance, consensus and your own estimate.", "Translate guidance words into numeric ranges and compute the implied fourth quarter.", "Explain why a guidance cut moves the stock more than a quarterly miss."],
    map=["guidance", "consensus", "own estimate", "guidance log", "beat pattern", "words to ranges", "implied Q4"],
    one="Track guidance words as ranges, compare them with consensus and your estimate, and the gap tells you where the bar is.",
    heur="Keep Base at guidance and log the beat-adjusted number beside it.",
    limits=["Consensus figures are ILLUSTRATIVE placeholders, not vendor data.", "Word-to-range readings are the author's."],
    predict=("Guidance says 'approximately 36%' margin. What range does the course read into it?",
             "Approximately means a narrow band.",
             ["30-40%", "34-38%", "35.5-36.5%", "Exactly 36.0%"],
             "c", "35.5-36.5%. 'High teens' growth reads as 16-19%."),
)
L["4-06"] = dict(
    obj=["Build Bear, Base and Bull scenarios from named driver changes.", "Compute a probability-weighted price target from scenario values.", "Compute the market-implied Bear probability from today's price."],
    map=["three stories", "scenario drivers", "EBITDA × multiple", "+ net cash", "÷ shares", "probability weights", "implied odds"],
    one="Three scenarios show the spread of outcomes, and the probability-weighted target is only as good as the weights.",
    heur="Start at 25/50/25 and move a weight only for named evidence.",
    limits=["All scenarios share one share-count path.", "Probabilities are judgement."],
    predict=("Base value is (EV $109,389mm + net cash $10,739mm) ÷ 573.5mm shares. About what price?",
             "Add, then divide.",
             ["About $180", "About $190", "About $209", "About $230"],
             "c", "About $209.47 per share."),
)
L["4-07"] = dict(
    obj=["State a variant perception as market view, your view, evidence and resolution date.", "Write a thesis memo with valuation, catalysts, risks and exit rules.", "Contrast a real catalyst with an event that produces no number."],
    map=["variant perception", "where the debate is", "take-rate debate", "thesis memo", "catalysts", "pre-mortem", "exit rules"],
    one="An edge is a view that differs from the market's on a measurable driver, with a dated event that will settle it.",
    heur="If you agree with the market, there is no trade; the price already reflects it.",
    limits=["The market view is a hypothesis; the course has no investor survey.", "Catalyst dates may be inferred."],
    predict=("Which is a qualifying catalyst?",
             "It must produce a number on a date.",
             ["'Management is strong'", "Q4 results, with take rate reported on a known date", "A general market rally", "A new logo"],
             "b", "A dated or datable event linked to a model driver that will produce a number, such as the Q4 print."),
)
L["4-08"] = dict(
    obj=["Compute position size from a risk budget and a stop distance.", "Compute expected return from scenario probabilities.", "Explain why full Kelly is only an upper bound."],
    map=["risk budget", "stop distance", "four sizing methods", "conviction scale", "size moves with price", "expected value"],
    one="A thesis creates value only at a sensible size, and size comes from the loss you accept if you are wrong.",
    heur="Size = risk budget ÷ distance to the stop (or to the Bear case).",
    limits=["Portfolio correlation and factor exposure are outside the workbook.", "Kelly inputs are estimates."],
    predict=("Risk budget 0.75% of NAV, stop 15% below entry. What size?",
             "Divide budget by stop distance.",
             ["0.75% of NAV", "3.6% of NAV", "5.0% of NAV", "11.3% of NAV"],
             "c", "0.75% ÷ 15% = 5.0% of NAV."),
)
L["4-09"] = dict(
    obj=["Write an earnings preview with an estimate by driver and a plan for each outcome.", "Compute a variance bridge for volume, price and take rate.", "Update the model after a print and record what moved the stock."],
    map=["preview (T−10)", "position decision", "fast read", "variance bridge", "what moved the stock", "model update"],
    one="A repeatable earnings cycle turns each print into a test of your drivers, not a reaction to a headline.",
    heur="Write what you will do in each outcome before the print.",
    limits=["The worked post-mortem uses one quarter.", "Stock-move attribution is judgement."],
    predict=("In a revenue variance bridge, which effect is computed as actual GBV × (actual − plan take rate)?",
             "It isolates monetization.",
             ["Volume", "Price", "Take rate", "FX"],
             "c", "The take-rate effect. Volume uses the nights change and price uses the ADR change."),
)
L["4-10"] = dict(
    obj=["List the ways a short differs from a long in risk and cost.", "Compute the expected return of a short after borrow cost.", "Compute the Bear probability a short needs to break even."],
    map=["unbounded loss", "short checklist", "short thesis", "model decides", "required belief", "pair structure", "risk controls"],
    one="A short needs a Bear probability above the market-implied level and a catalyst inside your holding period.",
    heur="If expected value is negative after borrow cost, take no position.",
    limits=["It uses the course's own scenarios.", "Borrow cost is an assumption."],
    predict=("At the course's weights, what is the expected return on shorting Airbnb after borrow cost?",
             "The Base and Bull cases are above today's price.",
             ["About +13%", "About 0%", "About −13%", "About −40%"],
             "c", "About −13.0% (−12.7% − 0.3% borrow). Negative expected value means no short."),
)

# ---------------------------------------------------------------- Course 5 Kestrel (fictional)
L["5-01"] = dict(
    map=["fees and expenses", "investable capital", "reserves", "initial cheque", "fund returner", "power law", "TVPI, DPI, IRR"],
    one="A VC fund lives on a few outsized exits, so size each cheque against the exit that would return the whole fund.",
    heur="Before you invest, write down the exit value that returns the fund, and ask if this company can reach it.",
    limits=["The fund is illustrative.", "Benchmarks are public medians at one date."],
    predict=("A $100m fund pays 2.0% fees for 5 years, 1.5% for 5 more, and $1.0m of expenses. How much is investable?",
             "Add fees and expenses, subtract from $100m.",
             ["$80.0m", "$81.5m", "$85.0m", "$90.0m"],
             "b", "Fees $17.5m + expenses $1.0m = $18.5m. Investable = $81.5m."),
)
L["5-02"] = dict(
    map=["pre-money", "post-money", "fully diluted shares", "price per share", "option pool shuffle", "liquidation preference", "deemed liquidation"],
    one="The headline pre-money hides the pool top-up, and the preference type decides who gets paid first at exit.",
    heur="Compute the effective pre-money: headline minus the pool top-up at the round price.",
    limits=["The company is fictional.", "It uses the NVCA model term sheet, not a negotiated one."],
    predict=("A $60m headline pre-money with a pool top-up of 1,742,397 shares at $3.4556. What is the effective pre-money?",
             "Subtract the top-up's value.",
             ["$60.0m", "$56.0m", "$53.98m", "$48.0m"],
             "c", "$60m − 1,742,397 × $3.4556 ≈ $53.98m. The top-up dilutes only pre-money holders."),
)
L["5-03"] = dict(
    map=["protective provisions", "board seats", "pro rata (NVCA)", "pro rata (YC side letter)", "information rights", "ROFR, co-sale, drag-along"],
    one="Control terms decide what a minority investor can block, and pro rata decides how much more it can buy.",
    heur="Check the voting threshold on protective provisions; a majority of all preferred lets later investors outvote seed.",
    limits=["It is not legal advice.", "Pro rata math uses the course's fictional cap table."],
    predict=("Exercising pro rata in later rounds raised dollars returned at a $250m exit. What happened to MOIC?",
             "Later shares cost more.",
             ["Rose", "Fell", "Unchanged", "Became infinite"],
             "b", "MOIC fell. Pro rata bought shares at higher prices, and at $250m the later preferred only got its money back."),
)
L["5-04"] = dict(
    map=["post-money SAFE", "Company Capitalization", "SAFE price", "YC Example 1", "capped discounted note", "cap vs discount", "SAFE in an acquisition"],
    one="A post-money SAFE fixes the holder's ownership before the round, and the cap or the discount, whichever is lower, sets the price.",
    heur="Test both the cap price and the discount price; the holder gets the lower one.",
    limits=["Note conventions vary; the model states its own.", "The pre-seed instruments are assumptions."],
    predict=("YC Example 1: $10m post-money cap, 15% SAFE. What is the Company Capitalization if 10,000,000 shares exist before the SAFE?",
             "Divide by 1 − SAFE ownership.",
             ["10,000,000", "11,500,000", "11,764,705", "15,000,000"],
             "c", "10,000,000 ÷ 0.85 = 11,764,705."),
)
L["5-05"] = dict(
    map=["V = pre + new money", "pool target k", "top-up X", "price P", "new shares", "Seed to Series C", "dilution per round"],
    one="A priced round follows five steps, and the closed-form pool top-up makes the round solve without circularity.",
    heur="X = max(0, (kS − U)/(1 − k)), with k = pool target × post ÷ pre.",
    limits=["Round terms are assumptions compared with 2026 medians.", "It ignores secondary sales by founders."],
    predict=("Pro rata rights are exercised in a round. Does the number of new shares issued change?",
             "Think about who buys versus how many.",
             ["Yes, more shares", "Yes, fewer shares", "No", "Only if the pool changes"],
             "c", "No. Pro rata changes who buys the new shares, not how many are issued."),
)
L["5-06"] = dict(
    map=["preference stack", "convert or take preference", "iterate passes", "pari passu vs stacked", "participation", "2x preference", "proceeds by holder"],
    one="At each exit value, each non-participating class takes the better of its preference or conversion, and the order of seniority shifts value.",
    heur="Solve conversions by iteration: convert a class only if value per common share exceeds its preference per share.",
    limits=["The unissued pool takes nothing at exit.", "Escrow and earn-outs are not modelled."],
    predict=("Kestrel's preference stack is $136.8m. At an $80m exit, what share of the stack is covered?",
             "Divide.",
             ["About 40%", "About 58.5%", "About 75%", "100%"],
             "b", "$80m ÷ $136.8m = 58.5%. Common gets nothing."),
)
L["5-07"] = dict(
    map=["why anti-dilution", "CP₂ = CP₁ × (A+B)/(A+C)", "broad base A", "full ratchet", "down round", "who pays"],
    one="Anti-dilution lowers a preferred series' conversion price after a down round, and common holders pay for it.",
    heur="A broader base A keeps the new conversion price closer to the old one.",
    limits=["The down round is an assumption.", "Pay-to-play is mentioned, not modelled."],
    predict=("In Kestrel's down round, how many extra shares does Series B get under full ratchet versus weighted average (450,798)?",
             "Full ratchet resets to the new price.",
             ["About 500,000", "About 1,000,000", "About 3,426,000", "About 10,000,000"],
             "c", "3,426,068 under full ratchet, versus 450,798 under broad-based weighted average."),
)
L["5-08"] = dict(
    map=["terminal value", "target multiple", "retention ratio", "max post-money", "required ownership", "back-solve exit"],
    one="The VC method values a startup from its exit, discounted at a target return and cut for future dilution.",
    heur="Max post-money = exit value × retention ÷ target multiple.",
    limits=["It ignores preferences and uses a single scenario.", "Retention is a guess."],
    predict=("A 40% target IRR over 5 years is about what target multiple?",
             "1.4^5.",
             ["2.0x", "3.5x", "5.4x", "10x"],
             "c", "1.40^5 = 5.38x."),
)
L["5-09"] = dict(
    map=["ARR roll-forward", "burn multiple", "NDR and GDR", "CAC", "payback", "LTV/CAC", "flattering tricks"],
    one="Startup metrics tie together only if ARR rolls forward cleanly, and each one has a common way to flatter it.",
    heur="Ask for a customer-level cohort before you trust a net dollar retention number.",
    limits=["NDR uses a proxy that credits all expansion to starting customers.", "LTV depends on an unobserved long life."],
    predict=("Net burn $1,350k and net new ARR $830k in a quarter. What is the burn multiple?",
             "Burn ÷ net new ARR.",
             ["0.61x", "1.00x", "1.63x", "2.50x"],
             "c", "1,350 ÷ 830 = 1.63x."),
)
L["5-10"] = dict(
    map=["LP-led sale", "GP-led continuation", "direct secondary", "tender offer", "% of NAV pricing", "common vs preferred", "transfer limits"],
    one="Secondaries price private stakes against NAV or the preferred price, and the waterfall shows what cheap common is worth.",
    heur="Run a common-stock purchase through the exit waterfall before you call it cheap.",
    limits=["Market pricing is one 2026 report.", "Kestrel is fictional."],
    predict=("About what share of NAV did venture LP stakes trade at in the 2026 report, versus 91% for buyout?",
             "Venture discounts are larger.",
             ["95%", "87%", "79%", "50%"],
             "c", "Venture about 79%, buyout 91%, all strategies 87% of NAV."),
)

# ---------------------------------------------------------------- Course 6 Solar ERCOT
L["6-01"] = dict(
    map=["non-recourse", "SPV", "parties and contracts", "risk allocation", "security package", "one dollar through the case"],
    one="Project finance lends against one project's cash flow, and each contract moves a risk away from the lenders.",
    heur="For each risk, name the party and the contract that carries it.",
    limits=["The case is a benchmark project, not a real asset.", "It is not legal advice."],
    predict=("Which contract moves construction cost and delay risk away from lenders?",
             "Fixed-price, date-certain.",
             ["PPA", "O&M agreement", "EPC contract", "Interconnection agreement"],
             "c", "The EPC contract: fixed price, date-certain with delay LDs, performance guarantees and single-point responsibility."),
)
L["6-02"] = dict(
    map=["benchmark data", "AC vs DC", "capex", "P50 / P90 / P99", "opex", "price", "timeline"],
    one="Ground every input in a public benchmark or label it an assumption, and get the AC/DC units right first.",
    heur="$/W AC = $/W DC × inverter loading ratio.",
    limits=["Inputs are benchmarks, not a bid.", "P99 here is one-year, not ten-year."],
    predict=("A 200 MWac plant runs at a 28.3% capacity factor. About how many MWh a year?",
             "MWac × 8,760 × CF.",
             ["About 50,000", "About 250,000", "About 496,000", "About 1,750,000"],
             "c", "200 × 8,760 × 28.3% = 495,816 MWh."),
)
L["6-03"] = dict(
    map=["construction budget", "S-curve", "uses by month", "equity first", "tranche A and bridge", "sources = uses"],
    one="Construction money goes in month by month, and the order of equity and debt draws decides cost and risk.",
    heur="F(x) = 3x² − 2x³ gives a simple S-curve when no milestone schedule exists.",
    limits=["A real EPC schedule replaces the S-curve.", "Retention is not modelled."],
    predict=("Why do lenders prefer equity-first funding?",
             "Think about who is exposed if construction fails early.",
             ["It lowers IDC", "The sponsor's money is at risk first", "It raises the equity IRR", "It removes the bridge loan"],
             "b", "The sponsor's money is at risk first. If construction fails early, lenders have not yet lent."),
)
L["6-04"] = dict(
    map=["upfront fee", "commitment fee", "IDC", "the loop", "iteration or algebra", "circularity switch", "convergence"],
    one="Lenders lend the interest during construction, so IDC feeds back into total uses and creates a loop you must control.",
    heur="Put a circularity switch on IDC and fees; set it to 0 to clear errors, then back to 1.",
    limits=["Total financing costs are small relative to capex here.", "A gearing cap would add a second loop not modelled."],
    predict=("In the base case, total financing costs during construction (fees + IDC) are about:",
             "Upfront $4.1mm, commitment $0.7mm, IDC $4.9mm.",
             ["$4.9mm", "$9.7mm", "$20mm", "$50mm"],
             "b", "$4.1mm + $0.7mm + $4.9mm = $9.7mm."),
)
L["6-05"] = dict(
    map=["generation", "degradation", "PPA then merchant", "opex escalation", "MRA", "CFADS", "sizing vs actual case"],
    one="CFADS is the cash available for debt service, and lenders size the loan once on a sizing case that never changes after close.",
    heur="CFADS = revenue − opex − MRA contributions.",
    limits=["Generation is semiannual, not hourly.", "Basis and curtailment risk are described, not modelled."],
    predict=("With 0.7% a year degradation, how much lower is year-20 output than year-1?",
             "1 − 0.993^19.",
             ["About 7%", "About 12.5%", "About 20%", "About 30%"],
             "b", "1 − 0.993^19 ≈ 12.5%."),
)
L["6-06"] = dict(
    map=["2025 law deadlines", "48E ITC", "45Y PTC", "§6418 transfer", "basis reduction", "5-year MACRS", "sponsor-level tax"],
    one="Tax credits and depreciation drive the equity return, and selling the credit for cash funds construction.",
    heur="Run ITC and PTC both; pick the one with the higher after-tax equity IRR.",
    limits=["It is not tax advice; the rules changed in 2025 and 2026.", "Credit sale price (90 cents) is an assumption."],
    predict=("ITC = 30% × eligible basis $253.5mm, sold at 90 cents. How much cash?",
             "Multiply twice.",
             ["$68.4mm", "$76.0mm", "$80.0mm", "$90.0mm"],
             "a", "$76.0mm × 0.90 = $68.4mm."),
)
L["6-07"] = dict(
    map=["coverage not collateral", "target DSCR", "sculpted debt service", "PV = debt size", "P50 and P99 tests", "tail", "DSRA from schedule"],
    one="Lenders size project debt on coverage: set each period's debt service to CFADS ÷ target DSCR, and the loan is its PV.",
    heur="Debt = Σ (CFADS ÷ DSCR) discounted at the loan rate; take the lower of the P50 and P99 results.",
    limits=["Rates are fixed at the sizing rate.", "It does not model refinancing."],
    predict=("Why does a sculpted loan hold more debt than a level-payment loan at the same minimum DSCR?",
             "Think about the weakest period.",
             ["It has a longer tenor", "Each payment follows CFADS, so no period holds slack", "It pays less interest", "It ignores P99"],
             "b", "Sculpting matches payments to CFADS in every period. A level loan must keep the target DSCR in its weakest period, so it holds less ($140.9mm)."),
)
L["6-08"] = dict(
    map=["waterfall order", "DSRA", "MRA", "lock-up test", "default test", "downside storyboard", "cash conservation"],
    one="The waterfall pays opex, reserves and debt before the sponsor, and DSCR tests can trap cash or trigger default.",
    heur="A lock-up blocks distributions; a default lets lenders accelerate. Know both thresholds.",
    limits=["The DSRA is cash-funded, not an LC.", "Cures are simplified."],
    predict=("In the high-degradation downside, how many of 36 periods lock up?",
             "Revenue falls but opex does not.",
             ["None", "About 10", "About 18", "All 36"],
             "d", "All 36 periods lock up, and the after-tax equity IRR falls from 8.50% to 4.09%."),
)
L["6-09"] = dict(
    map=["project view", "equity view", "dated cash flows", "XIRR and XNPV", "pre-tax vs after-tax", "leverage effect", "NPV, multiple, payback"],
    one="Project IRR measures the asset; equity IRR measures the sponsor's cash, and leverage helps when the asset earns more than debt costs.",
    heur="Use XIRR with exact dates when periods are unequal.",
    limits=["Tax sits at the sponsor level.", "Returns are base-case only; Module 10 flexes them."],
    predict=("The project earns 6.74% after tax; debt costs 5.85% × (1 − 21%). Does leverage raise the equity IRR?",
             "Compare asset return with after-tax debt cost.",
             ["No", "Yes", "Only pre-tax", "Cannot tell"],
             "b", "Yes. After-tax debt costs about 4.62%, below the 6.74% the asset earns, so leverage lifts the equity IRR."),
)
L["6-10"] = dict(
    map=["lender vs sponsor questions", "resize vs actual flex", "scenario set", "batch run", "table and tornado", "main risks"],
    one="Sensitivities must separate flexes that resize the loan at close from flexes that change cash flow after close.",
    heur="Degradation and delay are the risks to check first in this case.",
    limits=["Scenarios are one-at-a-time.", "Merchant price paths are simplified."],
    predict=("ATB's 0.7%/yr and LBNL's 1.5%/yr degradation differ. About how much equity IRR does the higher rate cost?",
             "It is one of the largest flexes.",
             ["About 0.2 points", "About 1 point", "About 2.7 points", "About 6 points"],
             "c", "About 2.7 points of equity IRR and 13 lock-up periods."),
)
