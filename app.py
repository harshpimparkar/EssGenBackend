from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime
import json
from google import genai

app = Flask(__name__)
CORS(app)

# Gemini API setup
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if GEMINI_API_KEY:
    client = genai.Client(api_key=GEMINI_API_KEY)
else:
    print("Warning: GEMINI_API_KEY not found in environment variables")
    client = None

class EssayGenerator:
    def __init__(self):
        self.grade_configs = {
            "K-2": {
                "age_range": "5-8 years",
                "vocabulary_level": "very simple",
                "sentence_length": "short",
                "paragraph_length": "2-3 sentences",
                "use_emojis": True,
                "max_words": 300,
                "complexity": "basic"
            },
            "3-5": {
                "age_range": "8-11 years",
                "vocabulary_level": "simple",
                "sentence_length": "medium",
                "paragraph_length": "3-4 sentences",
                "use_emojis": True,
                "max_words": 300,
                "complexity": "elementary"
            },
            "6-8": {
                "age_range": "11-14 years",
                "vocabulary_level": "moderate",
                "sentence_length": "varied",
                "paragraph_length": "4-5 sentences",
                "use_emojis": False,
                "max_words": 700,
                "complexity": "intermediate"
            },
            "9-12": {
                "age_range": "14-18 years",
                "vocabulary_level": "advanced",
                "sentence_length": "complex and varied",
                "paragraph_length": "5-7 sentences",
                "use_emojis": False,
                "max_words": 1000,
                "complexity": "advanced"
            },
            "College": {
                "age_range": "18+ years",
                "vocabulary_level": "sophisticated",
                "sentence_length": "complex with varied structures",
                "paragraph_length": "6-8 sentences",
                "use_emojis": False,
                "max_words": 2000,
                "complexity": "college-level"
            }
        }
        
    def create_prompt(self, topic, grade, essay_type="general"):
        config = self.grade_configs.get(grade, self.grade_configs["6-8"])
        
        base_prompt = f"""
        Write a {essay_type} essay about "{topic}" for students in grade {grade} ({config['age_range']}).
        
        Requirements:
        - Vocabulary level: {config['vocabulary_level']}
        - Sentence length: {config['sentence_length']}
        - Paragraph length: {config['paragraph_length']}
        - Maximum words: {config['max_words']}
        - Complexity: {config['complexity']}
        - Use emojis: {config['use_emojis']}
        """
        
        if grade == "K-2":
            specific_prompt = f"""
            {base_prompt}
            
            Style Guidelines:
            - Use very simple words that young children can understand
            - Include fun emojis 😊🌟📚 to make it engaging
            - Use "I", "you", and "we" to make it personal
            - Include questions to engage the reader
            - Make it fun and colorful in language
            - Use simple comparisons they can relate to
            - Structure: Introduction (1-2 sentences), 2-3 main points (2-3 sentences each), conclusion (1-2 sentences)
            """
            
        elif grade == "3-5":
            specific_prompt = f"""
            {base_prompt}
            
            Style Guidelines:
            - Use clear, simple language with some descriptive words
            - Include occasional emojis 📖✨ for engagement
            - Start building paragraph structure
            - Include basic transition words like "first", "next", "finally"
            - Use examples kids can relate to from school and home
            - Structure: Introduction paragraph, 2-3 body paragraphs, conclusion paragraph
            - Ask rhetorical questions to engage thinking
            """
            
        elif grade == "6-8":
            specific_prompt = f"""
            {base_prompt}
            
            Style Guidelines:
            - Use more sophisticated vocabulary appropriate for middle school
            - No emojis - focus on clear, mature writing
            - Include varied sentence structures
            - Use proper transition words and phrases
            - Include specific examples and details
            - Show beginning critical thinking
            - Structure: 5-paragraph format with clear thesis statement
            - Include topic sentences for each paragraph
            """
            
        elif grade == "9-12":
            specific_prompt = f"""
            {base_prompt}
            
            Style Guidelines:
            - Use advanced vocabulary and complex sentence structures
            - Demonstrate critical thinking and analysis
            - Include sophisticated transitions and connections between ideas
            - Use formal academic tone
            - Include multiple perspectives or arguments
            - Provide specific evidence and examples
            - Structure: Multi-paragraph essay with clear thesis, well-developed arguments, and strong conclusion
            - Show depth of understanding and original thinking
            """
            
        else:  # College
            specific_prompt = f"""
            {base_prompt}
            
            Style Guidelines:
            - Use sophisticated, academic language
            - Demonstrate complex critical thinking and analysis
            - Include nuanced arguments with counterpoints
            - Use formal academic tone with varied sentence structures
            - Integrate multiple sources or perspectives
            - Show original insight and deep understanding
            - Structure: Well-organized essay with compelling thesis, thorough development, and insightful conclusion
            - Demonstrate mastery of the subject matter
            """
        
        return specific_prompt
    
    def generate_essay(self, topic, grade, essay_type="general"):
        """Generate essay using Gemini API"""
        if not client:
            return self.generate_essay_mock(topic, grade, essay_type)
        
        prompt = self.create_prompt(topic, grade, essay_type)
        
        try:
            response = client.models.generate_content(
                model='gemini-2.0-flash-exp',
                contents=prompt
            )
            return response.text
        except Exception as e:
            print(f"Error generating essay with Gemini: {e}")
            return self.generate_essay_mock(topic, grade, essay_type)
    
    def generate_essay_mock(self, topic, grade, essay_type="general"):
        """Mock essay generation for demonstration purposes"""
        config = self.grade_configs.get(grade, self.grade_configs["6-8"])
        
        # Mock responses based on grade level
        if grade == "K-2":
            essay = f"""My Fun Topic: {topic} 🌟

{topic} is really cool! 😊 I think it's super interesting and fun to learn about.

There are many neat things about {topic}. It makes me happy to think about it! I like to ask questions about {topic} because learning is fun. 📚

{topic} is important because it helps us understand the world. When we learn about {topic}, we get smarter! That makes me feel proud. 

I hope I can learn more about {topic} soon. Learning new things is the best! 🎉"""

        elif grade == "3-5":
            essay = f"""All About {topic} 📖

{topic} is a fascinating subject that I enjoy learning about. There are many interesting facts and ideas connected to this topic.

First, {topic} is important in our daily lives. We can see examples of it all around us. Understanding {topic} helps us make sense of the world we live in. It's amazing how much we can discover when we pay attention!

Next, learning about {topic} can be really fun and exciting. There are lots of cool facts and stories related to this subject. When we study {topic}, we become better thinkers and learners.

Finally, {topic} connects to many other subjects we study in school. It helps us understand science, history, and even art! This makes learning feel like solving a big, interesting puzzle.

In conclusion, {topic} is a wonderful subject to explore. The more we learn about it, the more curious we become about our world! ✨"""

        elif grade == "6-8":
            essay = f"""Understanding {topic}: An In-Depth Look

{topic} represents an important area of study that deserves careful examination. This essay will explore the key aspects of {topic} and explain why it matters in our modern world.

To begin with, {topic} has significant relevance to our daily experiences. When we examine this subject closely, we can identify numerous ways it influences our lives and society. The complexity of {topic} requires us to consider multiple perspectives and examine various factors that contribute to our understanding.

Furthermore, the study of {topic} develops critical thinking skills that benefit students across all academic disciplines. By analyzing different aspects of this subject, we learn to evaluate information, form logical arguments, and draw meaningful conclusions. These skills prove valuable not only in academic settings but also in real-world problem-solving situations.

Additionally, {topic} connects to broader themes and concepts that extend beyond the classroom. Understanding this subject helps us become more informed citizens and contributes to our ability to participate meaningfully in discussions about important issues facing our community and world.

In conclusion, {topic} serves as an excellent example of how academic learning connects to practical life experiences. Through careful study of this subject, students develop both knowledge and skills that will serve them well in future educational and professional endeavors."""

        elif grade == "9-12":
            essay = f"""A Critical Analysis of {topic}

The examination of {topic} reveals complex interconnections between theoretical concepts and practical applications that demand sophisticated analytical thinking. This essay provides a comprehensive exploration of {topic}, considering its historical development, contemporary significance, and future implications.

The historical context surrounding {topic} demonstrates how human understanding has evolved over time through careful observation, experimentation, and scholarly discourse. Early perspectives on this subject laid important groundwork, while contemporary research has expanded our knowledge through advanced methodologies and interdisciplinary collaboration. This evolution illustrates the dynamic nature of knowledge and the importance of maintaining an open, questioning approach to learning.

Moreover, {topic} exemplifies the interconnected nature of modern academic disciplines. The study of this subject requires integration of multiple fields of knowledge, demonstrating how artificial boundaries between subjects often limit comprehensive understanding. By adopting an interdisciplinary perspective, scholars can address complex questions that single-discipline approaches cannot adequately explore.

Contemporary applications of {topic} extend far beyond academic institutions, influencing policy decisions, technological development, and social progress. The practical implications of research in this field demonstrate the vital connection between theoretical knowledge and real-world problem-solving. Understanding these applications helps students appreciate the relevance of their academic studies to their future professional and civic responsibilities.

In conclusion, {topic} serves as an excellent case study for developing advanced critical thinking skills while demonstrating the practical value of rigorous academic inquiry. Students who engage deeply with this subject develop analytical capabilities that prepare them for success in higher education and professional careers."""

        else:  # College
            essay = f"""A Comprehensive Academic Analysis of {topic}

The scholarly examination of {topic} necessitates a multifaceted approach that incorporates diverse theoretical frameworks, empirical evidence, and critical evaluation of existing literature. This analysis presents a sophisticated exploration of {topic}, examining its theoretical foundations, methodological considerations, and broader implications for academic discourse and practical application.

The theoretical underpinnings of {topic} demonstrate the evolution of scholarly thought and the ongoing dialogue between competing paradigms within the field. Contemporary research builds upon foundational work while challenging established assumptions through innovative methodological approaches and rigorous empirical investigation. This dynamic relationship between tradition and innovation exemplifies the self-correcting nature of academic inquiry and highlights the importance of maintaining intellectual humility in the face of complex phenomena.

Furthermore, the methodological considerations surrounding {topic} reveal the challenges inherent in attempting to understand complex systems through necessarily limited investigative tools. Researchers must navigate questions of validity, reliability, and generalizability while acknowledging the inherent limitations of their chosen approaches. This methodological sophistication requires practitioners to develop nuanced understanding of epistemological questions that extend beyond narrow technical concerns.

The broader implications of research in {topic} extend into multiple domains, influencing policy formation, technological development, and social institutions. The translation of academic knowledge into practical applications requires careful consideration of ethical implications, stakeholder concerns, and unintended consequences. This responsibility demands that scholars engage with questions that extend beyond their immediate research interests to consider the broader social context of their work.

In conclusion, the study of {topic} exemplifies the complexity and interconnectedness that characterize contemporary academic inquiry. Students and scholars who engage seriously with this subject develop sophisticated analytical capabilities while contributing to ongoing scholarly conversations that shape our understanding of fundamental questions facing society."""

        return essay

# Initialize the essay generator
essay_gen = EssayGenerator()

@app.route('/api/generate-essay', methods=['POST'])
def generate_essay():
    try:
        data = request.json
        topic = data.get('topic', '').strip()
        grade = data.get('grade', '6-8')
        essay_type = data.get('essay_type', 'general')
        
        if not topic:
            return jsonify({'error': 'Topic is required'}), 400
        
        if grade not in essay_gen.grade_configs:
            return jsonify({'error': 'Invalid grade level'}), 400
        
        essay = essay_gen.generate_essay(topic, grade, essay_type)
        
        return jsonify({
            'success': True,
            'essay': essay,
            'topic': topic,
            'grade': grade,
            'essay_type': essay_type,
            'timestamp': datetime.now().isoformat(),
            'config': essay_gen.grade_configs[grade]
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/grades', methods=['GET'])
def get_grades():
    return jsonify({
        'grades': list(essay_gen.grade_configs.keys()),
        'configs': essay_gen.grade_configs
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'gemini_available': client is not None
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)