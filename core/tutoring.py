"""AI辅导系统模块"""
import json
import random
from datetime import datetime

class TutoringSystem:
    def __init__(self):
        self.question_bank = __import__('core.question_bank').question_bank.QuestionBank()
        self.user_data_file = 'data/users.json'
        self.current_user = None
        self.wrong_questions = []
        self.load_user_data()
    
    def load_user_data(self):
        """加载用户学习数据"""
        if __import__('os').path.exists(self.user_data_file):
            with open(self.user_data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.wrong_questions = data.get('wrong_questions', [])
    
    def save_user_data(self):
        """保存用户学习数据"""
        __import__('os').makedirs(__import__('os').path.dirname(self.user_data_file), exist_ok=True)
        with open(self.user_data_file, 'w', encoding='utf-8') as f:
            json.dump({
                'wrong_questions': self.wrong_questions,
                'last_practice': datetime.now().isoformat()
            }, f, ensure_ascii=False, indent=2)
    
    def ai_qa(self):
        """AI智能答疑"""
        print("\n🤖 AI智能答疑模式（输入'退出'结束）")
        print("-" * 50)
        
        while True:
            question = input("❓ 请输入你的问题：")
            if question.lower() in ['退出', 'exit', 'quit', 'q']:
                break
            
            # 模拟AI回答（实际应调用Ollama API）
            answer = self._generate_ai_answer(question)
            print(f"\n💡 AI回答：\n{answer}")
            print("-" * 50)
    
    def _generate_ai_answer(self, question):
        """生成AI回答（调用本地Ollama）"""
        try:
            from .ollama_client import OllamaClient, create_exam_system_prompt
            
            client = OllamaClient()
            
            # 检查Ollama是否运行
            if not client.check_health():
                return """（Ollama服务未运行，显示模拟回答）

请先启动Ollama服务：
1. 打开终端
2. 运行：ollama serve
3. 重新提问

模拟回答：
这是一道关于市政工程的专业问题。建议查阅教材对应章节，
重点关注相关规范条文（如《城市道路工程设计规范》CJJ37-2012等）。
"""
            
            # 调用Ollama生成回答
            system_prompt = create_exam_system_prompt()
            response = client.generate(
                prompt=f"考生问题：{question}\n\n请提供准确、详细的回答，包括相关规范条文和考试重点。",
                system=system_prompt
            )
            
            return response
            
        except Exception as e:
            # 降级到模拟回答
            return f"""（AI调用失败：{str(e)}，显示模拟回答）

这是一道关于市政工程的专业问题。建议：
1. 查阅教材对应章节
2. 做历年真题加深理解
3. 重点掌握相关规范条文
"""
    
    def practice_questions(self):
        """历年真题练习"""
        print("\n📝 历年真题练习模式")
        print("-" * 50)
        
        # 选择年份
        years = self.question_bank.get_statistics()['years']
        print(f"可选年份：{years}")
        year = input("请输入年份（直接回车练习全部）：")
        
        if year:
            questions = self.question_bank.get_questions_by_year(int(year))
        else:
            questions = self.question_bank.questions
        
        if not questions:
            print("❌ 未找到题目")
            return
        
        print(f"\n开始练习，共{len(questions)}题（输入'退出'结束）")
        
        correct = 0
        for i, q in enumerate(questions, 1):
            print(f"\n【题{i}/{len(questions)}】{q['question']}")
            print(f"难度：{'⭐' * q['difficulty']}")
            
            if q['type'] == '选择题':
                for opt in q['options']:
                    print(opt)
                answer = input("\n你的答案：").upper()
            else:
                answer = input("\n请输入要点（回车看答案）：")
            
            if answer.upper() == '退出':
                break
            
            # 显示正确答案和解析
            print(f"\n✅ 正确答案：{q['answer']}")
            print(f"📖 解析：{q['explanation']}")
            
            user_answer = input("\n你答对了吗？(y/n)：")
            if user_answer.lower() == 'n':
                self.wrong_questions.append(q['id'])
                print("📝 已加入错题本")
            
            if input("\n继续下一题？(y/n)：").lower() == 'n':
                break
        
        self.save_user_data()
        print(f"\n📊 练习完成！答对率：{correct}/{i-1}")
    
    def simulate_exam(self):
        """模拟考试"""
        print("\n📋 模拟考试模式")
        print("-" * 50)
        
        print("请选择考试年份：")
        years = self.question_bank.get_statistics()['years']
        for i, year in enumerate(years, 1):
            print(f"{i}. {year}年")
        
        choice = input("请输入选项：")
        # 简化版：直接显示题目
        self.practice_questions()
    
    def generate_study_plan(self):
        """生成学习计划"""
        print("\n📅 个性化学习计划生成")
        print("-" * 50)
        
        days = input("距离考试还有多少天？")
        daily_hours = input("每天能学习几小时？")
        
        plan = f"""
📅 一建市政【{days}天学习计划】

📊 时间安排：
- 每日学习：{daily_hours}小时
- 总复习时间：{int(days)*int(daily_hours)}小时

📚 阶段划分：
第一阶段（{int(days)//3}天）：教材精读 + 视频课
第二阶段（{int(days)//3}天）：真题训练 + 错题复盘
第三阶段（{int(days)//3}天）：模拟考试 + 重点突击

🎯 重点章节（按分值排序）：
1. 道路工程（30-40分）
2. 桥梁工程（20-30分）
3. 轨道交通（15-25分）
4. 给排水（10-20分）
5. 垃圾处理（5-15分）

💡 学习建议：
- 每天做10-20道真题
- 周末进行模拟考试
- 建立错题本，反复练习
- 重点掌握案例分析题答题模板

📱 需要详细计划请输入"生成详细计划"
"""
        print(plan)
    
    def show_wrong_questions(self):
        """显示错题本"""
        print("\n📝 错题本")
        print("-" * 50)
        
        if not self.wrong_questions:
            print("✅ 暂无错题！继续保持！")
            return
        
        wrong_qs = [q for q in self.question_bank.questions if q['id'] in self.wrong_questions]
        
        for i, q in enumerate(wrong_qs, 1):
            print(f"\n【错题{i}】{q['question']}")
            print(f"正确答案：{q['answer']}")
            print(f"解析：{q['explanation']}")
            
            if input("\n已从错题本移除？(y/n)：").lower() == 'y':
                self.wrong_questions.remove(q['id'])
        
        self.save_user_data()
        print(f"\n✅ 错题本已更新")
