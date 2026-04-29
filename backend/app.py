from flask import Flask, request, jsonify
from flask_cors import CORS
from models import DatabaseManager
from magic_ai_service import MagicAIService
import os

app = Flask(__name__)
CORS(app)

db_manager = DatabaseManager()
ai_service = MagicAIService(use_real_api=False)


@app.route('/api/books', methods=['GET'])
def get_books():
    category = request.args.get('category')
    keyword = request.args.get('keyword')
    
    if keyword:
        books = db_manager.search_books(keyword)
    elif category:
        books = db_manager.get_books_by_category(category)
    else:
        books = db_manager.get_all_books()
    
    return jsonify([book.to_dict() for book in books])


@app.route('/api/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = db_manager.get_book_by_id(book_id)
    if book:
        return jsonify(book.to_dict())
    return jsonify({"error": "书籍不存在"}), 404


@app.route('/api/books/categories', methods=['GET'])
def get_categories():
    categories = ["咒语", "黑魔法", "魔药", "神奇动物"]
    return jsonify(categories)


@app.route('/api/borrow', methods=['POST'])
def borrow_book():
    data = request.json
    book_id = data.get('book_id')
    user_name = data.get('user_name', '访客')
    
    if not book_id:
        return jsonify({"success": False, "message": "缺少书籍ID"}), 400
    
    success = db_manager.borrow_book(book_id, user_name)
    
    if success:
        return jsonify({
            "success": True,
            "message": "借阅成功！魔法契约已生效。✨"
        })
    else:
        return jsonify({
            "success": False,
            "message": "借阅失败！这本书可能已经没有库存了。📚"
        })


@app.route('/api/return', methods=['POST'])
def return_book():
    data = request.json
    book_id = data.get('book_id')
    user_name = data.get('user_name', '访客')
    
    if not book_id:
        return jsonify({"success": False, "message": "缺少书籍ID"}), 400
    
    success = db_manager.return_book(book_id, user_name)
    
    if success:
        return jsonify({
            "success": True,
            "message": "归还成功！魔法契约已解除。✨"
        })
    else:
        return jsonify({
            "success": False,
            "message": "归还失败！未找到该借阅记录。📚"
        })


@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    
    if not user_message:
        return jsonify({"error": "消息为空"}), 400
    
    ai_response = ai_service.generate_response(user_message)
    chat_message = db_manager.save_chat_message(user_message, ai_response)
    
    return jsonify(chat_message.to_dict())


@app.route('/api/chat/history', methods=['GET'])
def get_chat_history():
    chat_history = db_manager.get_chat_history()
    return jsonify([msg.to_dict() for msg in chat_history])


@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "Hogwarts Library API"
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='127.0.0.1', port=port, debug=False, threaded=True)
