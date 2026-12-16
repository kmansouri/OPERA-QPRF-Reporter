# Section 7 record checks

`question_rules.csv` defines the questions included in the offline report. Edit the question wording or the integer priority there. A lower priority number puts a question earlier in the report. Each template can use the fields allowed for its trigger in `questions.py`. Source identifiers fall back to the OPERA neighbor rank when the row has no usable CAS registry number.

From the Core checkout, run the following after editing the table.

```powershell
python tools/core_review/questions.py
python tools/core_review/questions.py --check
```

The builder embeds the questions in the section 7 Java Snippet. Workflow users can run the resulting KNIME package offline. To add a finding, implement it in the snippet calculation, give it a named trigger in `questions.py`, and add a row with its required fields and wording. Check cases with and without the finding, as well as cases where the finding overlaps an existing trigger.

The largest-error and ordering rules use retained neighbors with observed and stored numeric values. A reversed pair must switch order in the two series. A tie in either series cannot trigger a reversal. When the largest contributor belongs to the reversed pair, a single question asks for the original measurement and a comparison of the two records. A unique target-identity match with observations on both sides raises a separate question about shared study provenance.
