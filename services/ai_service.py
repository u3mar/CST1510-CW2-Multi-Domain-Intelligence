import os
from openai import OpenAI


class AIService:
    """
    Simple wrapper for OpenAI client.
    """

    def __init__(self):
        # Get API key from environment variable
        api_key = os.getenv("OPENAI_API_KEY")

        # If no key, we will not create client
        if not api_key:
            self.client = None
        else:
            # Create OpenAI client
            self.client = OpenAI(api_key=api_key)

    def ask_cyber_assistant(self, user_message, context_text):
        """
        Ask AI about cybersecurity incidents.
        user_message: question from user
        context_text: small text with table sample
        """

        if self.client is None:
            return "AI is not configured. Please set OPENAI_API_KEY."

        # Short system message. B1 English level.
        system_message = (
            "You are a helpful cybersecurity assistant. "
            "Use short sentences. Use B1 English level."
        )

        # Combine context and question
        full_user_message = (
            "Here is some incident data:\n"
            + context_text
            + "\n\nUser question:\n"
            + user_message
        )

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": full_user_message},
                ],
                temperature=0.3,
            )
            answer = response.choices[0].message.content
            return answer
        except Exception as e:
            # Simple error message if API call fails
            return f"Error talking to AI: {e}"
