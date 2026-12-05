def prompt_validate(prompt):
    if not isinstance(prompt, str):
        raise ValueError("Prompt must be a string.")
    if len(prompt) == 0:
        raise ValueError("Prompt cannot be empty.")
    if len(prompt) > 1000:
        raise ValueError("Prompt is too long. Maximum length is 1000 characters.")
    return "good to go"
