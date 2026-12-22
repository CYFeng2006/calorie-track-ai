"""
食物营养数据库
==============
常见食物的营养成分数据（每100g可食用部分）
数据来源：中国食物成分表（简化版），用于演示和学习目的

字段说明：
- calories: 热量（千卡/kcal）
- protein: 蛋白质（克）
- carbs: 碳水化合物（克）
- fat: 脂肪（克）
- category: 食物类别
"""

FOOD_DATABASE = {
    # ===== 主食类 =====
    "米饭": {"calories": 116, "protein": 2.6, "carbs": 25.9, "fat": 0.3, "category": "主食"},
    "白米饭": {"calories": 116, "protein": 2.6, "carbs": 25.9, "fat": 0.3, "category": "主食"},
    "糙米饭": {"calories": 123, "protein": 2.6, "carbs": 25.6, "fat": 1.0, "category": "主食"},
    "杂粮饭": {"calories": 120, "protein": 4.0, "carbs": 24.0, "fat": 1.2, "category": "主食"},
    "馒头": {"calories": 223, "protein": 7.0, "carbs": 47.0, "fat": 1.1, "category": "主食"},
    "花卷": {"calories": 210, "protein": 6.5, "carbs": 44.0, "fat": 1.5, "category": "主食"},
    "包子": {"calories": 227, "protein": 8.8, "carbs": 35.0, "fat": 6.8, "category": "主食"},
    "小笼包": {"calories": 230, "protein": 9.0, "carbs": 32.0, "fat": 7.5, "category": "主食"},
    "饺子": {"calories": 253, "protein": 8.5, "carbs": 32.0, "fat": 10.0, "category": "主食"},
    "面条": {"calories": 109, "protein": 3.9, "carbs": 22.0, "fat": 0.5, "category": "主食"},
    "拉面": {"calories": 110, "protein": 4.0, "carbs": 22.0, "fat": 0.6, "category": "主食"},
    "牛肉面": {"calories": 120, "protein": 8.0, "carbs": 20.0, "fat": 3.0, "category": "主食"},
    "方便面": {"calories": 473, "protein": 9.5, "carbs": 62.0, "fat": 21.1, "category": "主食"},
    "螺蛳粉": {"calories": 130, "protein": 4.5, "carbs": 22.0, "fat": 3.0, "category": "主食"},
    "米线": {"calories": 92, "protein": 3.0, "carbs": 19.0, "fat": 0.5, "category": "主食"},
    "面包": {"calories": 312, "protein": 8.3, "carbs": 58.6, "fat": 5.1, "category": "主食"},
    "全麦面包": {"calories": 250, "protein": 9.0, "carbs": 49.0, "fat": 3.5, "category": "主食"},
    "吐司": {"calories": 280, "protein": 8.0, "carbs": 52.0, "fat": 4.5, "category": "主食"},
    "煎饼": {"calories": 359, "protein": 6.0, "carbs": 55.0, "fat": 12.0, "category": "主食"},
    "煎饼果子": {"calories": 180, "protein": 6.0, "carbs": 28.0, "fat": 5.5, "category": "主食"},
    "手抓饼": {"calories": 300, "protein": 5.5, "carbs": 42.0, "fat": 12.0, "category": "主食"},
    "粥": {"calories": 46, "protein": 1.1, "carbs": 9.9, "fat": 0.3, "category": "主食"},
    "小米粥": {"calories": 46, "protein": 1.4, "carbs": 9.8, "fat": 0.2, "category": "主食"},
    "白粥": {"calories": 46, "protein": 1.1, "carbs": 9.9, "fat": 0.3, "category": "主食"},
    "皮蛋瘦肉粥": {"calories": 60, "protein": 3.0, "carbs": 10.0, "fat": 1.0, "category": "主食"},
    "燕麦": {"calories": 377, "protein": 15.0, "carbs": 66.9, "fat": 6.7, "category": "主食"},
    "红薯": {"calories": 86, "protein": 1.6, "carbs": 20.1, "fat": 0.1, "category": "主食"},
    "紫薯": {"calories": 80, "protein": 1.5, "carbs": 18.0, "fat": 0.1, "category": "主食"},
    "玉米": {"calories": 112, "protein": 4.0, "carbs": 22.8, "fat": 1.2, "category": "主食"},
    "糯米饭": {"calories": 116, "protein": 2.4, "carbs": 26.0, "fat": 0.3, "category": "主食"},
    "三明治": {"calories": 280, "protein": 12.0, "carbs": 30.0, "fat": 12.0, "category": "主食"},
    "汉堡": {"calories": 295, "protein": 15.0, "carbs": 25.0, "fat": 15.0, "category": "主食"},
    "披萨": {"calories": 266, "protein": 11.0, "carbs": 33.0, "fat": 10.0, "category": "主食"},
    "肉夹馍": {"calories": 250, "protein": 12.0, "carbs": 28.0, "fat": 10.0, "category": "主食"},
    "饭团": {"calories": 150, "protein": 4.0, "carbs": 30.0, "fat": 2.0, "category": "主食"},
    "烧麦": {"calories": 220, "protein": 7.0, "carbs": 35.0, "fat": 6.0, "category": "主食"},
    "馄饨": {"calories": 120, "protein": 5.0, "carbs": 18.0, "fat": 3.5, "category": "主食"},
    "豆浆油条": {"calories": 200, "protein": 5.0, "carbs": 28.0, "fat": 8.0, "category": "主食"},

    # ===== 肉类/蛋/海鲜 =====
    "鸡胸肉": {"calories": 133, "protein": 19.4, "carbs": 2.5, "fat": 5.0, "category": "肉类"},
    "鸡腿": {"calories": 181, "protein": 16.0, "carbs": 0, "fat": 13.0, "category": "肉类"},
    "鸡翅": {"calories": 194, "protein": 17.4, "carbs": 4.6, "fat": 11.8, "category": "肉类"},
    "鸡排": {"calories": 180, "protein": 22.0, "carbs": 5.0, "fat": 8.0, "category": "肉类"},
    "炸鸡排": {"calories": 290, "protein": 18.0, "carbs": 18.0, "fat": 17.0, "category": "肉类"},
    "香煎鸡排": {"calories": 190, "protein": 22.0, "carbs": 5.0, "fat": 9.0, "category": "肉类"},
    "脆皮鸡排": {"calories": 300, "protein": 18.0, "carbs": 20.0, "fat": 18.0, "category": "肉类"},
    "大鸡排": {"calories": 280, "protein": 20.0, "carbs": 15.0, "fat": 17.0, "category": "肉类"},
    "奥尔良鸡排": {"calories": 175, "protein": 22.0, "carbs": 4.0, "fat": 7.5, "category": "肉类"},
    "鸡肉": {"calories": 167, "protein": 19.3, "carbs": 1.3, "fat": 9.4, "category": "肉类"},
    "牛肉": {"calories": 125, "protein": 19.9, "carbs": 2.0, "fat": 4.2, "category": "肉类"},
    "牛排": {"calories": 250, "protein": 26.0, "carbs": 0, "fat": 15.0, "category": "肉类"},
    "猪肉": {"calories": 395, "protein": 13.2, "carbs": 2.4, "fat": 37.0, "category": "肉类"},
    "瘦肉": {"calories": 143, "protein": 20.3, "carbs": 1.5, "fat": 6.2, "category": "肉类"},
    "五花肉": {"calories": 508, "protein": 9.5, "carbs": 0, "fat": 52.0, "category": "肉类"},
    "羊肉": {"calories": 203, "protein": 19.0, "carbs": 0, "fat": 14.1, "category": "肉类"},
    "鸭肉": {"calories": 240, "protein": 15.5, "carbs": 0.2, "fat": 19.7, "category": "肉类"},
    "烤鸭": {"calories": 430, "protein": 16.0, "carbs": 6.0, "fat": 38.0, "category": "肉类"},
    "培根": {"calories": 541, "protein": 22.3, "carbs": 2.0, "fat": 47.0, "category": "肉类"},
    "香肠": {"calories": 508, "protein": 24.1, "carbs": 11.2, "fat": 40.7, "category": "肉类"},
    "火腿": {"calories": 330, "protein": 16.0, "carbs": 5.0, "fat": 28.0, "category": "肉类"},
    "午餐肉": {"calories": 260, "protein": 10.0, "carbs": 8.0, "fat": 22.0, "category": "肉类"},
    "鱼": {"calories": 113, "protein": 18.6, "carbs": 0, "fat": 4.3, "category": "肉类"},
    "三文鱼": {"calories": 139, "protein": 17.2, "carbs": 0, "fat": 7.8, "category": "肉类"},
    "草鱼": {"calories": 113, "protein": 16.6, "carbs": 0, "fat": 5.2, "category": "肉类"},
    "鲈鱼": {"calories": 105, "protein": 18.6, "carbs": 0, "fat": 3.4, "category": "肉类"},
    "虾": {"calories": 93, "protein": 18.6, "carbs": 2.8, "fat": 0.8, "category": "肉类"},
    "基围虾": {"calories": 100, "protein": 18.0, "carbs": 3.0, "fat": 1.5, "category": "肉类"},
    "小龙虾": {"calories": 93, "protein": 14.8, "carbs": 0, "fat": 3.8, "category": "肉类"},
    "螃蟹": {"calories": 103, "protein": 17.5, "carbs": 2.3, "fat": 2.6, "category": "肉类"},
    "鸡蛋": {"calories": 144, "protein": 13.3, "carbs": 2.8, "fat": 8.8, "category": "肉类"},
    "煎蛋": {"calories": 175, "protein": 12.0, "carbs": 2.0, "fat": 13.0, "category": "肉类"},
    "水煮蛋": {"calories": 144, "protein": 13.3, "carbs": 2.8, "fat": 8.8, "category": "肉类"},
    "茶叶蛋": {"calories": 140, "protein": 13.0, "carbs": 3.0, "fat": 8.5, "category": "肉类"},
    "咸鸭蛋": {"calories": 190, "protein": 12.7, "carbs": 6.3, "fat": 12.7, "category": "肉类"},
    "鹌鹑蛋": {"calories": 160, "protein": 12.8, "carbs": 2.1, "fat": 11.1, "category": "肉类"},
    "豆腐": {"calories": 81, "protein": 8.1, "carbs": 3.8, "fat": 3.7, "category": "肉类"},
    "煎豆腐": {"calories": 120, "protein": 7.0, "carbs": 4.0, "fat": 8.0, "category": "肉类"},
    "腐竹": {"calories": 459, "protein": 44.6, "carbs": 22.3, "fat": 21.7, "category": "肉类"},
    "鱿鱼": {"calories": 84, "protein": 17.0, "carbs": 0, "fat": 1.4, "category": "肉类"},
    "花甲": {"calories": 45, "protein": 7.7, "carbs": 2.2, "fat": 0.6, "category": "肉类"},

    # ===== 蔬菜类 =====
    "西兰花": {"calories": 36, "protein": 4.1, "carbs": 4.3, "fat": 0.6, "category": "蔬菜"},
    "菜花": {"calories": 24, "protein": 2.1, "carbs": 4.6, "fat": 0.2, "category": "蔬菜"},
    "白菜": {"calories": 17, "protein": 1.5, "carbs": 3.2, "fat": 0.1, "category": "蔬菜"},
    "生菜": {"calories": 15, "protein": 1.4, "carbs": 2.1, "fat": 0.2, "category": "蔬菜"},
    "菠菜": {"calories": 28, "protein": 2.6, "carbs": 4.5, "fat": 0.3, "category": "蔬菜"},
    "黄瓜": {"calories": 16, "protein": 0.8, "carbs": 2.9, "fat": 0.2, "category": "蔬菜"},
    "西红柿": {"calories": 20, "protein": 0.9, "carbs": 4.0, "fat": 0.2, "category": "蔬菜"},
    "番茄": {"calories": 20, "protein": 0.9, "carbs": 4.0, "fat": 0.2, "category": "蔬菜"},
    "胡萝卜": {"calories": 37, "protein": 1.0, "carbs": 8.8, "fat": 0.2, "category": "蔬菜"},
    "土豆": {"calories": 77, "protein": 2.0, "carbs": 17.2, "fat": 0.1, "category": "蔬菜"},
    "马铃薯": {"calories": 77, "protein": 2.0, "carbs": 17.2, "fat": 0.1, "category": "蔬菜"},
    "茄子": {"calories": 23, "protein": 1.1, "carbs": 5.4, "fat": 0.2, "category": "蔬菜"},
    "青椒": {"calories": 22, "protein": 1.0, "carbs": 5.4, "fat": 0.2, "category": "蔬菜"},
    "豆角": {"calories": 30, "protein": 2.5, "carbs": 5.9, "fat": 0.2, "category": "蔬菜"},
    "四季豆": {"calories": 30, "protein": 2.5, "carbs": 5.9, "fat": 0.2, "category": "蔬菜"},
    "豌豆": {"calories": 105, "protein": 7.4, "carbs": 21.2, "fat": 0.3, "category": "蔬菜"},
    "玉米棒": {"calories": 112, "protein": 4.0, "carbs": 22.8, "fat": 1.2, "category": "蔬菜"},
    "蘑菇": {"calories": 24, "protein": 2.7, "carbs": 4.1, "fat": 0.1, "category": "蔬菜"},
    "香菇": {"calories": 26, "protein": 2.2, "carbs": 5.2, "fat": 0.3, "category": "蔬菜"},
    "金针菇": {"calories": 26, "protein": 2.4, "carbs": 6.0, "fat": 0.4, "category": "蔬菜"},
    "海带": {"calories": 12, "protein": 1.2, "carbs": 2.1, "fat": 0.1, "category": "蔬菜"},
    "紫菜": {"calories": 207, "protein": 26.7, "carbs": 44.1, "fat": 1.1, "category": "蔬菜"},
    "洋葱": {"calories": 40, "protein": 1.1, "carbs": 9.3, "fat": 0.2, "category": "蔬菜"},
    "大蒜": {"calories": 126, "protein": 4.5, "carbs": 27.6, "fat": 0.2, "category": "蔬菜"},
    "姜": {"calories": 46, "protein": 1.3, "carbs": 10.3, "fat": 0.6, "category": "蔬菜"},
    "辣椒": {"calories": 32, "protein": 1.3, "carbs": 7.0, "fat": 0.3, "category": "蔬菜"},
    "韭菜": {"calories": 26, "protein": 2.4, "carbs": 4.6, "fat": 0.4, "category": "蔬菜"},
    "芹菜": {"calories": 16, "protein": 0.8, "carbs": 3.9, "fat": 0.1, "category": "蔬菜"},
    "南瓜": {"calories": 22, "protein": 0.7, "carbs": 5.3, "fat": 0.1, "category": "蔬菜"},
    "冬瓜": {"calories": 12, "protein": 0.4, "carbs": 2.6, "fat": 0.2, "category": "蔬菜"},
    "莲藕": {"calories": 73, "protein": 1.9, "carbs": 16.4, "fat": 0.2, "category": "蔬菜"},
    "山药": {"calories": 57, "protein": 1.9, "carbs": 12.4, "fat": 0.2, "category": "蔬菜"},
    "芦笋": {"calories": 22, "protein": 2.6, "carbs": 4.9, "fat": 0.1, "category": "蔬菜"},
    "娃娃菜": {"calories": 15, "protein": 1.5, "carbs": 2.5, "fat": 0.1, "category": "蔬菜"},
    "小白菜": {"calories": 15, "protein": 1.5, "carbs": 2.7, "fat": 0.1, "category": "蔬菜"},
    "油麦菜": {"calories": 20, "protein": 1.4, "carbs": 3.5, "fat": 0.3, "category": "蔬菜"},
    "空心菜": {"calories": 20, "protein": 2.2, "carbs": 3.6, "fat": 0.3, "category": "蔬菜"},
    "秋葵": {"calories": 37, "protein": 2.0, "carbs": 7.0, "fat": 0.1, "category": "蔬菜"},

    # ===== 水果类 =====
    "苹果": {"calories": 54, "protein": 0.2, "carbs": 13.5, "fat": 0.2, "category": "水果"},
    "香蕉": {"calories": 93, "protein": 1.4, "carbs": 22.0, "fat": 0.2, "category": "水果"},
    "橙子": {"calories": 48, "protein": 0.8, "carbs": 11.1, "fat": 0.2, "category": "水果"},
    "橘子": {"calories": 51, "protein": 0.7, "carbs": 11.9, "fat": 0.2, "category": "水果"},
    "葡萄": {"calories": 44, "protein": 0.5, "carbs": 10.3, "fat": 0.2, "category": "水果"},
    "提子": {"calories": 44, "protein": 0.5, "carbs": 10.3, "fat": 0.2, "category": "水果"},
    "西瓜": {"calories": 25, "protein": 0.6, "carbs": 5.8, "fat": 0.1, "category": "水果"},
    "草莓": {"calories": 32, "protein": 1.0, "carbs": 7.1, "fat": 0.2, "category": "水果"},
    "蓝莓": {"calories": 57, "protein": 0.7, "carbs": 14.5, "fat": 0.3, "category": "水果"},
    "芒果": {"calories": 32, "protein": 0.6, "carbs": 8.3, "fat": 0.2, "category": "水果"},
    "菠萝": {"calories": 44, "protein": 0.5, "carbs": 10.8, "fat": 0.1, "category": "水果"},
    "凤梨": {"calories": 44, "protein": 0.5, "carbs": 10.8, "fat": 0.1, "category": "水果"},
    "梨": {"calories": 44, "protein": 0.4, "carbs": 11.0, "fat": 0.2, "category": "水果"},
    "桃子": {"calories": 48, "protein": 0.9, "carbs": 12.2, "fat": 0.1, "category": "水果"},
    "猕猴桃": {"calories": 61, "protein": 0.8, "carbs": 14.5, "fat": 0.6, "category": "水果"},
    "奇异果": {"calories": 61, "protein": 0.8, "carbs": 14.5, "fat": 0.6, "category": "水果"},
    "火龙果": {"calories": 51, "protein": 1.1, "carbs": 13.3, "fat": 0.2, "category": "水果"},
    "榴莲": {"calories": 147, "protein": 2.6, "carbs": 28.3, "fat": 3.3, "category": "水果"},
    "牛油果": {"calories": 160, "protein": 2.0, "carbs": 9.0, "fat": 15.0, "category": "水果"},
    "樱桃": {"calories": 46, "protein": 1.1, "carbs": 10.2, "fat": 0.2, "category": "水果"},
    "车厘子": {"calories": 46, "protein": 1.1, "carbs": 10.2, "fat": 0.2, "category": "水果"},
    "柠檬": {"calories": 35, "protein": 1.1, "carbs": 6.2, "fat": 1.2, "category": "水果"},
    "柚子": {"calories": 42, "protein": 0.8, "carbs": 9.5, "fat": 0.2, "category": "水果"},
    "石榴": {"calories": 63, "protein": 1.6, "carbs": 18.5, "fat": 0.2, "category": "水果"},
    "柿子": {"calories": 74, "protein": 0.7, "carbs": 18.5, "fat": 0.1, "category": "水果"},
    "荔枝": {"calories": 70, "protein": 0.9, "carbs": 16.6, "fat": 0.2, "category": "水果"},
    "龙眼": {"calories": 71, "protein": 1.2, "carbs": 16.6, "fat": 0.1, "category": "水果"},
    "椰子": {"calories": 231, "protein": 4.0, "carbs": 25.0, "fat": 12.0, "category": "水果"},
    "哈密瓜": {"calories": 34, "protein": 0.5, "carbs": 7.7, "fat": 0.1, "category": "水果"},
    "木瓜": {"calories": 29, "protein": 0.4, "carbs": 7.0, "fat": 0.1, "category": "水果"},
    "山竹": {"calories": 67, "protein": 0.4, "carbs": 18.0, "fat": 0.2, "category": "水果"},
    "百香果": {"calories": 97, "protein": 2.2, "carbs": 23.4, "fat": 0.7, "category": "水果"},

    # ===== 零食/甜品/奶制品 =====
    "薯片": {"calories": 552, "protein": 6.6, "carbs": 52.0, "fat": 35.0, "category": "零食"},
    "辣条": {"calories": 350, "protein": 8.0, "carbs": 45.0, "fat": 15.0, "category": "零食"},
    "巧克力": {"calories": 586, "protein": 4.3, "carbs": 53.4, "fat": 40.1, "category": "零食"},
    "饼干": {"calories": 433, "protein": 9.0, "carbs": 72.0, "fat": 12.7, "category": "零食"},
    "奥利奥": {"calories": 480, "protein": 5.0, "carbs": 65.0, "fat": 22.0, "category": "零食"},
    "蛋糕": {"calories": 347, "protein": 7.2, "carbs": 67.8, "fat": 5.7, "category": "零食"},
    "芝士蛋糕": {"calories": 320, "protein": 6.5, "carbs": 28.0, "fat": 20.0, "category": "零食"},
    "奶油蛋糕": {"calories": 380, "protein": 6.0, "carbs": 52.0, "fat": 18.0, "category": "零食"},
    "面包蛋糕": {"calories": 350, "protein": 7.0, "carbs": 50.0, "fat": 14.0, "category": "零食"},
    "冰淇淋": {"calories": 207, "protein": 3.5, "carbs": 24.0, "fat": 10.6, "category": "零食"},
    "冰激凌": {"calories": 207, "protein": 3.5, "carbs": 24.0, "fat": 10.6, "category": "零食"},
    "糖果": {"calories": 400, "protein": 0, "carbs": 98.0, "fat": 0.2, "category": "零食"},
    "坚果": {"calories": 600, "protein": 20.0, "carbs": 20.0, "fat": 50.0, "category": "零食"},
    "花生": {"calories": 563, "protein": 24.8, "carbs": 16.1, "fat": 44.3, "category": "零食"},
    "瓜子": {"calories": 580, "protein": 20.0, "carbs": 15.0, "fat": 50.0, "category": "零食"},
    "核桃": {"calories": 646, "protein": 14.9, "carbs": 9.6, "fat": 58.8, "category": "零食"},
    "杏仁": {"calories": 578, "protein": 22.5, "carbs": 23.0, "fat": 50.6, "category": "零食"},
    "腰果": {"calories": 552, "protein": 18.0, "carbs": 24.0, "fat": 44.0, "category": "零食"},
    "酸奶": {"calories": 72, "protein": 2.5, "carbs": 9.3, "fat": 2.7, "category": "零食"},
    "希腊酸奶": {"calories": 97, "protein": 10.0, "carbs": 3.6, "fat": 4.0, "category": "零食"},
    "老酸奶": {"calories": 85, "protein": 3.0, "carbs": 10.0, "fat": 3.5, "category": "零食"},
    "牛奶": {"calories": 54, "protein": 3.0, "carbs": 3.4, "fat": 3.2, "category": "零食"},
    "纯牛奶": {"calories": 54, "protein": 3.0, "carbs": 3.4, "fat": 3.2, "category": "零食"},
    "豆奶": {"calories": 30, "protein": 2.5, "carbs": 1.5, "fat": 1.5, "category": "零食"},
    "奶酪": {"calories": 328, "protein": 25.7, "carbs": 3.5, "fat": 23.5, "category": "零食"},
    "芝士": {"calories": 328, "protein": 25.7, "carbs": 3.5, "fat": 23.5, "category": "零食"},
    "果冻": {"calories": 70, "protein": 0, "carbs": 17.0, "fat": 0, "category": "零食"},
    "布丁": {"calories": 110, "protein": 2.5, "carbs": 18.0, "fat": 3.5, "category": "零食"},
    "蛋黄派": {"calories": 420, "protein": 5.0, "carbs": 55.0, "fat": 20.0, "category": "零食"},
    "泡芙": {"calories": 380, "protein": 6.0, "carbs": 42.0, "fat": 21.0, "category": "零食"},

    # ===== 饮料 =====
    "可乐": {"calories": 43, "protein": 0, "carbs": 10.6, "fat": 0, "category": "饮料"},
    "雪碧": {"calories": 43, "protein": 0, "carbs": 10.6, "fat": 0, "category": "饮料"},
    "果汁": {"calories": 45, "protein": 0.5, "carbs": 10.5, "fat": 0.1, "category": "饮料"},
    "橙汁": {"calories": 45, "protein": 0.7, "carbs": 10.5, "fat": 0.1, "category": "饮料"},
    "苹果汁": {"calories": 46, "protein": 0.1, "carbs": 11.0, "fat": 0.1, "category": "饮料"},
    "奶茶": {"calories": 95, "protein": 1.5, "carbs": 15.0, "fat": 3.5, "category": "饮料"},
    "珍珠奶茶": {"calories": 120, "protein": 1.5, "carbs": 22.0, "fat": 3.5, "category": "饮料"},
    "喜茶": {"calories": 150, "protein": 1.5, "carbs": 25.0, "fat": 5.0, "category": "饮料"},
    "奈雪": {"calories": 140, "protein": 1.5, "carbs": 24.0, "fat": 4.5, "category": "饮料"},
    "咖啡": {"calories": 2, "protein": 0.2, "carbs": 0, "fat": 0, "category": "饮料"},
    "美式咖啡": {"calories": 5, "protein": 0.3, "carbs": 0, "fat": 0, "category": "饮料"},
    "拿铁": {"calories": 75, "protein": 4.0, "carbs": 6.0, "fat": 4.0, "category": "饮料"},
    "卡布奇诺": {"calories": 80, "protein": 4.0, "carbs": 6.0, "fat": 4.5, "category": "饮料"},
    "瑞幸": {"calories": 100, "protein": 3.0, "carbs": 12.0, "fat": 4.5, "category": "饮料"},
    "星巴克": {"calories": 120, "protein": 3.5, "carbs": 15.0, "fat": 5.0, "category": "饮料"},
    "啤酒": {"calories": 43, "protein": 0.4, "carbs": 3.6, "fat": 0, "category": "饮料"},
    "奶茶（全糖）": {"calories": 140, "protein": 1.5, "carbs": 25.0, "fat": 4.0, "category": "饮料"},
    "奶茶（半糖）": {"calories": 90, "protein": 1.5, "carbs": 15.0, "fat": 3.0, "category": "饮料"},
    "茶": {"calories": 1, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "绿茶": {"calories": 1, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "红茶": {"calories": 1, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "矿泉水": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "白开水": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "柠檬水": {"calories": 15, "protein": 0.1, "carbs": 3.5, "fat": 0, "category": "饮料"},
    "运动饮料": {"calories": 25, "protein": 0, "carbs": 6.0, "fat": 0, "category": "饮料"},
    "红牛": {"calories": 56, "protein": 0, "carbs": 13.0, "fat": 0, "category": "饮料"},

    # ===== 中餐菜品 =====
    "宫保鸡丁": {"calories": 178, "protein": 15.0, "carbs": 8.0, "fat": 10.0, "category": "菜品"},
    "鱼香肉丝": {"calories": 165, "protein": 12.0, "carbs": 10.0, "fat": 9.0, "category": "菜品"},
    "糖醋里脊": {"calories": 270, "protein": 15.0, "carbs": 25.0, "fat": 12.0, "category": "菜品"},
    "西红柿炒鸡蛋": {"calories": 100, "protein": 6.0, "carbs": 5.0, "fat": 7.0, "category": "菜品"},
    "番茄炒蛋": {"calories": 100, "protein": 6.0, "carbs": 5.0, "fat": 7.0, "category": "菜品"},
    "青椒肉丝": {"calories": 125, "protein": 10.0, "carbs": 6.0, "fat": 7.0, "category": "菜品"},
    "炒青菜": {"calories": 50, "protein": 2.0, "carbs": 4.0, "fat": 3.0, "category": "菜品"},
    "蒜蓉西兰花": {"calories": 60, "protein": 3.0, "carbs": 5.0, "fat": 4.0, "category": "菜品"},
    "地三鲜": {"calories": 160, "protein": 3.0, "carbs": 15.0, "fat": 10.0, "category": "菜品"},
    "回锅肉": {"calories": 350, "protein": 15.0, "carbs": 8.0, "fat": 28.0, "category": "菜品"},
    "水煮鱼": {"calories": 180, "protein": 18.0, "carbs": 3.0, "fat": 11.0, "category": "菜品"},
    "酸菜鱼": {"calories": 120, "protein": 15.0, "carbs": 5.0, "fat": 5.0, "category": "菜品"},
    "剁椒鱼头": {"calories": 130, "protein": 15.0, "carbs": 4.0, "fat": 6.0, "category": "菜品"},
    "土豆丝": {"calories": 100, "protein": 2.0, "carbs": 18.0, "fat": 3.0, "category": "菜品"},
    "酸辣土豆丝": {"calories": 100, "protein": 2.0, "carbs": 18.0, "fat": 3.0, "category": "菜品"},
    "炒饭": {"calories": 170, "protein": 5.0, "carbs": 25.0, "fat": 6.0, "category": "菜品"},
    "蛋炒饭": {"calories": 170, "protein": 6.0, "carbs": 25.0, "fat": 6.0, "category": "菜品"},
    "扬州炒饭": {"calories": 180, "protein": 6.0, "carbs": 28.0, "fat": 6.0, "category": "菜品"},
    "炒面": {"calories": 155, "protein": 4.0, "carbs": 25.0, "fat": 5.0, "category": "菜品"},
    "干炒牛河": {"calories": 180, "protein": 6.0, "carbs": 28.0, "fat": 6.0, "category": "菜品"},
    "火锅": {"calories": 200, "protein": 15.0, "carbs": 10.0, "fat": 12.0, "category": "菜品"},
    "麻辣烫": {"calories": 120, "protein": 6.0, "carbs": 12.0, "fat": 6.0, "category": "菜品"},
    "烧烤": {"calories": 250, "protein": 20.0, "carbs": 5.0, "fat": 17.0, "category": "菜品"},
    "寿司": {"calories": 150, "protein": 6.0, "carbs": 20.0, "fat": 5.0, "category": "菜品"},
    "沙拉": {"calories": 50, "protein": 2.0, "carbs": 6.0, "fat": 2.5, "category": "菜品"},
    "蔬菜沙拉": {"calories": 50, "protein": 2.0, "carbs": 6.0, "fat": 2.5, "category": "菜品"},
    "炸鸡": {"calories": 290, "protein": 20.0, "carbs": 15.0, "fat": 18.0, "category": "菜品"},
    "肯德基": {"calories": 280, "protein": 18.0, "carbs": 18.0, "fat": 16.0, "category": "菜品"},
    "麦当劳": {"calories": 290, "protein": 18.0, "carbs": 20.0, "fat": 17.0, "category": "菜品"},
    "薯条": {"calories": 312, "protein": 3.5, "carbs": 42.0, "fat": 15.0, "category": "菜品"},
    "盖浇饭": {"calories": 160, "protein": 8.0, "carbs": 22.0, "fat": 5.0, "category": "菜品"},
    "便当": {"calories": 170, "protein": 10.0, "carbs": 22.0, "fat": 6.0, "category": "菜品"},
    "轻食": {"calories": 80, "protein": 8.0, "carbs": 10.0, "fat": 3.0, "category": "菜品"},
    "减脂餐": {"calories": 90, "protein": 12.0, "carbs": 8.0, "fat": 3.0, "category": "菜品"},
    "轻食沙拉": {"calories": 60, "protein": 6.0, "carbs": 8.0, "fat": 2.0, "category": "菜品"},
    "烤冷面": {"calories": 220, "protein": 6.0, "carbs": 28.0, "fat": 10.0, "category": "菜品"},
    "章鱼小丸子": {"calories": 180, "protein": 5.0, "carbs": 25.0, "fat": 7.0, "category": "菜品"},
    "臭豆腐": {"calories": 180, "protein": 8.0, "carbs": 15.0, "fat": 10.0, "category": "菜品"},
    "烤红薯": {"calories": 90, "protein": 1.5, "carbs": 21.0, "fat": 0.2, "category": "菜品"},
    "烤玉米": {"calories": 120, "protein": 4.0, "carbs": 24.0, "fat": 1.5, "category": "菜品"},

    # ===== 补充：更多早餐 =====
    "豆沙包": {"calories": 220, "protein": 6.5, "carbs": 45.0, "fat": 2.5, "category": "主食"},
    "肉包": {"calories": 230, "protein": 8.5, "carbs": 35.0, "fat": 7.0, "category": "主食"},
    "菜包": {"calories": 180, "protein": 6.0, "carbs": 35.0, "fat": 2.5, "category": "主食"},
    "叉烧包": {"calories": 250, "protein": 8.0, "carbs": 40.0, "fat": 7.0, "category": "主食"},
    "生煎包": {"calories": 280, "protein": 8.0, "carbs": 38.0, "fat": 10.0, "category": "主食"},
    "水煎包": {"calories": 260, "protein": 7.5, "carbs": 38.0, "fat": 9.0, "category": "主食"},
    "锅贴": {"calories": 240, "protein": 7.0, "carbs": 30.0, "fat": 10.0, "category": "主食"},
    "葱油饼": {"calories": 280, "protein": 6.0, "carbs": 40.0, "fat": 11.0, "category": "主食"},
    "鸡蛋饼": {"calories": 200, "protein": 7.0, "carbs": 28.0, "fat": 7.0, "category": "主食"},
    "韭菜盒子": {"calories": 220, "protein": 6.5, "carbs": 32.0, "fat": 8.0, "category": "主食"},
    "春卷": {"calories": 260, "protein": 5.0, "carbs": 35.0, "fat": 12.0, "category": "主食"},
    "糯米鸡": {"calories": 220, "protein": 8.0, "carbs": 35.0, "fat": 6.0, "category": "主食"},
    "肠粉": {"calories": 110, "protein": 4.0, "carbs": 18.0, "fat": 2.5, "category": "主食"},
    "皮蛋粥": {"calories": 55, "protein": 2.5, "carbs": 9.0, "fat": 1.0, "category": "主食"},
    "八宝粥": {"calories": 70, "protein": 2.0, "carbs": 15.0, "fat": 0.5, "category": "主食"},
    "绿豆粥": {"calories": 50, "protein": 2.0, "carbs": 10.0, "fat": 0.3, "category": "主食"},
    "豆浆": {"calories": 30, "protein": 1.8, "carbs": 1.1, "fat": 1.6, "category": "饮料"},
    "豆腐脑": {"calories": 45, "protein": 2.5, "carbs": 3.0, "fat": 1.8, "category": "零食"},
    "豆花": {"calories": 45, "protein": 2.5, "carbs": 3.0, "fat": 1.8, "category": "零食"},

    # ===== 补充：更多家常菜 =====
    "青椒土豆丝": {"calories": 95, "protein": 2.0, "carbs": 16.0, "fat": 3.0, "category": "菜品"},
    "红烧肉": {"calories": 450, "protein": 18.0, "carbs": 8.0, "fat": 38.0, "category": "菜品"},
    "可乐鸡翅": {"calories": 210, "protein": 15.0, "carbs": 12.0, "fat": 11.0, "category": "菜品"},
    "土豆炖牛肉": {"calories": 150, "protein": 12.0, "carbs": 10.0, "fat": 7.0, "category": "菜品"},
    "番茄牛腩": {"calories": 130, "protein": 14.0, "carbs": 8.0, "fat": 5.0, "category": "菜品"},
    "鱼香茄子": {"calories": 85, "protein": 2.0, "carbs": 10.0, "fat": 4.5, "category": "菜品"},
    "红烧茄子": {"calories": 100, "protein": 2.0, "carbs": 12.0, "fat": 5.5, "category": "菜品"},
    "肉末茄子": {"calories": 130, "protein": 5.0, "carbs": 10.0, "fat": 8.0, "category": "菜品"},
    "豆角烧肉": {"calories": 160, "protein": 8.0, "carbs": 8.0, "fat": 11.0, "category": "菜品"},
    "白菜炖豆腐": {"calories": 60, "protein": 3.5, "carbs": 4.0, "fat": 3.5, "category": "菜品"},
    "麻婆豆腐": {"calories": 107, "protein": 8.0, "carbs": 6.0, "fat": 6.0, "category": "菜品"},
    "辣子鸡": {"calories": 260, "protein": 18.0, "carbs": 10.0, "fat": 17.0, "category": "菜品"},
    "口水鸡": {"calories": 190, "protein": 16.0, "carbs": 5.0, "fat": 12.0, "category": "菜品"},
    "白切鸡": {"calories": 170, "protein": 20.0, "carbs": 0, "fat": 9.0, "category": "菜品"},
    "清蒸鱼": {"calories": 110, "protein": 18.0, "carbs": 0, "fat": 4.0, "category": "菜品"},
    "红烧鱼": {"calories": 140, "protein": 16.0, "carbs": 3.0, "fat": 7.0, "category": "菜品"},
    "糖醋排骨": {"calories": 280, "protein": 15.0, "carbs": 20.0, "fat": 16.0, "category": "菜品"},
    "红烧排骨": {"calories": 260, "protein": 16.0, "carbs": 8.0, "fat": 18.0, "category": "菜品"},
    "孜然羊肉": {"calories": 210, "protein": 18.0, "carbs": 5.0, "fat": 13.0, "category": "菜品"},
    "葱爆羊肉": {"calories": 200, "protein": 17.0, "carbs": 3.0, "fat": 13.0, "category": "菜品"},
    "凉拌黄瓜": {"calories": 25, "protein": 1.0, "carbs": 4.0, "fat": 0.8, "category": "菜品"},
    "凉拌木耳": {"calories": 35, "protein": 1.5, "carbs": 6.0, "fat": 1.0, "category": "菜品"},
    "凉拌土豆丝": {"calories": 80, "protein": 2.0, "carbs": 16.0, "fat": 1.5, "category": "菜品"},
    "拍黄瓜": {"calories": 25, "protein": 1.0, "carbs": 4.0, "fat": 0.8, "category": "菜品"},
    "皮蛋豆腐": {"calories": 90, "protein": 6.0, "carbs": 4.0, "fat": 5.5, "category": "菜品"},

    # ===== 补充：更多外卖/快餐 =====
    "黄焖鸡米饭": {"calories": 180, "protein": 12.0, "carbs": 20.0, "fat": 6.0, "category": "菜品"},
    "黄焖鸡": {"calories": 180, "protein": 15.0, "carbs": 8.0, "fat": 10.0, "category": "菜品"},
    "鸡排饭": {"calories": 220, "protein": 15.0, "carbs": 25.0, "fat": 8.0, "category": "菜品"},
    "照烧鸡排饭": {"calories": 230, "protein": 15.0, "carbs": 28.0, "fat": 8.0, "category": "菜品"},
    "烤肉饭": {"calories": 200, "protein": 14.0, "carbs": 22.0, "fat": 7.0, "category": "菜品"},
    "猪脚饭": {"calories": 250, "protein": 12.0, "carbs": 25.0, "fat": 11.0, "category": "菜品"},
    "隆江猪脚饭": {"calories": 250, "protein": 12.0, "carbs": 25.0, "fat": 11.0, "category": "菜品"},
    "滑蛋饭": {"calories": 180, "protein": 10.0, "carbs": 25.0, "fat": 5.0, "category": "菜品"},
    "咖喱饭": {"calories": 220, "protein": 8.0, "carbs": 30.0, "fat": 8.0, "category": "菜品"},
    "牛肉饭": {"calories": 200, "protein": 14.0, "carbs": 25.0, "fat": 6.0, "category": "菜品"},
    "鸡排咖喱饭": {"calories": 280, "protein": 15.0, "carbs": 32.0, "fat": 10.0, "category": "菜品"},
    "卤肉饭": {"calories": 260, "protein": 10.0, "carbs": 32.0, "fat": 10.0, "category": "菜品"},
    "猪排饭": {"calories": 280, "protein": 14.0, "carbs": 32.0, "fat": 10.0, "category": "菜品"},
    "照烧鸡腿饭": {"calories": 230, "protein": 15.0, "carbs": 28.0, "fat": 7.0, "category": "菜品"},
    "麻辣香锅": {"calories": 180, "protein": 10.0, "carbs": 15.0, "fat": 9.0, "category": "菜品"},
    "麻辣拌": {"calories": 150, "protein": 8.0, "carbs": 15.0, "fat": 7.0, "category": "菜品"},
    "冒菜": {"calories": 130, "protein": 8.0, "carbs": 12.0, "fat": 6.0, "category": "菜品"},
    "过桥米线": {"calories": 110, "protein": 4.0, "carbs": 20.0, "fat": 2.5, "category": "主食"},
    "炒河粉": {"calories": 160, "protein": 4.0, "carbs": 28.0, "fat": 4.0, "category": "主食"},
    "炒米粉": {"calories": 150, "protein": 4.0, "carbs": 26.0, "fat": 3.5, "category": "主食"},
    "炒年糕": {"calories": 180, "protein": 4.5, "carbs": 32.0, "fat": 4.5, "category": "主食"},
    "韩式拌饭": {"calories": 180, "protein": 8.0, "carbs": 28.0, "fat": 5.0, "category": "菜品"},
    "石锅拌饭": {"calories": 190, "protein": 9.0, "carbs": 28.0, "fat": 6.0, "category": "菜品"},
    "部队火锅": {"calories": 180, "protein": 10.0, "carbs": 18.0, "fat": 8.0, "category": "菜品"},
    "寿喜锅": {"calories": 140, "protein": 12.0, "carbs": 10.0, "fat": 6.0, "category": "菜品"},

    # ===== 补充：更多甜品 =====
    "提拉米苏": {"calories": 350, "protein": 6.0, "carbs": 32.0, "fat": 23.0, "category": "零食"},
    "慕斯蛋糕": {"calories": 320, "protein": 5.0, "carbs": 35.0, "fat": 19.0, "category": "零食"},
    "黑森林蛋糕": {"calories": 340, "protein": 5.5, "carbs": 40.0, "fat": 18.0, "category": "零食"},
    "布朗尼": {"calories": 420, "protein": 5.0, "carbs": 55.0, "fat": 22.0, "category": "零食"},
    "马卡龙": {"calories": 400, "protein": 6.0, "carbs": 60.0, "fat": 16.0, "category": "零食"},
    "甜甜圈": {"calories": 400, "protein": 4.0, "carbs": 50.0, "fat": 20.0, "category": "零食"},
    "蛋挞": {"calories": 375, "protein": 5.5, "carbs": 42.0, "fat": 22.0, "category": "零食"},
    "葡挞": {"calories": 375, "protein": 5.5, "carbs": 42.0, "fat": 22.0, "category": "零食"},
    "老婆饼": {"calories": 420, "protein": 6.0, "carbs": 58.0, "fat": 18.0, "category": "零食"},
    "绿豆糕": {"calories": 350, "protein": 5.0, "carbs": 55.0, "fat": 12.0, "category": "零食"},
    "红豆糕": {"calories": 320, "protein": 4.5, "carbs": 55.0, "fat": 8.0, "category": "零食"},
    "双皮奶": {"calories": 95, "protein": 3.5, "carbs": 10.0, "fat": 4.5, "category": "零食"},
    "姜撞奶": {"calories": 80, "protein": 3.5, "carbs": 8.0, "fat": 3.5, "category": "零食"},
    "西米露": {"calories": 110, "protein": 1.0, "carbs": 25.0, "fat": 0.8, "category": "零食"},
    "芋圆": {"calories": 150, "protein": 1.5, "carbs": 32.0, "fat": 1.5, "category": "零食"},
    "烧仙草": {"calories": 80, "protein": 1.5, "carbs": 18.0, "fat": 0.5, "category": "零食"},
    "冰粉": {"calories": 60, "protein": 0.5, "carbs": 14.0, "fat": 0.2, "category": "零食"},
    "凉粉": {"calories": 35, "protein": 0.2, "carbs": 8.0, "fat": 0.1, "category": "零食"},
    "龟苓膏": {"calories": 60, "protein": 1.0, "carbs": 13.0, "fat": 0.2, "category": "零食"},
    "红豆冰": {"calories": 120, "protein": 1.5, "carbs": 28.0, "fat": 0.5, "category": "零食"},
    "芒果班戟": {"calories": 250, "protein": 4.0, "carbs": 35.0, "fat": 11.0, "category": "零食"},
    "榴莲班戟": {"calories": 280, "protein": 4.5, "carbs": 35.0, "fat": 14.0, "category": "零食"},
    "千层蛋糕": {"calories": 320, "protein": 6.0, "carbs": 38.0, "fat": 17.0, "category": "零食"},
    "毛巾卷": {"calories": 300, "protein": 5.5, "carbs": 36.0, "fat": 16.0, "category": "零食"},
    "雪媚娘": {"calories": 280, "protein": 4.0, "carbs": 42.0, "fat": 11.0, "category": "零食"},
    "爆浆蛋糕": {"calories": 380, "protein": 6.0, "carbs": 45.0, "fat": 20.0, "category": "零食"},
    "舒芙蕾": {"calories": 260, "protein": 6.0, "carbs": 35.0, "fat": 11.0, "category": "零食"},
    "华夫饼": {"calories": 300, "protein": 7.0, "carbs": 45.0, "fat": 10.0, "category": "零食"},
    "松饼": {"calories": 320, "protein": 6.5, "carbs": 48.0, "fat": 11.0, "category": "零食"},
    "铜锣烧": {"calories": 280, "protein": 5.5, "carbs": 48.0, "fat": 7.0, "category": "零食"},
    "鲷鱼烧": {"calories": 290, "protein": 5.0, "carbs": 50.0, "fat": 8.0, "category": "零食"},

    # ===== 补充：更多小吃/街边美食 =====
    "铁板鱿鱼": {"calories": 150, "protein": 15.0, "carbs": 3.0, "fat": 8.0, "category": "菜品"},
    "烤面筋": {"calories": 200, "protein": 8.0, "carbs": 25.0, "fat": 7.0, "category": "菜品"},
    "烤串": {"calories": 220, "protein": 18.0, "carbs": 5.0, "fat": 14.0, "category": "菜品"},
    "羊肉串": {"calories": 240, "protein": 20.0, "carbs": 3.0, "fat": 16.0, "category": "菜品"},
    "牛肉串": {"calories": 230, "protein": 22.0, "carbs": 2.0, "fat": 15.0, "category": "菜品"},
    "烤茄子": {"calories": 80, "protein": 2.0, "carbs": 8.0, "fat": 5.0, "category": "菜品"},
    "烤韭菜": {"calories": 60, "protein": 2.5, "carbs": 5.0, "fat": 4.0, "category": "菜品"},
    "烤生蚝": {"calories": 90, "protein": 10.0, "carbs": 3.0, "fat": 4.0, "category": "菜品"},
    "烤扇贝": {"calories": 85, "protein": 12.0, "carbs": 2.0, "fat": 3.0, "category": "菜品"},
    "蛋包肠": {"calories": 220, "protein": 10.0, "carbs": 18.0, "fat": 12.0, "category": "菜品"},
    "鸡蛋灌饼": {"calories": 260, "protein": 7.0, "carbs": 38.0, "fat": 9.0, "category": "主食"},
    "土家酱香饼": {"calories": 330, "protein": 5.5, "carbs": 48.0, "fat": 13.0, "category": "主食"},
    "武大郎烧饼": {"calories": 280, "protein": 7.0, "carbs": 42.0, "fat": 10.0, "category": "主食"},
    "肉蛋堡": {"calories": 260, "protein": 12.0, "carbs": 25.0, "fat": 12.0, "category": "主食"},
    "车轮饼": {"calories": 240, "protein": 4.5, "carbs": 40.0, "fat": 7.0, "category": "零食"},
    "仙豆糕": {"calories": 350, "protein": 6.0, "carbs": 55.0, "fat": 12.0, "category": "零食"},
    "梅花糕": {"calories": 260, "protein": 3.5, "carbs": 48.0, "fat": 6.0, "category": "零食"},
    "鸡蛋仔": {"calories": 320, "protein": 6.0, "carbs": 52.0, "fat": 10.0, "category": "零食"},
    "钵仔糕": {"calories": 280, "protein": 2.0, "carbs": 50.0, "fat": 7.0, "category": "零食"},
    "米糕": {"calories": 220, "protein": 4.0, "carbs": 48.0, "fat": 1.0, "category": "零食"},
    "发糕": {"calories": 200, "protein": 4.5, "carbs": 42.0, "fat": 1.5, "category": "零食"},
    "青团": {"calories": 240, "protein": 4.0, "carbs": 45.0, "fat": 5.5, "category": "零食"},
    "粽子": {"calories": 195, "protein": 4.0, "carbs": 38.0, "fat": 3.0, "category": "主食"},
    "肉粽": {"calories": 240, "protein": 7.0, "carbs": 38.0, "fat": 7.0, "category": "主食"},
    "豆沙粽": {"calories": 200, "protein": 4.0, "carbs": 42.0, "fat": 2.0, "category": "主食"},
    "月饼": {"calories": 420, "protein": 6.0, "carbs": 55.0, "fat": 20.0, "category": "零食"},
    "汤圆": {"calories": 250, "protein": 4.0, "carbs": 48.0, "fat": 5.0, "category": "零食"},
    "元宵": {"calories": 250, "protein": 4.0, "carbs": 48.0, "fat": 5.0, "category": "零食"},
    "芝麻球": {"calories": 350, "protein": 3.0, "carbs": 55.0, "fat": 13.0, "category": "零食"},
    "麻团": {"calories": 350, "protein": 3.0, "carbs": 55.0, "fat": 13.0, "category": "零食"},
    "油条": {"calories": 386, "protein": 6.9, "carbs": 51.0, "fat": 17.6, "category": "主食"},
    "麻糍": {"calories": 300, "protein": 3.5, "carbs": 52.0, "fat": 8.5, "category": "零食"},
    "驴打滚": {"calories": 350, "protein": 5.0, "carbs": 58.0, "fat": 11.0, "category": "零食"},
    "豌豆黄": {"calories": 300, "protein": 5.5, "carbs": 58.0, "fat": 3.5, "category": "零食"},
    "茯苓饼": {"calories": 350, "protein": 2.5, "carbs": 65.0, "fat": 2.0, "category": "零食"},
    "桂花糕": {"calories": 280, "protein": 3.5, "carbs": 55.0, "fat": 5.0, "category": "零食"},
    "酸枣糕": {"calories": 320, "protein": 2.0, "carbs": 65.0, "fat": 4.0, "category": "零食"},
    "山楂片": {"calories": 340, "protein": 1.5, "carbs": 75.0, "fat": 2.0, "category": "零食"},
    "果脯": {"calories": 320, "protein": 1.0, "carbs": 70.0, "fat": 1.0, "category": "零食"},
    "蜜饯": {"calories": 330, "protein": 0.8, "carbs": 75.0, "fat": 0.8, "category": "零食"},
    "牛肉干": {"calories": 550, "protein": 45.0, "carbs": 10.0, "fat": 35.0, "category": "零食"},
    "猪肉脯": {"calories": 380, "protein": 30.0, "carbs": 15.0, "fat": 20.0, "category": "零食"},
    "鱼豆腐": {"calories": 150, "protein": 12.0, "carbs": 10.0, "fat": 7.0, "category": "肉类"},
    "鱼丸": {"calories": 120, "protein": 12.0, "carbs": 8.0, "fat": 5.0, "category": "肉类"},
    "虾滑": {"calories": 130, "protein": 15.0, "carbs": 6.0, "fat": 5.0, "category": "肉类"},
    "肉丸": {"calories": 200, "protein": 15.0, "carbs": 8.0, "fat": 12.0, "category": "肉类"},
    "牛肉丸": {"calories": 180, "protein": 18.0, "carbs": 6.0, "fat": 9.0, "category": "肉类"},
    "贡丸": {"calories": 190, "protein": 16.0, "carbs": 7.0, "fat": 10.0, "category": "肉类"},
    "蟹棒": {"calories": 95, "protein": 10.0, "carbs": 10.0, "fat": 1.5, "category": "肉类"},
    "鱼饼": {"calories": 160, "protein": 12.0, "carbs": 12.0, "fat": 7.0, "category": "肉类"},

    # ===== 补充：更多饮料 =====
    "气泡水": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "苏打水": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "无糖可乐": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "零度可乐": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "无糖雪碧": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "芬达": {"calories": 45, "protein": 0, "carbs": 11.0, "fat": 0, "category": "饮料"},
    "美年达": {"calories": 45, "protein": 0, "carbs": 11.0, "fat": 0, "category": "饮料"},
    "脉动": {"calories": 25, "protein": 0, "carbs": 6.0, "fat": 0, "category": "饮料"},
    "佳得乐": {"calories": 30, "protein": 0, "carbs": 7.0, "fat": 0, "category": "饮料"},
    "宝矿力": {"calories": 25, "protein": 0, "carbs": 6.0, "fat": 0, "category": "饮料"},
    "水溶C": {"calories": 40, "protein": 0, "carbs": 9.5, "fat": 0, "category": "饮料"},
    "养乐多": {"calories": 70, "protein": 1.5, "carbs": 13.0, "fat": 1.0, "category": "饮料"},
    "AD钙奶": {"calories": 55, "protein": 1.5, "carbs": 7.0, "fat": 2.0, "category": "饮料"},
    "旺仔牛奶": {"calories": 85, "protein": 2.5, "carbs": 10.0, "fat": 3.5, "category": "饮料"},
    "椰汁": {"calories": 60, "protein": 1.0, "carbs": 8.0, "fat": 2.5, "category": "饮料"},
    "椰奶": {"calories": 60, "protein": 1.0, "carbs": 8.0, "fat": 2.5, "category": "饮料"},
    "杏仁露": {"calories": 50, "protein": 1.5, "carbs": 6.0, "fat": 2.5, "category": "饮料"},
    "核桃露": {"calories": 65, "protein": 2.0, "carbs": 6.5, "fat": 3.5, "category": "饮料"},
    "花生露": {"calories": 70, "protein": 2.5, "carbs": 7.0, "fat": 3.5, "category": "饮料"},
    "果粒橙": {"calories": 45, "protein": 0, "carbs": 10.5, "fat": 0, "category": "饮料"},
    "鲜橙多": {"calories": 40, "protein": 0, "carbs": 9.5, "fat": 0, "category": "饮料"},
    "冰红茶": {"calories": 40, "protein": 0, "carbs": 9.5, "fat": 0, "category": "饮料"},
    "绿茶饮料": {"calories": 30, "protein": 0, "carbs": 7.0, "fat": 0, "category": "饮料"},
    "红茶饮料": {"calories": 35, "protein": 0, "carbs": 8.0, "fat": 0, "category": "饮料"},
    "乌龙茶饮料": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "东方树叶": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "三得利": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "元気森林": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "元气森林": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "白桃气泡水": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0, "category": "饮料"},
    "蜜雪冰城": {"calories": 100, "protein": 1.0, "carbs": 22.0, "fat": 1.5, "category": "饮料"},
    "益禾堂": {"calories": 110, "protein": 1.0, "carbs": 20.0, "fat": 2.5, "category": "饮料"},
    "一点点": {"calories": 120, "protein": 1.5, "carbs": 22.0, "fat": 3.0, "category": "饮料"},
    "古茗": {"calories": 120, "protein": 1.5, "carbs": 22.0, "fat": 3.0, "category": "饮料"},
    "茶百道": {"calories": 130, "protein": 1.5, "carbs": 24.0, "fat": 3.0, "category": "饮料"},
    "书亦烧仙草": {"calories": 130, "protein": 1.5, "carbs": 25.0, "fat": 2.5, "category": "饮料"},
    "沪上阿姨": {"calories": 120, "protein": 1.5, "carbs": 22.0, "fat": 2.5, "category": "饮料"},
    "CoCo": {"calories": 120, "protein": 1.5, "carbs": 22.0, "fat": 3.0, "category": "饮料"},
    "都可": {"calories": 120, "protein": 1.5, "carbs": 22.0, "fat": 3.0, "category": "饮料"},
    "茉莉奶绿": {"calories": 90, "protein": 1.5, "carbs": 16.0, "fat": 2.5, "category": "饮料"},
    "杨枝甘露奶茶": {"calories": 130, "protein": 1.5, "carbs": 25.0, "fat": 3.0, "category": "饮料"},
    "芋泥啵啵": {"calories": 150, "protein": 1.5, "carbs": 28.0, "fat": 3.5, "category": "饮料"},
    "多肉葡萄": {"calories": 120, "protein": 0.5, "carbs": 28.0, "fat": 0.5, "category": "饮料"},
    "芝芝莓莓": {"calories": 140, "protein": 1.0, "carbs": 30.0, "fat": 2.5, "category": "饮料"},
    "杨枝甘露": {"calories": 95, "protein": 1.0, "carbs": 22.0, "fat": 0.8, "category": "饮料"},
    "瑞幸生椰拿铁": {"calories": 120, "protein": 3.0, "carbs": 15.0, "fat": 5.5, "category": "饮料"},
    "生椰拿铁": {"calories": 120, "protein": 3.0, "carbs": 15.0, "fat": 5.5, "category": "饮料"},
    "厚乳拿铁": {"calories": 150, "protein": 5.0, "carbs": 12.0, "fat": 8.0, "category": "饮料"},
    "燕麦拿铁": {"calories": 130, "protein": 3.0, "carbs": 16.0, "fat": 5.5, "category": "饮料"},
    "生酪拿铁": {"calories": 180, "protein": 5.0, "carbs": 14.0, "fat": 10.0, "category": "饮料"},

    # ===== 酱料/调料 =====
    "番茄酱": {"calories": 112, "protein": 1.2, "carbs": 26.0, "fat": 0.3, "category": "调料"},
    "番茄沙司": {"calories": 112, "protein": 1.2, "carbs": 26.0, "fat": 0.3, "category": "调料"},
    "沙拉酱": {"calories": 380, "protein": 0.5, "carbs": 10.0, "fat": 38.0, "category": "调料"},
    "千岛酱": {"calories": 350, "protein": 0.5, "carbs": 15.0, "fat": 32.0, "category": "调料"},
    "芝麻酱": {"calories": 618, "protein": 19.0, "carbs": 22.0, "fat": 53.0, "category": "调料"},
    "花生酱": {"calories": 594, "protein": 25.0, "carbs": 20.0, "fat": 50.0, "category": "调料"},
    "蘑菇酱": {"calories": 90, "protein": 1.5, "carbs": 13.0, "fat": 3.5, "category": "调料"},
    "番茄蘑菇酱": {"calories": 95, "protein": 1.5, "carbs": 14.0, "fat": 3.5, "category": "调料"},
    "黑椒酱": {"calories": 100, "protein": 1.5, "carbs": 12.0, "fat": 5.5, "category": "调料"},
    "黑胡椒汁": {"calories": 100, "protein": 1.5, "carbs": 12.0, "fat": 5.5, "category": "调料"},
    "照烧酱": {"calories": 120, "protein": 1.0, "carbs": 22.0, "fat": 2.5, "category": "调料"},
    "咖喱酱": {"calories": 150, "protein": 2.0, "carbs": 18.0, "fat": 8.0, "category": "调料"},
    "糖醋汁": {"calories": 180, "protein": 0.5, "carbs": 40.0, "fat": 2.0, "category": "调料"},
    "辣椒油": {"calories": 900, "protein": 0, "carbs": 0, "fat": 100.0, "category": "调料"},
    "老干妈": {"calories": 500, "protein": 3.0, "carbs": 20.0, "fat": 45.0, "category": "调料"},
    "豆瓣酱": {"calories": 180, "protein": 8.0, "carbs": 25.0, "fat": 6.0, "category": "调料"},
    "黄豆酱": {"calories": 200, "protein": 10.0, "carbs": 30.0, "fat": 5.0, "category": "调料"},
    "甜面酱": {"calories": 150, "protein": 3.0, "carbs": 30.0, "fat": 2.5, "category": "调料"},
    "蚝油": {"calories": 120, "protein": 5.0, "carbs": 22.0, "fat": 1.0, "category": "调料"},
    "甜辣酱": {"calories": 120, "protein": 0.5, "carbs": 28.0, "fat": 1.0, "category": "调料"},
    "蒜蓉酱": {"calories": 80, "protein": 2.0, "carbs": 12.0, "fat": 2.5, "category": "调料"},
    "海鲜酱": {"calories": 150, "protein": 2.0, "carbs": 30.0, "fat": 2.0, "category": "调料"},
    "叉烧酱": {"calories": 200, "protein": 1.5, "carbs": 40.0, "fat": 3.0, "category": "调料"},
    "排骨酱": {"calories": 180, "protein": 2.0, "carbs": 35.0, "fat": 3.5, "category": "调料"},
    "蒜蓉辣酱": {"calories": 120, "protein": 2.0, "carbs": 20.0, "fat": 3.5, "category": "调料"},
    "剁椒酱": {"calories": 80, "protein": 2.0, "carbs": 15.0, "fat": 1.5, "category": "调料"},
    "蓝莓酱": {"calories": 250, "protein": 0.5, "carbs": 60.0, "fat": 0.5, "category": "调料"},
    "草莓酱": {"calories": 260, "protein": 0.5, "carbs": 62.0, "fat": 0.5, "category": "调料"},
    "苹果酱": {"calories": 280, "protein": 0.2, "carbs": 68.0, "fat": 0.3, "category": "调料"},
    "蜂蜜": {"calories": 320, "protein": 0.3, "carbs": 75.0, "fat": 0, "category": "调料"},
    "炼乳": {"calories": 320, "protein": 8.0, "carbs": 55.0, "fat": 8.0, "category": "调料"},
    "奶油": {"calories": 300, "protein": 2.0, "carbs": 3.0, "fat": 30.0, "category": "调料"},
    "黄油": {"calories": 888, "protein": 0.5, "carbs": 0.5, "fat": 98.0, "category": "调料"},
    "芝士碎": {"calories": 400, "protein": 25.0, "carbs": 3.0, "fat": 32.0, "category": "调料"},
    "芝士片": {"calories": 350, "protein": 22.0, "carbs": 2.0, "fat": 28.0, "category": "调料"},
    "肉松": {"calories": 380, "protein": 25.0, "carbs": 15.0, "fat": 25.0, "category": "调料"},
    "海苔碎": {"calories": 300, "protein": 30.0, "carbs": 20.0, "fat": 5.0, "category": "调料"},
}


# ===== 食物别名映射表 =====
# AI 可能识别出各种叫法，统一映射到数据库中的标准名称
FOOD_ALIASES = {
    # 主食
    "白饭": "米饭", "大米饭": "米饭", "饭": "米饭",
    "全麦": "全麦面包",
    "面条汤": "面条", "汤面": "面条",
    "泡面": "方便面",
    "螺狮粉": "螺蛳粉", "螺狮粉": "螺蛳粉",
    "煎饼馃子": "煎饼果子", "鸡蛋灌饼": "煎饼果子",
    "小米稀饭": "小米粥", "稀饭": "白粥",
    "番薯": "红薯", "地瓜": "红薯",
    "粟米": "玉米", "苞米": "玉米",
    "糯米饭团": "饭团",
    "云吞": "馄饨",

    # 肉类
    "鸡脯肉": "鸡胸肉", "鸡大胸": "鸡胸肉",
    "鸡腿肉": "鸡腿",
    "鸡翅膀": "鸡翅",
    "香煎鸡排": "香煎鸡排", "脆皮鸡排": "脆皮鸡排", "奥尔良鸡排": "奥尔良鸡排",
    "鸡": "鸡肉",
    "牛": "牛肉", "牛肉片": "牛肉",
    "猪": "猪肉", "猪瘦肉": "瘦肉",
    "三层肉": "五花肉", "三层": "五花肉",
    "羊": "羊肉",
    "鸭": "鸭肉", "北京烤鸭": "烤鸭",
    "培根肉": "培根",
    "香肠肉": "香肠", "火腿肠": "香肠",
    "三文鱼肉": "三文鱼", "鲑鱼": "三文鱼",
    "草鱼肉": "草鱼",
    "鲈鱼肉": "鲈鱼",
    "虾子": "虾", "鲜虾": "虾", "虾仁": "虾",
    "大闸蟹": "螃蟹", "蟹": "螃蟹",
    "鸡": "鸡肉",

    # 蛋
    "蛋": "鸡蛋", "鸡蛋羹": "鸡蛋", "蒸蛋": "鸡蛋", "溏心蛋": "水煮蛋", "温泉蛋": "水煮蛋",
    "煮蛋": "水煮蛋", "白煮蛋": "水煮蛋",
    "咸蛋": "咸鸭蛋",

    # 豆制品
    "水豆腐": "豆腐", "嫩豆腐": "豆腐", "老豆腐": "豆腐",
    "豆腐皮": "腐竹",

    # 蔬菜
    "花椰菜": "菜花", "花菜": "菜花",
    "大白菜": "白菜",
    # 包菜/卷心菜家族：不同叫法，都是约17kcal的低热量蔬菜
    "包菜": "白菜", "包菜丝": "白菜",
    "圆白菜": "白菜", "卷心菜": "白菜", "甘蓝": "白菜", "紫甘蓝": "白菜",
    "圆白菜丝": "白菜", "莲花白": "白菜", "高丽菜": "白菜",
    "菠菜叶": "菠菜",
    "青瓜": "黄瓜",
    "西红柿": "番茄",
    "红萝卜": "胡萝卜",
    "土豆丝": "土豆", "马铃薯": "土豆",
    "茄子煲": "茄子",
    "甜椒": "青椒", "柿子椒": "青椒",
    "豆角": "四季豆", "豇豆": "四季豆",
    "冬菇": "香菇",
    "金针蘑": "金针菇",
    "洋": "洋葱", "圆葱": "洋葱",
    "小韭菜": "韭菜",
    "芹菜叶": "芹菜",
    "莲藕片": "莲藕", "藕": "莲藕",
    "薯蓣": "山药", "淮山": "山药",
    "秋葵夹": "秋葵",

    # 水果
    "苹": "苹果", "红富士": "苹果",
    "蕉": "香蕉", "大蕉": "香蕉",
    "橙": "橙子", "脐橙": "橙子",
    "橘": "橘子", "桔子": "橘子",
    "葡": "葡萄", "提": "提子",
    "西瓜片": "西瓜",
    "草霉": "草莓", "士多啤梨": "草莓",
    "蓝苺": "蓝莓",
    "杧果": "芒果",
    "凤梨": "菠萝",
    "雪梨": "梨", "鸭梨": "梨",
    "桃": "桃子", "水蜜桃": "桃子",
    "猴桃": "猕猴桃", "奇异果": "猕猴桃",
    "红龙果": "火龙果",
    "榴梿": "榴莲",
    "牛油果": "牛油果", "鳄梨": "牛油果",
    "樱": "樱桃", "车厘子": "樱桃",
    "柠": "柠檬",
    "西柚": "柚子", "葡萄柚": "柚子",
    "石": "石榴",
    "荔": "荔枝",
    "桂圆": "龙眼",
    "椰汁": "椰子",
    "哈蜜瓜": "哈密瓜", "甜瓜": "哈密瓜",
    "番木瓜": "木瓜",
    "百香果": "百香果", "西番莲": "百香果",

    # 零食
    "薯片儿": "薯片", "土豆片": "薯片",
    "辣皮": "辣条", "辣片": "辣条",
    "朱古力": "巧克力",
    "曲奇": "饼干", "苏打饼": "饼干",
    "雪糕": "冰淇淋", "冰激凌": "冰淇淋", "冰棒": "冰淇淋",
    "糖": "糖果",
    "坚": "坚果",
    "花生米": "花生", "花生仁": "花生",
    "瓜子仁": "瓜子",  "葵花籽": "瓜子",
    "核桃仁": "核桃",
    "巴旦木": "杏仁",
    "腰": "腰果",
    "酸牛奶": "酸奶", "优格": "酸奶",
    "奶": "牛奶", "纯奶": "纯牛奶",
    "豆乳": "豆奶",
    "奶酪片": "奶酪", "芝士片": "芝士",
    "啫喱": "果冻",
    "布甸": "布丁",

    # 饮料
    "可口可乐": "可乐", "百事": "可乐",
    "七喜": "雪碧",
    "果": "果汁",
    "橘子汁": "橙汁",
    "珍珠奶": "珍珠奶茶", "波霸奶茶": "珍珠奶茶",
    "咖啡": "咖啡", "黑咖啡": "美式咖啡",
    "美式": "美式咖啡",
    "拿铁咖啡": "拿铁",
    "卡布": "卡布奇诺",
    "酒": "啤酒",
    "茶叶": "茶",
    "绿": "绿茶",
    "红": "红茶",
    "水": "矿泉水", "饮用水": "矿泉水", "白开水": "白开水",
    "柠檬水": "柠檬水",
    "功能饮料": "运动饮料",

    # 菜品
    "宫保鸡": "宫保鸡丁", "宫爆鸡丁": "宫保鸡丁",
    "鱼香肉": "鱼香肉丝",
    "麻婆豆": "麻婆豆腐",
    "红烧": "红烧肉",
    "番茄炒鸡蛋": "西红柿炒鸡蛋", "番茄炒蛋": "西红柿炒鸡蛋",
    "青椒肉": "青椒肉丝",
    "清炒时蔬": "炒青菜", "炒时蔬": "炒青菜",
    "西兰花炒蒜": "蒜蓉西兰花",
    "地三": "地三鲜",
    "回锅": "回锅肉",
    "酸菜鱼": "酸菜鱼",
    "剁椒鱼": "剁椒鱼头",
    "酸辣土豆丝": "酸辣土豆丝", "土豆丝": "土豆丝",
    "扬州炒饭": "扬州炒饭", "蛋炒饭": "蛋炒饭",
    "干炒牛": "干炒牛河",
    "串串香": "麻辣烫",
    "烤肉": "烧烤", "烤串": "烧烤",
    "寿": "寿司",
    "沙律": "沙拉", "色拉": "沙拉",
    "炸鸡腿": "炸鸡", "炸鸡块": "炸鸡",
    "KFC": "肯德基", "开封菜": "肯德基",
    "M记": "麦当劳", "金拱门": "麦当劳",
    "麦肯": "薯条", "炸薯条": "薯条",
    "黄焖鸡": "黄焖鸡", "黄焖鸡饭": "黄焖鸡米饭",
    "盖饭": "盖浇饭",
    "轻食餐": "轻食", "健康餐": "减脂餐",
    "沙拉轻食": "轻食沙拉",
}


# 烹饪/做法修饰词：带这些词的组合菜不能退化成基础食材的热量
# 例如「红烧牛肉」若匹配到「牛肉」125kcal，实际应在 250kcal 以上
COOKING_MODIFIERS = (
    "红烧", "红焖", "糖醋", "鱼香", "宫保", "麻辣", "水煮", "干煸", "干锅",
    "香煎", "煎", "炸", "酥", "烤", "爆", "清炒", "炒", "蒜蓉", "凉拌",
    "卤", "酱", "炖", "焖", "蒸", "白灼", "照烧", "咖喱", "黑椒", "铁板",
    "椒盐", "蜜汁", "拔丝", "红烧", "黄焖", "酸辣", "香辣", "孜然", "粥",
)


def _is_composite_dish(name: str) -> bool:
    """是否为带做法的组合菜（应交给 smart_estimator 估算）"""
    return any(mod in name for mod in COOKING_MODIFIERS)


def get_food_nutrition(food_name: str) -> dict | None:
    """
    根据食物名称获取营养数据

    匹配顺序：精确 → 别名 → 模糊（最长优先）
    关键约束：
    - 带烹饪词的组合菜不返回基础食材热量，返回 None 交给 smart_estimator
    - 单字别名只在精确匹配时生效，避免「牛」「糖」「水」误伤
    - 模糊匹配取最长命中，避免「红烧牛肉」被「牛肉」截胡
    """
    if not food_name:
        return None

    # 1. 精确匹配（含单字别名，此时语义明确）
    if food_name in FOOD_DATABASE:
        return FOOD_DATABASE[food_name]

    if food_name in FOOD_ALIASES:
        standard_name = FOOD_ALIASES[food_name]
        if standard_name in FOOD_DATABASE:
            return FOOD_DATABASE[standard_name]

    # 2. 组合菜：不让基础食材的热量冒充成品菜
    if _is_composite_dish(food_name):
        return None

    # 3. 模糊匹配：收集所有候选，取最长的食材名
    candidates = []
    for db_name, nutrition in FOOD_DATABASE.items():
        if len(db_name) < 2:
            continue
        if db_name in food_name or food_name in db_name:
            # 查询词明显更长时说明是组合菜，同样不放行
            if db_name in food_name and len(db_name) / len(food_name) < 0.6:
                continue
            candidates.append((len(db_name), db_name, nutrition))

    if candidates:
        candidates.sort(key=lambda x: -x[0])
        return candidates[0][2]

    # 4. 反向别名匹配：只接受长度>=2的别名，且不做单字子串命中
    for alias, standard_name in FOOD_ALIASES.items():
        if len(alias) < 2:
            continue
        if alias in food_name or food_name in alias:
            if standard_name in FOOD_DATABASE:
                return FOOD_DATABASE[standard_name]

    return None


def search_food(keyword: str) -> list[tuple[str, dict]]:
    """
    搜索食物，返回匹配的食物列表
    """
    results = []
    keyword = keyword.lower()
    seen = set()
    
    # 1. 精确匹配优先
    for name, nutrition in FOOD_DATABASE.items():
        if keyword == name.lower():
            results.append((name, nutrition))
            seen.add(name)
    
    # 2. 名称包含
    for name, nutrition in FOOD_DATABASE.items():
        if name not in seen and keyword in name.lower():
            results.append((name, nutrition))
            seen.add(name)
    
    # 3. 别名匹配
    for alias, standard_name in FOOD_ALIASES.items():
        if keyword in alias.lower() and standard_name not in seen:
            if standard_name in FOOD_DATABASE:
                results.append((standard_name, FOOD_DATABASE[standard_name]))
                seen.add(standard_name)
    
    # 4. 反向包含（关键词更长时）
    for name, nutrition in FOOD_DATABASE.items():
        if name not in seen and name.lower() in keyword:
            results.append((name, nutrition))
            seen.add(name)
    
    return results[:20]


def calculate_nutrition(food_name: str, grams: float) -> dict | None:
    """
    根据食物名称和克数，计算总营养成分
    """
    nutrition = get_food_nutrition(food_name)
    if not nutrition:
        return None
    
    ratio = grams / 100.0
    return {
        "calories": round(nutrition["calories"] * ratio, 1),
        "protein": round(nutrition["protein"] * ratio, 1),
        "carbs": round(nutrition["carbs"] * ratio, 1),
        "fat": round(nutrition["fat"] * ratio, 1),
        "category": nutrition["category"],
    }
