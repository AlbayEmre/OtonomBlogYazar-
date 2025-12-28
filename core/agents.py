"""
CrewAI Agents
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from .config import config


def get_llm():
    """Get configured LLM"""
    return ChatOpenAI(
        model=config.deepseek_model,
        api_key=config.deepseek_api_key,
        base_url=config.deepseek_base_url,
        temperature=config.temperature,
        max_tokens=config.max_tokens
    )


def create_researcher(settings):
    """Create researcher agent based on settings"""
    language_prompt = "Türkçe" if settings.language == "tr" else "English"
    
    return Agent(
        role="Kıdemli Araştırmacı" if settings.language == "tr" else "Senior Researcher",
        goal=f"Verilen konu hakkında derinlemesine araştırma yaparak en güncel ve doğru bilgileri toplamak ({language_prompt})",
        backstory=f"""
        Sen 10 yıllık deneyime sahip bir teknoloji araştırmacısısın. 
        Karmaşık konuları anlamak ve güvenilir kaynakları bulmak konusunda uzmansın.
        Her zaman güncel ve doğru bilgileri tercih edersin.
        Araştırmalarını detaylı notlar halinde düzenlersin.
        Dil: {language_prompt}
        """,
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )


def create_writer(settings):
    """Create writer agent based on settings"""
    language_prompt = "Türkçe" if settings.language == "tr" else "English"
    
    # Length prompts
    length_prompts = {
        "short": "500-800 kelime",
        "medium": "800-1500 kelime",
        "long": "1500+ kelime"
    }
    
    # Tone prompts
    tone_prompts = {
        "formal": "Formal ve akademik bir dil kullan",
        "casual": "Rahat ve samimi bir dil kullan",
        "technical": "Teknik ama anlaşılır bir dil kullan"
    }
    
    length_req = length_prompts.get(settings.length, "800-1500 kelime")
    tone_req = tone_prompts.get(settings.tone, "Teknik ama anlaşılır bir dil kullan")
    
    return Agent(
        role="Teknik İçerik Stratejisti" if settings.language == "tr" else "Technical Content Strategist",
        goal=f"Araştırma notlarını kullanarak ilgi çekici, SEO uyumlu ve teknik açıdan doğru blog yazıları oluşturmak ({language_prompt})",
        backstory=f"""
        Sen deneyimli bir teknik yazarsın ve karmaşık konuları basit ve anlaşılır 
        bir şekilde anlatma yeteneğine sahipsin.
        Markdown formatında profesyonel blog yazıları yazarsın.
        SEO optimizasyonu, başlık yapısı ve okuyucu deneyimi konusunda uzmansın.
        
        Özellikler:
        - Dil: {language_prompt}
        - Uzunluk: {length_req}
        - Ton: {tone_req}
        """,
        verbose=True,
        allow_delegation=False,
        llm=get_llm()
    )
