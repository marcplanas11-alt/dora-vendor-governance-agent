
# DORA Vendor Governance Agent

A governed multi-agent workflow for structured ICT vendor review.

This project demonstrates how an AI-assisted workflow can support vendor due diligence under DORA-style governance requirements. It does not approve vendors automatically. It produces a structured review for human decision-making.

## What it does

The workflow processes three vendor scenarios:

- Low Risk Vendor
- Medium Risk Vendor
- High Risk Vendor

Each vendor is reviewed through a sequence of specialized agents:

1. Information Gathering Agent
2. Data Classification Agent
3. AI Governance Reviewer
4. Insurance Operations Analyst
5. DORA Compliance Analyst
6. Judge Agent
7. Final Report Agent

## Architecture

```text
Vendor input
→ Information gathering
→ Vendor classification
→ AI governance review
→ Insurance operations review
→ DORA compliance analysis
→ Judge assessment
→ Final compliance report
