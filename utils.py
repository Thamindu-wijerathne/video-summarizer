def chunk_text(text: str, chunk_size: int = 2000, overlap: int = 200) -> list:
    # Split the text into chunks of appromixamtely 'chunk_size' characters
    # with an optional overlap to help maintain context continity
    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = min(start + chunk_size, text_length)
        chunk = text[start:end]
        chunks.append(chunk)

        # move the start pointer, allowing for overlap if any
        start += chunk_size - overlap

        if start < 0:
            start = 0

    return chunks


def chunk_summarize(text: str, summarize_func, max_chunk_size: int = 2000) -> str:
    # summarizes large text by splitting it into chunks, summarizing each chunk
    # and then combining those summaries into final summary

    # split large text into sammeler text chunks
    text_chunks = chunk_text(text, chunk_size=max_chunk_size, overlap=200)

    # summarize eah chunk individualy
    partial_summaries = [summarize_func(chunk) for chunk in text_chunks]

    # combine partial summaries
    combined_summary_input = " ".join(partial_summaries)

    # run a final summarization step on combine summaries
    final_summary = summarize_func(combined_summary_input)

    return final_summary
