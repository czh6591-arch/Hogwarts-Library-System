const API_BASE_URL = 'http://localhost:5000/api';

class HogwartsLibraryApp {
    constructor() {
        this.books = [];
        this.currentCategory = '';
        this.currentKeyword = '';
        this.selectedBook = null;
        this.chatMessages = [];
        this.isTyping = false;
        this.isInitialized = false;
    }

    async initialize() {
        if (this.isInitialized) return;
        
        console.log('🧙 初始化霍格沃茨图书馆系统...');
        
        try {
            this.setupEventListeners();
            console.log('✅ 事件监听器已绑定');
            
            this.createMagicParticles();
            console.log('✨ 魔法粒子已创建');
            
            await this.loadCategories();
            console.log('📚 分类已加载');
            
            await this.loadBooks();
            console.log('📖 书籍已加载');
            
            await this.loadChatHistory();
            console.log('💬 聊天历史已加载');
            
            this.isInitialized = true;
            console.log('🎉 霍格沃茨图书馆系统初始化完成！');
            
        } catch (error) {
            console.error('❌ 初始化失败:', error);
            this.showNotification('系统初始化出错，请刷新页面重试', 'error');
        }
    }

    setupEventListeners() {
        console.log('🔧 绑定事件监听器...');
        
        const searchBtn = document.getElementById('searchBtn');
        const searchInput = document.getElementById('searchInput');
        
        if (searchBtn) {
            searchBtn.addEventListener('click', (e) => {
                e.preventDefault();
                console.log('🔍 搜索按钮被点击');
                this.handleSearch();
            });
            console.log('✅ 搜索按钮事件已绑定');
        } else {
            console.error('❌ 未找到搜索按钮元素');
        }
        
        if (searchInput) {
            searchInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    console.log('🔍 搜索框Enter键被按下');
                    this.handleSearch();
                }
            });
            console.log('✅ 搜索框Enter事件已绑定');
        }

        const toggleChatBtn = document.getElementById('toggleChatBtn');
        const chatCloseBtn = document.getElementById('chatCloseBtn');
        
        if (toggleChatBtn) {
            toggleChatBtn.addEventListener('click', (e) => {
                e.preventDefault();
                console.log('🧙 魔法顾问按钮被点击');
                this.toggleChat();
            });
            console.log('✅ 魔法顾问按钮事件已绑定');
        } else {
            console.error('❌ 未找到魔法顾问按钮元素');
        }
        
        if (chatCloseBtn) {
            chatCloseBtn.addEventListener('click', (e) => {
                e.preventDefault();
                this.toggleChat(false);
            });
            console.log('✅ 聊天关闭按钮事件已绑定');
        }

        const sendChatBtn = document.getElementById('sendChatBtn');
        const chatInput = document.getElementById('chatInput');
        
        if (sendChatBtn) {
            sendChatBtn.addEventListener('click', (e) => {
                e.preventDefault();
                this.handleSendChat();
            });
        }
        
        if (chatInput) {
            chatInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    this.handleSendChat();
                }
            });
        }

        const closeDetailBtn = document.getElementById('closeDetailBtn');
        const modalBackdrop = document.getElementById('modalBackdrop');
        
        if (closeDetailBtn) {
            closeDetailBtn.addEventListener('click', () => this.closeBookDetail());
        }
        if (modalBackdrop) {
            modalBackdrop.addEventListener('click', () => this.closeBookDetail());
        }

        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                this.closeBookDetail();
                this.toggleChat(false);
            }
        });
    }

    createMagicParticles() {
        const container = document.getElementById('magic-particles');
        if (!container) return;
        
        const particleCount = window.innerWidth < 768 ? 20 : 40;

        for (let i = 0; i < particleCount; i++) {
            const particle = document.createElement('div');
            particle.className = 'magic-particle';
            
            particle.style.left = `${Math.random() * 100}%`;
            particle.style.animationDelay = `${Math.random() * 10}s`;
            particle.style.animationDuration = `${8 + Math.random() * 6}s`;
            
            const colors = ['var(--accent-gold)', 'var(--success)', 'var(--accent-gold-light)'];
            particle.style.background = colors[Math.floor(Math.random() * colors.length)];
            particle.style.width = `${2 + Math.random() * 4}px`;
            particle.style.height = particle.style.width;
            
            container.appendChild(particle);
        }
    }

    async loadCategories() {
        const categoryButtons = document.getElementById('categoryButtons');
        if (!categoryButtons) {
            console.error('未找到分类按钮容器');
            this.loadDefaultCategories();
            return;
        }

        try {
            console.log('📡 从API加载分类...');
            const response = await fetch(`${API_BASE_URL}/books/categories`, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json',
                }
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const categories = await response.json();
            console.log('✅ 从API获取到分类:', categories);
            
            categoryButtons.innerHTML = '<button class="category-btn active" data-category="">全部</button>';
            
            categories.forEach(category => {
                const btn = document.createElement('button');
                btn.className = 'category-btn';
                btn.dataset.category = category;
                btn.textContent = category;
                btn.addEventListener('click', () => this.handleCategoryClick(btn));
                categoryButtons.appendChild(btn);
            });
            
        } catch (error) {
            console.warn('⚠️ 从API加载分类失败，使用默认分类:', error);
            this.loadDefaultCategories();
        }
    }

    loadDefaultCategories() {
        console.log('📚 加载默认分类...');
        const categoryButtons = document.getElementById('categoryButtons');
        if (!categoryButtons) return;
        
        categoryButtons.innerHTML = '<button class="category-btn active" data-category="">全部</button>';
        
        const defaultCategories = ['咒语', '黑魔法', '魔药', '神奇动物'];
        
        defaultCategories.forEach(category => {
            const btn = document.createElement('button');
            btn.className = 'category-btn';
            btn.dataset.category = category;
            btn.textContent = category;
            btn.addEventListener('click', () => this.handleCategoryClick(btn));
            categoryButtons.appendChild(btn);
        });
        
        console.log('✅ 默认分类已加载');
    }

    async loadBooks() {
        const booksGrid = document.getElementById('booksGrid');
        if (!booksGrid) {
            console.error('未找到书籍网格容器');
            return;
        }
        
        booksGrid.innerHTML = `
            <div class="loading-container">
                <div class="loading-spinner"></div>
            </div>
        `;

        try {
            console.log('📡 从API加载书籍...');
            let url = `${API_BASE_URL}/books`;
            const params = new URLSearchParams();
            
            if (this.currentCategory) {
                params.append('category', this.currentCategory);
            }
            if (this.currentKeyword) {
                params.append('keyword', this.currentKeyword);
            }
            
            if (params.toString()) {
                url += '?' + params.toString();
            }

            console.log('📡 请求URL:', url);
            const response = await fetch(url, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json',
                }
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            this.books = await response.json();
            console.log(`✅ 从API获取到 ${this.books.length} 本书籍`);
            
            this.renderBooks();
            
        } catch (error) {
            console.warn('⚠️ 从API加载书籍失败，使用模拟数据:', error);
            this.books = this.getMockBooks();
            console.log(`📚 使用模拟数据，共 ${this.books.length} 本书籍`);
            this.renderBooks();
            this.showNotification('使用本地演示数据（后端未启动或连接失败）', 'error');
        }
    }

    getMockBooks() {
        return [
            {
                id: 1,
                title: "《标准咒语·初级》",
                author: "米兰达·戈沙克",
                category: "咒语",
                rarity: "普通",
                description: "霍格沃茨一年级新生必备教材，包含基础的咒语知识和实用咒语。",
                stock: 10,
                available: 10,
                cover_url: "/images/book1.jpg"
            },
            {
                id: 2,
                title: "《黑魔法：自卫指南》",
                author: "昆丁·特林布",
                category: "黑魔法",
                rarity: "普通",
                description: "详细介绍了各种黑魔法的防御方法，包括反恶咒、防御咒等实用技能。",
                stock: 8,
                available: 8,
                cover_url: "/images/book2.jpg"
            },
            {
                id: 3,
                title: "《高级魔药制作》",
                author: "利巴修·波拉奇",
                category: "魔药",
                rarity: "稀有",
                description: "包含复杂的高级魔药配方，如'福灵剂'、'活地狱汤剂'等。",
                stock: 3,
                available: 3,
                cover_url: "/images/book3.jpg"
            },
            {
                id: 4,
                title: "《神奇动物在哪里》",
                author: "纽特·斯卡曼德",
                category: "神奇动物",
                rarity: "普通",
                description: "介绍了世界各地的神奇动物，包括它们的习性、栖息地。",
                stock: 15,
                available: 15,
                cover_url: "/images/book4.jpg"
            },
            {
                id: 5,
                title: "《诗翁彼豆故事集》",
                author: "诗翁彼豆",
                category: "咒语",
                rarity: "稀有",
                description: "魔法世界的经典童话集，包含著名的'三兄弟的传说'等故事。",
                stock: 5,
                available: 5,
                cover_url: "/images/book5.jpg"
            },
            {
                id: 6,
                title: "《黑暗力量：自卫指南》",
                author: "昆丁·特林布",
                category: "黑魔法",
                rarity: "稀有",
                description: "深入探讨黑魔法的本质和防御策略，是学习黑魔法防御术的高级教材。",
                stock: 2,
                available: 2,
                cover_url: "/images/book6.jpg"
            },
            {
                id: 7,
                title: "《魔法药剂与药水》",
                author: "阿森尼·吉格",
                category: "魔药",
                rarity: "普通",
                description: "霍格沃茨魔药课基础教材，包含各种基础魔药的配方和制作方法。",
                stock: 12,
                available: 12,
                cover_url: "/images/book7.jpg"
            },
            {
                id: 8,
                title: "《妖怪们的妖怪书》",
                author: "纽特·斯卡曼德",
                category: "神奇动物",
                rarity: "稀有",
                description: "一本会自己动的书，介绍了危险的神奇动物，需要特别提醒读者注意安全。",
                stock: 4,
                available: 4,
                cover_url: "/images/book8.jpg"
            },
            {
                id: 9,
                title: "《标准咒语·中级》",
                author: "米兰达·戈沙克",
                category: "咒语",
                rarity: "普通",
                description: "霍格沃茨三至四年级教材，包含更多进阶咒语，如'守护神咒'等。",
                stock: 7,
                available: 7,
                cover_url: "/images/book9.jpg"
            },
            {
                id: 10,
                title: "《标准咒语·高级》",
                author: "米兰达·戈沙克",
                category: "咒语",
                rarity: "稀有",
                description: "霍格沃茨五至七年级教材，包含高级咒语和复杂咒语的高级应用。",
                stock: 3,
                available: 3,
                cover_url: "/images/book10.jpg"
            }
        ];
    }

    renderBooks() {
        const booksGrid = document.getElementById('booksGrid');
        const bookCount = document.getElementById('bookCount');
        
        if (!booksGrid) {
            console.error('未找到书籍网格容器');
            return;
        }
        
        if (bookCount) {
            bookCount.textContent = `${this.books.length} 本书籍`;
        }

        if (this.books.length === 0) {
            booksGrid.innerHTML = `
                <div class="empty-state">
                    <div class="empty-state-icon">📖</div>
                    <h3>未找到魔法书籍</h3>
                    <p>尝试其他搜索关键词或分类吧，年轻的魔法师！</p>
                </div>
            `;
            return;
        }

        booksGrid.innerHTML = this.books.map((book, index) => this.createBookCard(book, index)).join('');

        booksGrid.querySelectorAll('.book-card').forEach(card => {
            const bookId = parseInt(card.dataset.bookId);
            const book = this.books.find(b => b.id === bookId);
            
            if (book) {
                card.addEventListener('click', (e) => {
                    if (!e.target.closest('.borrow-btn')) {
                        this.openBookDetail(book);
                    }
                });

                const borrowBtn = card.querySelector('.borrow-btn');
                if (borrowBtn) {
                    borrowBtn.addEventListener('click', (e) => {
                        e.stopPropagation();
                        this.handleBorrow(book);
                    });
                }
            }
        });
    }

    createBookCard(book, index) {
        const isAvailable = book.available > 0;
        const rarityClass = book.rarity === '稀有' ? 'rarity-rare' : '';
        const coverEmoji = this.getBookCoverEmoji(book.category);

        return `
            <div class="book-card" data-book-id="${book.id}" style="animation-delay: ${index * 0.1}s">
                <div class="book-cover">${coverEmoji}</div>
                <div class="book-info">
                    <h3 class="book-title" title="${book.title}">${book.title}</h3>
                    <p class="book-author">${book.author}</p>
                    <div class="book-meta">
                        <span class="meta-tag">📚 ${book.category}</span>
                        <span class="meta-tag ${rarityClass}">⭐ ${book.rarity}</span>
                    </div>
                    <div class="book-stock">
                        <div class="stock-info">
                            库存: <span class="${isAvailable ? 'available' : 'unavailable'}">${book.available}/${book.stock}</span>
                        </div>
                        <button class="magic-btn borrow-btn ${isAvailable ? '' : 'unavailable'}" 
                            ${isAvailable ? '' : 'disabled'}>
                            ${isAvailable ? '借阅' : '已借完'}
                        </button>
                    </div>
                </div>
            </div>
        `;
    }

    getBookCoverEmoji(category) {
        const emojis = {
            '咒语': '📕',
            '黑魔法': '📗',
            '魔药': '📙',
            '神奇动物': '🦉',
            '默认': '📚'
        };
        return emojis[category] || emojis['默认'];
    }

    handleCategoryClick(button) {
        const buttons = document.querySelectorAll('.category-btn');
        buttons.forEach(btn => btn.classList.remove('active'));
        button.classList.add('active');

        this.currentCategory = button.dataset.category;
        console.log('📂 选择分类:', this.currentCategory);
        this.loadBooks();
    }

    handleSearch() {
        const searchInput = document.getElementById('searchInput');
        if (!searchInput) return;
        
        this.currentKeyword = searchInput.value.trim();
        console.log('🔍 搜索关键词:', this.currentKeyword);
        this.loadBooks();
    }

    async openBookDetail(book) {
        this.selectedBook = book;
        const modal = document.getElementById('bookDetailModal');
        const detailContent = document.getElementById('bookDetailContent');
        
        if (!modal || !detailContent) return;
        
        const isAvailable = book.available > 0;
        const coverEmoji = this.getBookCoverEmoji(book.category);

        detailContent.innerHTML = `
            <div class="detail-header">
                <div class="detail-cover">${coverEmoji}</div>
                <div class="detail-info">
                    <h2 class="detail-title">${book.title}</h2>
                    <p class="detail-author">作者: ${book.author}</p>
                    <div class="detail-meta">
                        <span class="meta-tag">📚 ${book.category}</span>
                        <span class="meta-tag ${book.rarity === '稀有' ? 'rarity-rare' : ''}">⭐ ${book.rarity}</span>
                    </div>
                    <div class="detail-stock">
                        <div class="stock-row">
                            <span class="stock-label">可借阅:</span>
                            <span class="stock-value ${isAvailable ? 'available' : 'unavailable'}">${book.available} 本</span>
                        </div>
                        <div class="stock-row">
                            <span class="stock-label">总库存:</span>
                            <span class="stock-value">${book.stock} 本</span>
                        </div>
                    </div>
                    <div class="detail-actions">
                        <button class="magic-btn ${isAvailable ? '' : 'unavailable'}" 
                            id="detailBorrowBtn"
                            ${isAvailable ? '' : 'disabled'}>
                            ${isAvailable ? '✨ 借阅此书' : '📖 暂无库存'}
                        </button>
                    </div>
                </div>
            </div>
            <div class="detail-description">
                <h3>📜 书籍简介</h3>
                <p>${book.description}</p>
            </div>
        `;

        const borrowBtn = document.getElementById('detailBorrowBtn');
        if (borrowBtn && isAvailable) {
            borrowBtn.addEventListener('click', () => this.handleBorrow(book, true));
        }

        modal.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    closeBookDetail() {
        const modal = document.getElementById('bookDetailModal');
        if (modal) {
            modal.classList.remove('active');
        }
        document.body.style.overflow = '';
        this.selectedBook = null;
    }

    async handleBorrow(book, fromDetail = false) {
        if (book.available <= 0) {
            this.showNotification('这本书已经没有库存了！', 'error');
            return;
        }

        try {
            const response = await fetch(`${API_BASE_URL}/borrow`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    book_id: book.id,
                    user_name: '访客'
                })
            });

            const result = await response.json();

            if (result.success) {
                book.available--;
                this.showNotification(result.message, 'success');
                
                if (fromDetail) {
                    this.closeBookDetail();
                }
                
                this.loadBooks();
            } else {
                this.showNotification(result.message, 'error');
            }
        } catch (error) {
            console.warn('借阅API调用失败，使用模拟模式:', error);
            book.available--;
            this.showNotification('借阅成功！魔法契约已生效。✨', 'success');
            
            if (fromDetail) {
                this.closeBookDetail();
            }
            
            this.renderBooks();
        }
    }

    toggleChat(forceState = null) {
        const chatContainer = document.getElementById('chatContainer');
        if (!chatContainer) {
            console.error('未找到聊天容器元素');
            return;
        }
        
        const isActive = chatContainer.classList.contains('active');
        const shouldOpen = forceState !== null ? forceState : !isActive;

        console.log(`💬 切换聊天界面: ${shouldOpen ? '打开' : '关闭'}`);

        if (shouldOpen) {
            chatContainer.classList.add('active');
            console.log('✅ 聊天界面已打开');
        } else {
            chatContainer.classList.remove('active');
        }
    }

    async loadChatHistory() {
        try {
            const response = await fetch(`${API_BASE_URL}/chat/history`);
            const history = await response.json();
            
            if (history.length > 0) {
                const chatMessages = document.getElementById('chatMessages');
                const welcomeMessage = document.getElementById('welcomeMessage');
                
                history.forEach(msg => {
                    this.addChatMessage(msg.user_message, 'user', false);
                    this.addChatMessage(msg.ai_response, 'ai', false);
                });
                
                if (welcomeMessage) {
                    welcomeMessage.parentElement.parentElement.style.display = 'none';
                }
            }
        } catch (error) {
            console.log('无法加载聊天历史，使用新对话');
        }
    }

    async handleSendChat() {
        const chatInput = document.getElementById('chatInput');
        if (!chatInput) return;
        
        const message = chatInput.value.trim();

        if (!message || this.isTyping) {
            return;
        }

        this.addChatMessage(message, 'user');
        chatInput.value = '';

        this.isTyping = true;
        this.showThinkingIndicator();

        try {
            const response = await fetch(`${API_BASE_URL}/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: message
                })
            });

            const result = await response.json();
            this.hideThinkingIndicator();
            
            await this.typewriterEffect(result.ai_response);
        } catch (error) {
            console.warn('聊天API调用失败，使用模拟回复:', error);
            this.hideThinkingIndicator();
            
            const mockResponse = this.getMockAIResponse(message);
            await this.typewriterEffect(mockResponse);
        }

        this.isTyping = false;
    }

    getMockAIResponse(userMessage) {
        const lowerMessage = userMessage.toLowerCase();
        
        if (lowerMessage.includes('推荐') || lowerMessage.includes('recommend')) {
            if (lowerMessage.includes('黑魔法')) {
                return "啊，对黑魔法防御感兴趣的年轻魔法师！我推荐你阅读：\n\n📚 《黑魔法：自卫指南》 - 昆丁·特林布\n📚 《黑暗力量：自卫指南》 - 昆丁·特林布（高级）\n\n这些书籍将教你如何识别和防御各种黑魔法。记住：知识是你最好的防御！🪄";
            }
            if (lowerMessage.includes('魔药')) {
                return "对魔药感兴趣吗？我推荐这些优秀的魔药书籍：\n\n📚 《魔法药剂与药水》 - 阿森尼·吉格（适合初学者）\n📚 《高级魔药制作》 - 利巴修·波拉奇（高级）\n\n魔药制作需要耐心和精准，但一旦掌握，将是强大的魔法技能！🧪";
            }
            return "作为霍格沃茨图书馆的魔法顾问，我为你推荐这些经典魔法书籍：\n\n📚 《标准咒语·初级》 - 米兰达·戈沙克\n📚 《神奇动物在哪里》 - 纽特·斯卡曼德\n📚 《魔法药剂与药水》 - 阿森尼·吉格\n📚 《黑魔法：自卫指南》 - 昆丁·特林布\n\n这些都是魔法世界的必读之作！你对哪个领域特别感兴趣呢？✨";
        }
        
        if (lowerMessage.includes('初学者') || lowerMessage.includes('beginner')) {
            return "啊，魔法世界的新学徒！欢迎来到霍格沃茨图书馆。🎓\n\n对于初学者，我特别推荐以下书籍：\n\n📚 《标准咒语·初级》\n📚 《魔法药剂与药水》\n📚 《神奇动物在哪里》\n\n这些书籍从基础开始，循序渐进地教授魔法知识。记住：每一位伟大的魔法师都始于初学者！✨\n\n你想从哪一门课程开始呢？";
        }
        
        if (lowerMessage.includes('黑魔法')) {
            return "关于黑魔法，我必须提醒你：知识是力量，但必须负责任地使用。⚠️\n\n在霍格沃茨图书馆，我们提供关于黑魔法防御的书籍：\n\n📚 《黑魔法：自卫指南》 - 昆丁·特林布\n📚 《黑暗力量：自卫指南》 - 昆丁·特林布\n\n这些书籍教授如何识别、理解和防御黑魔法，而不是如何使用它们。记住：真正的力量来自于正义和智慧！🪄";
        }
        
        if (lowerMessage.includes('稀有')) {
            return "啊，对稀有魔法书籍感兴趣！在霍格沃茨图书馆，我们珍藏着一些特别珍贵的书籍：📚\n\n✨ 稀有书籍收藏：\n\n📚 《高级魔药制作》\n📚 《诗翁彼豆故事集》\n📚 《黑暗力量：自卫指南》\n📚 《妖怪们的妖怪书》\n📚 《标准咒语·高级》\n\n这些书籍由于其内容的特殊性或稀少的副本数量，被列为稀有书籍。借阅稀有书籍可能需要特别的许可，库存也有限。\n\n你对哪一本特别感兴趣呢？我可以帮你查询当前的可借阅状态！🪄";
        }
        
        if (lowerMessage.includes('你好') || lowerMessage.includes('hello') || lowerMessage.includes('hi')) {
            return "欢迎来到霍格沃茨图书馆，年轻的魔法师！✨🪄\n\n我是这里的魔法顾问，可以帮你：\n\n📚 推荐魔法书籍\n❓ 解答书籍相关问题\n🔍 帮助你找到需要的资料\n💡 提供学习建议\n\n你想了解什么呢？告诉我，我会尽力帮助你！🌟";
        }
        
        if (lowerMessage.includes('谢谢') || lowerMessage.includes('thank')) {
            return "不用客气，年轻的魔法师！我很乐意为你提供帮助。如果还有其他问题，随时问我。✨";
        }
        
        return "我理解你问的是关于魔法的问题。作为霍格沃茨图书馆的魔法顾问，我可以帮你：\n\n📚 推荐魔法书籍\n❓ 解答书籍相关问题\n🔍 帮助你找到需要的资料\n\n你可以问我：\n- '推荐一些魔药书'\n- '这本书适合初学者吗？'\n- '有哪些稀有书籍？'\n- '黑魔法方面有什么书？'\n\n或者直接告诉我你感兴趣的主题，我来为你推荐合适的书籍！🪄✨";
    }

    addChatMessage(content, type, animate = true) {
        const chatMessages = document.getElementById('chatMessages');
        if (!chatMessages) return null;
        
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}-message`;

        const avatar = type === 'ai' ? '🧙‍♂️' : '🧑‍🎓';
        
        messageDiv.innerHTML = `
            <div class="message-avatar">${avatar}</div>
            <div class="message-content">
                <div class="${animate ? '' : ''}">${content}</div>
            </div>
        `;

        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;

        return messageDiv.querySelector('.message-content > div');
    }

    showThinkingIndicator() {
        const chatMessages = document.getElementById('chatMessages');
        if (!chatMessages) return;
        
        const indicatorDiv = document.createElement('div');
        indicatorDiv.className = 'message ai-message';
        indicatorDiv.id = 'thinkingIndicator';
        
        indicatorDiv.innerHTML = `
            <div class="message-avatar">🧙‍♂️</div>
            <div class="message-content">
                <div class="thinking-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
                <div style="font-size: 0.85rem; color: var(--text-secondary); margin-top: 0.5rem;">思考中...</div>
            </div>
        `;

        chatMessages.appendChild(indicatorDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    hideThinkingIndicator() {
        const indicator = document.getElementById('thinkingIndicator');
        if (indicator) {
            indicator.remove();
        }
    }

    async typewriterEffect(text) {
        const messageElement = this.addChatMessage('', 'ai', false);
        if (!messageElement) return;
        
        const chatMessages = document.getElementById('chatMessages');
        
        const lines = text.split('\n');
        let currentText = '';
        
        for (let line of lines) {
            for (let i = 0; i < line.length; i++) {
                currentText += line[i];
                messageElement.innerHTML = currentText.replace(/\n/g, '<br>');
                if (chatMessages) {
                    chatMessages.scrollTop = chatMessages.scrollHeight;
                }
                await this.delay(20);
            }
            currentText += '\n';
            messageElement.innerHTML = currentText.replace(/\n/g, '<br>');
            await this.delay(100);
        }
    }

    delay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }

    showNotification(message, type = 'success') {
        const container = document.getElementById('notificationContainer');
        if (!container) {
            console.log(`📢 通知 [${type}]: ${message}`);
            return;
        }
        
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;

        const icon = type === 'success' ? '✨' : '⚠️';

        notification.innerHTML = `
            <div class="notification-icon">${icon}</div>
            <div class="notification-content">${message}</div>
        `;

        container.appendChild(notification);

        setTimeout(() => {
            notification.style.animation = 'notification-slide-out 0.3s ease-in forwards';
            setTimeout(() => {
                notification.remove();
            }, 300);
        }, 4000);
    }
}

console.log('🧙 霍格沃茨图书馆系统脚本已加载');

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        console.log('📜 DOMContentLoaded 事件触发');
        const app = new HogwartsLibraryApp();
        app.initialize();
    });
} else {
    console.log('📜 DOM 已就绪，立即初始化');
    const app = new HogwartsLibraryApp();
    app.initialize();
}
