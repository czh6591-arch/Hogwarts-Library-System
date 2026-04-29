import sqlite3
import os
from typing import Optional, List
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Book:
    id: Optional[int]
    title: str
    author: str
    category: str
    rarity: str
    description: str
    stock: int
    available: int
    cover_url: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "rarity": self.rarity,
            "description": self.description,
            "stock": self.stock,
            "available": self.available,
            "cover_url": self.cover_url
        }


@dataclass
class BorrowRecord:
    id: Optional[int]
    book_id: int
    user_name: str
    borrow_date: str
    return_date: Optional[str]
    status: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "book_id": self.book_id,
            "user_name": self.user_name,
            "borrow_date": self.borrow_date,
            "return_date": self.return_date,
            "status": self.status
        }


@dataclass
class ChatMessage:
    id: Optional[int]
    user_message: str
    ai_response: str
    timestamp: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "user_message": self.user_message,
            "ai_response": self.ai_response,
            "timestamp": self.timestamp
        }


class DatabaseManager:
    def __init__(self, db_path: str = "library.db"):
        self.db_path = db_path
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self):
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                category TEXT NOT NULL,
                rarity TEXT NOT NULL,
                description TEXT NOT NULL,
                stock INTEGER NOT NULL,
                available INTEGER NOT NULL,
                cover_url TEXT NOT NULL
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS borrow_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL,
                user_name TEXT NOT NULL,
                borrow_date TEXT NOT NULL,
                return_date TEXT,
                status TEXT NOT NULL,
                FOREIGN KEY (book_id) REFERENCES books (id)
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_message TEXT NOT NULL,
                ai_response TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')

        self._seed_books(cursor)
        conn.commit()
        conn.close()

    def _seed_books(self, cursor):
        cursor.execute('SELECT COUNT(*) FROM books')
        if cursor.fetchone()[0] > 0:
            return

        books = [
            (
                "《标准咒语·初级》",
                "米兰达·戈沙克",
                "咒语",
                "普通",
                "霍格沃茨一年级新生必备教材，包含基础的咒语知识和实用咒语，如'漂浮咒'、'照明咒'等。",
                10,
                10,
                "/images/book1.jpg"
            ),
            (
                "《黑魔法：自卫指南》",
                "昆丁·特林布",
                "黑魔法",
                "普通",
                "详细介绍了各种黑魔法的防御方法，包括反恶咒、防御咒等实用技能。",
                8,
                8,
                "/images/book2.jpg"
            ),
            (
                "《高级魔药制作》",
                "利巴修·波拉奇",
                "魔药",
                "稀有",
                "包含复杂的高级魔药配方，如'福灵剂'、'活地狱汤剂'等高级魔药的制作方法。",
                3,
                3,
                "/images/book3.jpg"
            ),
            (
                "《神奇动物在哪里》",
                "纽特·斯卡曼德",
                "神奇动物",
                "普通",
                "介绍了世界各地的神奇动物，包括它们的习性、栖息地和如何与它们相处的方法。",
                15,
                15,
                "/images/book4.jpg"
            ),
            (
                "《诗翁彼豆故事集》",
                "诗翁彼豆",
                "咒语",
                "稀有",
                "魔法世界的经典童话集，包含著名的'三兄弟的传说'等故事。",
                5,
                5,
                "/images/book5.jpg"
            ),
            (
                "《黑暗力量：自卫指南》",
                "昆丁·特林布",
                "黑魔法",
                "稀有",
                "深入探讨黑魔法的本质和防御策略，是学习黑魔法防御术的高级教材。",
                2,
                2,
                "/images/book6.jpg"
            ),
            (
                "《魔法药剂与药水》",
                "阿森尼·吉格",
                "魔药",
                "普通",
                "霍格沃茨魔药课基础教材，包含各种基础魔药的配方和制作方法。",
                12,
                12,
                "/images/book7.jpg"
            ),
            (
                "《妖怪们的妖怪书》",
                "纽特·斯卡曼德",
                "神奇动物",
                "稀有",
                "一本会自己动的书，介绍了危险的神奇动物，需要特别提醒读者注意安全。",
                4,
                4,
                "/images/book8.jpg"
            ),
            (
                "《标准咒语·中级》",
                "米兰达·戈沙克",
                "咒语",
                "普通",
                "霍格沃茨三至四年级教材，包含更多进阶咒语，如'守护神咒'等。",
                7,
                7,
                "/images/book9.jpg"
            ),
            (
                "《标准咒语·高级》",
                "米兰达·戈沙克",
                "咒语",
                "稀有",
                "霍格沃茨五至七年级教材，包含高级咒语和复杂咒语的高级应用。",
                3,
                3,
                "/images/book10.jpg"
            )
        ]

        cursor.executemany('''
            INSERT INTO books (title, author, category, rarity, description, stock, available, cover_url)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', books)

    def get_all_books(self) -> List[Book]:
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM books')
        rows = cursor.fetchall()
        conn.close()
        
        return [Book(
            id=row['id'],
            title=row['title'],
            author=row['author'],
            category=row['category'],
            rarity=row['rarity'],
            description=row['description'],
            stock=row['stock'],
            available=row['available'],
            cover_url=row['cover_url']
        ) for row in rows]

    def get_book_by_id(self, book_id: int) -> Optional[Book]:
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM books WHERE id = ?', (book_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Book(
                id=row['id'],
                title=row['title'],
                author=row['author'],
                category=row['category'],
                rarity=row['rarity'],
                description=row['description'],
                stock=row['stock'],
                available=row['available'],
                cover_url=row['cover_url']
            )
        return None

    def search_books(self, keyword: str) -> List[Book]:
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM books 
            WHERE title LIKE ? OR author LIKE ? OR description LIKE ?
        ''', (f'%{keyword}%', f'%{keyword}%', f'%{keyword}%'))
        rows = cursor.fetchall()
        conn.close()
        
        return [Book(
            id=row['id'],
            title=row['title'],
            author=row['author'],
            category=row['category'],
            rarity=row['rarity'],
            description=row['description'],
            stock=row['stock'],
            available=row['available'],
            cover_url=row['cover_url']
        ) for row in rows]

    def get_books_by_category(self, category: str) -> List[Book]:
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM books WHERE category = ?', (category,))
        rows = cursor.fetchall()
        conn.close()
        
        return [Book(
            id=row['id'],
            title=row['title'],
            author=row['author'],
            category=row['category'],
            rarity=row['rarity'],
            description=row['description'],
            stock=row['stock'],
            available=row['available'],
            cover_url=row['cover_url']
        ) for row in rows]

    def has_borrowed_book(self, book_id: int, user_name: str) -> bool:
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT COUNT(*) as count FROM borrow_records 
            WHERE book_id = ? AND user_name = ? AND status = ?
        ''', (book_id, user_name, "已借阅"))
        
        result = cursor.fetchone()
        conn.close()
        
        return result['count'] > 0

    def borrow_book(self, book_id: int, user_name: str) -> tuple:
        conn = self._get_connection()
        cursor = conn.cursor()
        
        if self.has_borrowed_book(book_id, user_name):
            conn.close()
            return (False, "你已经借阅过这本书了，请先归还后再借阅。📖")
        
        cursor.execute('SELECT available FROM books WHERE id = ?', (book_id,))
        result = cursor.fetchone()
        
        if not result or result['available'] <= 0:
            conn.close()
            return (False, "这本书已经没有库存了！📚")
        
        cursor.execute('''
            UPDATE books SET available = available - 1 WHERE id = ?
        ''', (book_id,))
        
        borrow_date = datetime.now().isoformat()
        cursor.execute('''
            INSERT INTO borrow_records (book_id, user_name, borrow_date, status)
            VALUES (?, ?, ?, ?)
        ''', (book_id, user_name, borrow_date, "已借阅"))
        
        conn.commit()
        conn.close()
        return (True, "借阅成功！魔法契约已生效。✨")

    def return_book(self, book_id: int, user_name: str) -> bool:
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM borrow_records 
            WHERE book_id = ? AND user_name = ? AND status = ?
        ''', (book_id, user_name, "已借阅"))
        record = cursor.fetchone()
        
        if not record:
            conn.close()
            return False
        
        cursor.execute('''
            UPDATE books SET available = available + 1 WHERE id = ?
        ''', (book_id,))
        
        return_date = datetime.now().isoformat()
        cursor.execute('''
            UPDATE borrow_records 
            SET return_date = ?, status = ? 
            WHERE id = ?
        ''', (return_date, "已归还", record['id']))
        
        conn.commit()
        conn.close()
        return True

    def save_chat_message(self, user_message: str, ai_response: str) -> ChatMessage:
        conn = self._get_connection()
        cursor = conn.cursor()
        
        timestamp = datetime.now().isoformat()
        cursor.execute('''
            INSERT INTO chat_messages (user_message, ai_response, timestamp)
            VALUES (?, ?, ?)
        ''', (user_message, ai_response, timestamp))
        
        message_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return ChatMessage(
            id=message_id,
            user_message=user_message,
            ai_response=ai_response,
            timestamp=timestamp
        )

    def get_chat_history(self) -> List[ChatMessage]:
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM chat_messages ORDER BY timestamp ASC')
        rows = cursor.fetchall()
        conn.close()
        
        return [ChatMessage(
            id=row['id'],
            user_message=row['user_message'],
            ai_response=row['ai_response'],
            timestamp=row['timestamp']
        ) for row in rows]
