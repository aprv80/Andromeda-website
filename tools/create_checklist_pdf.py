from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "andromeda-retirement-readiness-checklist.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

FOREST_GREEN = colors.HexColor("#153D32")
GOLD = colors.HexColor("#D4AF37")
CREAM = colors.HexColor("#F3EEE3")
SLATE = colors.HexColor("#637367")
LIGHT = colors.HexColor("#DBE2D7")
WHITE = colors.white

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Brand", fontName="Helvetica-Bold", fontSize=10, leading=12, tracking=2, textColor=FOREST_GREEN))
styles.add(ParagraphStyle(name="CoverTitle", fontName="Times-Roman", fontSize=32, leading=37, textColor=FOREST_GREEN, spaceAfter=15))
styles.add(ParagraphStyle(name="CoverSub", fontName="Helvetica", fontSize=12, leading=18, textColor=SLATE, spaceAfter=14))
styles.add(ParagraphStyle(name="Section", fontName="Times-Roman", fontSize=22, leading=26, textColor=FOREST_GREEN, spaceAfter=8, keepWithNext=True))
styles.add(ParagraphStyle(name="SectionIntro", fontName="Helvetica", fontSize=9.5, leading=14, textColor=SLATE, spaceAfter=12))
styles.add(ParagraphStyle(name="Item", fontName="Helvetica", fontSize=9, leading=12.4, textColor=FOREST_GREEN))
styles.add(ParagraphStyle(name="Small", fontName="Helvetica", fontSize=8, leading=11, textColor=SLATE))
styles.add(ParagraphStyle(name="Prompt", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=FOREST_GREEN, spaceAfter=3))
styles.add(ParagraphStyle(name="TableHead", fontName="Helvetica-Bold", fontSize=8.5, leading=10, textColor=WHITE))
styles.add(ParagraphStyle(name="Callout", fontName="Helvetica", fontSize=9.5, leading=14, textColor=FOREST_GREEN, backColor=CREAM, borderColor=GOLD, borderWidth=0.7, borderPadding=10, spaceAfter=14))
styles.add(ParagraphStyle(name="Footer", fontName="Helvetica", fontSize=7.5, leading=9, textColor=SLATE, alignment=TA_CENTER))


def header_footer(canvas, doc):
    canvas.saveState()
    width, height = letter
    canvas.setFillColor(FOREST_GREEN)
    canvas.rect(0, height - 0.3 * inch, width, 0.3 * inch, fill=1, stroke=0)
    canvas.setFillColor(GOLD)
    canvas.circle(0.55 * inch, height - 0.15 * inch, 0.045 * inch, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 7.8)
    canvas.drawString(0.68 * inch, height - 0.18 * inch, "ANDROMEDA RETIREMENT STRATEGIES")
    canvas.setStrokeColor(LIGHT)
    canvas.line(0.62 * inch, 0.52 * inch, width - 0.62 * inch, 0.52 * inch)
    canvas.setFillColor(SLATE)
    canvas.setFont("Helvetica", 7.2)
    canvas.drawString(0.62 * inch, 0.34 * inch, "Retirement Readiness Checklist | Educational use only")
    canvas.drawRightString(width - 0.62 * inch, 0.34 * inch, f"Page {doc.page}")
    canvas.restoreState()


def checkbox_rows(items):
    rows = []
    for item in items:
        box = Table([[""]], colWidths=[0.14 * inch], rowHeights=[0.14 * inch])
        box.setStyle(TableStyle([
            ("BOX", (0, 0), (-1, -1), 0.8, FOREST_GREEN),
            ("BACKGROUND", (0, 0), (-1, -1), WHITE),
        ]))
        rows.append([box, Paragraph(item, styles["Item"])])
    table = Table(rows, colWidths=[0.25 * inch, 6.35 * inch], hAlign="LEFT")
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (0, -1), 6),
    ]))
    return table


def section(title, intro, items):
    return [
        Paragraph(title, styles["Section"]),
        Paragraph(intro, styles["SectionIntro"]),
        checkbox_rows(items),
        Spacer(1, 0.12 * inch),
    ]


def note_lines(prompt, count=3):
    rows = [[Paragraph(prompt, styles["Prompt"])]]
    for _ in range(count):
        rows.append([""])
    table = Table(rows, colWidths=[6.55 * inch], rowHeights=[0.22 * inch] + [0.3 * inch] * count)
    table.setStyle(TableStyle([
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, colors.HexColor("#B5C3B5")),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
    ]))
    return table


