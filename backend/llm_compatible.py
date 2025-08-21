#!/usr/bin/env python3
"""
兼容版本的LLM调用，解决OpenAI库兼容性问题
"""
import json
import requests
import sys
import os

# 从原始llm.py读取配置
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# API配置
api_key = "sk-347a4db697db4e26a254f5c7bd73d348"
base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1"

def llm_generate_questions(user_prompt: str, n: int = 3) -> dict:
    """
    使用requests直接调用LLM API，避免OpenAI库兼容性问题
    """
    print(f"🤖 调用真实LLM服务: {user_prompt}, 数量: {n}")
    
    # 构造提示词
    system_prompt = """
用户输入生成选择题的领域关键词及难度描述，格式如："领域：Python编程 难度：中等"，请根据输入的领域关键词，自由发挥生成该领域相关的{}道单选选择题，每道题有A、B、C、D四个选项，
在JSON格式的出题结果中，请用"questions"字段以数组形式记录各道题目信息，
其中每道题都为一个字典，具有"question"字段记录问题内容，"A"字段记录选项A内容，"B"字段记录选项B内容，"C"字段记录选项C内容，"D"字段记录选项D内容，
"answer"字段记录正确选项（取值在A、B、C、D中），"answer_explain"字段记录正确选项的详细解释内容，
上述内容需要用中文回答
"""

    # 构造请求数据
    data = {
        "model": "qwen-plus",
        "messages": [
            {"role": "system", "content": system_prompt.format(n)},
            {"role": "user", "content": user_prompt},
        ],
        "response_format": {"type": "json_object"}
    }
    
    # 请求头
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    try:
        # 发送请求
        print("📡 发送请求到LLM服务...")
        response = requests.post(
            f"{base_url}/chat/completions",
            json=data,
            headers=headers,
            timeout=60
        )
        
        if response.status_code != 200:
            error_msg = f"API请求失败: {response.status_code} - {response.text}"
            print(f"❌ {error_msg}")
            return {"error": error_msg}
        
        result = response.json()
        
        if "error" in result:
            error_msg = f"LLM服务错误: {result['error']}"
            print(f"❌ {error_msg}")
            return {"error": error_msg}
        
        if "choices" not in result or len(result["choices"]) == 0:
            error_msg = "LLM响应格式异常"
            print(f"❌ {error_msg}")
            return {"error": error_msg}
        
        content = result["choices"][0]["message"]["content"]
        questions_data = json.loads(content)
        
        print(f"✅ LLM调用成功，生成 {len(questions_data.get('questions', []))} 道题目")
        return questions_data
        
    except requests.exceptions.Timeout:
        error_msg = "请求超时，请检查网络连接"
        print(f"❌ {error_msg}")
        return {"error": error_msg}
    
    except requests.exceptions.ConnectionError:
        error_msg = "连接失败，请检查网络和API服务状态"
        print(f"❌ {error_msg}")
        return {"error": error_msg}
    
    except json.JSONDecodeError as e:
        error_msg = f"解析LLM响应失败: {str(e)}"
        print(f"❌ {error_msg}")
        return {"error": error_msg}
    
    except Exception as e:
        error_msg = f"调用LLM服务时发生错误: {str(e)}"
        print(f"❌ {error_msg}")
        return {"error": error_msg}

# 测试函数
if __name__ == "__main__":
    # 测试真实LLM调用
    test_result = llm_generate_questions("领域：Python编程 难度：中等", 2)
    print("\n📋 生成的题目:")
    print(json.dumps(test_result, ensure_ascii=False, indent=2))