"""
智能食物估算器
==============
当食物不在数据库里时，通过分析食物名称/描述，智能推算其营养成分。

核心思路：
1. 关键词匹配 → 判断食物类别、烹饪方式、主要食材
2. 根据类别和烹饪方式 → 估算基础热量范围
3. 叠加主要食材的营养贡献
4. 给出估算值 + 置信度标注

这是产品的核心差异化能力：不是穷举数据库，而是理解食物本质。
"""

from food_database import FOOD_DATABASE


# ===== 烹饪方式对热量的影响系数 =====
# 越油的烹饪方式，热量越高
COOKING_METHOD_FACTORS = {
    "清蒸": 1.0, "白灼": 1.0, "水煮": 1.0, "清炒": 1.1,
    "凉拌": 1.1, "卤": 1.15, "酱": 1.2, "炒": 1.2,
    "烧": 1.3, "炖": 1.25, "煮": 1.05, "焖": 1.3,
    "烤": 1.35, "煎": 1.4, "炸": 1.8, "酥脆": 1.7,
    "糖醋": 1.5, "鱼香": 1.4, "宫保": 1.4, "麻辣": 1.35,
    "红烧": 1.5, "干煸": 1.5, "干锅": 1.5, "香锅": 1.4,
    "铁板": 1.35, "椒盐": 1.4, "盐焗": 1.2, "照烧": 1.4,
    "咖喱": 1.35, "黑椒": 1.3, "芝士": 1.5, "奶油": 1.6,
}

