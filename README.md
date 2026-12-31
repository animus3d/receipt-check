# Receipt Check

**Can you send 20 USDT if you have exactly 20?** Open the [interactive field guide](index.html) locally, [save the four cards](cards/) or [download the 48-second silent cut](receipt-check.mp4). The examples use fictional numbers, not live quotes or wallet screenshots.

[![Solana receipt](cards/01-solana.png)](cards/01-solana.png)

## What to look for in TokenPocket

1. **Solana.** On Send, choose the asset and enter the recipient and amount. Open **Network Fee → Payment Method**. Choose a supported token if offered, then review the updated quote. If the fee uses the same asset as the transfer, the balance must cover both. If it uses a different asset, check that balance separately.
2. **A switch is not a discount.** Ethereum, BNB Chain, Base, Polygon, Arbitrum and TRON support alternative fee payment for eligible transactions. For example, start a TRON transfer, select USDT under Payment Method if offered, and review the fee currency and amount before confirming.
3. **Free is transaction-specific.** The guide lists two daily opportunities and includes EURC on Ethereum, USDT and USDC on BNB Chain, USDT and DAI on Polygon, and USDC and EURC on Base. Check the current token list, remaining quota and **Free**, **Gas-Free** or **0** on your own transfer.
4. **TRON subsidy.** In the TRON wallet, choose an asset, then **Transfer → Subsidy → Claim**. The guide describes a limited first-come daily allocation. If the claim succeeds, return to the transfer and enter the recipient and amount. Check the estimated fee, deduction and amount still due. Don't subtract a credit a second time from an already reduced fee.

Always check the full recipient address and network. Do not enter private keys, recovery phrases or account data into a tutorial. This independent learning tool cannot connect a wallet, claim anything or initiate a transfer.

## Sources

Official TokenPocket guides reviewed 31 December 2026:
[fee token selection](https://www.tokenpocket.pro/en/blog/how-to-use-stablecoin-gas-payment-service) ·
[free transfers](https://www.tokenpocket.pro/en/blog/how-to-use-zero-gas-stablecoin-transfers-service) ·
[TRON subsidy](https://www.tokenpocket.pro/en/blog/how-to-claim-tron-transfer-subsidy).
The app's live terms take precedence. These original, AI-assisted illustrations show the logic, not a reproduction of the app's interface.

## Reproduce

Open `index.html` locally; no server or packages are required. The practice calculator accepts up to six decimal places and operates on integer micro-units. It stores nothing and sends no inputs over the network. `node --test desk.test.js` checks rounding, overdrafts, subsidies and invalid values (Node 18+). `python render.py` regenerates the illustrations using Pillow and system Lato/DejaVu fonts on Linux. Add `--video` with FFmpeg and libx264 installed to regenerate the portrait cut.
