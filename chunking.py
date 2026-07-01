def chunk_text(text, size=10, overlap=5):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start+size])
        start += size - overlap
    return chunks
print(chunk_text("rrrrrrrrrrrrrrrrraaaaaaaabbbbbbbbbb"))