# ===== 主要食材的基础营养（每100g） =====
INGREDIENT_PROFILE = {
    # 肉类
    "鸡": {"calories": 167, "protein": 19.3, "carbs": 1.3, "fat": 9.4, "category": "肉类"},
    "鸡肉": {"calories": 167, "protein": 19.3, "carbs": 1.3, "fat": 9.4, "category": "肉类"},
    "鸡胸": {"calories": 133, "protein": 19.4, "carbs": 2.5, "fat": 5.0, "category": "肉类"},
    "鸡腿": {"calories": 181, "protein": 16.0, "carbs": 0, "fat": 13.0, "category": "肉类"},
    "牛": {"calories": 125, "protein": 19.9, "carbs": 2.0, "fat": 4.2, "category": "肉类"},
    "牛肉": {"calories": 125, "protein": 19.9, "carbs": 2.0, "fat": 4.2, "category": "肉类"},
    "牛柳": {"calories": 120, "protein": 20.0, "carbs": 1.5, "fat": 3.8, "category": "肉类"},
    "猪": {"calories": 395, "protein": 13.2, "carbs": 2.4, "fat": 37.0, "category": "肉类"},
    "猪肉": {"calories": 200, "protein": 15.0, "carbs": 2.0, "fat": 14.0, "category": "肉类"},
    "瘦肉": {"calories": 143, "protein": 20.3, "carbs": 1.5, "fat": 6.2, "category": "肉类"},
    "五花": {"calories": 508, "protein": 9.5, "carbs": 0, "fat": 52.0, "category": "肉类"},
    "羊": {"calories": 203, "protein": 19.0, "carbs": 0, "fat": 14.1, "category": "肉类"},
    "羊肉": {"calories": 203, "protein": 19.0, "carbs": 0, "fat": 14.1, "category": "肉类"},
    "鸭": {"calories": 240, "protein": 15.5, "carbs": 0.2, "fat": 19.7, "category": "肉类"},
    "鸭肉": {"calories": 240, "protein": 15.5, "carbs": 0.2, "fat": 19.7, "category": "肉类"},
    "鱼": {"calories": 113, "protein": 18.6, "carbs": 0, "fat": 4.3, "category": "肉类"},
    "鱼肉": {"calories": 113, "protein": 18.6, "carbs": 0, "fat": 4.3, "category": "肉类"},
    "虾": {"calories": 93, "protein": 18.6, "carbs": 2.8, "fat": 0.8, "category": "肉类"},
    "蛋": {"calories": 144, "protein": 13.3, "carbs": 2.8, "fat": 8.8, "category": "肉类"},
    "鸡蛋": {"calories": 144, "protein": 13.3, "carbs": 2.8, "fat": 8.8, "category": "肉类"},
    "豆腐": {"calories": 81, "protein": 8.1, "carbs": 3.8, "fat": 3.7, "category": "肉类"},
    "排骨": {"calories": 260, "protein": 16.0, "carbs": 8.0, "fat": 18.0, "category": "肉类"},
    
    # 主食
    "米饭": {"calories": 116, "protein": 2.6, "carbs": 25.9, "fat": 0.3, "category": "主食"},
    "面": {"calories": 109, "protein": 3.9, "carbs": 22.0, "fat": 0.5, "category": "主食"},
    "面条": {"calories": 109, "protein": 3.9, "carbs": 22.0, "fat": 0.5, "category": "主食"},
    "粉": {"calories": 100, "protein": 3.0, "carbs": 21.0, "fat": 0.5, "category": "主食"},
    "米线": {"calories": 92, "protein": 3.0, "carbs": 19.0, "fat": 0.5, "category": "主食"},
    "米粉": {"calories": 95, "protein": 3.0, "carbs": 20.0, "fat": 0.5, "category": "主食"},
    "河粉": {"calories": 100, "protein": 2.5, "carbs": 21.0, "fat": 0.5, "category": "主食"},
    "年糕": {"calories": 155, "protein": 3.3, "carbs": 34.0, "fat": 0.6, "category": "主食"},
    "饼": {"calories": 250, "protein": 6.0, "carbs": 45.0, "fat": 5.0, "category": "主食"},
    "饭": {"calories": 116, "protein": 2.6, "carbs": 25.9, "fat": 0.3, "category": "主食"},
    "粥": {"calories": 46, "protein": 1.1, "carbs": 9.9, "fat": 0.3, "category": "主食"},
    
    # 蔬菜类（通用）
    "蔬菜": {"calories": 35, "protein": 2.0, "carbs": 6.0, "fat": 0.5, "category": "蔬菜"},
    "青菜": {"calories": 20, "protein": 1.5, "carbs": 3.5, "fat": 0.3, "category": "蔬菜"},
    "土豆": {"calories": 77, "protein": 2.0, "carbs": 17.2, "fat": 0.1, "category": "蔬菜"},
    "茄子": {"calories": 23, "protein": 1.1, "carbs": 5.4, "fat": 0.2, "category": "蔬菜"},
    "豆角": {"calories": 30, "protein": 2.5, "carbs": 5.9, "fat": 0.2, "category": "蔬菜"},
    "青椒": {"calories": 22, "protein": 1.0, "carbs": 5.4, "fat": 0.2, "category": "蔬菜"},
    "番茄": {"calories": 20, "protein": 0.9, "carbs": 4.0, "fat": 0.2, "category": "蔬菜"},
    "西红柿": {"calories": 20, "protein": 0.9, "carbs": 4.0, "fat": 0.2, "category": "蔬菜"},
    "黄瓜": {"calories": 16, "protein": 0.8, "carbs": 2.9, "fat": 0.2, "category": "蔬菜"},
    "白菜": {"calories": 17, "protein": 1.5, "carbs": 3.2, "fat": 0.1, "category": "蔬菜"},
    "圆白菜": {"calories": 17, "protein": 1.5, "carbs": 3.2, "fat": 0.1, "category": "蔬菜"},
    "包菜": {"calories": 17, "protein": 1.5, "carbs": 3.2, "fat": 0.1, "category": "蔬菜"},
    "西兰花": {"calories": 36, "protein": 4.1, "carbs": 4.3, "fat": 0.6, "category": "蔬菜"},
    "蘑菇": {"calories": 24, "protein": 2.7, "carbs": 4.1, "fat": 0.1, "category": "蔬菜"},
    "木耳": {"calories": 27, "protein": 1.5, "carbs": 6.0, "fat": 0.2, "category": "蔬菜"},
    "胡萝卜": {"calories": 37, "protein": 1.0, "carbs": 8.8, "fat": 0.2, "category": "蔬菜"},
}


