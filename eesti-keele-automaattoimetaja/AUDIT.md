# Audit — Eesti keele automaattoimetaja V2

Scope: all 13 archive entries inspected structurally; automated character scan of all text files; targeted linguistic review of SKILL.md, usage guidance, rule headings and quotation-related passages. This is not a sentence-by-sentence review of the entire 672 KB corpus.

## Findings
- 1170 typographic double quotation marks in source; none remain in revised archive. Apostrophes retained.
- 387 private-use PDF link icons removed. Underlying missing hyperlink destinations cannot be recovered from these icons.
- Historical quotation-shape passage replaced with a labelled summary, because mechanical substitution would make the distinct examples identical. Original archive remains authoritative for that passage.
- Usage guide referred to an Ekilex plugin query not described by SKILL.md; aligned with optional Sõnaveeb lookup.
- Output instructions could add notes to machine-readable responses; explicit output format now takes precedence.
- Rule 31 heading corrected (omadussõnad → omadussõnade).
- Other instruction-language edits listed in CHANGELOG.md; some are stylistic.
- PDF extraction appears to have lost italics and table structure; do not assume every example is faithfully rendered. No external EKI comparison performed.
- Source license and redistribution permission not established.

## Verified locally
YAML and JSON parse; all nine index paths resolve; rule headings 1–63 appear once and in order; no targeted curly double quotes remain; ZIP integrity checked.

## Not verified
Full linguistic self-audit, API upload, model regression performance and current EKI normative accuracy. Test cases supplied are proposed expectations, not observed model results.
