"use strict";

const guides = [
  "how-to-use-stablecoin-gas-payment-service",
  "how-to-use-zero-gas-stablecoin-transfers-service",
  "how-to-claim-tron-transfer-subsidy",
];
const receipts = [
  {
    title: "Same token, two costs", color: "#b6f0dc", chain: "Solana", unit: "USDT",
    guide: 0, fee: "0.08", balance: "20.00",
    text: "In TokenPocket, choose Solana → Send → token. Enter the recipient and amount. Tap Network Fee → Payment Method and select a supported token. If USDT is offered, compare the amount due with your balance before confirming.",
    note: "For transfers and fees in the same token only. Use your own quote, not this example."
  },
  {
    title: "Another way to pay", color: "#ffc9ad", chain: "TRON", unit: "USDT",
    guide: 0, fee: "1.00", balance: "21.00",
    text: "Look for alternative fee payments on Ethereum, BNB Chain, Base, Polygon, Arbitrum and TRON. Example: open a TRON transfer, tap Network Fee → Payment Method and choose USDT if offered. Check the updated amount and units. You changed how to pay, not whether to pay.",
    note: "This example pays the TRON network fee in USDT, not TRX. Never add amounts in different currencies."
  },
  {
    title: "Read the actual quote", color: "#f9dd84", chain: "Base", unit: "USDC",
    guide: 1, fee: "0.12", balance: "20.00", toggle: "App shows Free, Gas-Free or 0",
    text: "Guide examples: EURC on Ethereum, USDT or USDC on BNB Chain, USDT or DAI on Polygon, and USDC or EURC on Base. The guide lists two free transfers a day. Check eligibility, remaining quota and the fee shown for this particular send.",
    note: "Try switching between a paid example and a confirmed zero-fee quote. This switch cannot change real fees."
  },
  {
    title: "A claim is not a zero", color: "#b7dcff", chain: "TRON", unit: "USDT",
    guide: 2, fee: "1.00", balance: "20.35", toggle: "Claim succeeded; deduction shown",
    text: "TRON wallet → asset → Transfer → Subsidy → Claim. Check the conditions: once daily if eligible, while allocations last. Return to Transfer, enter recipient and amount, and check the deduction and net fee on the review screen. If the pool is empty, assume no saving.",
    note: "Start with the fee BEFORE subsidy. If the app already shows the net fee, do not subtract the deduction twice."
  }
];

function micros(raw) {
  const parts = /^(\d{1,10})(?:\.(\d{1,6}))?$/.exec(raw.trim());
  if (!parts) throw Error("Use a positive amount and non-negative values with up to six decimal places.");
  return BigInt(parts[1] + (parts[2] || "").padEnd(6, "0"));
}

function format(value) {
  const n = value.toString().padStart(7, "0");
  return n.slice(0, -6) + "." + n.slice(-6).replace(/0+$/, "").padEnd(2, "0");
}

function calculate(amount, balance, fee, deduction) {
  const [send, held, gross, credit] = [amount, balance, fee, deduction].map(micros);
  if (send === 0n) throw Error("The amount to send must be greater than zero.");
  if (credit > gross) throw Error("The deduction exceeds the fee. Check the units and whether the fee is already net.");
  const net = gross - credit;
  return {net, total: send + net, remaining: held - send - net};
}

function mount() {
  const id = name => document.getElementById(name);
  const form = id("calculator");
  const fields = form.elements;
  let selected = 0;
  function update() {
    const {unit} = receipts[selected];
    const waive = selected === 2 && fields.toggle.checked;
    const claim = selected === 3 && fields.toggle.checked;
    fields.fee.disabled = waive;
    fields.fee.closest("label").hidden = waive;
    id("deduct").hidden = !claim;
    try {
      const {net, total, remaining} = calculate(fields.amount.value, fields.balance.value,
        waive ? "0" : fields.fee.value, claim ? fields.deduction.value : "0");
      id("net").textContent = `Fee due: ${format(net)} ${unit}`;
      id("total").textContent = `Total: ${format(total)} ${unit}`;
      id("hint").textContent = remaining < 0n
        ? `Short by ${format(-remaining)} ${unit}. Pause and adjust.`
        : `${format(remaining)} ${unit} left in this example. Check the app before signing.`;
    } catch (error) {
      id("net").textContent = "Check the inputs";
      id("total").textContent = "—";
      id("hint").textContent = error.message;
    }
  }
  function choose(index) {
    selected = index;
    const r = receipts[index];
    document.documentElement.style.setProperty("--bg", r.color);
    id("title").textContent = r.title;
    id("explain").textContent = r.text;
    id("source").href = "https://www.tokenpocket.pro/en/blog/" + guides[r.guide];
    id("network").textContent = `${r.chain} · ${r.unit}`;
    id("note").textContent = r.note;
    fields.amount.value = "20.00";
    fields.balance.value = r.balance;
    fields.fee.value = r.fee;
    fields.deduction.value = "0.65";
    fields.toggle.checked = index === 3;
    id("scenario").hidden = !r.toggle;
    id("toggleText").textContent = r.toggle || "";
    for (const b of document.querySelectorAll("[data-id]")) {
      b.setAttribute("aria-pressed", String(Number(b.dataset.id) === index));
    }
    update();
  }
  for (const b of document.querySelectorAll("[data-id]")) {
    b.addEventListener("click", () => choose(Number(b.dataset.id)));
  }
  form.addEventListener("input", update);
  form.addEventListener("submit", event => event.preventDefault());
  id("reset").addEventListener("click", () => choose(selected));
  choose(0);
}

if (typeof document !== "undefined") mount();
if (typeof module !== "undefined") module.exports = {calculate, format};
