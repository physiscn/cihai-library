from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import json
import os
from datetime import datetime
from pathlib import Path

app = Flask(__name__, static_folder='../frontend')
CORS(app)

# 书籍数据文件
DATA_FILE = os.path.join(os.path.dirname(__file__), 'books.json')
# 书籍存储目录
BOOKS_DIR = os.path.join(os.path.dirname(__file__), '..', 'books')

def load_books():
    """从文件加载书籍数据"""
    if not os.path.exists(DATA_FILE):
        return {"books": []}
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_books(books_data):
    """保存书籍数据到文件"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(books_data, f, ensure_ascii=False, indent=4)

# 启动时加载
books_data = load_books()

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

# ========== API 接口 ==========

@app.route('/api/books', methods=['GET'])
def get_books():
    """获取书籍列表"""
    return jsonify(books_data)

@app.route('/api/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    """获取单本书籍"""
    book = next((b for b in books_data['books'] if b['id'] == book_id), None)
    if book:
        return jsonify(book)
    return jsonify({'error': 'Book not found'}), 404

@app.route('/api/books', methods=['POST'])
def add_book():
    """添加书籍"""
    global books_data
    new_book = request.json
    new_book['id'] = len(books_data['books']) + 1
    new_book['created_at'] = datetime.utcnow().isoformat()
    books_data['books'].append(new_book)
    save_books(books_data)
    return jsonify(new_book), 201

@app.route('/api/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    """更新书籍"""
    global books_data
    book = next((b for b in books_data['books'] if b['id'] == book_id), None)
    if book:
        updated_data = request.json
        book.update(updated_data)
        book['updated_at'] = datetime.utcnow().isoformat()
        save_books(books_data)
        return jsonify(book)
    return jsonify({'error': 'Book not found'}), 404

@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    """删除书籍"""
    global books_data
    books_data['books'] = [b for b in books_data['books'] if b['id'] != book_id]
    save_books(books_data)
    return jsonify({'message': 'Book deleted'}), 200

@app.route('/api/search', methods=['GET'])
def search_books():
    """搜索书籍（书名、作者、出版社、全文）"""
    query = request.args.get('q', '').lower()
    results = [b for b in books_data['books'] if 
               query in b.get('title', '').lower() or 
               query in b.get('author', '').lower() or 
               query in b.get('publisher', '').lower() or 
               query in b.get('content', '').lower()]
    return jsonify(results)

@app.route('/api/books/import', methods=['POST'])
def import_books():
    """从 books 目录导入 epub"""
    global books_data
    
    if not os.path.exists(BOOKS_DIR):
        return jsonify({'detail': 'books 文件夹不存在'}), 400
    
    imported = []
    for filename in os.listdir(BOOKS_DIR):
        if filename.endswith('.epub'):
            # 检查是否已存在
            if any(b.get('file') == filename for b in books_data['books']):
                continue
            
            # 添加新书（简化处理，实际需要解析 epub）
            new_book = {
                'id': len(books_data['books']) + 1,
                'title': filename.replace('.epub', ''),
                'author': '未知作者',
                'publisher': '',
                'cover': '',
                'content': '',
                'file': filename,
                'created_at': datetime.utcnow().isoformat()
            }
            books_data['books'].append(new_book)
            imported.append(new_book['title'])
    
    save_books(books_data)
    return jsonify({'imported': len(imported), 'books': imported})

@app.route('/api/books/<int:book_id>/file')
def get_book_file(book_id):
    """获取书籍文件"""
    book = next((b for b in books_data['books'] if b['id'] == book_id), None)
    if not book:
        return jsonify({'error': 'Book not found'}), 404
    
    filename = book.get('file', '')
    if not filename:
        return jsonify({'error': 'No file'}), 404
    
    file_path = os.path.join(BOOKS_DIR, filename)
    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404
    
    return send_from_directory(BOOKS_DIR, filename, mimetype='application/epub+zip')

if __name__ == '__main__':
    # 确保 books 目录存在
    os.makedirs(BOOKS_DIR, exist_ok=True)
    app.run(debug=True, port=8000, host='0.0.0.0')
