import re


def clean_text(text):
    text = text.lower()
    text = text.replace("c++", "cpp")
    text = text.replace("c#", "csharp")
    text = text.replace(".net", "dotnet")
    text = text.replace("ms excel", "excel")
    text = text.replace("microsoft excel", "excel")
    text = re.sub(r"[^a-z0-9\\s]", " ", text)
    text = re.sub(r"\\s+", " ", text)
    text = text.strip()
    return text
