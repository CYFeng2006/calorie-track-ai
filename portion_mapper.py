"""
生活化量词映射表
================
把抽象的"克数"转换成普通人有直观概念的生活化量词
用户选择量词后，系统自动换算成对应的克数

设计原则：
1. 量词必须是日常生活中人们常说的表达
2. 每个量词附带大约克数，既方便理解又有参考
3. 不同类别的食物有不同的量词体系
4. 尽量丰富，让用户总能找到一个"差不多"的选项
"""

# 通用量词（按类别划分）
# 设计原则：
# 1. 量词必须是日常真的会说的话（拒绝"几筷子"这种奇怪表达）
# 2. 有清晰的视觉参照，用户一看就知道选哪个
# 3. 档位不要太多，5-8个最合适，太多反而选择困难
CATEGORY_PORTION_OPTIONS = {
    "主食": [
        {"label": "小半碗", "grams": 80, "description": "约80g，半碗不到"},
        {"label": "一小碗", "grams": 100, "description": "约100g，女生小碗"},
        {"label": "正常一碗", "grams": 150, "description": "约150g，普通饭碗"},
        {"label": "一大碗", "grams": 250, "description": "约250g，大碗"},
        {"label": "满满一碗", "grams": 300, "description": "约300g，饭冒出来了"},
        {"label": "一拳大小", "grams": 200, "description": "约200g，握紧的拳头"},
    ],
    "肉类": [
        {"label": "一小块", "grams": 50, "description": "约50g，两三口就吃完"},
        {"label": "正常一块", "grams": 100, "description": "约100g，普通一块"},
        {"label": "一大块", "grams": 150, "description": "约150g，大块肉"},
        {"label": "一整盘", "grams": 250, "description": "约250g，一盘全是肉"},
        {"label": "手掌心大小", "grams": 100, "description": "约100g，跟手掌心差不多"},
    ],
    "蔬菜": [
        {"label": "一小碟", "grams": 80, "description": "约80g，小碟配菜"},
        {"label": "正常一盘", "grams": 200, "description": "约200g，普通一盘菜"},
        {"label": "一大盘", "grams": 300, "description": "约300g，大盘蔬菜"},
        {"label": "一拳头", "grams": 150, "description": "约150g，一个拳头那么多"},
        {"label": "两三片", "grams": 50, "description": "约50g，就几片"},
    ],
    "水果": [
        {"label": "一个小的", "grams": 100, "description": "约100g，小个水果"},
        {"label": "正常一个", "grams": 180, "description": "约180g，中等大小"},
        {"label": "一个大的", "grams": 250, "description": "约250g，大个水果"},
        {"label": "切好一小碗", "grams": 150, "description": "约150g，切好装碗里"},
        {"label": "切好一大碗", "grams": 300, "description": "约300g，一大碗果切"},
    ],
    "零食": [
        {"label": "一小包", "grams": 50, "description": "约50g，小包装"},
        {"label": "正常一包", "grams": 100, "description": "约100g，普通包装"},
        {"label": "一大包", "grams": 200, "description": "约200g，家庭装"},
        {"label": "一小块", "grams": 30, "description": "约30g，掰一小块"},
        {"label": "一小把", "grams": 30, "description": "约30g，抓一小把"},
    ],
    "饮料": [
        {"label": "小杯", "grams": 250, "description": "约250ml，小杯"},
        {"label": "中杯", "grams": 400, "description": "约400ml，中杯"},
        {"label": "大杯", "grams": 600, "description": "约600ml，大杯"},
        {"label": "一瓶", "grams": 500, "description": "约500ml，普通瓶装"},
        {"label": "一罐", "grams": 330, "description": "约330ml，罐装可乐那种"},
        {"label": "喝了一半", "grams": 250, "description": "约250ml，剩一半"},
    ],
    "菜品": [
        {"label": "一小份", "grams": 150, "description": "约150g，单人小份"},
        {"label": "正常一份", "grams": 250, "description": "约250g，普通一份菜"},
        {"label": "一大份", "grams": 400, "description": "约400g，大盘菜"},
        {"label": "外卖小份", "grams": 300, "description": "约300g，外卖小份"},
        {"label": "外卖正常份", "grams": 400, "description": "约400g，外卖正常份"},
        {"label": "外卖大份", "grams": 500, "description": "约500g，外卖大份"},
    ],
    "调料": [
        {"label": "就挤了一点", "grams": 10, "description": "约10g，意思意思"},
        {"label": "一勺左右", "grams": 20, "description": "约20g，普通一勺"},
        {"label": "两勺", "grams": 40, "description": "约40g，放得比较多"},
        {"label": "一整包酱", "grams": 30, "description": "约30g，外卖那种小酱包"},
        {"label": "厚厚一层", "grams": 60, "description": "约60g，铺得满满的"},
    ],
}


