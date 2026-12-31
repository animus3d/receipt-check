"""Draw four original illustrated receipts, plus a silent, captioned portrait cut."""
from functools import lru_cache
from math import cos, pi, sin
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "cards"
OUT.mkdir(exist_ok=True)
INK = "#102636"
PAPER = "#FFF9EE"
TEAL = "#006853"
GRAY = "#465865"
BG = ["#B6F0DC", "#FFC9AD", "#F9DD84", "#B7DCFF"]
LABELS = ["SOLANA", "EVM + TRON", "FREE TRANSFERS", "TRON DAILY SUBSIDY"]
STEMS = ["01-solana", "02-pay-with", "03-free", "04-subsidy"]
S = 2


@lru_cache(None)
def font(size, weight):
    family = Path("/usr/share/fonts/truetype")
    face = family / ("dejavu/DejaVuSansMono-Bold.ttf" if weight == "Mono"
                     else f"lato/Lato-{weight}.ttf")
    return ImageFont.truetype(str(face), size * S)


def line(x, y, text, size=39, weight="Bold", color=INK, anchor="lt", limit=915):
    face = font(size, weight)
    box = d.textbbox((x*S, y*S), text, font=face, anchor=anchor)
    if box[0] < 0 or box[2] > 1080*S or box[2]-box[0] > limit*S:
        raise ValueError(f"Overflow: {text} ({(box[2]-box[0])/S}px)")
    d.text((x*S, y*S), text, font=face, fill=color, anchor=anchor)


def box(x, y, w, h, r, c):
    d.rounded_rectangle((x*S, y*S, (x+w)*S, (y+h)*S), r*S, fill=c)


def star(x, y, radius, color):
    for k in range(4):
        dx, dy = radius*cos(k*pi/4), radius*sin(k*pi/4)
        d.line(((x-dx)*S, (y-dy)*S, (x+dx)*S, (y+dy)*S), fill=color, width=5*S)


def row(y, left, right, highlight=False):
    if highlight:
        box(94, y-22, 892, 79, 14, BG[i])
    line(119, y, left, 34, "Bold", GRAY if not highlight else INK, limit=410)
    line(958, y-2, right, 38, "Black", INK, "rt", limit=456)


def step(y, number, head, sub):
    box(103, y, 62, 62, 31, INK)
    line(134, y+15, str(number), 35, "Black", PAPER, "mt")
    line(190, y+1, head, 40, "Black", limit=796)
    line(190, y+56, sub, 34, "Regular", GRAY, limit=796)


def slip(index, headline, second, desc):
    global img, d, i
    i = index
    img = Image.new("RGB", (1080*S, 1350*S), BG[i])
    d = ImageDraw.Draw(img)
    star(80, 73, 26, INK)
    line(130, 55, "RECEIPT CHECK", 33, "Black")
    line(1014, 56, f"TOKENPOCKET   /   0{i+1} OF 04", 26, "Mono", INK, "rt")
    box(59, 140, 963, 1116, 48, INK)
    box(50, 129, 963, 1116, 48, PAPER)
    box(102, 179, 55+len(LABELS[i])*19, 59, 29, INK)
    line(129, 194, LABELS[i], 29, "Mono", PAPER)
    for x, y, r in ((936, 205, 26), (868, 184, 11), (887, 233, 10)):
        star(x, y, r, TEAL)
    line(100, 276, headline, 77, "Black", limit=875)
    line(100, 363, second, 77, "Black", TEAL, limit=875)
    line(105, 468, desc, 33, "Bold", GRAY, limit=875)
    for x in range(94, 975, 24):
        box(x, 535, 12, 3, 1, GRAY)
    for x in (49, 1013):
        d.ellipse(((x-19)*S, 517*S, (x+19)*S, 555*S), fill=BG[i])
    line(540, 1292, "ILLUSTRATION ONLY    /    CHECK THE LIVE APP BEFORE SENDING",
         24, "Mono", INK, "mt", 1000)


