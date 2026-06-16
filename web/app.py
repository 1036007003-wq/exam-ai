#!/usr/bin/env python3
"""
一建市政AI辅导 - Web界面（Flask）
"""
from flask import Flask, render_template, request, jsonify
import json
import os
from core.question_bank import QuestionBank
from core.tutoring import TutoringSystem

app = Flask(__name__)

# 初始化
qb = QuestionBank()
tutoring = TutoringSystem()

@app.route('/')
def index():
    """首页"""
    stats = qb.get_statistics()
    return render_template('index.html', stats=stats)

@app.route('/api/qa', methods=['POST'])
def ai_qa():
    """AI答疑API"""
    data = request.get_json()
    question = data.get('question', '')
    
    if not question:
        return jsonify({'error': '请输入问题'}), 400
    
    # 调用AI回答（实际应调用Ollama API）
    answer = tutoring._generate_ai_answer(question)
    
    return jsonify({
        'question': question,
        'answer': answer
    })

@app.route('/api/questions')
def get_questions():
    """获取真题列表"""
    year = request.args.get('year', type=int)
    chapter = request.args.get('chapter', '')
    
    if year:
        questions = qb.get_questions_by_year(year)
    elif chapter:
        questions = qb.get_questions_by_chapter(chapter)
    else:
        questions = qb.questions
    
    # 不返回答案（练习模式）
    result = []
    for q in questions:
        result.append({
            'id': q['id'],
            'year': q['year'],
            'type': q['type'],
            'question': q['question'],
            'difficulty': q['difficulty'],
            'chapter': q['chapter']
        })
    
    return jsonify({'questions': result, 'total': len(result)})

@app.route('/api/question/<int:q_id>')
def get_question_detail(q_id):
    """获取题目详情（含答案）"""
    questions = [q for q in qb.questions if q['id'] == q_id]
    
    if not questions:
        return jsonify({'error': '题目不存在'}), 404
    
    return jsonify(questions[0])

@app.route('/api/exam/simulate')
def simulate_exam():
    """模拟考试"""
    year = request.args.get('year', type=int)
    
    if year:
        questions = qb.get_questions_by_year(year)
    else:
        # 随机抽题（模拟考试）
        import random
        questions = random.sample(qb.questions, min(20, len(qb.questions)))
    
    return jsonify({
        'exam_id': 'exam_001',
        'total_questions': len(questions),
        'time_limit': 240,  # 4小时
        'questions': questions
    })

@app.route('/api/study-plan', methods=['POST'])
def generate_study_plan():
    """生成学习计划"""
    data = request.get_json()
    days = data.get('days', 90)
    daily_hours = data.get('daily_hours', 2)
    
    plan = tutoring.generate_study_plan()
    
    return jsonify({
        'days': days,
        'daily_hours': daily_hours,
        'plan': plan
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