# 特定食物的定制化量词（优先级高于类别通用量词）
FOOD_SPECIFIC_PORTIONS = {
    "米饭": [
        {"label": "一小口", "grams": 30, "description": "约30g，一两口"},
        {"label": "小半碗", "grams": 80, "description": "约80g，半碗不到"},
        {"label": "一小碗", "grams": 100, "description": "约100g，女生小碗"},
        {"label": "正常一碗", "grams": 150, "description": "约150g，普通饭碗"},
        {"label": "一大碗", "grams": 250, "description": "约250g，大碗"},
        {"label": "满满一碗", "grams": 300, "description": "约300g，冒尖"},
        {"label": "一拳大小", "grams": 200, "description": "约200g，握紧的拳头"},
        {"label": "半拳", "grams": 100, "description": "约100g，半个拳头"},
        {"label": "两拳", "grams": 400, "description": "约400g，两个拳头"},
    ],
    "鸡蛋": [
        {"label": "一个", "grams": 50, "description": "约50g，中等大小"},
        {"label": "两个", "grams": 100, "description": "约100g，两个"},
        {"label": "三个", "grams": 150, "description": "约150g，三个"},
        {"label": "半个", "grams": 25, "description": "约25g，半个鸡蛋"},
    ],
    "苹果": [
        {"label": "一个小的", "grams": 100, "description": "约100g，小苹果"},
        {"label": "正常一个", "grams": 180, "description": "约180g，中等大小"},
        {"label": "一个大的", "grams": 250, "description": "约250g，大苹果"},
        {"label": "半个", "grams": 90, "description": "约90g，一半"},
    ],
    "香蕉": [
        {"label": "一根小的", "grams": 100, "description": "约100g，小香蕉"},
        {"label": "正常一根", "grams": 120, "description": "约120g，中等大小"},
        {"label": "一根大的", "grams": 180, "description": "约180g，大香蕉"},
        {"label": "半根", "grams": 60, "description": "约60g，半根"},
    ],
    "奶茶": [
        {"label": "小杯", "grams": 350, "description": "约350ml，小杯"},
        {"label": "中杯", "grams": 500, "description": "约500ml，中杯"},
        {"label": "大杯", "grams": 700, "description": "约700ml，大杯"},
        {"label": "半杯", "grams": 250, "description": "约250ml，喝了一半"},
        {"label": "几口", "grams": 100, "description": "约100ml，喝几口"},
    ],
    "可乐": [
        {"label": "一罐", "grams": 330, "description": "约330ml，罐装"},
        {"label": "一小瓶", "grams": 500, "description": "约500ml，小瓶"},
        {"label": "大瓶", "grams": 1000, "description": "约1L，大瓶"},
        {"label": "半罐", "grams": 165, "description": "约165ml，半罐"},
        {"label": "几口", "grams": 100, "description": "约100ml，喝几口"},
    ],
    "汉堡": [
        {"label": "一个", "grams": 200, "description": "约200g，普通汉堡"},
        {"label": "大汉堡", "grams": 300, "description": "约300g，双层/巨无霸"},
        {"label": "半个", "grams": 100, "description": "约100g，吃了一半"},
    ],
    "披萨": [
        {"label": "一块", "grams": 100, "description": "约100g，一块切片"},
        {"label": "两块", "grams": 200, "description": "约200g，两块"},
        {"label": "三块", "grams": 300, "description": "约300g，三块"},
        {"label": "半个披萨", "grams": 400, "description": "约400g，一半"},
        {"label": "一整个", "grams": 800, "description": "约800g，9寸整个"},
    ],
    "薯条": [
        {"label": "小份", "grams": 70, "description": "约70g，小份薯条"},
        {"label": "中份", "grams": 110, "description": "约110g，中份"},
        {"label": "大份", "grams": 150, "description": "约150g，大份"},
        {"label": "几根", "grams": 30, "description": "约30g，几根"},
    ],
    "炸鸡": [
        {"label": "一块", "grams": 80, "description": "约80g，一块炸鸡"},
        {"label": "两块", "grams": 160, "description": "约160g，两块"},
        {"label": "三块", "grams": 240, "description": "约240g，三块"},
        {"label": "半只", "grams": 300, "description": "约300g，半只鸡"},
        {"label": "一只", "grams": 600, "description": "约600g，整只鸡"},
    ],
    "饺子": [
        {"label": "5个", "grams": 100, "description": "约100g，5个饺子"},
        {"label": "10个", "grams": 200, "description": "约200g，10个饺子"},
        {"label": "15个", "grams": 300, "description": "约300g，15个饺子"},
        {"label": "20个", "grams": 400, "description": "约400g，20个饺子"},
    ],
    "包子": [
        {"label": "一个", "grams": 100, "description": "约100g，普通包子"},
        {"label": "两个", "grams": 200, "description": "约200g，两个包子"},
        {"label": "三个", "grams": 300, "description": "约300g，三个包子"},
        {"label": "小笼包一笼", "grams": 200, "description": "约200g，一笼小笼包"},
    ],
    "寿司": [
        {"label": "2个", "grams": 60, "description": "约60g，两个寿司"},
        {"label": "4个", "grams": 120, "description": "约120g，四个寿司"},
        {"label": "6个", "grams": 180, "description": "约180g，六个寿司"},
        {"label": "一盘（12个）", "grams": 360, "description": "约360g，一盘"},
    ],
    "酸奶": [
        {"label": "一小杯", "grams": 100, "description": "约100g，小杯"},
        {"label": "正常一杯", "grams": 150, "description": "约150g，普通杯"},
        {"label": "一大杯", "grams": 250, "description": "约250g，大杯"},
        {"label": "一盒", "grams": 200, "description": "约200g，盒装酸奶"},
    ],
    "坚果": [
        {"label": "一小把", "grams": 20, "description": "约20g，一小把"},
        {"label": "一大把", "grams": 40, "description": "约40g，一大把"},
        {"label": "一小包", "grams": 30, "description": "约30g，小包装"},
        {"label": "几颗", "grams": 10, "description": "约10g，几颗"},
    ],
    "沙拉": [
        {"label": "一小碗", "grams": 100, "description": "约100g，小份沙拉"},
        {"label": "正常一碗", "grams": 200, "description": "约200g，普通一份"},
        {"label": "一大碗", "grams": 350, "description": "约350g，大份沙拉"},
    ],
    "咖啡": [
        {"label": "小杯", "grams": 200, "description": "约200ml，小杯"},
        {"label": "中杯", "grams": 350, "description": "约350ml，中杯"},
        {"label": "大杯", "grams": 500, "description": "约500ml，大杯"},
        {"label": "几口", "grams": 50, "description": "约50ml，喝几口"},
    ],
    # ===== 各种鸡肉 =====
    "鸡排": [
        {"label": "一小块", "grams": 80, "description": "约80g，小鸡排"},
        {"label": "正常一块", "grams": 120, "description": "约120g，普通鸡排"},
        {"label": "大鸡排", "grams": 180, "description": "约180g，大鸡排"},
        {"label": "半块", "grams": 60, "description": "约60g，吃了一半"},
    ],
    "香煎鸡排": [
        {"label": "一块", "grams": 120, "description": "约120g，普通大小"},
        {"label": "大的一块", "grams": 180, "description": "约180g，大鸡排"},
        {"label": "半块", "grams": 60, "description": "约60g，一半"},
    ],
    "脆皮鸡排": [
        {"label": "一块", "grams": 150, "description": "约150g，带皮鸡排"},
        {"label": "大的一块", "grams": 220, "description": "约220g，大的"},
        {"label": "半块", "grams": 75, "description": "约75g，一半"},
    ],
    "鸡腿": [
        {"label": "一个小的", "grams": 100, "description": "约100g，小鸡腿"},
        {"label": "正常一个", "grams": 150, "description": "约150g，中等大小"},
        {"label": "一个大的", "grams": 200, "description": "约200g，大鸡腿"},
        {"label": "半个", "grams": 75, "description": "约75g，半只鸡腿"},
        {"label": "两个", "grams": 300, "description": "约300g，两个鸡腿"},
    ],
    "鸡翅": [
        {"label": "一个", "grams": 40, "description": "约40g，一个鸡翅"},
        {"label": "两个", "grams": 80, "description": "约80g，两个"},
        {"label": "四个", "grams": 160, "description": "约160g，四个"},
        {"label": "六个", "grams": 240, "description": "约240g，六个"},
    ],
    "鸡胸肉": [
        {"label": "一小块", "grams": 80, "description": "约80g，小份"},
        {"label": "正常一块", "grams": 120, "description": "约120g，普通大小"},
        {"label": "一大块", "grams": 180, "description": "约180g，大的一块"},
        {"label": "半块", "grams": 60, "description": "约60g，一半"},
    ],
    # ===== 猪牛羊 =====
    "牛排": [
        {"label": "小块", "grams": 100, "description": "约100g，儿童牛排"},
        {"label": "正常一块", "grams": 150, "description": "约150g，普通牛排"},
        {"label": "大块", "grams": 220, "description": "约220g，大牛排"},
        {"label": "半块", "grams": 75, "description": "约75g，吃了一半"},
    ],
    "猪肉": [
        {"label": "一小块", "grams": 50, "description": "约50g，几片肉"},
        {"label": "正常一份", "grams": 100, "description": "约100g，一份肉"},
        {"label": "一大份", "grams": 150, "description": "约150g，肉很多"},
    ],
    "五花肉": [
        {"label": "两三片", "grams": 50, "description": "约50g，两三片"},
        {"label": "五六片", "grams": 100, "description": "约100g，五六片"},
        {"label": "十片左右", "grams": 180, "description": "约180g，十片"},
    ],
    "排骨": [
        {"label": "一块", "grams": 40, "description": "约40g，一块排骨"},
        {"label": "三块", "grams": 120, "description": "约120g，三块"},
        {"label": "五块", "grams": 200, "description": "约200g，五块"},
        {"label": "一小盘", "grams": 250, "description": "约250g，一盘"},
    ],
    "牛肉": [
        {"label": "几片", "grams": 50, "description": "约50g，几片牛肉"},
        {"label": "正常一份", "grams": 100, "description": "约100g，一份"},
        {"label": "一大份", "grams": 150, "description": "约150g，肉很多"},
    ],
    "羊肉": [
        {"label": "几片", "grams": 50, "description": "约50g，几片"},
        {"label": "正常一份", "grams": 100, "description": "约100g，一份"},
        {"label": "一大份", "grams": 150, "description": "约150g，很多"},
    ],
    # ===== 鱼虾海鲜 =====
    "鱼": [
        {"label": "一小块", "grams": 80, "description": "约80g，一块鱼肉"},
        {"label": "正常一块", "grams": 120, "description": "约120g，一块鱼排"},
        {"label": "半条", "grams": 200, "description": "约200g，半条鱼"},
        {"label": "一条小的", "grams": 300, "description": "约300g，整条小鱼"},
    ],
    "三文鱼": [
        {"label": "一片", "grams": 60, "description": "约60g，一片三文鱼"},
        {"label": "两片", "grams": 120, "description": "约120g，两片"},
        {"label": "三块", "grams": 150, "description": "约150g，三块"},
    ],
    "虾": [
        {"label": "5只", "grams": 50, "description": "约50g，5只虾"},
        {"label": "10只", "grams": 100, "description": "约100g，10只"},
        {"label": "15只", "grams": 150, "description": "约150g，15只"},
        {"label": "一盘", "grams": 250, "description": "约250g，一盘虾"},
    ],
    "豆腐": [
        {"label": "一小块", "grams": 80, "description": "约80g，一小块"},
        {"label": "正常一块", "grams": 150, "description": "约150g，一块豆腐"},
        {"label": "一大块", "grams": 250, "description": "约250g，一大块"},
        {"label": "半块", "grams": 75, "description": "约75g，半块"},
    ],
    "肉丸": [
        {"label": "3个", "grams": 60, "description": "约60g，三个丸子"},
        {"label": "5个", "grams": 100, "description": "约100g，五个"},
        {"label": "8个", "grams": 160, "description": "约160g，八个"},
        {"label": "十几个", "grams": 250, "description": "约250g，十几个"},
    ],
    # ===== 蔬菜 =====
    "西兰花": [
        {"label": "几朵", "grams": 50, "description": "约50g，三四朵"},
        {"label": "一小份", "grams": 100, "description": "约100g，小份"},
        {"label": "正常一份", "grams": 150, "description": "约150g，一份"},
        {"label": "一大份", "grams": 250, "description": "约250g，很多"},
    ],
    "土豆": [
        {"label": "小的一个", "grams": 100, "description": "约100g，小土豆"},
        {"label": "正常一个", "grams": 150, "description": "约150g，中等大小"},
        {"label": "大的一个", "grams": 250, "description": "约250g，大土豆"},
        {"label": "半个", "grams": 75, "description": "约75g，半个"},
    ],
    "黄瓜": [
        {"label": "半根", "grams": 100, "description": "约100g，半根"},
        {"label": "一根小的", "grams": 150, "description": "约150g，小黄瓜"},
        {"label": "正常一根", "grams": 200, "description": "约200g，正常大小"},
        {"label": "几小块", "grams": 50, "description": "约50g，几块黄瓜"},
    ],
    "西红柿": [
        {"label": "一个小的", "grams": 100, "description": "约100g，小的"},
        {"label": "正常一个", "grams": 150, "description": "约150g，中等大小"},
        {"label": "一个大的", "grams": 200, "description": "约200g，大番茄"},
        {"label": "半个", "grams": 75, "description": "约75g，一半"},
    ],
    "白菜": [
        {"label": "几片叶子", "grams": 50, "description": "约50g，几片"},
        {"label": "一小份", "grams": 100, "description": "约100g，小份"},
        {"label": "正常一份", "grams": 200, "description": "约200g，一份"},
    ],
    "青菜": [
        {"label": "一小把", "grams": 80, "description": "约80g，一小把"},
        {"label": "正常一把", "grams": 150, "description": "约150g，一把"},
        {"label": "一大把", "grams": 250, "description": "约250g，一大把"},
    ],
    "蘑菇": [
        {"label": "几朵", "grams": 30, "description": "约30g，几朵"},
        {"label": "一小份", "grams": 80, "description": "约80g，小份"},
        {"label": "正常一份", "grams": 150, "description": "约150g，一份"},
    ],
    "胡萝卜": [
        {"label": "半根", "grams": 50, "description": "约50g，半根"},
        {"label": "一根", "grams": 100, "description": "约100g，一根胡萝卜"},
        {"label": "几片", "grams": 30, "description": "约30g，几片"},
    ],
    "玉米": [
        {"label": "半根", "grams": 100, "description": "约100g，半根玉米"},
        {"label": "一根小的", "grams": 150, "description": "约150g，小玉米"},
        {"label": "正常一根", "grams": 200, "description": "约200g，正常大小"},
    ],
    "茄子": [
        {"label": "小的一个", "grams": 100, "description": "约100g，小茄子"},
        {"label": "正常一个", "grams": 200, "description": "约200g，中等大小"},
        {"label": "半个", "grams": 100, "description": "约100g，半个"},
    ],
    # ===== 主食 =====
    "面条": [
        {"label": "一小碗", "grams": 100, "description": "约100g，小碗面"},
        {"label": "正常一碗", "grams": 150, "description": "约150g，普通一碗"},
        {"label": "一大碗", "grams": 250, "description": "约250g，大碗面"},
        {"label": "半拳", "grams": 80, "description": "约80g，半拳头量"},
        {"label": "一拳", "grams": 150, "description": "约150g，一个拳头"},
    ],
    "馒头": [
        {"label": "一个小的", "grams": 80, "description": "约80g，小馒头"},
        {"label": "正常一个", "grams": 120, "description": "约120g，普通馒头"},
        {"label": "大的一个", "grams": 200, "description": "约200g，大馒头"},
        {"label": "半个", "grams": 60, "description": "约60g，半个馒头"},
    ],
    "面包": [
        {"label": "一片", "grams": 30, "description": "约30g，一片吐司"},
        {"label": "两片", "grams": 60, "description": "约60g，两片吐司"},
        {"label": "一个餐包", "grams": 80, "description": "约80g，一个小餐包"},
        {"label": "一大片", "grams": 50, "description": "约50g，厚切吐司"},
    ],
    "炒饭": [
        {"label": "小半碗", "grams": 100, "description": "约100g，半碗不到"},
        {"label": "一小碗", "grams": 150, "description": "约150g，小碗"},
        {"label": "正常一碗", "grams": 200, "description": "约200g，普通一碗"},
        {"label": "一大碗", "grams": 300, "description": "约300g，大碗"},
    ],
    "粥": [
        {"label": "一小碗", "grams": 200, "description": "约200g，小碗粥"},
        {"label": "正常一碗", "grams": 300, "description": "约300g，普通一碗"},
        {"label": "一大碗", "grams": 450, "description": "约450g，大碗粥"},
        {"label": "几口", "grams": 50, "description": "约50g，喝几口"},
    ],
    "米粉": [
        {"label": "一小碗", "grams": 100, "description": "约100g，小碗"},
        {"label": "正常一碗", "grams": 180, "description": "约180g，普通一碗"},
        {"label": "一大碗", "grams": 280, "description": "约280g，大碗"},
    ],
    "米线": [
        {"label": "一小碗", "grams": 120, "description": "约120g，小碗"},
        {"label": "正常一碗", "grams": 200, "description": "约200g，普通一碗"},
        {"label": "一大碗", "grams": 300, "description": "约300g，大碗"},
    ],
    # ===== 酱料 =====
    "番茄酱": [
        {"label": "挤了一点", "grams": 10, "description": "约10g，意思意思"},
        {"label": "挤一条", "grams": 20, "description": "约20g，一条番茄酱"},
        {"label": "挤了很多", "grams": 40, "description": "约40g，挤了一大堆"},
    ],
    "沙拉酱": [
        {"label": "淋了一点", "grams": 10, "description": "约10g，随便淋点"},
        {"label": "正常一勺", "grams": 20, "description": "约20g，一勺左右"},
        {"label": "加了很多", "grams": 40, "description": "约40g，厚厚一层沙拉酱"},
    ],
    "芝麻酱": [
        {"label": "一小勺", "grams": 10, "description": "约10g，就一点"},
        {"label": "一勺", "grams": 25, "description": "约25g，正常一勺"},
        {"label": "两勺麻酱", "grams": 50, "description": "约50g，麻酱给得很足"},
    ],
    "蘑菇酱": [
        {"label": "薄薄一层", "grams": 15, "description": "约15g，浇了一点"},
        {"label": "正常一份", "grams": 30, "description": "约30g，普通一份酱"},
        {"label": "厚厚一层", "grams": 50, "description": "约50g，蘑菇酱很多"},
    ],
    "黑椒酱": [
        {"label": "淋了一点", "grams": 15, "description": "约15g，就淋点汁"},
        {"label": "正常一份", "grams": 30, "description": "约30g，普通一份黑椒汁"},
        {"label": "加了很多", "grams": 50, "description": "约50g，黑椒汁很多"},
    ],
    "咖喱酱": [
        {"label": "一勺咖喱", "grams": 30, "description": "约30g，一勺"},
        {"label": "正常一份", "grams": 60, "description": "约60g，普通一份咖喱"},
        {"label": "咖喱很多", "grams": 100, "description": "约100g，咖喱给得很足"},
    ],
    "辣椒油": [
        {"label": "几滴", "grams": 3, "description": "约3g，点几滴意思下"},
        {"label": "一勺辣油", "grams": 8, "description": "约8g，放了一勺"},
        {"label": "放了很多", "grams": 20, "description": "约20g，红彤彤一片"},
    ],
    # ===== 饮料 =====
    "牛奶": [
        {"label": "小盒", "grams": 200, "description": "约200ml，小盒"},
        {"label": "正常一盒", "grams": 250, "description": "约250ml，普通盒"},
        {"label": "大盒", "grams": 500, "description": "约500ml，大盒"},
        {"label": "半杯", "grams": 125, "description": "约125ml，半杯"},
        {"label": "几口", "grams": 50, "description": "约50ml，喝几口"},
    ],
    "果汁": [
        {"label": "一小杯", "grams": 200, "description": "约200ml，小杯"},
        {"label": "正常一杯", "grams": 300, "description": "约300ml，普通一杯"},
        {"label": "一大杯", "grams": 500, "description": "约500ml，大杯"},
        {"label": "几口", "grams": 50, "description": "约50ml，喝几口"},
    ],
    "豆浆": [
        {"label": "小杯", "grams": 250, "description": "约250ml，小杯"},
        {"label": "中杯", "grams": 350, "description": "约350ml，中杯"},
        {"label": "大杯", "grams": 500, "description": "约500ml，大杯"},
        {"label": "几口", "grams": 50, "description": "约50ml，喝几口"},
    ],
    "拿铁": [
        {"label": "小杯", "grams": 250, "description": "约250ml，小杯"},
        {"label": "中杯", "grams": 350, "description": "约350ml，中杯"},
        {"label": "大杯", "grams": 500, "description": "约500ml，大杯"},
        {"label": "几口", "grams": 50, "description": "约50ml，喝几口"},
    ],
    "生椰拿铁": [
        {"label": "小杯", "grams": 250, "description": "约250ml，小杯"},
        {"label": "中杯", "grams": 350, "description": "约350ml，中杯"},
        {"label": "大杯", "grams": 500, "description": "约500ml，大杯"},
    ],
    # ===== 零食甜品 =====
    "薯片": [
        {"label": "一小包", "grams": 30, "description": "约30g，小包装"},
        {"label": "正常一包", "grams": 70, "description": "约70g，普通袋"},
        {"label": "大包", "grams": 150, "description": "约150g，家庭装"},
        {"label": "几片", "grams": 10, "description": "约10g，吃了几片"},
    ],
    "巧克力": [
        {"label": "一小块", "grams": 10, "description": "约10g，一小块"},
        {"label": "两三块", "grams": 30, "description": "约30g，两三块"},
        {"label": "一整条", "grams": 50, "description": "约50g，一条巧克力"},
        {"label": "一大块", "grams": 100, "description": "约100g，大板巧克力"},
    ],
    "蛋糕": [
        {"label": "一小块", "grams": 50, "description": "约50g，小切块"},
        {"label": "正常一块", "grams": 100, "description": "约100g，普通一块"},
        {"label": "大一块", "grams": 150, "description": "约150g，厚切蛋糕"},
        {"label": "整个", "grams": 500, "description": "约500g，六寸整个"},
    ],
    "冰淇淋": [
        {"label": "一个球", "grams": 60, "description": "约60g，一个球"},
        {"label": "两个球", "grams": 120, "description": "约120g，两个球"},
        {"label": "一支甜筒", "grams": 100, "description": "约100g，甜筒"},
        {"label": "一杯", "grams": 150, "description": "约150g，杯装"},
    ],
    "饼干": [
        {"label": "两三片", "grams": 20, "description": "约20g，几片"},
        {"label": "一小包", "grams": 50, "description": "约50g，小包装"},
        {"label": "正常一包", "grams": 100, "description": "约100g，一包"},
    ],
    "坚果": [
        {"label": "几颗", "grams": 10, "description": "约10g，几颗"},
        {"label": "一小把", "grams": 20, "description": "约20g，一小把"},
        {"label": "一大把", "grams": 40, "description": "约40g，一大把"},
        {"label": "一小包", "grams": 30, "description": "约30g，小包装"},
    ],
    "薯条": [
        {"label": "几根", "grams": 30, "description": "约30g，几根"},
        {"label": "小份", "grams": 70, "description": "约70g，小份薯条"},
        {"label": "中份", "grams": 110, "description": "约110g，中份"},
        {"label": "大份", "grams": 150, "description": "约150g，大份"},
    ],
    "鸡块": [
        {"label": "一块", "grams": 30, "description": "约30g，一块鸡块"},
        {"label": "三块", "grams": 90, "description": "约90g，三块"},
        {"label": "五块", "grams": 150, "description": "约150g，五块"},
    ],
    "鸡米花": [
        {"label": "一小份", "grams": 50, "description": "约50g，小份"},
        {"label": "正常一份", "grams": 100, "description": "约100g，普通一份"},
        {"label": "大份", "grams": 150, "description": "约150g，大份"},
    ],
    # ===== 常见中式早餐 =====
    "包子": [
        {"label": "一个", "grams": 100, "description": "约100g，普通包子"},
        {"label": "两个", "grams": 200, "description": "约200g，两个包子"},
        {"label": "三个", "grams": 300, "description": "约300g，三个包子"},
        {"label": "小笼包一笼", "grams": 200, "description": "约200g，一笼小笼包"},
    ],
    "饺子": [
        {"label": "5个", "grams": 100, "description": "约100g，5个饺子"},
        {"label": "10个", "grams": 200, "description": "约200g，10个饺子"},
        {"label": "15个", "grams": 300, "description": "约300g，15个饺子"},
        {"label": "20个", "grams": 400, "description": "约400g，20个饺子"},
    ],
    "煎饼果子": [
        {"label": "一套", "grams": 200, "description": "约200g，一套煎饼"},
        {"label": "半套", "grams": 100, "description": "约100g，吃了一半"},
    ],
    "肉夹馍": [
        {"label": "一个", "grams": 200, "description": "约200g，普通肉夹馍"},
        {"label": "大的一个", "grams": 300, "description": "约300g，大的"},
        {"label": "半个", "grams": 100, "description": "约100g，一半"},
    ],
    "油条": [
        {"label": "一根", "grams": 60, "description": "约60g，一根油条"},
        {"label": "两根", "grams": 120, "description": "约120g，两根"},
        {"label": "半根", "grams": 30, "description": "约30g，半根"},
    ],
    "烧麦": [
        {"label": "2个", "grams": 80, "description": "约80g，两个烧麦"},
        {"label": "4个", "grams": 160, "description": "约160g，四个"},
        {"label": "6个", "grams": 240, "description": "约240g，六个"},
    ],
    "馄饨": [
        {"label": "10个", "grams": 150, "description": "约150g，10个馄饨"},
        {"label": "15个", "grams": 220, "description": "约220g，15个"},
        {"label": "20个", "grams": 300, "description": "约300g，20个"},
    ],
}


