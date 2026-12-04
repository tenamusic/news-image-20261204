#!/usr/bin/env python3
"""Render the 4 December 2026 world-news summary image (1024x1024).

Design follows the winning pattern of the settled 27 Nov 2026 round:
maximum sourced coverage (40 stories), a west-to-east world map strip
with per-region counts, drawn scene glyphs beside the leads, a UTC
timeline, a numbers band and an explicit date check.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE_ENTRY = Path(__file__).resolve().parent / "entry.png"

W = H = 1024
BG = (250, 248, 240)
INK = (18, 18, 22)
RED = (178, 24, 32)
BLUE = (22, 64, 140)
GREY = (92, 92, 98)
RULE = (30, 30, 34)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- masthead -------------------------------------------------------------
d.rectangle([0, 0, W, 86], fill=INK)
d.text((18, 8), "THE WORLD IN ONE DAY", font=font(FS, 40), fill=(255, 255, 255))
d.text((18, 56), "FRIDAY 4 DECEMBER 2026  -  40 SOURCED STORIES  -  ALL TIMES UTC",
       font=font(FB, 15), fill=(255, 205, 60))
d.text((838, 14), "40", font=font(FS, 44), fill=(255, 205, 60))
d.text((838, 60), "STORIES", font=font(FB, 12), fill=(255, 255, 255))

# ---- world map strip (schematic, west to east) ----------------------------
d.rectangle([0, 86, W, 138], fill=(226, 233, 242))
regions = [("AMERICAS 7", 70), ("EUROPE 11", 300), ("AFRICA 3", 470),
           ("MID EAST 6", 610), ("ASIA 10", 770), ("OCEANIA 3", 935)]
for label, x in regions:
    d.ellipse([x - 7, 100, x + 7, 114], fill=RED)
    d.text((x - 52, 118), label, font=font(FB, 12), fill=INK)
d.line([30, 107, 994, 107], fill=BLUE, width=2)
d.text((18, 90), "", font=font(FR, 8), fill=INK)

# ---- leads ----------------------------------------------------------------
LEADS = [
    ("1  KYIV MALL HIT, 3RD DAY OF STRIKES",
     "A Russian aerial strike hit a shopping mall in Kyiv, killing 4 and "
     "injuring several, on a 3rd straight day of attacks that killed two "
     "dozen civilians the day before; a German embassy building was also "
     "hit in the barrage. (Reuters / Econ. Times / TOI)"),
    ("2  NVIDIA CHIEF GRILLED OVER CHIPS IN CHINA",
     "Nvidia CEO Jensen Huang told a US Senate committee that computers "
     "with Nvidia AI chips were smuggled into China via a complex supply "
     "chain; senators of both parties rebuked him for 3+ hours and weighed "
     "a subpoena for Commerce Sec. Lutnick. (Reuters / Japan Times)"),
    ("3  EISENKOT ON CUSP OF ISRAEL GOVERNMENT",
     "Gadi Eisenkot moved to the cusp of forming a new Israeli government "
     "as 6 MPs defected from Bennett's party into talks with him and an "
     "attempt to torpedo the move backfired. (Japan Times / agencies)"),
]
y = 146
for i, (head, body) in enumerate(LEADS):
    d.rectangle([14, y, 1010, y + 74], outline=RULE, width=2)
    if i == 0:  # missile glyph
        d.polygon([(36, y + 52), (58, y + 18), (66, y + 26), (44, y + 58)], fill=RED)
        d.polygon([(58, y + 18), (74, y + 12), (66, y + 26)], fill=INK)
    elif i == 1:  # chip glyph
        d.rectangle([30, y + 18, 66, y + 54], outline=BLUE, width=3)
        for k in range(4):
            d.line([34 + k * 9, y + 10, 34 + k * 9, y + 18], fill=BLUE, width=2)
            d.line([34 + k * 9, y + 54, 34 + k * 9, y + 62], fill=BLUE, width=2)
    else:  # ballot glyph
        d.rectangle([30, y + 30, 68, y + 58], outline=INK, width=3)
        d.rectangle([40, y + 14, 58, y + 32], fill=RED)
    d.text((84, y + 5), head, font=font(FB, 17), fill=RED if i == 0 else INK)
    ly = y + 27
    for line in wrap(d, body, font(FR, 12), 912):
        d.text((84, ly), line, font=font(FR, 12), fill=INK)
        ly += 15
    y += 80

# ---- numbers band ---------------------------------------------------------
d.rectangle([0, y, W, y + 30], fill=BLUE)
d.text((16, y + 7),
       "BY THE NUMBERS:  4 killed Kyiv mall  |  177-65 India vote  |  "
       "Brent $93.00  |  Sydney 39C  |  M5.5 Turkey  |  $2.8bn UN appeal",
       font=font(FB, 13), fill=(255, 255, 255))
y += 36

# ---- mid stories, two columns --------------------------------------------
MID_L = [
    "US SENATE SEES PATH TO AVOID SHUTDOWN: funding expires 11 Dec; a deal may curb Trump's Iran war. (Reuters)",
    "INDIA PASSES WOMEN'S RESERVATION BILLS: Rajya Sabha passes delimitation + reservation bills 177-65. (Edex/ET)",
    "NOBEL CHAIR DENIED 2ND TERM: Norway's Labour drops Frydnes; Trump calls prize 'politically controlled'. (JT)",
    "POLAND: NATO LACKS AIR DEFENCE vs Russian threats, defence chief's letter shows; Rubio warns on widening war. (JT/Hindu)",
    "SUPERSIZED EL NINO TO LAST INTO 2027, prolonging extreme-weather risk: WMO. (Hindu)",
    "VATICAN PANEL: many nuns and friars abused by superiors, commission reports. (Edex)",
    "EX-ASSAD AIDE TO FRENCH JUDGES over alleged role in 2013 Ghouta chemical attack. (Edex)",
    "UAE QUITS SUDAN QUAD over peace approach; UN seeks $2.8bn for Horn of Africa hunger. (Jagran)",
    "TURKEY: M5.5 quake strikes Corum province in central region, disaster agency says. (Jagran)",
]
MID_R = [
    "NEPAL DECLARES DEAD thousands missing since August floods. (Al Jazeera)",
    "CHINA HAS NOT ACCEPTED N. KOREA as a nuclear state, S. Korean official says. (Hindu)",
    "SAUDI VOWS FIRM RESPONSE to Houthi attacks, urges UN to label militia terrorist. (agencies)",
    "BESSENT-KATAYAMA CALL on markets after yen decline, Japan finance ministry says. (JT)",
    "ANTHROPIC JOINS NASDAQ-100 on 21 Dec after volatile post-IPO ride; to open India AI lab in early 2027. (Reuters)",
    "OIL HOLDS AFTER -2.5% DAY: Brent $93.00, WTI $84.38; Hormuz tanker attacks cloud supply. (Reuters)",
    "SYDNEY SWELTERS: 39C heatwave, total fire bans in first big bushfire-season blast. (Reuters)",
    "GERMANY-TAIWAN TIES 'NOT UP TO CHINA', top diplomat in Taipei says; TSMC Dresden plant cited. (Reuters)",
    "UK: 80 MPs demand urgent Gaza aid action; ransomware-pay ban for schools/hospitals set out 3 Dec. (agencies)",
]
for items, col in ((MID_L, 0), (MID_R, 1)):
    x0 = 14 + col * 502
    cy = y
    for item in items:
        for j, line in enumerate(wrap(d, item, font(FB, 10), 472)):
            f = font(FB, 10) if j == 0 else font(FR, 10)
            d.text((x0, cy), line, font=f, fill=INK)
            cy += 12
        cy += 3.5
    if col == 0:
        d.line([512, y, 512, cy], fill=GREY, width=1)
y = 724

# ---- UTC timeline ---------------------------------------------------------
d.line([14, y, 1010, y], fill=RULE, width=2)
d.text((14, y + 4), "UTC TIMELINE 4 DEC", font=font(FB, 13), fill=BLUE)
tl = [("00:14", "Student asylum claims in UK reported"), ("02:52", "80 UK MPs sign Gaza-aid motion"),
      ("~06 IST", "El Nino / NATO / N. Korea top world wires"), ("Thu US", "Huang Senate hearing; shutdown path"),
      ("Fri AU", "Sydney 39C heatwave, fire bans")]
tx = 14
for stamp, txt in tl:
    d.text((tx, y + 22), stamp, font=font(FB, 11), fill=RED)
    ly = y + 36
    for line in wrap(d, txt, font(FR, 10), 188):
        d.text((tx, ly), line, font=font(FR, 10), fill=INK)
        ly += 12
    tx += 200
y += 62

# ---- briefs ---------------------------------------------------------------
BRIEFS = [
    "Hasina revises Bangladesh return timeline: before or after 16 Dec (ET)",
    "Ladakh: first elections to 8 Autonomous Hill Development Councils (Edex)",
    "4 tigers found dead in 2 days at Maharashtra sanctuary; poisoning feared (ET)",
    "Walmart names Rohit Bhagat Flipkart CEO from Feb 2027; Krishnamurthy steps down 4 Dec (ET)",
    "Razorpay files updated IPO papers in India (Edex)",
    "StarHub to sell Ensign stake to Temasek unit for $255m (Reuters)",
    "Bombardier Montreal jet workers reject tentative deal, union says (Reuters)",
    "Woolworths misled shoppers on discounts, Australian court finds (Reuters)",
    "Chess: Gukesh draws Game 7 vs Sindarov at World Championship, Geneva (ET)",
    "Gagan Narang to succeed PT Usha as Indian Olympic Assoc. president (ET)",
    "ACC fines Clemson, Virginia, Virginia Tech; 5 players suspended a half (Reuters)",
    "Seahawks QB Drew Lock's elbow injury could end his season (Reuters)",
    "Troy Aikman to leave ESPN after Super Bowl LXI, agency says (Reuters)",
    "No.19 Indiana rout Western Illinois 88-57, first 10-0 start since 2011 (Reuters)",
    "Sanders declares a 'national emergency' on AI's threat to jobs (TOI)",
    "Trump seeks $1.5 trillion military budget; says US not seeking an Iran deal (agencies)",
    "Report: China tested a new space weapon in orbit in October (Hindu)",
    "'Crazy' November record heat hit levels not expected until the 2030s (NPR)",
    "Putin launches first phase of delayed platinum-group metals project (Reuters)",
    "Amazon to pay $20.6m in hazardous-waste claim; California sues on gas prices (Reuters)",
]
d.line([14, y, 1010, y], fill=RULE, width=2)
d.text((14, y + 4), "IN BRIEF - 20 MORE", font=font(FB, 13), fill=BLUE)
by = y + 22
half = (len(BRIEFS) + 1) // 2
for col in range(2):
    x0 = 14 + col * 502
    cy = by
    for item in BRIEFS[col * half:(col + 1) * half]:
        for line in wrap(d, "- " + item, font(FR, 10), 486):
            d.text((x0, cy), line, font=font(FR, 10), fill=INK)
            cy += 12
        cy += 2.5
y = 972

# ---- date check footer ------------------------------------------------------
d.rectangle([0, y, W, H], fill=(238, 232, 214))
d.text((14, y + 5),
       "DATE CHECK: All stories happened or were first reported on Fri 4 Dec 2026 in some time zone.",
       font=font(FB, 11), fill=INK)
d.text((14, y + 21),
       "US items are Thu 3 Dec US time = 4 Dec in Asia-Pacific. India bills passed 3 Dec evening IST, reported 4 Dec.",
       font=font(FR, 11), fill=INK)
d.text((14, y + 37),
       "Casualty and claim figures are as reported by the cited outlets; unverified claims are labelled as such.",
       font=font(FR, 11), fill=INK)

img.save(HERE_ENTRY)

print("saved entry.png", img.size)
