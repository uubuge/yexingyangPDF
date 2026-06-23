#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
叶兴阳双语音标有声读物 PDF 下载站
HuggingFace Spaces 部署入口
"""
import http.server
import socketserver
import os
import sys

PORT = int(os.environ.get("PORT", 7860))

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)

    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {args[0]}", flush=True)

if __name__ == "__main__":
    print(f"📖 叶兴阳双语音标有声读物 PDF 下载站", flush=True)
    print(f"🌐 服务启动: http://0.0.0.0:{PORT}", flush=True)

    with socketserver.TCPServer(("0.0.0.0", PORT), MyHandler) as httpd:
        httpd.serve_forever()
