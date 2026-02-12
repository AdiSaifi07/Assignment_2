import string

# Read the file
file = open("sample-file.txt", "r")
text = file.read()
file.close()

# Split into words
words = text.split()

# Clean the words
clean_words = []
for w in words:
    w = w.lower()
    w = w.strip(string.punctuation)

    # Count alphabetic characters in the token
    alpha_count = 0
    for ch in w:
        if ch.isalpha():
            alpha_count += 1

    # Keep only tokens with at least 2 alphabetic characters
    if alpha_count >= 2:
        clean_words.append(w)

# Make bigrams (pairs of consecutive cleaned words)
bigrams = []
for i in range(len(clean_words) - 1):
    bigrams.append(clean_words[i] + " " + clean_words[i + 1])

# Count bigrams
counts = {}
for bg in bigrams:
    counts[bg] = counts.get(bg, 0) + 1

# Sort by frequency (highest first)
sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

# Print top 5
for bg, count in sorted_counts[:5]:
    print(bg, "->", count)
