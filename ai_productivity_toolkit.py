"""Reusable prompt builders for Module 02. No API key required."""
def summarize_prompt(text, bullets=3):
    return f"Summarize the text in {bullets} bullets. Do not add facts.\\nText: {text}"

def email_prompt(purpose, tone="professional"):
    return f"Draft a {tone} email for this purpose: {purpose}. Include a subject and concise body."

def resume_prompt(experience, target_role):
    return (f"Act as a resume coach. Improve these experience notes for a {target_role} role. "
            f"Use action verbs and measurable results only when supplied. Notes: {experience}")

def coding_prompt(language, goal, code_text=""):
    return (f"Act as a {language} coding assistant. Goal: {goal}. "
            f"Explain your approach, provide readable code, and include a test. Existing code: {code_text}")

def research_prompt(topic):
    return (f"Create a beginner-friendly research brief on {topic}. Separate verified facts, "
            "uncertainties, and sources to check. Do not invent citations.")
