import PR5

print("Введите текст (пустая строка — конец ввода):")

lines = []
while True:
    line = input()
    if line == "":  
        break
    lines.append(line)

text = "\n".join(lines)

word = input("Введите слово для поиска: ")

text_lower = text.lower()
word_lower = word.lower()

pattern = r'\b' + re.escape(word_lower) + r'\b'
matches = re.findall(pattern, text_lower)

print(f"Слово '{word}' встречается {len(matches)} раз(а).")