def save(summary):
    box(99, 1124, 866, 80, 18, INK)
    line(532, 1147, summary, 32, "Black", PAPER, "mt", 842)
    img.resize((1080, 1350), Image.Resampling.LANCZOS).save(OUT / f"{STEMS[i]}.png")


slip(0, "20 USDT to send.", "20 USDT in hand.", "Enough on Solana? Check the fee line first.")
step(578, 1, "Send → choose the token", "Enter the recipient and amount on Solana.")
step(715, 2, "Network Fee → Payment Method", "Pick USDT only if offered. Review the quote.")
row(862, "Send amount", "20.00 USDT")
row(947, "Example fee", "+ 0.08 USDT", True)
row(1040, "Total needed", "20.08 USDT")
save("Short by 0.08. Stop and adjust before confirming.")

slip(1, "Change how you pay.", "Still check the fee.", "A different fee token does not make a transfer free.")
line(106, 579, "LOOK FOR ALTERNATIVES ON", 29, "Mono", TEAL)
line(106, 642, "Ethereum  /  BNB Chain  /  Base", 46, "Black")
line(106, 712, "Polygon  /  Arbitrum  /  TRON", 46, "Black")
step(819, 1, "Example: TRON → Transfer", "Open Network Fee → Payment Method.")
step(962, 2, "Choose USDT if listed", "Check fee units, amount and available balance.")
save("Only use a method offered for this transfer.")

slip(2, "Free is a quote,", "not a token list.", "Examples from the guide. Check eligibility in the app.")
row(590, "Ethereum", "EURC")
row(681, "BNB Chain", "USDT or USDC", True)
row(773, "Polygon", "USDT or DAI")
row(866, "Base", "USDC or EURC", True)
line(107, 954, "The guide lists two free transfers a day.", 41, "Black", limit=863)
line(107, 1025, "Check your quota and the exact token + network.", 35, "Regular", GRAY, limit=875)
save("Look for Gas-Free, Free or 0 on this transfer.")

slip(3, "Claim first.", "Read the balance.", "A Daily Subsidy can be partial. It can also run out.")
step(580, 1, "TRON → asset → Transfer", "Subsidy → Claim once a day, if eligible.")
step(716, 2, "Return to the transfer", "Enter recipient and amount. Verify the network.")
row(862, "Example fee", "1.00 USDT")
row(947, "Deduction", "− 0.65 USDT", True)
row(1040, "Still due", "0.35 USDT")
save("Limited daily pool. Check claim terms and net fee.")

if "--video" in sys.argv:
    with subprocess.Popen([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "rgb24",
        "-video_size", "1080x1920", "-framerate", "12", "-i", "-", "-an", "-c:v",
        "libx264", "-threads", "3", "-pix_fmt", "yuv420p", "-crf", "16",
        "-movflags", "+faststart", str(ROOT / "receipt-check.mp4"),
    ], stdin=subprocess.PIPE) as enc:
        for index, (stem, caption) in enumerate(zip(STEMS, [
            "Add the fee if it uses the same token.",
            "Alternative payment ≠ free transfer.",
            "The live quote decides eligibility.",
            "Subtract the subsidy. Check what’s left.",
        ])):
            frame = Image.new("RGB", (1080, 1920), BG[index])
            frame.paste(Image.open(OUT / f"{stem}.png"), (0, 210))
            draw = ImageDraw.Draw(frame)
            draw.text((540, 150), "THE HOLIDAY TRANSFER GUIDE", anchor="mm",
                      font=font(16, "Mono"), fill=INK)
            draw.text((540, 1640), caption, anchor="mm", font=font(24, "Black"), fill=INK)
            for n in range(12*12):
                draw.rectangle((80, 1700, 80+int(920*(n+1)/144), 1710), fill=INK)
                enc.stdin.write(frame.tobytes())
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("Video export failed")
