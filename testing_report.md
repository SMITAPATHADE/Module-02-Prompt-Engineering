# Prompt Testing Report – Module 02

## Test approach
Each prompt is reviewed on a 1–5 scale (1 = needs major improvement, 5 = excellent).

| Test | Expected result | Review criteria |
|---|---|---|
| Zero-shot review classification | One correct sentiment label and reason | Relevance, clarity |
| Few-shot review classification | Follows example labels | Consistency |
| JSON extraction | Valid JSON with required keys | Schema validity |
| Summarization | Requested number of concise bullets | Completeness, no added facts |
| Email generation | Subject and polite concise body | Tone, format |
| Coding/debugging | Corrected code and passing test | Correctness, explanation |
| Research brief | Facts and uncertainties separated | Accuracy, source transparency |

## Illustrative self-review
| Criterion | Score / 5 |
|---|---:|
| Clarity | 5 |
| Relevance | 5 |
| Constraints | 4 |
| Output format | 5 |
| Accuracy after checking | 4 |
| **Average** | **4.6 / 5** |

**Note:** These are sample/illustrative scores, not independently measured model benchmarks. Run your own prompts and update the scores and observations before final submission.

## Improvement notes
- Specify the desired output format.
- Add examples when consistent output is important.
- Add constraints such as word limits and "do not invent facts".
- Test edge cases and validate structured outputs with code.
- Always review AI-generated answers before relying on them.
