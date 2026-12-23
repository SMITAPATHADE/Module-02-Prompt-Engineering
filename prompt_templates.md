# Reusable Prompt Templates

## 1. Summarization
Role: You are a careful summarization assistant.  
Task: Summarize the text below in [NUMBER] bullet points.  
Constraints: Preserve important facts; do not add information; use simple language.  
Text: [PASTE TEXT]

## 2. Professional email
Role: You are a professional communication assistant.  
Context: I need to write to [RECIPIENT].  
Task: Draft an email about [PURPOSE].  
Constraints: [TONE], concise, polite; do not invent dates or promises.  
Output: Subject line + email body.

## 3. Resume improvement
Role: You are a resume coach.  
Context: Target role: [ROLE].  
Task: Rewrite my experience notes as clear resume bullets.  
Constraints: Use action verbs; do not invent achievements, numbers, or skills.  
Notes: [PASTE REAL EXPERIENCE]

## 4. Coding and debugging
Role: You are a [LANGUAGE] programming tutor.  
Task: Find the bug and explain the fix.  
Constraints: Beginner-friendly explanation; preserve intended behaviour; include corrected code and a test.  
Code/error: [PASTE CODE AND ERROR]

## 5. Research assistance
Role: You are a research assistant.  
Task: Prepare a brief on [TOPIC].  
Constraints: Separate established facts from uncertainty; do not invent sources; suggest reliable sources to verify.  
Output: Overview, key points, limitations, sources to check.

## 6. Few-shot classification
Classify each review as Positive or Negative.  
Examples:  
"Very useful and easy to use." -> Positive  
"The app crashes every time." -> Negative  
Now classify: "[PASTE REVIEW]"  
Return the label and one short reason.

## 7. Structured JSON
Extract details from: [PASTE TEXT]  
Return valid JSON only using this schema:  
{"task":"string","priority":"Low|Medium|High","deadline":"string"}  
Do not include Markdown fences or extra commentary.
