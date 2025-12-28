"""
Interactive Menu System
"""
import questionary
from questionary import Style

# Custom style
custom_style = Style([
    ('qmark', 'fg:#673ab7 bold'),
    ('question', 'bold'),
    ('answer', 'fg:#f44336 bold'),
    ('pointer', 'fg:#673ab7 bold'),
    ('highlighted', 'fg:#673ab7 bold'),
    ('selected', 'fg:#cc5454'),
    ('separator', 'fg:#cc5454'),
    ('instruction', ''),
    ('text', ''),
])


def main_menu():
    """Main menu"""
    return questionary.select(
        "Ne yapmak istersiniz?",
        choices=[
            "🆕 Yeni Blog Oluştur",
            "📚 Blog Geçmişi",
            "⚙️  Ayarlar",
            "📊 İstatistikler",
            "🔄 Toplu İşlem",
            "❓ Yardım",
            "❌ Çıkış"
        ],
        style=custom_style
    ).ask()


def get_topic():
    """Get blog topic"""
    return questionary.text(
        "📝 Blog konusu:",
        validate=lambda text: len(text) >= 3 or "En az 3 karakter olmalı"
    ).ask()


def get_length():
    """Get blog length"""
    return questionary.select(
        "📏 Yazı uzunluğu:",
        choices=[
            {"name": "Kısa (500-800 kelime)", "value": "short"},
            {"name": "Orta (800-1500 kelime)", "value": "medium"},
            {"name": "Uzun (1500+ kelime)", "value": "long"}
        ],
        style=custom_style
    ).ask()


def get_tone():
    """Get writing tone"""
    return questionary.select(
        "🎭 Yazı tonu:",
        choices=[
            {"name": "Formal (Akademik)", "value": "formal"},
            {"name": "Casual (Samimi)", "value": "casual"},
            {"name": "Teknik (Profesyonel)", "value": "technical"}
        ],
        style=custom_style
    ).ask()


def get_language():
    """Get language"""
    return questionary.select(
        "🌐 Dil:",
        choices=[
            {"name": "Türkçe", "value": "tr"},
            {"name": "English", "value": "en"}
        ],
        style=custom_style
    ).ask()


def get_formats():
    """Get export formats"""
    return questionary.checkbox(
        "📄 Çıktı formatları:",
        choices=[
            {"name": "Markdown (.md)", "value": "md", "checked": True},
            {"name": "HTML (.html)", "value": "html"},
            {"name": "PDF (.pdf)", "value": "pdf"},
            {"name": "Word (.docx)", "value": "docx"}
        ],
        style=custom_style
    ).ask()


def confirm(message):
    """Confirmation dialog"""
    return questionary.confirm(
        message,
        default=True,
        style=custom_style
    ).ask()


def settings_menu():
    """Settings menu"""
    return questionary.select(
        "⚙️  Ayarlar:",
        choices=[
            "📏 Varsayılan Uzunluk",
            "🎭 Varsayılan Ton",
            "🌐 Varsayılan Dil",
            "📄 Varsayılan Formatlar",
            "💾 Ayarları Kaydet",
            "🔙 Geri"
        ],
        style=custom_style
    ).ask()


def blog_history_menu():
    """Blog history menu"""
    return questionary.select(
        "📚 Blog Geçmişi:",
        choices=[
            "📋 Tüm Blogları Listele",
            "🔍 Blog Ara",
            "👁️  Blog Görüntüle",
            "🗑️  Blog Sil",
            "🔙 Geri"
        ],
        style=custom_style
    ).ask()


def batch_menu():
    """Batch processing menu"""
    return questionary.select(
        "🔄 Toplu İşlem:",
        choices=[
            "📁 CSV Dosyasından Oku",
            "✍️  Manuel Konu Listesi",
            "🔙 Geri"
        ],
        style=custom_style
    ).ask()
