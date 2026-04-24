def build_prompt(idea, context):
    return f"""
Idea: {idea}
Context: {context}

Generate a detailed product idea.
"""