def get_portion_options(food_name: str, category: str) -> list[dict]:
    """
    获取指定食物的分量选项
    
    优先级：特定食物定制 > 类别通用
    """
    # 1. 先看有没有特定食物的定制量词
    if food_name in FOOD_SPECIFIC_PORTIONS:
        return FOOD_SPECIFIC_PORTIONS[food_name]
    
    # 2. 再看类别通用量词
    if category in CATEGORY_PORTION_OPTIONS:
        return CATEGORY_PORTION_OPTIONS[category]
    
    # 3. 默认通用选项
    return [
        {"label": "少量", "grams": 50, "description": "约50g，少量"},
        {"label": "正常一份", "grams": 150, "description": "约150g，正常一份"},
        {"label": "大量", "grams": 300, "description": "约300g，大量"},
    ]


def estimate_portion_by_visual(food_name: str, category: str, 
                               visual_hint: str, estimated_grams: float) -> dict:
    """
    根据 AI 的视觉估算，匹配最合适的量词选项
    
    Args:
        food_name: 食物名称
        category: 食物类别
        visual_hint: AI 给出的视觉描述
        estimated_grams: AI 估算的克数
        
    Returns:
        最匹配的量词选项字典
    """
    options = get_portion_options(food_name, category)
    
    # 如果 AI 估算了克数，找最接近的选项
    if estimated_grams and estimated_grams > 0:
        best_match = options[len(options)//2]  # 默认中间值
        min_diff = float('inf')
        
        for opt in options:
            diff = abs(opt["grams"] - estimated_grams)
            if diff < min_diff:
                min_diff = diff
                best_match = opt
        
        return best_match
    
    # 根据视觉提示关键词匹配
    visual_hint = visual_hint or ""
    hint_lower = visual_hint.lower()
    
    # 关键词映射到选项索引（从小到大）
    if any(word in hint_lower for word in ["少", "小", "半", "几口", "几筷子", "几片", "几颗", "一小块"]):
        return options[0] if len(options) > 0 else options[len(options)//2]
    elif any(word in hint_lower for word in ["大", "多", "满", "一大", "满满"]):
        return options[-1] if len(options) > 0 else options[len(options)//2]
    elif any(word in hint_lower for word in ["正常", "普通", "一般", "中等", "中"]):
        return options[len(options)//2]
    
    # 默认返回中间值
    return options[len(options)//2]


def grams_to_description(grams: float, food_name: str = "", food_type: str = "其他") -> str:
    """
    把克数转换成生活化描述（反向换算）
    
    用户拖动滑块时，实时告诉TA：现在的克数大概相当于多少
    
    Args:
        grams: 克数
        food_name: 食物名称（用于特定食物的定制描述）
        food_type: 食物类型（主食/肉类/蔬菜等）
    
    Returns:
        生活化描述字符串，比如"正常一碗"、"手掌大一块"
    """
    grams = float(grams)
    name = (food_name or "").lower()
    
    # ===== 特定食物的定制描述 =====
    
    # 鸡蛋
    if "蛋" in name and food_type in ["肉类", "其他"]:
        if grams < 25:
            return "半个鸡蛋"
        elif grams < 45:
            return "一个小鸡蛋"
        elif grams < 65:
            return "一个正常鸡蛋"
        elif grams < 90:
            return "一个大鸡蛋"
        else:
            return f"约 {grams/50:.1f} 个鸡蛋"
    
    # 鸡排/鸡腿
    if "鸡排" in name:
        if grams < 80:
            return "一小块鸡排"
        elif grams < 120:
            return "正常一块鸡排"
        elif grams < 180:
            return "大鸡排"
        else:
            return "超大一块鸡排"
    
    if "鸡腿" in name:
        if grams < 80:
            return "一个小鸡腿"
        elif grams < 130:
            return "正常一个鸡腿"
        elif grams < 200:
            return "一个大鸡腿"
        else:
            return "超大鸡腿"
    
    # 饺子/馄饨
    if "饺" in name or "馄饨" in name:
        count = max(1, round(grams / 20))
        return f"约 {count} 个"
    
    # 包子
    if "包" in name and food_type == "主食":
        if grams < 50:
            return "一个小包子"
        elif grams < 90:
            return "正常一个包子"
        elif grams < 150:
            return "一个大包子"
        else:
            return f"约 {grams/80:.1f} 个包子"
    
    # 饮料/奶茶/咖啡
    if food_type == "饮料":
        if grams < 200:
            return "小半杯"
        elif grams < 350:
            return "小杯"
        elif grams < 500:
            return "中杯"
        elif grams < 700:
            return "大杯"
        else:
            return "超大杯"
    
    # 调料
    if food_type == "调料":
        if grams < 5:
            return "就一点点"
        elif grams < 15:
            return "一小勺"
        elif grams < 30:
            return "正常一勺"
        elif grams < 50:
            return "两勺的样子"
        else:
            return "加了很多"
    
    # 水果
    if food_type == "水果":
        if grams < 80:
            return "一小块"
        elif grams < 150:
            return "一个小的"
        elif grams < 250:
            return "正常一个"
        elif grams < 400:
            return "一个大的"
        else:
            return "好几个"
    
    # ===== 按类型的通用描述 =====
    
    # 主食（米饭、面等）
    if food_type == "主食":
        if grams < 50:
            return "就几口"
        elif grams < 100:
            return "小半碗"
        elif grams < 150:
            return "一小碗"
        elif grams < 220:
            return "正常一碗"
        elif grams < 300:
            return "一大碗"
        elif grams < 400:
            return "满满一碗"
        else:
            return "超级多（两大碗）"
    
    # 肉类
    if food_type == "肉类":
        if grams < 50:
            return "两三口的量"
        elif grams < 100:
            return "一小块"
        elif grams < 180:
            return "正常一块/一份"
        elif grams < 280:
            return "一大块/一份"
        else:
            return "好多肉"
    
    # 蔬菜
    if food_type == "蔬菜":
        if grams < 40:
            return "就几筷子"
        elif grams < 100:
            return "一小碟"
        elif grams < 200:
            return "正常一盘"
        elif grams < 350:
            return "一大盘"
        else:
            return "好多菜"
    
    # 菜品（炒菜、炖菜等）
    if food_type == "菜品":
        if grams < 80:
            return "一小份"
        elif grams < 180:
            return "正常一份"
        elif grams < 300:
            return "一大份"
        else:
            return "超大一份"
    
    # 零食
    if food_type == "零食":
        if grams < 20:
            return "一两口"
        elif grams < 50:
            return "一小把"
        elif grams < 100:
            return "正常一份"
        elif grams < 200:
            return "一大袋"
        else:
            return "好多"
    
    # 兜底
    if grams < 30:
        return "很少一点"
    elif grams < 100:
        return "一小份"
    elif grams < 200:
        return "正常一份"
    elif grams < 400:
        return "一大份"
    else:
        return "很多"