# ===== 菜品类型的食材比例模板 =====
# 常见类型的菜品中，各种食材的大致比例
DISH_TYPE_TEMPLATES = {
    # 炒菜类：主料+配菜
    # 油量按家庭炒菜的实际情况估算：一盘菜用油约10-15g，占成品5-8%，不是15%
    "肉炒菜": {"meat": 0.42, "veg": 0.52, "oil": 0.06},
    "素菜": {"veg": 0.94, "oil": 0.06},
    "肉菜": {"meat": 0.62, "veg": 0.32, "oil": 0.06},
    
    # 主食套餐类
    "盖饭": {"rice": 0.55, "meat": 0.25, "veg": 0.15, "oil": 0.05},
    "拌面": {"noodle": 0.55, "meat": 0.2, "veg": 0.15, "oil": 0.1},
    "汤面": {"noodle": 0.4, "meat": 0.15, "veg": 0.1, "soup": 0.35},
    "炒饭": {"rice": 0.6, "egg": 0.15, "veg": 0.15, "oil": 0.1},
    
    # 炖煮类
    "炖菜": {"meat": 0.35, "veg": 0.5, "soup": 0.1, "oil": 0.05},
    "红烧": {"meat": 0.5, "sauce": 0.3, "oil": 0.15, "veg": 0.05},
    "汤": {"meat": 0.15, "veg": 0.15, "soup": 0.65, "oil": 0.05},
    
    # 煎炸烤类
    "炸物": {"meat": 0.6, "coating": 0.25, "oil": 0.15},
    "烤物": {"meat": 0.8, "oil": 0.15, "seasoning": 0.05},
    
    # 甜品
    "蛋糕": {"flour": 0.4, "sugar": 0.25, "fat": 0.25, "egg": 0.1},
    "奶茶": {"tea": 0.6, "milk": 0.25, "sugar": 0.1, "topping": 0.05},
}


def smart_estimate(food_name: str, ai_category: str = "菜品") -> dict:
    """
    智能估算食物的营养成分
    
    算法：
    1. 先判断食物属于什么类型（炒菜/盖饭/汤面/甜品等）
    2. 识别主要食材（鸡/牛/猪/鱼/虾/蛋/豆腐等）
    3. 识别烹饪方式（炒/炸/烤/红烧等）
    4. 根据类型模板分配食材比例
    5. 乘以烹饪方式的热量系数
    6. 计算最终营养估算
    
    Args:
        food_name: 食物名称
        ai_category: AI给出的分类（作参考）
        
    Returns:
        包含营养数据的字典，附带 estimated 标记
    """
    name = food_name.strip()
    name_lower = name.lower()
    
    # 1. 先判断食物类型
    dish_type = _detect_dish_type(name, ai_category)
    
    # 2. 识别主要食材
    main_ingredient, ingredient_profile = _detect_main_ingredient(name)
    
    # 3. 识别烹饪方式和热量系数
    cooking_factor = _detect_cooking_factor(name)
    
    # 4. 根据类型模板计算基础营养
    base_nutrition = _calculate_by_template(dish_type, ingredient_profile)
    
    # 5. 应用烹饪方式系数（主要影响脂肪和热量）
    final_nutrition = _apply_cooking_factor(base_nutrition, cooking_factor)
    
    # 6. 确定最终分类
    final_category = _determine_category(name, dish_type, ai_category)
    
    return {
        "calories": round(final_nutrition["calories"], 1),
        "protein": round(final_nutrition["protein"], 1),
        "carbs": round(final_nutrition["carbs"], 1),
        "fat": round(final_nutrition["fat"], 1),
        "category": final_category,
        "is_estimated": True,
        "estimate_method": f"基于{dish_type}类型 + {main_ingredient}主料 + 烹饪系数{cooking_factor}x",
        "confidence": _calc_confidence(name, dish_type, main_ingredient),
    }


