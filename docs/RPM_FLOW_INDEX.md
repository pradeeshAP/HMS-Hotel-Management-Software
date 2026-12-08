# RPM flow index – every workflow as a numbered click path

> Planned paths from `docs/RPM_SCREEN_SPEC.md` (“Workflows that must be clickable end to end”); file names follow `docs/RPM_BUILD_INSTRUCTIONS.md`. Each path is checked with `python tools/flow-check.py docs/checks/rpm-flows.txt` when RPM is built. The last workflow (RPS) can be walked now.

## 1. New review to live reply

1. RPM-01 Reputation Dashboard (Needs attention) → RPM-02 Review Inbox (Needs reply tab)
2. RPM-02 → click row opens RPM-D04, Open → RPM-03 Review Details (rv-0004.html)
3. RPM-03-3 reply panel: Template → RPM-P09 or Write with AI → RPM-P10
4. Send for approval → policy check RPM-P11 → RPM-P12 Send for Approval (reply status Waiting approval)
5. RPM-04 Approval Queue (Waiting) → click row → RPM-D06 → Approve
6. RPM-03 shows banner Waiting for website → Live (RPM-X04 result state)

## 2. Website without reply API

1. RPM-03 (a Tripadvisor / Agoda review) → Reply on website → RPM-P14 → tick “I have posted it” → Mark as replied
2. RPM-02 Replied tab shows the review with reply status Marked as replied

## 3. Complaint to fix

1. RPM-03 → Create case → RPM-P15 → Create → RPM-D15 case drawer
2. RPM-D15 → Create task → RPM-P35 → HK / MT task (page shows the RPM-W04 badge)
3. RPM-D15 → Resolve → RPM-P33 → RPM-O05 guest follow-up message

## 4. In-stay complaint

1. FD in-house panel RPM-W03 (FD-07) → case link → RPM-D15 → Create task RPM-P35 → Resolve RPM-P33

## 5. Check-out survey

1. RPM-O02 survey message → RPM-18 Guest Survey Page → Submit → RPM-19 Thank-you page
2. (low score) RPM-11 Survey Results › Responses → RPM-D13 → Create case RPM-P15

## 6. Review invitation

1. RPM-12 → New campaign / Edit → RPM-D14 → Preview RPM-P30 → RPM-O03 invitation message → RPM-19 review buttons

## 7. Unsubscribe

1. RPM-O02 / RPM-O03 footer link → RPM-21 Unsubscribe & Consent Page → Save choices

## 8. Reply rejected by website

1. RPM-D01 notifications drawer alert → RPM-03 (Rejected banner with reason) → Edit → Confirm post RPM-P13

## 9. Broken connection

1. RPM-01 banner → RPS-02 Review Sources → RPS-D01 Agoda drawer → Re-authorize → RPS-P01 step 3

## 10. Monthly report

1. RPM-15 Reports → pick report → RPM-D18 → Run → RPM-17 Report Preview, or Schedule → RPM-P39

## 11. Mobile

1. RPM-M01 → RPM-M02 → RPM-M03 / RPM-M04 / RPM-M06 → Resolve RPM-P33

## 12. Setup (RPS, built)

1. RPS-01 → Run validation → readiness cards → RPS-02 → RPS-D01 Agoda → Re-authorize RPS-P01 step 3 → Next … Finish
2. RPS-03 Save → RPS-P11 Send for GM approval → Pending GM approval banner → RPS-16 Settings Audit → RPS-D05 → DA-03

