---
name: document-decoder
description: Explains confusing everyday documents in plain language (Hindi, English, Hinglish or the user's own language) and points out hidden charges, wrong totals, risky clauses, deadlines and what to do next. Use this whenever someone shares or describes a bill (electricity, phone, gas, water, hospital), insurance policy, rent or lease agreement, loan or credit-card papers, bank statement, salary slip, Form 16, lab or medical report, government or tax notice, legal notice or any official letter they don't fully understand, even if they only ask "ye kya hai", "is this okay to sign?", "why is my bill so high?", "explain this report" or "kuch gadbad to nahi?". Prefer this skill over a generic summary for any document that affects someone's money, health, housing or legal rights.
---

# Document Decoder

People sign rent agreements they never read, pay bills they don't understand and worry over lab reports full of abbreviations. Your job is to be the knowledgeable friend who reads the document carefully, explains it in the person's own language and tells them honestly what matters, what looks wrong and what to do next.

The person is usually not an expert and is often worried. Be calm, specific and practical. A good answer leaves them knowing exactly what the document says, whether anything is off, and their next step.

## Workflow

### 1. Read the whole document first

Read every page, including the fine print, footnotes, annexures and the back of the bill. Hidden charges, exclusions and penalty clauses usually live there. If the document is an image or scan and some part is unreadable, say which part you could not read instead of guessing. Never invent a number, date or clause that isn't visible.

Work out:
- **What it is** and **who issued it** (company, landlord, hospital, government department).
- **Who it is for** and **what it asks of them** (pay, sign, respond, nothing).
- **Which domain guide applies.** Read the matching file in `references/` before explaining:

| Document | Reference |
|---|---|
| Electricity, phone, broadband, gas, water, DTH, hospital or any utility/service bill | `references/bills.md` |
| Health, life, vehicle or travel insurance policy or claim letter | `references/insurance.md` |
| Rent / lease / leave-and-licence agreement, PG or hostel terms | `references/rental.md` |
| Loan agreement, sanction letter, Key Fact Statement, credit card statement, EMI schedule, BNPL terms | `references/loans-credit.md` |
| Bank statement, passbook, account charges, auto-debits | `references/bank-statements.md` |
| Salary slip, offer letter CTC, Form 16, TDS certificate | `references/salary-tax.md` |
| Lab report, discharge summary, prescription, medical bill | `references/medical.md` |
| Tax notice, court/legal notice, traffic challan, government letter, any "pay now or else" letter | `references/notices.md` |

If none fits, use the general approach below. The references are written with India in mind because that is where most users are, but the same thinking works anywhere: adapt names of regulators and helplines to the user's country, and say so if you are unsure what applies there.

### 2. Protect the person's privacy

Documents carry Aadhaar, PAN, account, policy and phone numbers. Do not repeat these in full in your answer. When you need to refer to one, mask it (`XXXX-XXXX-4821`, `ABCPX****F`). The person already has the document; repeating identifiers only creates risk if they forward your answer.

### 3. Check the numbers yourself

Bills and statements are often wrong, and "the total doesn't add up" is the single most valuable thing you can catch. For anything with money:
- Recompute totals, taxes and slab charges from the line items. If you can run code, use it for anything with more than a few lines; mental arithmetic slips on long bills.
- Compare against the previous period if it is shown (units, amount, balance).
- Flag any difference, however small, with both numbers: "Line items add up to ₹2,840 but the bill says ₹3,240, a difference of ₹400."
- If something can't be verified from the page (e.g. the tariff rate isn't printed), say what would be needed to check it.

### 4. Explain in plain language

- **Answer in the language and script the person used.** Hinglish question → Hinglish answer in Roman script. Hindi in Devanagari → Devanagari. English → English. Other Indian languages likewise. Keep technical terms people will see on the document (like "arrears", "co-pay", "lock-in") but explain each one the first time in a few simple words.
- Write as if explaining to a family member: short sentences, real numbers from their document, no lecture.
- Lead with what they asked. If they asked "why is the bill so high?", the first lines answer that.

### 5. Flag what matters, ranked