doc = BaseDocTemplate(
    str(OUTPUT), pagesize=letter, rightMargin=0.72 * inch, leftMargin=0.72 * inch,
    topMargin=0.58 * inch, bottomMargin=0.68 * inch,
    title="Andromeda Retirement Readiness Checklist",
    author="Andromeda Retirement Strategies LLC",
    subject="Educational retirement planning preparation checklist",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([PageTemplate(id="Andromeda", frames=[frame], onPage=header_footer, autoNextPageTemplate="Andromeda")])

story = []
story += [
    Spacer(1, 0.55 * inch),
    Paragraph("ANDROMEDA", styles["Brand"]),
    Spacer(1, 0.12 * inch),
    Paragraph("Retirement Readiness<br/>Checklist", styles["CoverTitle"]),
    Paragraph("A practical workbook for organizing the decisions, documents, and questions that shape a retirement plan.", styles["CoverSub"]),
    Spacer(1, 0.12 * inch),
    Paragraph("PLAN TODAY. THRIVE TOMORROW.", ParagraphStyle("Tagline", parent=styles["Brand"], textColor=GOLD)),
    Spacer(1, 0.42 * inch),
    Paragraph("How to use this workbook", styles["Section"]),
    Paragraph("Work through the sections at your own pace. Check completed items, circle topics that need attention, and bring your notes and supporting documents to a planning conversation. You do not need to complete everything before reaching out.", styles["SectionIntro"]),
    Paragraph("This checklist is educational. It does not provide individualized investment, tax, legal, insurance, Medicare, or Social Security advice. Rules and personal circumstances change; verify decisions with appropriately qualified professionals.", styles["Callout"]),
    note_lines("Name(s)", 1),
    Spacer(1, 0.16 * inch),
    note_lines("Target retirement date or age", 1),
    Spacer(1, 0.16 * inch),
    note_lines("The three outcomes that matter most to me", 3),
    PageBreak(),
]

story += section("1. Retirement vision and timing", "Define the life the plan is meant to support before choosing financial strategies.", [
    "Write down your preferred retirement date and an acceptable range of dates.",
    "Describe where you expect to live and whether you anticipate relocating, downsizing, or maintaining more than one home.",
    "Estimate how you expect to spend your time, including travel, family support, volunteering, hobbies, or part-time work.",
    "Identify large one-time goals during the first ten retirement years.",
    "Discuss retirement timing with your spouse or partner and note any differences in priorities.",
    "List the circumstances that could cause you to retire earlier or later than planned.",
])
story += section("2. Household cash flow and reserves", "Build a realistic spending picture using actual records rather than a percentage of current income.", [
    "Review at least 12 months of bank and credit-card activity.",
    "Separate essential, flexible, and discretionary monthly spending.",
    "Estimate irregular annual expenses such as property taxes, insurance premiums, repairs, gifts, and travel.",
    "Identify expenses likely to stop, start, or materially change at retirement.",
    "Set aside a working estimate for healthcare, dental, vision, and long-term-care costs.",
    "Decide how much cash or near-cash reserve would help you avoid selling investments during a market decline.",
    "List outstanding debts, rates, minimum payments, and target payoff dates.",
])
story += [PageBreak()]

story += section("3. Retirement income sources", "Document each source, when it can begin, how it changes, and whether it continues for a survivor.", [
    "Download current Social Security benefit estimates for each spouse or partner.",
    "List possible Social Security claiming ages and questions about household or survivor benefits.",
    "Gather pension estimates and compare single-life, joint-and-survivor, lump-sum, and inflation-adjustment options.",
    "List annuity, rental, royalty, business, or part-time income and note how reliable each source may be.",
    "Separate income that adjusts for inflation from income that remains level.",
    "Identify income sources subject to federal or state tax and whether withholding is available.",
    "Estimate the monthly amount that may need to come from savings after reliable income begins.",
])
story += section("4. Savings, investments, and implementation", "Create a complete inventory and identify practical risks before considering portfolio changes.", [
    "List every retirement, brokerage, bank, health savings, deferred-compensation, stock-plan, and legacy account.",
    "Record each account's owner, custodian, tax treatment, approximate value, and beneficiary designation.",
    "Collect recent statements and current investment or fund expense information.",
    "Compare the household's overall mix of stocks, bonds, cash, concentrated holdings, and employer stock.",
    "Identify money needed within one to three years that should not depend on short-term market performance.",
    "Write down how you responded during past market declines and what level of loss could change your plan.",
    "Confirm that you, rather than the adviser, will decide whether and how to implement recommendations.",
])
story += [PageBreak()]

story += section("5. Taxes and withdrawal planning", "Coordinate retirement decisions with a qualified tax professional and use multi-year estimates where appropriate.", [
    "Gather the most recent two years of federal and state income-tax returns.",
    "List pre-tax, Roth, taxable, and health savings assets separately.",
    "Estimate taxable income before and after retirement, including pensions, Social Security, and investment income.",
    "Identify years that may offer room for Roth conversions or realizing capital gains at lower rates.",
    "Note current and future required minimum distribution considerations.",
    "Review tax withholding and estimated-payment needs as paychecks end.",
    "Consider how withdrawals or conversions could affect Medicare income-related surcharges.",
    "Coordinate charitable giving, appreciated securities, and qualified charitable distributions with your tax adviser.",
])
story += section("6. Healthcare and protection", "Plan for coverage transitions and risks that could disrupt the household plan.", [
    "Confirm health coverage between retirement and Medicare eligibility.",
    "Create a Medicare enrollment timeline and compare Parts A, B, D, Medigap, and Medicare Advantage options with a qualified resource.",
    "Estimate recurring premiums and out-of-pocket healthcare costs separately.",
    "Discuss how a long-term care event would be funded and who would coordinate care.",
    "Review life, disability, long-term care, umbrella, property, and liability insurance coverage.",
    "Record policy owners, insured persons, beneficiaries, premiums, renewal dates, and major exclusions.",
])
story += [PageBreak()]

story += section("7. Estate, beneficiaries, and trusted contacts", "Make sure the legal and administrative plan supports the financial plan.", [
    "Review wills, trusts, powers of attorney, medical directives, and guardianship provisions with an attorney.",
    "Confirm beneficiary and contingent-beneficiary designations on retirement accounts, insurance, and transfer-on-death accounts.",
    "Check whether account titling and property ownership match your estate plan.",
    "Identify an executor, trustee, agent, and trusted contact, and confirm that each person is willing to serve.",
    "Create a secure inventory of accounts, key contacts, recurring bills, digital assets, and document locations.",
    "Discuss family gifts, charitable goals, support for dependents, and any special circumstances.",
    "Schedule legal review after major family, health, residence, or asset changes.",
])
story += section("8. Documents to gather", "Bring copies or secure access. Do not send sensitive records through ordinary email unless the recipient provides an approved secure method.", [
    "Recent statements for investment, retirement, bank, HSA, pension, annuity, and stock-plan accounts.",
    "Social Security estimates and pension-election materials.",
    "Two years of tax returns and the most recent pay statements.",
    "A monthly spending estimate plus records for large irregular expenses.",
    "Mortgage, credit, and other debt statements.",
    "Insurance declarations and policy summaries.",
    "Estate-planning document summary and current beneficiary list.",
    "Employee-benefit, retiree-benefit, severance, and deferred-compensation information.",
])
story += [PageBreak()]

story += [
    Paragraph("9. Decisions and questions", styles["Section"]),
    Paragraph("Use these prompts to identify where analysis or coordination would be most useful.", styles["SectionIntro"]),
    note_lines("What would make me feel financially ready to retire?", 3),
    Spacer(1, 0.12 * inch),
    note_lines("Which decisions have deadlines or could be difficult to reverse?", 3),
    Spacer(1, 0.12 * inch),
    note_lines("Where do my spouse or partner and I see things differently?", 3),
    Spacer(1, 0.12 * inch),
    note_lines("What risks concern me most: market losses, inflation, longevity, healthcare, taxes, or something else?", 3),
    Spacer(1, 0.12 * inch),
    note_lines("Which questions should be coordinated with a tax professional, attorney, insurance professional, or Medicare resource?", 3),
    PageBreak(),
    Paragraph("10. My next actions", styles["Section"]),
    Paragraph("Choose a small number of concrete next steps. A useful action has an owner and a date.", styles["SectionIntro"]),
]

action_rows = [[Paragraph("Action", styles["TableHead"]), Paragraph("Owner", styles["TableHead"]), Paragraph("Target date", styles["TableHead"]), Paragraph("Done", styles["TableHead"])]]
for _ in range(8):
    action_rows.append(["", "", "", ""])
action_table = Table(action_rows, colWidths=[3.55 * inch, 1.25 * inch, 1.2 * inch, 0.48 * inch], rowHeights=[0.28 * inch] + [0.45 * inch] * 8)
action_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), FOREST_GREEN),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#B5C3B5")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 7),
]))
story += [action_table, Spacer(1, 0.25 * inch)]
story += section("Before your first conversation", "You can begin even if every item is not complete.", [
    "Choose the three questions you most want answered.",
    "Gather the documents that are easiest to access now.",
    "Avoid emailing sensitive personal or account information through ordinary email.",
    "Confirm the scope, responsibilities, conflicts, services, and compensation before engaging any professional.",
    "You retain sole responsibility for deciding whether, when and how to implement recommendations. Andromeda does not execute transactions or exercise investment discretion.",
])
story += [Paragraph("Andromeda Retirement Strategies LLC | 713-304-5807 | androfinancial.com", styles["Footer"])]

doc.build(story)
print(OUTPUT)
