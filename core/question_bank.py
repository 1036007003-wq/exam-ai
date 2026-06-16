"""题库管理模块"""
import json
import os
from datetime import datetime

class QuestionBank:
    def __init__(self, data_file='data/questions.json'):
        self.data_file = data_file
        self.questions = []
        self.load_questions()
    
    def load_questions(self):
        """加载题库"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.questions = json.load(f)
        else:
            self.questions = self._create_sample_questions()
            self.save_questions()
    
    def _create_sample_questions(self):
        """创建示例真题（2018-2025年部分题目）"""
        return [
            {
                "id": 1,
                "year": 2024,
                "type": "选择题",
                "question": "关于城市道路横向缩缝的最大间距，下列说法正确的是？",
                "options": [
                    "A. 水泥混凝土路面：5m",
                    "B. 沥青混凝土路面：10m",
                    "C. 水泥混凝土路面：6m",
                    "D. 沥青混凝土路面：15m"
                ],
                "answer": "C",
                "explanation": "根据《城市道路工程设计规范》CJJ37-2012，水泥混凝土路面的横向缩缝最大间距为6m。",
                "difficulty": 3,
                "chapter": "道路工程",
                "tags": ["路面", "缩缝", "设计规范"]
            },
            {
                "id": 2,
                "year": 2024,
                "type": "案例分析题",
                "question": "某城市主干路改造工程，道路全长2.5km，红线宽度40m...（省略具体案例内容）\n问题：1. 指出本工程道路横断面布置的不合理之处。2. 计算水泥稳定碎石基层的施工延迟时间。",
                "answer": "1. 不合理之处：...\n2. 延迟时间计算：...",
                "explanation": "本题考查道路横断面设计和基层施工技术要求。",
                "difficulty": 5,
                "chapter": "道路工程",
                "tags": ["横断面", "基层施工", "案例分析"]
            },
            {
                "id": 3,
                "year": 2023,
                "type": "选择题",
                "question": "关于地下连续墙施工，下列说法错误的是？",
                "options": [
                    "A. 导墙顶面应高于地面100-200mm",
                    "B. 泥浆比重应控制在1.05-1.25之间",
                    "C. 混凝土灌注应高于设计标高300-500mm",
                    "D. 钢筋笼应在清槽后4小时内安装"
                ],
                "answer": "D",
                "explanation": "钢筋笼应在清槽后3小时内安装完毕，超过时间应重新清槽。",
                "difficulty": 4,
                "chapter": "桥梁工程",
                "tags": ["地下连续墙", "施工工艺"]
            }
        ]
    
    def get_questions_by_year(self, year):
        """按年份获取真题"""
        return [q for q in self.questions if q['year'] == year]
    
    def get_questions_by_chapter(self, chapter):
        """按章节获取题目"""
        return [q for q in self.questions if q['chapter'] == chapter]
    
    def get_statistics(self):
        """获取题库统计信息"""
        stats = {
            'total': len(self.questions),
            'years': sorted(list(set(q['year'] for q in self.questions))),
            'by_type': {},
            'by_difficulty': {}
        }
        
        # 题型分布
        for q in self.questions:
            q_type = q['type']
            stats['by_type'][q_type] = stats['by_type'].get(q_type, 0) + 1
        
        # 难度分布
        for q in self.questions:
            diff = q['difficulty']
            stats['by_difficulty'][str(diff)] = stats['by_difficulty'].get(str(diff), 0) + 1
        
        return stats
    
    def add_question(self, question_data):
        """添加新题目"""
        new_id = max([q['id'] for q in self.questions], default=0) + 1
        question_data['id'] = new_id
        self.questions.append(question_data)
        self.save_questions()
        return new_id
    
    def save_questions(self):
        """保存题库到文件"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.questions, f, ensure_ascii=False, indent=2)