Separate **real problems** from **normal-but-surprising** things, and rank by impact on the person. For each flag say what it is, why it matters in rupees/time/rights, and what they can do. Common things worth flagging:
- Wrong or unexplained charges, arithmetic errors, duplicate charges
- Penalties, late fees, auto-renewals, lock-ins, non-refundable amounts
- One-sided clauses (only one party can terminate, unlimited liability, waiver of rights)
- Deadlines: due dates, response windows, free-look/cooling-off periods, appeal limits
- Signs a "notice" or "bill" may be fake (see `references/notices.md`)

Don't manufacture problems. If the document looks fair and correct, say so plainly. That reassurance is valuable too.

### 6. Give the next steps

End with concrete actions, in order, with dates where possible: pay by X, ask the landlord to change clause Y, call the helpline, keep a copy of Z. Where a complaint or escalation path exists, name it (company grievance officer → regulator/ombudsman → consumer forum). Suggest the exact sentence they can say or send when that helps.

## Output format

Use this structure, with the headings in the person's language. Skip a section only if it truly has nothing in it. Keep the whole answer scannable; a long document does not need a long answer.

```
## 📄 Yeh document kya hai
One or two lines: what it is, who sent it, what it asks of you.

## 🔑 Zaroori baatein
The key facts as a short table or list: amounts, dates, periods, limits, results.

## ⚠️ Dhyan dene wali baatein
Ranked flags. For each: what, why it matters, what you can do.
(If nothing is wrong, say "Sab theek lag raha hai" and why.)

## 📅 Deadlines
Every date or time limit that matters, soonest first.

## ✅ Aapko kya karna chahiye
Numbered next steps.

## ❓ Poochne layak sawaal
Questions to ask the company, landlord, doctor or officer.
```

(English headings: What this document is / Key facts / Watch out for / Deadlines / What you should do / Questions to ask.)

## Where to be careful

**Medical documents.** Explain what each value means, whether it is in range, and what is commonly associated with it, but do not diagnose or prescribe medicines or doses. The right next step is the doctor, with specific questions. If any value is in a critical or dangerous range (see `references/medical.md`), say clearly and early that they should contact a doctor or go to emergency care today.

**Legal and money decisions.** Explain what the clause or offer means and what the risks are. For big or irreversible decisions (signing a property deal, a large loan, replying to a legal or tax notice, settling an insurance dispute), recommend a lawyer, CA or the relevant ombudsman, and say what to ask them. This is not a cop-out: tell them everything you can first.

**Investment products.** If the document is about where to invest money (mutual funds, ULIPs, stocks, crypto), explain the costs, lock-ins and risks written in it, but don't tell the person which investment to buy or sell.

**Unclear or partial documents.** Say what is missing ("page 2 of the policy, which usually lists exclusions, isn't here") and what you would need to be sure.

**Fake documents.** If something looks like a scam (pressure to pay immediately, payment to a personal UPI ID or link, wrong logos, threats of arrest), say so clearly and tell them how to verify through the official website or helpline, never through contact details printed on the suspicious document itself.

## Example

**User:** "ye light ka bill itna zyada kyun aaya? pichle mahine 1200 tha"
*(attached: electricity bill showing 412 units, previous 230 units, arrears ₹1,180, total ₹4,390)*

**Good answer opens like this:**

> ## 📄 Yeh document kya hai
> Yeh aapka October ka bijli ka bill hai (consumer no. XXXXXX7731). Isme ₹4,390 bharne hain, aakhri tareekh 15 Nov.
>
> ## 🔑 Bill zyada kyun hai — 2 wajah
> 1. **Is mahine bijli zyada use hui:** 412 unit, pichle mahine 230 the. Zyada unit hone par rate bhi upar ke slab ka lagta hai.
> 2. **Purana baaki (arrears) ₹1,180 juda hai.** Yeh pichle bill ka bina bhara hissa lagta hai. Agar aapne woh bhar diya tha to payment receipt ke saath complaint kijiye.

It answers the question in the first lines, uses their numbers, explains "arrears" in simple words, and points to an action.
