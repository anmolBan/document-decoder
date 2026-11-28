<h1 align="center">📄 Document Decoder</h1>

<p align="center">
  <b>A Claude skill that explains confusing documents in plain Hindi, English or Hinglish,<br/>and catches what you'd miss: wrong totals, hidden charges, risky clauses and deadlines.</b>
</p>

<p align="center">
  <a href="https://github.com/anmolBan/document-decoder/actions/workflows/validate.yml"><img alt="Validate" src="https://github.com/anmolBan/document-decoder/actions/workflows/validate.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
  <img alt="Languages" src="https://img.shields.io/badge/Hindi%20%7C%20English%20%7C%20Hinglish-supported-orange">
</p>

<p align="center">
  <i>Bijli ka bill samajh nahi aaya? Rent agreement sign karne se pehle dar lag raha hai? Maa-papa ki blood report mein H aur L ka matlab nahi pata?<br/>Document Claude ko dijiye, aur skill aapko aapki bhasha mein sab samjha degi.</i>
</p>

---

## Why this exists

Most people sign rent agreements they never fully read, pay bills they don't understand, and worry over lab reports full of abbreviations. A generic "summarise this" misses what matters. This skill makes Claude read like a careful, knowledgeable friend:

- 🧮 **Rechecks every number.** It recomputes totals and slabs, and catches bills that don't add up.
- ⚠️ **Ranks what's actually risky.** One-sided clauses, non-refundable fees and penalties come first, with the cost in rupees.
- 📅 **Pulls out every deadline**, such as due dates, free-look periods and response windows.
- ✅ **Tells you what to do next**, often with the exact message to send.
- 🗣️ **Answers in your language and script.** Hinglish in, Hinglish out. Devanagari in, Devanagari out.
- 🔒 **Masks your Aadhaar, PAN and account numbers** in its answers.
- 🩺 **Stays careful with medical, legal and money matters.** It explains, flags emergencies, and sends you to the right professional with the right questions.

## See it in action

From the [electricity bill example](examples/electricity-bill-hinglish.md). The user asked *"ye light ka bill itna zyada kyun aaya?"* and the skill found:

> **1. Total galat hai: ₹360 zyada joda gaya hai.** Saari lines jodne par ₹4,029.90 banta hai, bill mein ₹4,389.90 likha hai.
>
> **2. Arrears shayad pehle hi bhar chuke hain.** Aapne 14-10-2026 ko ₹1,239 bhare. Arrears ₹1,180 + surcharge ₹59 = theek ₹1,239.
>
> **3. Meter padha hi nahi gaya.** Status "ADF (Average)" hai. Aapke pichhle 3 mahine ka average ~236 unit hai, 412 nahi.

More examples, all on fictional documents:

| Example | Language | What it catches |
|---|---|---|
| [Electricity bill](examples/electricity-bill-hinglish.md) | Hinglish | Wrong total, double-charged arrears, estimated reading |
| [Rent agreement](examples/rent-agreement-english.md) | English | Deposit held indefinitely, one-sided lock-in (₹2.24 lakh risk), unregistered agreement in Maharashtra |
| [Blood report](examples/lab-report-hindi.md) | हिंदी | Low Hb + MCV, prediabetes-range sugar, high LDL; what to ask the doctor |

## What it understands

| | |
|---|---|
| 💡 **Bills** | Electricity, phone, broadband, gas, water, DTH, hospital |
| 🛡️ **Insurance** | Health (room-rent caps, co-pay, waiting periods), life, motor, claim rejections |
| 🏠 **Rent** | Leave & licence, lease, PG terms, deposits, lock-ins, registration |
| 🏦 **Loans & credit** | Key Fact Statements, APR vs flat rate, foreclosure charges, credit card statements, loan apps |
| 📒 **Bank statements** | Hidden charges, auto-debits, cryptic narration codes, unauthorised transactions |
| 💼 **Salary & tax** | CTC vs in-hand, salary slips, Form 16, TDS vs 26AS |
| 🩺 **Medical** | Lab reports, discharge summaries, prescriptions (explains, never prescribes) |
| 📨 **Notices** | Income-tax, legal, traffic challans, government letters, and how to spot fake ones |

The domain guides are written for India (RBI, IRDAI, consumer forums, ombudsmen, 1930 cyber helpline), but the approach works anywhere.

## Install

### Option 1: claude.ai (no coding needed)

1. Download **`document-decoder.zip`** from the [latest release](https://github.com/anmolBan/document-decoder/releases/latest).
2. In Claude, open **Settings → Capabilities → Skills** and upload the zip.
3. Start a chat, attach your document and ask your question in any language.

### Option 2: Claude Code (plugin)

```text
/plugin marketplace add anmolBan/document-decoder
/plugin install document-decoder@document-decoder
```

### Option 3: Claude Code (manual)

```bash
git clone https://github.com/anmolBan/document-decoder.git
cp -r document-decoder/skills/document-decoder ~/.claude/skills/
```

Then just ask, for example: *"is rent agreement mein kuch gadbad to nahi?"* with the file attached. The skill triggers on its own.

## How it works

```text
skills/document-decoder/
├── SKILL.md              # workflow: read → protect privacy → check numbers → explain → flag → next steps
├── references/           # domain guides, loaded only when needed
│   ├── bills.md
│   ├── insurance.md
│   ├── rental.md
│   ├── loans-credit.md
│   ├── bank-statements.md
│   ├── salary-tax.md
│   ├── medical.md
│   └── notices.md
└── evals/                # test cases with fictional documents and pass/fail checks
```

Claude reads `SKILL.md` when a document question comes up, then opens only the reference guide that matches the document, so it stays fast and focused.

## Testing

Each case in [`skills/document-decoder/evals/`](skills/document-decoder/evals) has a fictional document, a realistic question and a list of checks (e.g. *"identifies that the line items add up to ₹4,029.90 while the bill says ₹4,389.90"*). With Claude Code you can run them against the skill and a no-skill baseline:

```bash
cd skills/document-decoder
claude plugin eval . --scaffold
```

CI validates the skill's structure on every push.

## Contributing

The most valuable contributions are **local knowledge**: your state's electricity tariff quirks, rent registration rules, a new kind of scam notice, a document type we don't cover yet, or a translation check. See [CONTRIBUTING.md](CONTRIBUTING.md). Please **never upload real personal documents**; use fictional samples like the ones in `evals/`.

If this skill saved you money or worry, a ⭐ helps others find it.

## Important

This skill helps you **understand** documents. It is not a lawyer, doctor, CA or financial adviser, and rules change. For big or irreversible decisions it will tell you to consult one, and what to ask them. Always verify important facts with the official source.

## License

[MIT](LICENSE) © Anmol Bansal
