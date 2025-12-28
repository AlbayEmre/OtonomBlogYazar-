"""
Batch Processing
"""
import csv
from rich.progress import track
from core.config import BlogSettings
from core.crew import BlogWriterCrew
from utils.storage import storage
from utils.analytics import analyze_content
from export.formats import export_all


def process_csv(csv_file, progress_callback=None):
    """Process blogs from CSV file"""
    results = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            topics = list(reader)
        
        for idx, row in enumerate(track(topics, description="Bloglar oluşturuluyor...")):
            topic = row.get('topic', '')
            if not topic:
                continue
            
            # Create settings
            settings = BlogSettings(
                length=row.get('length', 'medium'),
                tone=row.get('tone', 'technical'),
                language=row.get('language', 'tr'),
                formats=row.get('formats', 'md').split(',')
            )
            
            # Generate blog
            try:
                base_path = storage.get_output_path(topic)
                output_file = f"{base_path}.md"
                
                crew = BlogWriterCrew(settings)
                crew.run(topic, output_file)
                
                # Read content
                with open(output_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Analyze
                stats, _ = analyze_content(content)
                
                # Export
                file_paths = export_all(content, base_path, topic, settings.formats)
                
                # Save metadata
                blog_entry = storage.save_blog(topic, settings, file_paths, stats)
                
                results.append({
                    "success": True,
                    "topic": topic,
                    "blog_id": blog_entry["id"]
                })
                
            except Exception as e:
                results.append({
                    "success": False,
                    "topic": topic,
                    "error": str(e)
                })
        
        return results
        
    except Exception as e:
        return {"error": str(e)}


def process_list(topics_list, settings, progress_callback=None):
    """Process list of topics"""
    results = []
    
    for topic in track(topics_list, description="Bloglar oluşturuluyor..."):
        try:
            base_path = storage.get_output_path(topic)
            output_file = f"{base_path}.md"
            
            crew = BlogWriterCrew(settings)
            crew.run(topic, output_file)
            
            # Read content
            with open(output_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Analyze
            stats, _ = analyze_content(content)
            
            # Export
            file_paths = export_all(content, base_path, topic, settings.formats)
            
            # Save metadata
            blog_entry = storage.save_blog(topic, settings, file_paths, stats)
            
            results.append({
                "success": True,
                "topic": topic,
                "blog_id": blog_entry["id"]
            })
            
        except Exception as e:
            results.append({
                "success": False,
                "topic": topic,
                "error": str(e)
            })
    
    return results
