import string

# importing string lets us use string.punctuation

# Read the entire text file
file = open("sample-file.txt", "r")
text = file.read()      # reads everything into one big string
file.close()            # file no longer in use

# Split the text into tokens (words) using whitespace
raw_words = text.split()

clean_words = []
for word in raw_words:
    word = word.lower()                     # convert to lowercase
    word = word.strip(string.punctuation)   # remove punctuation only at start/end

    # Count how many alphabetic characters are inside the token
    # (this allows words like "data-driven" because it still contains letters)
    alpha_count = 0
    for ch in word:
        if ch.isalpha():
            alpha_count += 1

    # Keep token if it contains at least 2 alphabetic characters
    if alpha_count >= 2:
        clean_words.append(word)

# Count how often each word appears
word_counts = {}
for word in clean_words:
    word_counts[word] = word_counts.get(word, 0) + 1

# Sort by frequency (highest first)
count_list = list(word_counts.items())
count_list.sort(key=lambda x: x[1], reverse=True)

# Print top 10 most frequent words
for word, count in count_list[:10]:
    print(word, "->", count)
