def normalize_tag(text: str) -> str:
    """Убирает пробелы по краям, приводит тег к нижнему регистру."""
    cleaned = text.strip().lower()
    if cleaned == "":
        raise ValueError("Тег не может быть пустым")
    return cleaned
