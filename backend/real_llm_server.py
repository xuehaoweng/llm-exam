#!/usr/bin/env python3
"""
真实LLM接入的HTTP服务器
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import sys
import os

# 导入兼容的LLM函数
from llm_compatible import llm_generate_questions

class APIHandler(BaseHTTPRequestHandler):
    """API请求处理器"""
    
    def _set_cors_headers(self):
        """设置CORS头部"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
    
    def _send_json_response(self, data, status_code=200):
        """发送JSON响应"""
        self.send_response(status_code)
        self.send_header('Content-type', 'application/json; charset=utf-8')
        self._set_cors_headers()
        self.end_headers()
        
        json_str = json.dumps(data, ensure_ascii=False, indent=2)
        self.wfile.write(json_str.encode('utf-8'))
    
    def _send_error_response(self, message, status_code=400):
        """发送错误响应"""
        error_data = {"error": message, "status_code": status_code}
        self._send_json_response(error_data, status_code)
    
    def do_OPTIONS(self):
        """处理预检请求"""
        self.send_response(200)
        self._set_cors_headers()
        self.end_headers()
    
    def do_GET(self):
        """处理GET请求"""
        from urllib.parse import urlparse
        path = urlparse(self.path).path
        
        if path == '/':
            # 根路径
            data = {
                "message": "AI在线出题系统API - 真实LLM版本",
                "version": "1.0.0",
                "status": "running",
                "mode": "真实LLM服务",
                "endpoints": [
                    "GET /health - 健康检查",
                    "POST /api/generate-questions - 生成题目"
                ]
            }
            self._send_json_response(data)
        
        elif path == '/health':
            # 健康检查
            self._send_json_response({"status": "healthy", "mode": "real_llm"})
        
        else:
            # 404 Not Found
            self._send_error_response("未找到请求的资源", 404)
    
    def do_POST(self):
        """处理POST请求"""
        from urllib.parse import urlparse
        path = urlparse(self.path).path
        
        if path == '/api/generate-questions':
            self._handle_generate_questions()
        else:
            self._send_error_response("未找到请求的资源", 404)
    
    def _handle_generate_questions(self):
        """处理生成题目请求"""
        try:
            # 读取请求体
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length == 0:
                self._send_error_response("请求体不能为空")
                return
            
            post_data = self.rfile.read(content_length)
            
            try:
                request_data = json.loads(post_data.decode('utf-8'))
            except json.JSONDecodeError:
                self._send_error_response("无效的JSON格式")
                return
            
            # 提取参数
            keyword = request_data.get("keyword", "").strip()
            difficulty = request_data.get("difficulty", "中等")
            count = request_data.get("count", 5)
            
            # 验证参数
            if not keyword:
                self._send_error_response("领域关键词不能为空")
                return
            
            if not isinstance(count, int) or count < 1 or count > 20:
                self._send_error_response("题目数量必须是1-20之间的整数")
                return
            
            if difficulty not in ["简单", "中等", "困难"]:
                self._send_error_response("难度必须是：简单、中等或困难")
                return
            
            print(f"🎯 生成题目请求: 关键词={keyword}, 难度={difficulty}, 数量={count}")
            
            # 调用真实LLM生成题目
            user_prompt = f"领域：{keyword} 难度：{difficulty}"
            result = llm_generate_questions(user_prompt, count)
            
            # 检查结果
            if "error" in result:
                self._send_error_response(f"生成题目失败: {result['error']}", 500)
                return
            
            if "questions" not in result:
                self._send_error_response("生成的题目格式不正确", 500)
                return
            
            print(f"✅ 成功生成 {len(result['questions'])} 道题目")
            
            # 返回结果
            self._send_json_response(result)
            
        except Exception as e:
            print(f"❌ 处理请求时发生错误: {str(e)}")
            self._send_error_response(f"服务器内部错误: {str(e)}", 500)
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"🌐 {self.address_string()} - {format % args}")

def run_server(host='0.0.0.0', port=8000):
    """启动HTTP服务器"""
    server_address = (host, port)
    httpd = HTTPServer(server_address, APIHandler)
    
    print("🚀 AI在线出题系统真实LLM服务器启动成功！")
    print("🤖 当前使用真实LLM服务生成题目")
    print(f"📍 服务地址: http://localhost:{port}")
    print(f"🏥 健康检查: http://localhost:{port}/health")
    print(f"📚 API端点: http://localhost:{port}/api/generate-questions")
    print("💡 确保网络连接正常，API密钥有效")
    print("按 Ctrl+C 停止服务")
    print("-" * 60)
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务已停止")
        httpd.shutdown()

if __name__ == "__main__":
    run_server()