def _detect_dish_type(name: str, ai_category: str) -> str:
    """判断菜品类型"""
    name_lower = name
    
    # ===== 饮料类（优先级最高）=====
    if any(x in name for x in ["奶茶", "奶绿", "拿铁", "美式", "卡布奇诺", "摩卡",
                                 "果茶", "奶昔", "气泡水", "苏打水", "可乐", "雪碧",
                                 "果汁", "咖啡", "茶", "椰汁", "豆奶", "牛奶"]):
        return "奶茶"
    
    # ===== 甜品类 =====
    if any(x in name for x in ["蛋糕", "慕斯", "提拉米苏", "布朗尼", "千层", "瑞士卷",
                                 "雪媚娘", "班戟", "泡芙", "布丁", "果冻", "冰淇淋", "雪糕"]):
        return "蛋糕"
    
    # ===== 主食套餐类（优先级高于炒菜）=====
    if any(x in name for x in ["盖饭", "盖浇饭", "拌饭", "焗饭", "烩饭",
                                 "鸡排饭", "牛肉饭", "烤肉饭", "猪脚饭", "卤肉饭",
                                 "猪排饭", "黄焖鸡米饭", "滑蛋饭", "咖喱饭", "照烧",
                                 "饭"]):
        # 注意：名字里有"饭"且有肉的，优先算盖饭
        if _has_meat(name) or any(x in name for x in ["咖喱", "黄焖", "照烧"]):
            return "盖饭"
    
    if any(x in name for x in ["拌面", "炒面", "捞面", "干拌面", "牛肉面",
                                 "牛腩面", "肉丝面"]):
        return "拌面"
    if any(x in name for x in ["汤面", "拉面", "米线", "米粉", "粉汤", "汤粉",
                                 "过桥米线"]):
        return "汤面"
    if "炒饭" in name or "烩饭" in name:
        return "炒饭"
    if "粥" in name:
        return "汤"
    if "饼" in name and any(x in name for x in ["灌", "夹", "烤", "煎", "烙"]):
        # 带馅/夹东西的饼算主食
        return "盖饭"  # 近似用盖饭模板（主食+肉+菜）
    
    # ===== 煎炸烤类 =====
    if any(x in name for x in ["炸", "酥脆", "香酥"]):
        return "炸物"
    if any(x in name for x in ["烤", "铁板", "炙", "烧"]):
        # "烤XX"且是主食类的，优先算烤物（比如烤冷面、烤面筋）
        if name.startswith("烤") or "铁板" in name:
            return "烤物"
    if any(x in name for x in ["煎", "扒"]):
        return "烤物"
    
    # ===== 红烧/炖煮类 =====
    if any(x in name for x in ["红烧", "红焖", "焖"]):
        return "红烧"
    if any(x in name for x in ["炖", "煲", "熬"]):
        return "炖菜"
    if name.endswith("汤"):
        return "汤"
    
    # ===== 炒菜类 =====
    if any(x in name for x in ["炒", "爆", "溜", "煸"]):
        if _has_meat(name):
            return "肉炒菜"
        else:
            return "素菜"
    
    # ===== 凉拌/冷菜 =====
    if any(x in name for x in ["凉拌", "拌", "捞", "冷"]):
        if _has_meat(name):
            return "肉菜"
        else:
            return "素菜"
    
    # ===== 麻辣香锅/冒菜/麻辣烫 =====
    if any(x in name for x in ["香锅", "麻辣香锅", "冒菜", "麻辣烫", "麻辣拌"]):
        return "炖菜"  # 近似用炖菜模板
    
    # ===== 根据名称判断 =====
    # 有饭有肉 → 盖饭
    if "饭" in name and _has_meat(name):
        return "盖饭"
    # 有面有肉 → 拌面
    if "面" in name and _has_meat(name):
        return "拌面"
    # 有粉有肉 → 汤面
    if "粉" in name and _has_meat(name):
        return "汤面"
    
    # 默认根据 AI 分类判断
    if ai_category == "主食":
        return "盖饭"
    elif ai_category == "肉类":
        return "肉菜"
    elif ai_category == "蔬菜":
        return "素菜"
    elif ai_category == "零食":
        return "蛋糕"
    elif ai_category == "饮料":
        return "奶茶"
    
    # 最后兜底
    if _has_meat(name):
        return "肉菜"
    return "素菜"


