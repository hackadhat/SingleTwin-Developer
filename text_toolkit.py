def clean_text(text):
    lines = text.splitlines()
    cleaned = []

    for line in lines:
        line = " ".join(line.split())

        if line and line not in cleaned:
            cleaned.append(line)

    return "\n".join(cleaned)


if __name__ == "__main__":
    print("SingleTwin Text Toolkit")
    print("Enter text (type END on a new line to finish):")

    entries = []

    while True:
        line = input()
        if line == "END":
            break
        entries.append(line)

    result = clean_text("\n".join(entries))

    print("\n--- Cleaned Text ---")
    print(result)
