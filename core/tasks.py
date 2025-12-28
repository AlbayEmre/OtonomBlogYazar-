"""
CrewAI Tasks
"""
from crewai import Task


def create_research_task(topic, agent, settings):
    """Create research task"""
    language = "tr" if settings.language == "tr" else "en"
    
    descriptions = {
        "tr": f"""
        '{topic}' konusunu derinlemesine araştır.
        
        Yapılacaklar:
        1. Konuyla ilgili en güncel bilgileri bul
        2. Teknik detayları, örnekleri ve kullanım alanlarını araştır
        3. En az 3-5 güvenilir kaynak bul
        4. Bulguları detaylı notlar halinde düzenle
        
        Araştırma notlarında şunlar olmalı:
        - Konunun tanımı ve önemi
        - Teknik detaylar ve özellikler
        - Kullanım alanları ve örnekler
        - Avantajlar ve dezavantajlar
        - Güncel trendler ve gelecek öngörüleri
        """,
        "en": f"""
        Research '{topic}' in depth.
        
        Tasks:
        1. Find the most current information
        2. Research technical details, examples, and use cases
        3. Find at least 3-5 reliable sources
        4. Organize findings in detailed notes
        
        Research notes should include:
        - Definition and importance
        - Technical details and features
        - Use cases and examples
        - Advantages and disadvantages
        - Current trends and future predictions
        """
    }
    
    return Task(
        description=descriptions[language],
        agent=agent,
        expected_output="Detaylı araştırma notları (markdown formatında)"
    )


def create_writing_task(topic, agent, settings, output_file):
    """Create writing task"""
    language = "tr" if settings.language == "tr" else "en"
    
    # Length requirements
    length_reqs = {
        "short": "500-800",
        "medium": "800-1500",
        "long": "1500+"
    }
    
    min_words = length_reqs.get(settings.length, "800-1500")
    
    descriptions = {
        "tr": f"""
        Araştırmacının notlarını kullanarak '{topic}' hakkında profesyonel bir blog yazısı yaz.
        
        Blog yazısı gereksinimleri:
        1. Markdown formatında olmalı
        2. Çekici bir başlık (H1)
        3. Giriş bölümü (konunun önemi ve yazının kapsamı)
        4. Ana içerik (H2 ve H3 başlıklarla bölümlendirilmiş)
        5. Kod örnekleri (varsa, uygun syntax highlighting ile)
        6. Sonuç ve öneriler bölümü
        7. Kaynaklar (araştırmada kullanılan linkler)
        
        Yazım kuralları:
        - Ton: {settings.tone}
        - Minimum {min_words} kelime olmalı
        - Türkçe dilbilgisi kurallarına uy
        - SEO uyumlu başlıklar kullan
        """,
        "en": f"""
        Using the researcher's notes, write a professional blog post about '{topic}'.
        
        Blog post requirements:
        1. Markdown format
        2. Catchy title (H1)
        3. Introduction (importance and scope)
        4. Main content (structured with H2 and H3)
        5. Code examples (if applicable, with syntax highlighting)
        6. Conclusion and recommendations
        7. Sources (links used in research)
        
        Writing rules:
        - Tone: {settings.tone}
        - Minimum {min_words} words
        - Follow English grammar rules
        - Use SEO-friendly headings
        """
    }
    
    return Task(
        description=descriptions[language],
        agent=agent,
        expected_output="Profesyonel blog yazısı (markdown formatında)",
        output_file=output_file
    )