def _detect_main_ingredient(name: str) -> tuple[str, dict]:
    """识别主要食材"""
    
    # 先处理特殊情况（完整短语优先匹配）
    special_cases = [
        ("鱼香肉丝", "猪肉"),
        ("鱼香茄子", "茄子"),
        ("鱼香鸡", "鸡"),
        ("肉夹馍", "猪肉"),
        ("肉包", "猪肉"),
        ("肉粽", "猪肉"),
        ("肉饭", "猪肉"),
        ("红烧肉", "猪肉"),
        ("红烧排骨", "排骨"),
        ("红烧茄子", "茄子"),
        ("红烧豆腐", "豆腐"),
        ("鸡蛋灌饼", "鸡蛋"),
        ("鸡蛋饼", "鸡蛋"),
        ("蛋炒饭", "鸡蛋"),
        ("番茄炒蛋", "鸡蛋"),
        ("西红柿炒鸡蛋", "鸡蛋"),
        ("韭菜盒子", "鸡蛋"),
        ("烤冷面", "面"),
    ]
    
    for keyword, replacement in special_cases:
        if keyword in name:
            if replacement in INGREDIENT_PROFILE:
                return replacement, INGREDIENT_PROFILE[replacement]
            # 兜底
            return "猪肉", INGREDIENT_PROFILE["猪肉"]
    
    # 按优先级匹配（更具体的在前）
    # 注意：鸡蛋要放在鸡前面，否则"鸡蛋"会先匹配到"鸡"
    ingredients_order = [
        "鸡胸", "鸡腿", "鸡蛋", "蛋", "鸡肉", "鸡",
        "牛柳", "牛肉", "牛",
        "五花肉", "五花", "瘦肉", "排骨", "猪肉", "猪",
        "羊肉", "羊",
        "鸭肉", "鸭",
        "虾", "鱼肉", "鱼",
        "豆腐",
        "土豆", "茄子", "豆角", "青椒", "番茄", "西红柿",
        "黄瓜", "圆白菜", "包菜", "卷心菜", "甘蓝", "白菜", "青菜", "菠菜",
        "西兰花", "菜花", "蘑菇", "木耳", "胡萝卜", "冬瓜", "南瓜", "芹菜",
        "米饭", "米线", "米粉", "河粉", "面条", "面", "粉", "年糕",
        "粥", "饭", "饼",
        "肉",  # 最后兜底的"肉"
    ]
    
    for ing in ingredients_order:
        if ing in name:
            if ing in INGREDIENT_PROFILE:
                return ing, INGREDIENT_PROFILE[ing]
            # 部分名称映射
            if ing in ["鸡", "鸡肉", "鸡胸", "鸡腿"]:
                return "鸡肉", INGREDIENT_PROFILE["鸡肉"]
            if ing in ["牛", "牛肉", "牛柳"]:
                return "牛肉", INGREDIENT_PROFILE["牛肉"]
            if ing in ["猪", "猪肉", "五花", "瘦肉", "排骨"]:
                return "猪肉", INGREDIENT_PROFILE["猪肉"]
            if ing in ["羊", "羊肉"]:
                return "羊肉", INGREDIENT_PROFILE["羊肉"]
            if ing in ["鸭", "鸭肉"]:
                return "鸭肉", INGREDIENT_PROFILE["鸭肉"]
            if ing in ["鱼", "鱼肉"]:
                return "鱼", INGREDIENT_PROFILE["鱼"]
            if ing in ["虾"]:
                return "虾", INGREDIENT_PROFILE["虾"]
            if ing in ["蛋", "鸡蛋"]:
                return "鸡蛋", INGREDIENT_PROFILE["鸡蛋"]
            if ing in ["豆腐"]:
                return "豆腐", INGREDIENT_PROFILE["豆腐"]
            if ing in ["米饭", "饭", "粥"]:
                return "米饭", INGREDIENT_PROFILE["米饭"]
            if ing in ["面", "面条", "粉", "米线", "米粉", "河粉", "年糕"]:
                return "面条", INGREDIENT_PROFILE["面条"]
            if ing in ["圆白菜", "包菜", "卷心菜", "甘蓝"]:
                return "包菜", INGREDIENT_PROFILE["包菜"]
            if ing in ["土豆", "茄子", "豆角", "青椒", "番茄", "西红柿",
                       "黄瓜", "白菜", "青菜", "菠菜", "西兰花", "菜花",
                       "蘑菇", "木耳", "胡萝卜", "冬瓜", "南瓜", "芹菜"]:
                return "蔬菜", INGREDIENT_PROFILE["蔬菜"]
    
    # 默认
    return "未知食材", INGREDIENT_PROFILE["蔬菜"]


