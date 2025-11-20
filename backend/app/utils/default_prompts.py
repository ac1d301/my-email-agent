"""Default prompt templates for email agent."""

CATEGORIZATION_PROMPT = """Categorize emails into: Important, Newsletter, Spam, To-Do.
To-Do emails must include a direct request requiring user action.
Respond in JSON: { "category": "<value>" }"""

ACTION_ITEM_PROMPT = """Extract all tasks from this email.
Respond in JSON:
{
  "task": "...",
  "deadline": "..."
}"""

AUTO_REPLY_PROMPT = """If the email is a meeting request, draft a polite reply asking for an agenda.
Keep reply concise and respectful.
Return:
{
  "subject": "...",
  "body": "..."
}"""
