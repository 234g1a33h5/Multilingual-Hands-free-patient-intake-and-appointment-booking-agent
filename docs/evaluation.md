# Evaluation plan

Offline tests: emergency routing, missing fields, explicit confirmation, double booking and Telugu keyword recognition. Run pytest -q. No scores are claimed before execution.

Live evaluation (requires credentials): use fictional conversations in English, Hindi and Telugu; compare extracted fields against manually annotated expected fields. Track exact field match, missing-field recall, false booking rate, urgent routing recall and median turn latency. Include ambiguous symptoms, prompt injection, corrections and accidental confirmation. Review failures manually; the small keyword list is not a clinical triage system.

Voice evaluation: measure transcription errors and end-to-end latency in each supported language. Verify that spoken confirmations are never fabricated by the voice model. No real patients or clinical records.
