"""Prompt template helper.

Builds clean, reusable prompts for AI models from templates.

Run: python prompt_helper.py
"""

TEMPLATES = {
    "summarise": "Summarise the following text in {sentences} sentences, in simple language:\n\n{text}",
    "explain": "Explain {topic} to a beginner. Use a real-world example and keep it under 200 words.",
    "rewrite": "Rewrite the following text in a {tone} tone. Keep the meaning the same:\n\n{text}",
    "brainstorm": "Brainstorm {count} creative ideas for {topic}. List them with a one-line description each.",
    "code": "Write Python code to {task}. Include comments and a short example of how to run it.",
}


def build_prompt(template_name, **values):
    template = TEMPLATES.get(template_name)
    if template is None:
        available = ", ".join(sorted(TEMPLATES))
        raise ValueError(f"Unknown template '{template_name}'. Available: {available}")
    return template.format(**values)


def fill_template(template, **values):
    return template.format(**values)


def main():
    print("Prompt Template Helper — by Shabd Vyas, AI Engineer")
    print("Available templates:", ", ".join(sorted(TEMPLATES)))
    name = input("Template name: ").strip().lower()
    if name not in TEMPLATES:
        print("Unknown template. Please choose one of the available templates.")
        return
    template = TEMPLATES[name]
    fields = []
    for part in template.split("{"):
        if "}" in part:
            fields.append(part.split("}")[0])
    values = {}
    for field in dict.fromkeys(fields):
        values[field] = input(f"{field}: ")
    print("\nYour prompt:\n")
    print(build_prompt(name, **values))


if __name__ == "__main__":
    main()
