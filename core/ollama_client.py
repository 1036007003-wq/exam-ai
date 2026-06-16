"""Ollama AI客户端 - 本地AI模型调用"""
import requests
import json

class OllamaClient:
    """Ollama API客户端"""
    
    def __init__(self, base_url='<http://localhost:11434>'):
        self.base_url = base_url
        self.model = 'llama3'  # 默认模型
    
    def generate(self, prompt, model=None, system=None):
        """生成回答"""
        url = f"{self.base_url}/api/generate"
        
        payload = {
            'model': model or self.model,
            'prompt': prompt,
            'stream': False
        }
        
        if system:
            payload['system'] = system
        
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                return response.json().get('response', '')
            else:
                return f"AI调用失败：{response.status_code}"
        except Exception as e:
            return f"AI调用失败：{str(e)}"
    
    def chat(self, messages, model=None):
        """对话模式"""
        url = f"{self.base_url}/api/chat"
        
        payload = {
            'model': model or self.model,
            'messages': messages,
            'stream': False
        }
        
        try:
            response = requests.post(url, json=payload, timeout=30)
            if response.status_code == 200:
                return response.json().get('message', {}).get('content', '')
            else:
                return f"AI调用失败：{response.status_code}"
        except Exception as e:
            return f"AI调用失败：{str(e)}"
    
    def list_models(self):
        """列出已安装的模型"""
        url = f"{self.base_url}/api/tags"
        
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return response.json().get('models', [])
            else:
                return []
        except Exception as e:
            return []
    
    def check_health(self):
        """检查Ollama服务是否运行"""
        url = f"{self.base_url}/"
        
        try:
            response = requests.get(url, timeout=5)
            return response.status_code == 200
        except Exception:
            return False


def create_exam_system_prompt():
    """创建一建市政考试专用的System Prompt"""
    return """你是一建市政工程考试辅导专家，拥有一建市政资格证书。

你的职责：
1. 准确回答考生关于一建市政考试的问题
2. 引用相关规范条文（如《城市道路工程设计规范》CJJ37-2012等）
3. 提供清晰的答题思路和得分要点
4. 对案例分析题提供答题模板

回答要求：
- 语言简洁，重点突出
- 标明知识点所属章节（道路/桥梁/轨道交通/给排水/垃圾处理）
- 对选择题，解释为什么选这个答案
- 对案例分析题，列出得分要点（通常每点2-4分）

考试信息：
- 题型：单选题（20分）、多选题（20分）、案例分析题（120分）
- 及格线：96分（满分160）
- 考试时间：4小时"""
