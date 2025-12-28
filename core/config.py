"""
Configuration Management
"""
import os
from dotenv import load_dotenv
from dataclasses import dataclass
import json

load_dotenv()


@dataclass
class BlogSettings:
    """Blog generation settings"""
    length: str = "medium"  # short, medium, long
    tone: str = "technical"  # formal, casual, technical
    language: str = "tr"  # tr, en
    formats: list = None  # md, html, pdf, docx
    
    def __post_init__(self):
        if self.formats is None or len(self.formats) == 0:
            self.formats = ["md"]
        # Ensure formats is always a list
        if isinstance(self.formats, str):
            self.formats = [self.formats]


class Config:
    """Application configuration"""
    
    def __init__(self):
        self.deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
        self.deepseek_model = "deepseek/deepseek-chat"
        self.deepseek_base_url = "https://api.deepseek.com"
        self.temperature = 0.7
        self.max_tokens = 4000
        
        # Paths
        self.output_dir = "output"
        self.templates_dir = "templates"
        self.config_file = "config.json"
        
        # Default settings
        self.default_settings = BlogSettings()
        
        # Load user config
        self.load_config()
    
    def load_config(self):
        """Load user configuration from file"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.default_settings = BlogSettings(**data.get('default_settings', {}))
    
    def save_config(self):
        """Save configuration to file"""
        data = {
            'default_settings': {
                'length': self.default_settings.length,
                'tone': self.default_settings.tone,
                'language': self.default_settings.language,
                'formats': self.default_settings.formats
            }
        }
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


# Global config instance
config = Config()
