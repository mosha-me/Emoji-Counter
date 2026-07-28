# 😂 Emoji Counter

text = input("Enter your message: ")

emoji_count = 0
for char in text:
    if 0x1F600 <= ord(char) <= 0x1F64F:
        emoji_count += 1

print(f"\n😊 Emoji found: {emoji_count}")
