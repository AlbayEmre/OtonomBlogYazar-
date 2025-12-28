"""
Crew Orchestration
"""
from crewai import Crew, Process
from .agents import create_researcher, create_writer
from .tasks import create_research_task, create_writing_task


class BlogWriterCrew:
    """Blog Writer Crew Manager"""
    
    def __init__(self, settings):
        self.settings = settings
        self.researcher = create_researcher(settings)
        self.writer = create_writer(settings)
    
    def run(self, topic, output_file, progress_callback=None):
        """
        Run the blog writing crew
        
        Args:
            topic: Blog topic
            output_file: Output file path
            progress_callback: Optional callback for progress updates
        """
        # Create tasks
        research_task = create_research_task(topic, self.researcher, self.settings)
        writing_task = create_writing_task(topic, self.writer, self.settings, output_file)
        
        # Create crew
        crew = Crew(
            agents=[self.researcher, self.writer],
            tasks=[research_task, writing_task],
            process=Process.sequential,
            verbose=True
        )
        
        # Execute
        if progress_callback:
            progress_callback(0, "Başlatılıyor...")
        
        result = crew.kickoff()
        
        if progress_callback:
            progress_callback(100, "Tamamlandı!")
        
        return result
