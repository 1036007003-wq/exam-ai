# 🎓 Exam AI - AI Exam Tutoring System

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Ollama](https://img.shields.io/badge/AI-Ollama-orange.svg)](https://ollama.ai/)
[![GitHub stars](https://img.shields.io/github/stars/1036007003-wq/exam-ai.svg)](https://github.com/1036007003-wq/exam-ai/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/1036007003-wq/exam-ai.svg)](https://github.com/1036007003-wq/exam-ai/network)

> 🚀 Intelligent exam preparation assistant with local LLM support via Ollama. Track wrong questions, get AI-powered explanations, and boost your exam scores!

---

## ✨ Features

- 🤖 **AI-Powered Tutoring** - Integration with Ollama for intelligent question answering and explanations
- 📝 **Question Bank Management** - Organize questions by exam type, subject, and difficulty
- ❌ **Wrong Question Tracker** - Automatically track and review incorrect answers
- 📊 **Statistics & Analytics** - Visual progress tracking with detailed statistics
- 🌐 **Web Interface** - Beautiful Flask-based web UI for easy interaction
- 💻 **CLI Tool** - Fast command-line interface for quick practice
- 🎯 **Multi-Exam Support** - Easily extensible for any exam type (Gaokao, Civil Service, Certifications, etc.)
- 🔒 **Privacy-First** - All AI processing happens locally with Ollama - no data sent to cloud

---

## 🚀 Quick Start

### 1. Install Ollama (for AI features)

```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama service
ollama serve

# Pull a model (recommended: qwen2.5:3b for Chinese, llama3 for English)
ollama pull qwen2.5:3b
```

### 2. Install Exam AI

```bash
# Clone the repository
git clone https://github.com/1036007003-wq/exam-ai.git
cd exam-ai

# Install dependencies
pip install -r requirements.txt

# Or install in development mode
pip install -e .
```

### 3. Start Using

#### CLI Mode
```bash
# Start interactive tutoring
python cli.py start

# Query a specific question
python cli.py query "What is the capital of France?"

# Review wrong questions
python cli.py wrong

# View statistics
python cli.py stats
```

#### Web Mode
```bash
# Start the web server
python web/app.py

# Open browser and visit
# http://localhost:5000
```

---

## 📚 Usage Examples

### Adding Questions

Questions are stored in `data/questions.json`. Format:

```json
{
  "id": 1,
  "exam_type": "Civil Service",
  "subject": "Administrative Ability",
  "question": "What is the main purpose of...?",
  "options": ["A. Option 1", "B. Option 2", "C. Option 3", "D. Option 4"],
  "answer": "A",
  "explanation": "Detailed explanation here...",
  "difficulty": "medium",
  "year": 2024
}
```

### AI Tutoring

```python
from core.tutoring import TutoringSystem

# Initialize tutoring system
tutor = TutoringSystem()

# Get AI explanation for a question
explanation = tutor.explain_question(question_id=1)
print(explanation)

# Get study recommendations
recommendations = tutor.recommend_study_plan()
```

### Tracking Wrong Questions

```bash
# Mark question as wrong
python cli.py wrong --add 1

# Review all wrong questions
python cli.py wrong --review

# Clear wrong question after mastering
python cli.py wrong --clear 1
```

---

## 🏗️ Project Structure

```
exam-ai/
├── cli.py                  # Command-line interface
├── core/
│   ├── question_bank.py    # Question bank management
│   ├── tutoring.py         # AI tutoring system
│   └── ollama_client.py   # Ollama API client
├── web/
│   ├── app.py              # Flask web application
│   └── templates/          # HTML templates
├── data/
│   └── questions.json      # Question database
├── promotion/              # Marketing materials
└── README.md
```

---

## 🎯 Supported Exams (Extensible)

Currently includes sample questions for:
- 🏛️ **Civil Service Exam** (行政职业能力测验)
- 🏗️ **Engineering Certifications** (一级建造师, 监理工程师)
- 💼 **Professional Certifications** (PMP, CPA, etc.)

Adding new exam types is easy - just add questions to `data/questions.json`!

---

## 🤝 Integrating with Ollama

Exam AI uses Ollama for local LLM inference. Supported models:

| Model | Size | Use Case |
|-------|------|----------|
| qwen2.5:3b | 2.0GB | Fast Chinese Q&A |
| llama3:8b | 4.7GB | Balanced English/Chinese |
| qwen2.5:7b | 4.7GB | High-quality Chinese |
| mistral:7b | 4.1GB | Efficient multilingual |

Configure in `core/ollama_client.py`:

```python
client = OllamaClient(
    base_url="http://localhost:11434",
    model="qwen2.5:3b"  # Change to your preferred model
)
```

---

## 📊 Statistics Dashboard

Track your progress with detailed statistics:

```
📊 Exam AI - Study Statistics
==================================================
Total Questions: 150
Correct Answers: 120 (80.0%)
Wrong Answers: 30 (20.0%)
Questions Reviewed: 25
Average Score: 82.5
Study Streak: 7 days 🔥
==================================================
```

---

## 🌟 Advanced Features

### 1. Custom Question Import

```python
from core.question_bank import QuestionBank

qb = QuestionBank()
qb.import_from_csv("my_questions.csv")
```

### 2. Spaced Repetition

Wrong questions are automatically scheduled for review based on spaced repetition algorithm.

### 3. Export Study Notes

```bash
python cli.py export --format markdown --output study_notes.md
```

---

## 🔧 Configuration

Create `config.json`:

```json
{
  "ollama_url": "http://localhost:11434",
  "model": "qwen2.5:3b",
  "question_bank_path": "data/questions.json",
  "auto_track_wrong": true,
  "spaced_repetition": true
}
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

## 📧 Contact & Support

- GitHub Issues: [Report bugs or request features](https://github.com/1036007003-wq/exam-ai/issues)
- Discussions: [Join the community](https://github.com/1036007003-wq/exam-ai/discussions)

---

## 🎉 Acknowledgments

- [Ollama](https://ollama.ai/) for providing excellent local LLM infrastructure
- All contributors who help improve this project

---

## 🚀 Roadmap

- [ ] Add more question import formats (PDF, Word, Excel)
- [ ] Mobile app support
- [ ] Multi-user support with user accounts
- [ ] Integration with popular learning platforms
- [ ] Advanced analytics and performance prediction
- [ ] GPT/Claude API support (in addition to Ollama)

---

<div align="center">

**Made with ❤️ for students and lifelong learners**

[⬆ Back to Top](#-exam-ai---ai-exam-tutoring-system)

</div>
