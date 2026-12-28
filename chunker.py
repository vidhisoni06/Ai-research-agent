def split_text(text, size=120, overlap=25):
    """Cut text into pieces of `size` words that overlap a little."""
    words = text.split()
    chunks = []
    for start in range(0, len(words), size - overlap):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return chunks