def _detect_cooking_factor(name: str) -> float:
    """识别烹饪方式的热量系数"""
    
    # 按系数从大到小匹配
    for method, factor in sorted(COOKING_METHOD_FACTORS.items(), 
                                  key=lambda x: -x[1]):
        if method in name:
            return factor
    
    # 根据菜品类型估算
    if any(x in name for x in ["炸", "酥"]):
        return 1.7
    if any(x in name for x in ["烤", "煎", "铁板"]):
        return 1.35
    if any(x in name for x in ["红烧", "焖", "烧"]):
        return 1.4
    if any(x in name for x in ["炒", "爆", "溜"]):
        return 1.2
    if any(x in name for x in ["炖", "煮", "蒸", "白灼"]):
        return 1.05
    if any(x in name for x in ["凉拌", "拌"]):
        return 1.1
    
    # 默认
    return 1.2


def _calculate_by_template(dish_type: str, ingredient_profile: dict) -> dict:
    """根据菜品类型模板计算基础营养"""
    
    if dish_type not in DISH_TYPE_TEMPLATES:
        # 兜底：直接用食材本身
        return ingredient_profile.copy()
    
    template = DISH_TYPE_TEMPLATES[dish_type]
    total_cal = 0
    total_protein = 0
    total_carbs = 0
    total_fat = 0
    
    # 各成分的基础营养值
    component_nutrition = {
        "meat": ingredient_profile,
        "veg": INGREDIENT_PROFILE["蔬菜"],
        "rice": INGREDIENT_PROFILE["米饭"],
        "noodle": INGREDIENT_PROFILE["面条"],
        "egg": INGREDIENT_PROFILE["鸡蛋"],
        "soup": {"calories": 10, "protein": 0.5, "carbs": 1.0, "fat": 0.5},
        "sauce": {"calories": 80, "protein": 1.0, "carbs": 15.0, "fat": 2.0},
        "oil": {"calories": 900, "protein": 0, "carbs": 0, "fat": 100},
        "coating": {"calories": 350, "protein": 6.0, "carbs": 70.0, "fat": 5.0},
        "seasoning": {"calories": 50, "protein": 1.0, "carbs": 10.0, "fat": 0.5},
        "flour": {"calories": 350, "protein": 10.0, "carbs": 70.0, "fat": 1.5},
        "sugar": {"calories": 400, "protein": 0, "carbs": 100, "fat": 0},
        "fat": {"calories": 900, "protein": 0, "carbs": 0, "fat": 100},
        "milk": {"calories": 54, "protein": 3.0, "carbs": 3.4, "fat": 3.2},
        "tea": {"calories": 1, "protein": 0, "carbs": 0, "fat": 0},
        "topping": {"calories": 100, "protein": 1.0, "carbs": 20.0, "fat": 1.0},
    }
    
    for component, ratio in template.items():
        nutri = component_nutrition.get(component, {"calories": 0, "protein": 0, "carbs": 0, "fat": 0})
        total_cal += nutri["calories"] * ratio
        total_protein += nutri["protein"] * ratio
        total_carbs += nutri["carbs"] * ratio
        total_fat += nutri["fat"] * ratio
    
    return {
        "calories": total_cal,
        "protein": total_protein,
        "carbs": total_carbs,
        "fat": total_fat,
    }


