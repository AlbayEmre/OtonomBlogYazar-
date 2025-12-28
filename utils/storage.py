"""
Blog Storage and History Management
"""
import os
import json
from datetime import datetime
from pathlib import Path


class BlogStorage:
    """Manage blog history and storage"""
    
    def __init__(self, output_dir="output"):
        self.output_dir = output_dir
        self.metadata_file = os.path.join(output_dir, "metadata.json")
        self._ensure_output_dir()
        self.metadata = self._load_metadata()
    
    def _ensure_output_dir(self):
        """Ensure output directory exists"""
        os.makedirs(self.output_dir, exist_ok=True)
    
    def _load_metadata(self):
        """Load metadata from file"""
        if os.path.exists(self.metadata_file):
            with open(self.metadata_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"blogs": []}
    
    def _save_metadata(self):
        """Save metadata to file"""
        with open(self.metadata_file, 'w', encoding='utf-8') as f:
            json.dump(self.metadata, f, indent=2, ensure_ascii=False)
    
    def generate_filename(self, topic):
        """Generate filename from topic and timestamp"""
        # Clean topic for filename
        clean_topic = "".join(c if c.isalnum() or c in (' ', '-') else '' for c in topic)
        clean_topic = clean_topic.replace(' ', '-').lower()[:50]
        
        # Add timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        return f"{timestamp}_{clean_topic}"
    
    def get_output_path(self, topic):
        """Get output path for a blog"""
        # Create date-based subdirectory
        date_dir = datetime.now().strftime("%Y-%m-%d")
        full_dir = os.path.join(self.output_dir, date_dir)
        os.makedirs(full_dir, exist_ok=True)
        
        # Generate filename
        filename = self.generate_filename(topic)
        
        return os.path.join(full_dir, filename)
    
    def save_blog(self, topic, settings, file_paths, stats):
        """Save blog metadata"""
        blog_entry = {
            "id": len(self.metadata["blogs"]) + 1,
            "topic": topic,
            "created_at": datetime.now().isoformat(),
            "settings": {
                "length": settings.length,
                "tone": settings.tone,
                "language": settings.language
            },
            "files": file_paths,
            "stats": stats
        }
        
        self.metadata["blogs"].append(blog_entry)
        self._save_metadata()
        
        return blog_entry
    
    def get_all_blogs(self):
        """Get all blogs"""
        return self.metadata["blogs"]
    
    def search_blogs(self, query):
        """Search blogs by topic"""
        query = query.lower()
        return [
            blog for blog in self.metadata["blogs"]
            if query in blog["topic"].lower()
        ]
    
    def get_blog_by_id(self, blog_id):
        """Get blog by ID"""
        for blog in self.metadata["blogs"]:
            if blog["id"] == blog_id:
                return blog
        return None
    
    def delete_blog(self, blog_id):
        """Delete blog and its files"""
        blog = self.get_blog_by_id(blog_id)
        if not blog:
            return False
        
        # Delete files
        for file_path in blog.get("files", {}).values():
            if os.path.exists(file_path):
                os.remove(file_path)
        
        # Remove from metadata
        self.metadata["blogs"] = [
            b for b in self.metadata["blogs"]
            if b["id"] != blog_id
        ]
        self._save_metadata()
        
        return True
    
    def get_stats(self):
        """Get overall statistics"""
        blogs = self.metadata["blogs"]
        
        if not blogs:
            return {
                "total_blogs": 0,
                "total_words": 0,
                "avg_words": 0
            }
        
        total_words = sum(b.get("stats", {}).get("word_count", 0) for b in blogs)
        
        return {
            "total_blogs": len(blogs),
            "total_words": total_words,
            "avg_words": total_words // len(blogs) if blogs else 0,
            "languages": list(set(b.get("settings", {}).get("language", "tr") for b in blogs)),
            "formats": list(set(fmt for b in blogs for fmt in b.get("files", {}).keys()))
        }


# Global storage instance
storage = BlogStorage()
