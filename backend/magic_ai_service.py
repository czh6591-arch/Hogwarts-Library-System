from abc import ABC, abstractmethod
from typing import Optional
import time


class BaseMagicAIService(ABC):
    @abstractmethod
    def generate_response(self, user_input: str) -> str:
        pass


class MockMagicAIService(BaseMagicAIService):
    def __init__(self):
        self._book_database = {
            "咒语": [
                "《标准咒语·初级》",
                "《标准咒语·中级》",
                "《标准咒语·高级》",
                "《诗翁彼豆故事集》"
            ],
            "黑魔法": [
                "《黑魔法：自卫指南》",
                "《黑暗力量：自卫指南》"
            ],
            "魔药": [
                "《高级魔药制作》",
                "《魔法药剂与药水》"
            ],
            "神奇动物": [
                "《神奇动物在哪里》",
                "《妖怪们的妖怪书》"
            ]
        }
        
        self._beginner_books = [
            "《标准咒语·初级》",
            "《魔法药剂与药水》",
            "《神奇动物在哪里》"
        ]
        
        self._rare_books = [
            "《高级魔药制作》",
            "《诗翁彼豆故事集》",
            "《黑暗力量：自卫指南》",
            "《妖怪们的妖怪书》",
            "《标准咒语·高级》"
        ]

    def generate_response(self, user_input: str) -> str:
        user_input_lower = user_input.lower()
        
        if "推荐" in user_input or "recommend" in user_input_lower:
            return self._handle_recommendation(user_input_lower)
        
        if "初学者" in user_input or "beginner" in user_input_lower:
            return self._handle_beginner_question()
        
        if "黑魔法" in user_input or "dark" in user_input_lower:
            return self._handle_dark_magic_question()
        
        if "魔药" in user_input or "potion" in user_input_lower:
            return self._handle_potion_question()
        
        if "神奇动物" in user_input or "fantastic beast" in user_input_lower:
            return self._handle_beast_question()
        
        if "稀有" in user_input or "rare" in user_input_lower:
            return self._handle_rare_books()
        
        if "《" in user_input and "》" in user_input:
            return self._handle_book_detail_question(user_input)
        
        if "借阅" in user_input or "borrow" in user_input_lower:
            return self._handle_borrow_question()
        
        if "分类" in user_input or "category" in user_input_lower:
            return self._handle_category_question()
        
        if "你好" in user_input or "hello" in user_input_lower or "hi" in user_input_lower:
            return self._handle_greeting()
        
        if "谢谢" in user_input or "thank" in user_input_lower:
            return "不用客气，年轻的魔法师！我很乐意为你提供帮助。如果还有其他问题，随时问我。✨"
        
        return self._handle_default_response(user_input)

    def _handle_recommendation(self, user_input_lower: str) -> str:
        if "黑魔法" in user_input_lower or "dark" in user_input_lower:
            return "啊，对黑魔法防御感兴趣的年轻魔法师！我推荐你阅读：\n\n📚 《黑魔法：自卫指南》 - 昆丁·特林布\n📚 《黑暗力量：自卫指南》 - 昆丁·特林布（高级）\n\n这些书籍将教你如何识别和防御各种黑魔法。记住：知识是你最好的防御！🪄"
        
        if "魔药" in user_input_lower or "potion" in user_input_lower:
            return "对魔药感兴趣吗？我推荐这些优秀的魔药书籍：\n\n📚 《魔法药剂与药水》 - 阿森尼·吉格（适合初学者）\n📚 《高级魔药制作》 - 利巴修·波拉奇（高级）\n\n魔药制作需要耐心和精准，但一旦掌握，将是强大的魔法技能！🧪"
        
        if "咒语" in user_input_lower or "spell" in user_input_lower:
            return "想要学习咒语？这里是我的推荐：\n\n📚 《标准咒语·初级》 - 米兰达·戈沙克\n📚 《标准咒语·中级》 - 米兰达·戈沙克\n📚 《标准咒语·高级》 - 米兰达·戈沙克\n\n这套书是霍格沃茨的官方教材，循序渐进地教授各种咒语！🪄"
        
        if "神奇动物" in user_input_lower or "beast" in user_input_lower:
            return "对神奇动物着迷吗？这些书会让你大开眼界：\n\n📚 《神奇动物在哪里》 - 纽特·斯卡曼德\n📚 《妖怪们的妖怪书》 - 纽特·斯卡曼德\n\n纽特·斯卡曼德是世界上最著名的神奇动物学家之一，他的书充满了珍贵的知识！🦉"
        
        return "作为霍格沃茨图书馆的魔法顾问，我为你推荐这些经典魔法书籍：\n\n📚 《标准咒语·初级》 - 米兰达·戈沙克\n📚 《神奇动物在哪里》 - 纽特·斯卡曼德\n📚 《魔法药剂与药水》 - 阿森尼·吉格\n📚 《黑魔法：自卫指南》 - 昆丁·特林布\n\n这些都是魔法世界的必读之作！你对哪个领域特别感兴趣呢？✨"

    def _handle_beginner_question(self) -> str:
        beginner_books = "、".join(self._beginner_books)
        return "啊，魔法世界的新学徒！欢迎来到霍格沃茨图书馆。🎓\n\n对于初学者，我特别推荐以下书籍：\n\n📚 " + "\n📚 ".join(self._beginner_books) + "\n\n这些书籍从基础开始，循序渐进地教授魔法知识。记住：每一位伟大的魔法师都始于初学者！✨\n\n你想从哪一门课程开始呢？"

    def _handle_dark_magic_question(self) -> str:
        return "关于黑魔法，我必须提醒你：知识是力量，但必须负责任地使用。⚠️\n\n在霍格沃茨图书馆，我们提供关于黑魔法防御的书籍：\n\n📚 《黑魔法：自卫指南》 - 昆丁·特林布\n📚 《黑暗力量：自卫指南》 - 昆丁·特林布\n\n这些书籍教授如何识别、理解和防御黑魔法，而不是如何使用它们。记住：真正的力量来自于正义和智慧！🪄"

    def _handle_potion_question(self) -> str:
        return "魔药学是魔法世界中最精妙的技艺之一！🧪\n\n在霍格沃茨图书馆，你可以找到：\n\n📚 《魔法药剂与药水》 - 阿森尼·吉格\n   - 基础魔药配方\n   - 常见成分的准备方法\n   - 安全制作指南\n\n📚 《高级魔药制作》 - 利巴修·波拉奇\n   - 复杂魔药配方\n   - 如'福灵剂'、'活地狱汤剂'等\n   - 需要高超的技巧和耐心\n\n魔药制作需要精准和细心，但一旦掌握，将是你最强大的魔法工具之一！"

    def _handle_beast_question(self) -> str:
        return "神奇动物是魔法世界中最迷人的部分之一！🦉\n\n我推荐你阅读：\n\n📚 《神奇动物在哪里》 - 纽特·斯卡曼德\n   - 世界各地的神奇动物\n   - 它们的习性和栖息地\n   - 如何安全地与它们互动\n\n📚 《妖怪们的妖怪书》 - 纽特·斯卡曼德\n   - 危险的神奇动物\n   - 如何应对和保护自己\n   - 特别提醒：这本书会自己动哦！📖\n\n纽特·斯卡曼德是世界上最著名的神奇动物学家之一，他的书充满了珍贵的知识！✨"

    def _handle_rare_books(self) -> str:
        rare_books = "、".join(self._rare_books)
        return "啊，对稀有魔法书籍感兴趣！在霍格沃茨图书馆，我们珍藏着一些特别珍贵的书籍：📚\n\n✨ 稀有书籍收藏：\n\n📚 " + "\n📚 ".join(self._rare_books) + "\n\n这些书籍由于其内容的特殊性或稀少的副本数量，被列为稀有书籍。借阅稀有书籍可能需要特别的许可，库存也有限。\n\n你对哪一本特别感兴趣呢？我可以帮你查询当前的可借阅状态！🪄"

    def _handle_book_detail_question(self, user_input: str) -> str:
        book_name = user_input[user_input.find("《"):user_input.find("》") + 1]
        
        book_info = {
            "《标准咒语·初级》": "📖 作者：米兰达·戈沙克\n📚 分类：咒语\n⭐ 稀有度：普通\n\n霍格沃茨一年级新生必备教材，包含基础的咒语知识和实用咒语，如'漂浮咒'、'照明咒'等。",
            "《黑魔法：自卫指南》": "📖 作者：昆丁·特林布\n📚 分类：黑魔法\n⭐ 稀有度：普通\n\n详细介绍了各种黑魔法的防御方法，包括反恶咒、防御咒等实用技能。",
            "《高级魔药制作》": "📖 作者：利巴修·波拉奇\n📚 分类：魔药\n⭐ 稀有度：稀有\n\n包含复杂的高级魔药配方，如'福灵剂'、'活地狱汤剂'等高级魔药的制作方法。",
            "《神奇动物在哪里》": "📖 作者：纽特·斯卡曼德\n📚 分类：神奇动物\n⭐ 稀有度：普通\n\n介绍了世界各地的神奇动物，包括它们的习性、栖息地和如何与它们相处的方法。",
            "《诗翁彼豆故事集》": "📖 作者：诗翁彼豆\n📚 分类：咒语\n⭐ 稀有度：稀有\n\n魔法世界的经典童话集，包含著名的'三兄弟的传说'等故事。",
            "《黑暗力量：自卫指南》": "📖 作者：昆丁·特林布\n📚 分类：黑魔法\n⭐ 稀有度：稀有\n\n深入探讨黑魔法的本质和防御策略，是学习黑魔法防御术的高级教材。",
            "《魔法药剂与药水》": "📖 作者：阿森尼·吉格\n📚 分类：魔药\n⭐ 稀有度：普通\n\n霍格沃茨魔药课基础教材，包含各种基础魔药的配方和制作方法。",
            "《妖怪们的妖怪书》": "📖 作者：纽特·斯卡曼德\n📚 分类：神奇动物\n⭐ 稀有度：稀有\n\n一本会自己动的书，介绍了危险的神奇动物，需要特别提醒读者注意安全。",
            "《标准咒语·中级》": "📖 作者：米兰达·戈沙克\n📚 分类：咒语\n⭐ 稀有度：普通\n\n霍格沃茨三至四年级教材，包含更多进阶咒语，如'守护神咒'等。",
            "《标准咒语·高级》": "📖 作者：米兰达·戈沙克\n📚 分类：咒语\n⭐ 稀有度：稀有\n\n霍格沃茨五至七年级教材，包含高级咒语和复杂咒语的高级应用。"
        }
        
        if book_name in book_info:
            return f"关于{book_name}：\n\n{book_info[book_name]}\n\n你想了解更多关于这本书的信息吗？或者想借阅它？✨"
        else:
            return f"我没有关于{book_name}的具体信息，但我可以帮你在图书馆搜索！你对哪方面的知识特别感兴趣呢？🪄"

    def _handle_borrow_question(self) -> str:
        return "想要借阅魔法书籍？让我为你说明：📖\n\n📋 借阅流程：\n1. 在图书馆找到你想要的书籍\n2. 点击'借阅'按钮\n3. 确认借阅信息\n4. 完成借阅！\n\n📌 注意事项：\n- 每本书都有库存限制\n- 库存为'0'时无法借阅\n- 请在规定时间内归还书籍\n- 稀有书籍的借阅可能有特别规定\n\n有了这些知识，你就可以开始你的魔法阅读之旅了！✨"

    def _handle_category_question(self) -> str:
        return "霍格沃茨图书馆的魔法书籍分为以下几大类：📚\n\n📖 **咒语**\n   - 标准咒语系列\n   - 基础到高级的咒语学习\n   - 各种实用咒语和防御咒\n\n🔮 **黑魔法**\n   - 黑魔法防御术\n   - 如何识别和防御黑魔法\n   - 注意：我们不教授如何使用黑魔法\n\n🧪 **魔药**\n   - 基础魔药制作\n   - 高级魔药配方\n   - 各种魔法药剂的知识\n\n🦉 **神奇动物**\n   - 神奇动物在哪里\n   - 各种魔法生物的习性\n   - 如何与它们互动\n\n你对哪个分类特别感兴趣呢？我可以为你推荐相关的书籍！✨"

    def _handle_greeting(self) -> str:
        return "欢迎来到霍格沃茨图书馆，年轻的魔法师！✨🪄\n\n我是这里的魔法顾问，可以帮你：\n\n📚 推荐魔法书籍\n❓ 解答书籍相关问题\n🔍 帮助你找到需要的资料\n💡 提供学习建议\n\n你想了解什么呢？告诉我，我会尽力帮助你！🌟"

    def _handle_default_response(self, user_input: str) -> str:
        return "我理解你问的是关于魔法的问题。作为霍格沃茨图书馆的魔法顾问，我可以帮你：\n\n📚 推荐魔法书籍\n❓ 解答书籍相关问题\n🔍 帮助你找到需要的资料\n\n你可以问我：\n- '推荐一些魔药书'\n- '这本书适合初学者吗？'\n- '有哪些稀有书籍？'\n- '黑魔法方面有什么书？'\n\n或者直接告诉我你感兴趣的主题，我来为你推荐合适的书籍！🪄✨"


