"""
Content Analytics and SEO
"""
import textstat


def analyze_content(content):
    """Analyze blog content for SEO and readability"""
    
    # Basic stats
    words = content.split()
    word_count = len(words)
    char_count = len(content)
    sentences = textstat.sentence_count(content)
    paragraphs = content.count('\n\n') + 1
    
    # Readability (Flesch Reading Ease)
    try:
        readability = textstat.flesch_reading_ease(content)
    except:
        readability = 50  # Default
    
    # Reading time (average 200 words per minute)
    reading_time = max(1, word_count // 200)
    
    # SEO suggestions
    suggestions = []
    
    if word_count < 500:
        suggestions.append("⚠️  İçerik çok kısa (min 500 kelime önerilir)")
    elif word_count < 800:
        suggestions.append("ℹ️  İçerik kısa (800+ kelime daha iyi)")
    
    if readability < 30:
        suggestions.append("⚠️  Okunması zor (cümleleri kısaltın)")
    elif readability < 50:
        suggestions.append("ℹ️  Orta zorlukta (basitleştirilebilir)")
    
    if sentences > 0:
        avg_sentence_length = word_count / sentences
        if avg_sentence_length > 25:
            suggestions.append("⚠️  Cümleler çok uzun (ortalama 25 kelimeden az olmalı)")
    
    # Check for headings
    h1_count = content.count('\n# ')
    h2_count = content.count('\n## ')
    
    if h1_count == 0:
        suggestions.append("⚠️  H1 başlığı eksik")
    elif h1_count > 1:
        suggestions.append("⚠️  Birden fazla H1 başlığı (SEO için 1 tane olmalı)")
    
    if h2_count < 3:
        suggestions.append("ℹ️  Daha fazla H2 başlığı ekleyin (yapı için)")
    
    # Check for code blocks
    code_blocks = content.count('```')
    
    stats = {
        "word_count": word_count,
        "char_count": char_count,
        "sentences": sentences,
        "paragraphs": paragraphs,
        "readability": round(readability, 1),
        "reading_time": reading_time,
        "avg_sentence_length": round(word_count / sentences, 1) if sentences > 0 else 0,
        "h1_count": h1_count,
        "h2_count": h2_count,
        "code_blocks": code_blocks // 2  # Opening and closing
    }
    
    return stats, suggestions
