# v2 evaluator regression fixtures

Run from repository root:

```sh
python3 -m unittest discover -s evals/fixtures -p 'test_*.py' -v
```

The synthetic fixture strings and operator-judged gate values live in the self-contained test module. They are not real training topics, are not judged by the scorer itself, and are never supplied to the writer. Tests cover empty text, the exact eight-word keyword-only exploit, wrong port with high other dimensions, clarity cap, delayed question-answer, legitimate “inniki,” explicit prohibited agenda/reference, TTS flags, stage tags, recap/comment sequencing, individual gates, invalid/missing judge schema, word-count invariance, default held-out isolation, CLI error handling and aggregate selection blocking. The semantic gate values in tests are intentionally assigned; passing tests do not establish that software can automatically detect a false engineering claim or predict retention.