class MagicAIService:
    def __init__(self, use_real_api: bool = False, api_key: Optional[str] = None):
        self.use_real_api = use_real_api
        self.api_key = api_key
        self._mock_service = MockMagicAIService()
        
        if use_real_api and not api_key:
            raise ValueError("API key is required when using real API")

    def generate_response(self, user_input: str) -> str:
        if self.use_real_api:
            return self._call_real_api(user_input)
        else:
            time.sleep(0.5)
            return self._mock_service.generate_response(user_input)

    def _call_real_api(self, user_input: str) -> str:
        import requests
        
        if not self.api_key:
            raise ValueError("API key not configured")
        
        url = "https://api.deepseek.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        system_prompt = """你是霍格沃茨图书馆的魔法顾问，一位智慧的老魔法师。
你的回答应该：
1. 充满魔法世界的氛围，使用魔法相关的表达方式
2. 友好、专业，对待年轻魔法师要有耐心
3. 提供有价值的书籍推荐和魔法知识
4. 可以适当使用✨🪄📚等魔法相关的表情符号
5. 记住霍格沃茨图书馆的书籍包括：咒语类、黑魔法防御类、魔药类、神奇动物类等

重要规则：
- 对于黑魔法，只能教授如何防御，不能教授如何使用
- 对初学者要给予鼓励和合适的入门推荐
- 稀有书籍要特别说明其珍贵性
"""
        
        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        try:
            response = requests.post(url, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]
        except Exception as e:
            return f"哎呀，魔法通信似乎出了点问题... 不过别担心，我用古老的魔法为你服务：\n\n{self._mock_service.generate_response(user_input)}"
