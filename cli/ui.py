"""
Rich UI Components
"""
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich.table import Table
from rich.markdown import Markdown
from rich import box

console = Console()


def show_banner():
    """Display application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║          🤖 OTONOM TEKNİK BLOG YAZARI 🤖                    ║
    ║                                                              ║
    ║                    v2.0 - Gelişmiş Versiyon                  ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, border_style="cyan", box=box.DOUBLE))


def show_success(message):
    """Show success message"""
    console.print(f"[bold green]✅ {message}[/bold green]")


def show_error(message):
    """Show error message"""
    console.print(f"[bold red]❌ {message}[/bold red]")


def show_info(message):
    """Show info message"""
    console.print(f"[cyan]ℹ️  {message}[/cyan]")


def show_warning(message):
    """Show warning message"""
    console.print(f"[yellow]⚠️  {message}[/yellow]")


def create_progress():
    """Create progress bar"""
    return Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console
    )


def show_blog_stats(stats):
    """Display blog statistics"""
    table = Table(title="📊 Blog İstatistikleri", box=box.ROUNDED)
    
    table.add_column("Metrik", style="cyan")
    table.add_column("Değer", style="green")
    
    table.add_row("Kelime Sayısı", str(stats.get('word_count', 0)))
    table.add_row("Karakter Sayısı", str(stats.get('char_count', 0)))
    table.add_row("Okunabilirlik", f"{stats.get('readability', 0):.1f}/100")
    table.add_row("Okuma Süresi", f"~{stats.get('reading_time', 0)} dakika")
    table.add_row("Cümle Sayısı", str(stats.get('sentences', 0)))
    table.add_row("Paragraf Sayısı", str(stats.get('paragraphs', 0)))
    
    console.print(table)


def show_blog_list(blogs):
    """Display blog history"""
    table = Table(title="📚 Blog Geçmişi", box=box.ROUNDED)
    
    table.add_column("#", style="cyan", width=4)
    table.add_column("Konu", style="white")
    table.add_column("Tarih", style="green")
    table.add_column("Kelime", style="yellow", width=8)
    table.add_column("Format", style="magenta")
    
    for idx, blog in enumerate(blogs, 1):
        table.add_row(
            str(idx),
            blog.get('topic', 'N/A')[:50],
            blog.get('created_at', 'N/A')[:19],
            str(blog.get('word_count', 0)),
            ", ".join(blog.get('formats', []))
        )
    
    console.print(table)


def show_markdown_preview(content, max_lines=20):
    """Show markdown preview"""
    lines = content.split('\n')
    preview = '\n'.join(lines[:max_lines])
    
    if len(lines) > max_lines:
        preview += f"\n\n... ({len(lines) - max_lines} satır daha)"
    
    md = Markdown(preview)
    console.print(Panel(md, title="📝 Önizleme", border_style="green"))
