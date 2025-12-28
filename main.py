"""
🤖 Otonom Teknik Blog Yazarı v2.0
Gelişmiş CLI Versiyonu
"""
import sys
from cli.ui import (
    show_banner, show_success, show_error, show_info,
    show_blog_stats, show_blog_list, show_markdown_preview,
    create_progress, console
)
from cli.menu import (
    main_menu, get_topic, get_length, get_tone, get_language,
    get_formats, confirm, settings_menu, blog_history_menu, batch_menu
)
from core.config import config, BlogSettings
from core.crew import BlogWriterCrew
from utils.storage import storage
from utils.analytics import analyze_content
from export.formats import export_all


def create_blog():
    """Create a new blog"""
    console.clear()
    show_banner()
    
    # Get topic
    topic = get_topic()
    if not topic:
        return
    
    # Get settings
    show_info("Blog ayarlarını yapılandırın:")
    length = get_length()
    tone = get_tone()
    language = get_language()
    formats = get_formats()
    
    if not formats:
        formats = ["md"]
    
    # Create settings
    settings = BlogSettings(
        length=length,
        tone=tone,
        language=language,
        formats=formats
    )
    
    # Confirm
    console.print("\n[bold cyan]📋 Özet:[/bold cyan]")
    console.print(f"  Konu: {topic}")
    console.print(f"  Uzunluk: {length}")
    console.print(f"  Ton: {tone}")
    console.print(f"  Dil: {language}")
    console.print(f"  Formatlar: {', '.join(formats)}")
    
    if not confirm("\n✅ Devam edilsin mi?"):
        show_info("İptal edildi.")
        return
    
    # Generate blog
    try:
        base_path = storage.get_output_path(topic)
        output_file = f"{base_path}.md"
        
        console.print("\n[bold cyan]🔄 Blog oluşturuluyor...[/bold cyan]\n")
        
        crew = BlogWriterCrew(settings)
        crew.run(topic, output_file)
        
        # Read content
        with open(output_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Analyze
        stats, suggestions = analyze_content(content)
        
        # Export to other formats
        console.print("\n[bold cyan]📤 Formatlar dışa aktarılıyor...[/bold cyan]")
        file_paths = export_all(content, base_path, topic, settings.formats)
        
        # Save metadata
        blog_entry = storage.save_blog(topic, settings, file_paths, stats)
        
        # Show results
        console.print("\n")
        show_success("Blog başarıyla oluşturuldu!")
        
        # Show stats
        show_blog_stats(stats)
        
        # Show suggestions
        if suggestions:
            console.print("\n[bold yellow]💡 SEO Önerileri:[/bold yellow]")
            for suggestion in suggestions:
                console.print(f"  {suggestion}")
        
        # Show files
        console.print("\n[bold green]📁 Kaydedilen Dosyalar:[/bold green]")
        for fmt, path in file_paths.items():
            console.print(f"  ✓ {path}")
        
        # Preview
        if confirm("\n👁️  Önizleme görmek ister misiniz?"):
            show_markdown_preview(content)
        
    except Exception as e:
        show_error(f"Hata: {str(e)}")


def view_history():
    """View blog history"""
    console.clear()
    show_banner()
    
    while True:
        choice = blog_history_menu()
        
        if choice == "🔙 Geri":
            break
        elif choice == "📋 Tüm Blogları Listele":
            blogs = storage.get_all_blogs()
            if not blogs:
                show_info("Henüz blog oluşturulmamış.")
            else:
                show_blog_list(blogs)
            input("\nDevam etmek için Enter'a basın...")
        
        elif choice == "🔍 Blog Ara":
            query = get_topic()
            if query:
                results = storage.search_blogs(query)
                if not results:
                    show_info("Sonuç bulunamadı.")
                else:
                    show_blog_list(results)
            input("\nDevam etmek için Enter'a basın...")
        
        elif choice == "👁️  Blog Görüntüle":
            blogs = storage.get_all_blogs()
            if not blogs:
                show_info("Henüz blog oluşturulmamış.")
            else:
                show_blog_list(blogs)
                try:
                    blog_id = int(input("\nBlog ID: "))
                    blog = storage.get_blog_by_id(blog_id)
                    if blog:
                        # Read content
                        md_file = blog.get("files", {}).get("md")
                        if md_file:
                            with open(md_file, 'r', encoding='utf-8') as f:
                                content = f.read()
                            show_markdown_preview(content, max_lines=50)
                    else:
                        show_error("Blog bulunamadı.")
                except:
                    show_error("Geçersiz ID.")
            input("\nDevam etmek için Enter'a basın...")


def show_statistics():
    """Show statistics"""
    console.clear()
    show_banner()
    
    stats = storage.get_stats()
    
    console.print("\n[bold cyan]📊 Genel İstatistikler[/bold cyan]\n")
    console.print(f"  Toplam Blog: {stats['total_blogs']}")
    console.print(f"  Toplam Kelime: {stats['total_words']:,}")
    console.print(f"  Ortalama Kelime: {stats['avg_words']}")
    console.print(f"  Diller: {', '.join(stats.get('languages', []))}")
    console.print(f"  Formatlar: {', '.join(stats.get('formats', []))}")
    
    input("\n\nDevam etmek için Enter'a basın...")


def manage_settings():
    """Manage settings"""
    console.clear()
    show_banner()
    
    while True:
        choice = settings_menu()
        
        if choice == "🔙 Geri":
            break
        elif choice == "📏 Varsayılan Uzunluk":
            config.default_settings.length = get_length()
            show_success("Varsayılan uzunluk güncellendi.")
        elif choice == "🎭 Varsayılan Ton":
            config.default_settings.tone = get_tone()
            show_success("Varsayılan ton güncellendi.")
        elif choice == "🌐 Varsayılan Dil":
            config.default_settings.language = get_language()
            show_success("Varsayılan dil güncellendi.")
        elif choice == "📄 Varsayılan Formatlar":
            config.default_settings.formats = get_formats()
            show_success("Varsayılan formatlar güncellendi.")
        elif choice == "💾 Ayarları Kaydet":
            config.save_config()
            show_success("Ayarlar kaydedildi!")
        
        input("\nDevam etmek için Enter'a basın...")


def show_help():
    """Show help"""
    console.clear()
    show_banner()
    
    help_text = """
[bold cyan]📖 Yardım[/bold cyan]

[bold]Yeni Blog Oluştur:[/bold]
  1. Konu girin
  2. Ayarları yapılandırın (uzunluk, ton, dil, format)
  3. Onaylayın ve bekleyin
  4. Blog otomatik olarak oluşturulur ve kaydedilir

[bold]Blog Geçmişi:[/bold]
  - Tüm bloglarınızı listeleyin
  - Arama yapın
  - Blogları görüntüleyin
  - Blogları silin

[bold]Ayarlar:[/bold]
  - Varsayılan değerleri ayarlayın
  - Her blog için tekrar sormaz

[bold]Toplu İşlem:[/bold]
  - CSV dosyasından çoklu blog oluşturun
  - Manuel liste ile toplu işlem

[bold]Formatlar:[/bold]
  - Markdown (.md)
  - HTML (.html)
  - PDF (.pdf)
  - Word (.docx)
"""
    
    console.print(help_text)
    input("\n\nDevam etmek için Enter'a basın...")


def main():
    """Main application loop"""
    console.clear()
    show_banner()
    
    # Check API key
    if not config.deepseek_api_key:
        show_error("DEEPSEEK_API_KEY bulunamadı!")
        show_info(".env dosyasını kontrol edin.")
        sys.exit(1)
    
    show_success("DeepSeek LLM başarıyla yapılandırıldı!")
    
    while True:
        choice = main_menu()
        
        if choice == "❌ Çıkış":
            show_info("Görüşmek üzere! 👋")
            break
        elif choice == "🆕 Yeni Blog Oluştur":
            create_blog()
        elif choice == "📚 Blog Geçmişi":
            view_history()
        elif choice == "⚙️  Ayarlar":
            manage_settings()
        elif choice == "📊 İstatistikler":
            show_statistics()
        elif choice == "🔄 Toplu İşlem":
            show_info("Toplu işlem yakında eklenecek...")
            input("\nDevam etmek için Enter'a basın...")
        elif choice == "❓ Yardım":
            show_help()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Program kullanıcı tarafından durduruldu.[/yellow]")
        sys.exit(0)
    except Exception as e:
        show_error(f"Beklenmeyen hata: {str(e)}")
        sys.exit(1)