def _apply_cooking_factor(base_nutrition: dict, factor: float) -> dict:
    """
    应用烹饪方式系数

    多出来的热量主要来自油，因此只放大脂肪；热量则由三大营养素反推，
    保证前端「总热量」和「供能比」用的是同一套自洽数据。
    """
    protein = base_nutrition["protein"]
    carbs = base_nutrition["carbs"]
    fat_change = max(0.0, (factor - 1) * 0.7)
    fat = base_nutrition["fat"] * (1 + fat_change)
    calories = protein * 4 + carbs * 4 + fat * 9

    return {
        "calories": round(calories, 1),
        "protein": round(protein, 1),
        "carbs": round(carbs, 1),
        "fat": round(fat, 1),
    }


def _determine_category(name: str, dish_type: str, ai_category: str) -> str:
    """确定食物分类"""
    # 酱料类优先判断（名字里带"酱/汁/油"的基本都是调料）
    if name.endswith("酱") or name.endswith("汁") or name.endswith("油"):
        return "调料"
    if any(x in name for x in ["酱料", "酱汁", "调味料", "蘸料"]):
        return "调料"
    
    # 根据菜品类型判断
    if dish_type in ["盖饭", "拌面", "汤面", "炒饭"]:
        return "菜品"
    if dish_type in ["肉炒菜", "肉菜", "红烧", "炖菜", "炸物", "烤物"]:
        return "菜品"
    if dish_type in ["素菜", "汤"]:
        return "菜品"
    if dish_type in ["蛋糕", "奶茶"]:
        return "零食" if dish_type == "蛋糕" else "饮料"
    
    # 名称关键词判断
    if any(x in name for x in ["饭", "面", "粉", "饼", "包", "饺", "粥"]):
        return "主食"
    if any(x in name for x in ["肉", "鸡", "牛", "猪", "鱼", "虾", "蛋"]):
        return "菜品"
    if any(x in name for x in ["奶茶", "咖啡", "茶", "可乐", "汁"]):
        return "饮料"
    if any(x in name for x in ["蛋糕", "巧克力", "糖", "饼", "冰淇淋"]):
        return "零食"
    
    return ai_category or "菜品"


def _has_meat(name: str) -> bool:
    """判断名称中是否含有肉类关键词"""
    meat_keywords = ["鸡", "牛", "猪", "羊", "鸭", "鱼", "虾", "肉", "蛋", "排骨", "牛柳", "五花"]
    return any(k in name for k in meat_keywords)


def _calc_confidence(name: str, dish_type: str, main_ingredient: str) -> float:
    """计算估算的置信度（0-100）"""
    score = 50  # 基础分
    
    # 能识别出主要食材 +20
    if main_ingredient != "未知食材":
        score += 20
    
    # 能识别出菜品类型 +20
    if dish_type in DISH_TYPE_TEMPLATES:
        score += 20
    
    # 名称长度合适（2-6字最可靠）+10
    if 2 <= len(name) <= 6:
        score += 10
    
    return min(95, score)  # 最高95，永远保留一点不确定性


# 测试用
if __name__ == "__main__":
    test_foods = [
        "宫保鸡丁",
        "鱼香肉丝",
        "黄焖鸡米饭",
        "番茄牛腩面",
        "鸡排饭",
        "麻辣香锅",
        "红烧肉",
        "清炒时蔬",
        "提拉米苏",
        "生椰拿铁",
        "烤冷面",
        "鸡蛋灌饼",
    ]
    
    for food in test_foods:
        result = smart_estimate(food)
        print(f"{food}: {result['calories']}kcal "
              f"(蛋白{result['protein']}g 碳水{result['carbs']}g 脂肪{result['fat']}g) "
              f"[{result['category']}] "
              f"置信度{result['confidence']}% "
              f"方法: {result['estimate_method']}")
