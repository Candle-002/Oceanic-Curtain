"""
窗帘海洋 - 本地开发服务器
仅用于本地预览，index.html本身是完全独立的静态页面
可直接部署到 GitHub Pages / Netlify 等任何静态托管

使用方法:
  python app.py
  或
  python -m http.server 5000 -d static
"""
import socket
import http.server
import os

PORT = 5000
STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')


def get_local_ip():
    """获取本机局域网IP地址"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return '127.0.0.1'


class CurtainHandler(http.server.SimpleHTTPRequestHandler):
    """静态文件服务器，根路由返回index.html"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        return super().do_GET()

    def end_headers(self):
        if self.path.endswith('.task'):
            self.send_header('Content-Type', 'application/octet-stream')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def log_message(self, format, *args):
        print(f"  {args[0]} {args[1]} {args[2]}")


if __name__ == '__main__':
    local_ip = get_local_ip()
    print('=' * 50)
    print('  窗帘海洋 - 手势交互Web应用')
    print('=' * 50)
    print(f'  本机访问: http://localhost:{PORT}')
    print(f'  局域网访问: http://{local_ip}:{PORT}')
    print(f'  手机访问: 确保手机与电脑在同一网络')
    print('=' * 50)
    print('  提示: index.html是完全独立的静态页面')
    print('  可直接部署到 GitHub Pages / Netlify')
    print('=' * 50)

    with http.server.HTTPServer(('0.0.0.0', PORT), CurtainHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\n服务器已停止')
