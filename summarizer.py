def summarize_text(text):
    # temporary simple summarizer
    return text[:100] + '...' if len(text) > 100 else text