"""
热量与营养计算模块
==================
根据用户确认的食物分量计算总热量和营养成分分析
"""

from typing import List, Dict
from dataclasses import dataclass


# ===== 用油量档位 =====
# 油量以"每100g成品菜增减的脂肪克数"体现（1g油=9kcal）
# 以"正常"为基准：数据库/估算值已经包含常规油量，这里只做相对增减
OIL_LEVEL_ADJUST = {
    "少油": -4.0,
    "正常": 0.0,
    "多油": 6.0,
}

OIL_LEVEL_LABELS = {
    "少油": "少油（少放一半）",
    "正常": "正常",
    "多油": "多油（餐厅重油）",
}


def apply_oil_level(nutrition: dict, oil_level: str) -> dict:
    """
    按用油量调整每100g营养数据。

    油就是纯脂肪，所以只增减脂肪；热量由三大营养素反推，
    保证「总热量」和「供能比」始终用同一套自洽数据。

    Args:
        nutrition: 每100g营养数据（基准值）
        oil_level: 少油 / 正常 / 多油

    Returns:
        调整后的每100g营养数据（新字典，不改原对象）
    """
    result = dict(nutrition)
    delta = OIL_LEVEL_ADJUST.get(oil_level, 0.0)
    if delta == 0:
        return result

    protein = nutrition.get("protein", 0)
    carbs = nutrition.get("carbs", 0)
    fat = nutrition.get("fat", 0)
    # 生食材/低脂食材（如生蔬菜、米饭）本身几乎不含油，
    # "少油"不该把脂肪减到负值再 clamp 造成热量倒挂。脂肪不足时少油不生效。
    if delta < 0 and fat < abs(delta):
        return result
    new_fat = max(0.3, round(fat + delta, 1))
    result["fat"] = new_fat
    result["calories"] = round(protein * 4 + carbs * 4 + new_fat * 9, 1)
    return result


@dataclass
class NutritionSummary:
    """
    营养汇总结果
    """
    total_calories: float      # 总热量（千卡）
    total_protein: float       # 总蛋白质（克）
    total_carbs: float         # 总碳水（克）
    total_fat: float           # 总脂肪（克）
    protein_ratio: float       # 蛋白质供能比（%）
    carbs_ratio: float         # 碳水供能比（%）
    fat_ratio: float           # 脂肪供能比（%）
    food_details: List[Dict]   # 每种食物的详细信息
    suggestions: List[str]     # 营养建议


def calculate_nutrition_summary(food_items: List[Dict]) -> NutritionSummary:
    """
    根据用户选择的食物和分量计算营养汇总
    
    Args:
        food_items: 食物列表，每个元素包含：
            - name: 食物名称
            - grams: 克数
            - nutrition_per_100g: 每100g营养数据
    
    Returns:
        NutritionSummary 营养汇总
    """
    total_calories = 0.0
    total_protein = 0.0
    total_carbs = 0.0
    total_fat = 0.0
    food_details = []

    for item in food_items:
        name = item.get("name", "未知食物")
        grams = float(item.get("grams", 0))
        nutrition = item.get("nutrition_per_100g", {})

        if grams <= 0 or not nutrition:
            continue

        factor = grams / 100.0
        calories = round(nutrition.get("calories", 0) * factor, 1)
        protein = round(nutrition.get("protein", 0) * factor, 1)
        carbs = round(nutrition.get("carbs", 0) * factor, 1)
        fat = round(nutrition.get("fat", 0) * factor, 1)
        category = nutrition.get("category", "未知")

        total_calories += calories
        total_protein += protein
        total_carbs += carbs
        total_fat += fat

        food_details.append({
            "name": name,
            "category": category,
            "grams": grams,
            "calories": calories,
            "protein": protein,
            "carbs": carbs,
            "fat": fat,
            "calorie_ratio": 0  # 后面算
        })

    # 计算每种食物的热量占比
    if total_calories > 0:
        for detail in food_details:
            detail["calorie_ratio"] = round(
                detail["calories"] / total_calories * 100, 1)

    # 计算三大营养素供能比
    # 蛋白质: 4 kcal/g, 碳水: 4 kcal/g, 脂肪: 9 kcal/g
    protein_energy = total_protein * 4
    carbs_energy = total_carbs * 4
    fat_energy = total_fat * 9
    total_energy = protein_energy + carbs_energy + fat_energy

    if total_energy > 0:
        protein_ratio = round(protein_energy / total_energy * 100, 1)
        carbs_ratio = round(carbs_energy / total_energy * 100, 1)
        fat_ratio = round(fat_energy / total_energy * 100, 1)
    else:
        protein_ratio = carbs_ratio = fat_ratio = 0.0

    # 生成营养建议
    suggestions = generate_suggestions(
        total_calories, total_protein, total_carbs, total_fat,
        protein_ratio, carbs_ratio, fat_ratio, food_details
    )

    return NutritionSummary(
        total_calories=round(total_calories, 1),
        total_protein=round(total_protein, 1),
        total_carbs=round(total_carbs, 1),
        total_fat=round(total_fat, 1),
        protein_ratio=protein_ratio,
        carbs_ratio=carbs_ratio,
        fat_ratio=fat_ratio,
        food_details=food_details,
        suggestions=suggestions
    )


def generate_suggestions(
    total_calories: float,
    total_protein: float,
    total_carbs: float,
    total_fat: float,
    protein_ratio: float,
    carbs_ratio: float,
    fat_ratio: float,
    food_details: List[Dict]
) -> List[str]:
    """
    根据营养数据生成健康建议
    
    这是产品的"营养分析"亮点，给出有针对性的建议
    """
    suggestions = []

    # ===== 热量建议 =====
    # 假设这是一餐（用户可以是任意一餐，我们按午餐/晚餐的标准来建议）
    # 一般成年人一天 1800-2200 千卡，一餐约 600-800 千卡
    if total_calories < 200:
        suggestions.append("🍽️ 这餐热量偏低，如果是正餐建议适当增加食物量")
    elif total_calories < 400:
        suggestions.append("🥗 这餐热量适中偏低，适合作为轻食或减脂餐")
    elif total_calories < 700:
        suggestions.append("✅ 这餐热量适中，符合一般正餐的热量范围")
    elif total_calories < 1000:
        suggestions.append("⚠️ 这餐热量偏高，如果是减脂期建议适当控制分量")
    else:
        suggestions.append("🔴 这餐热量很高，注意控制总摄入，避免暴饮暴食")

    # ===== 蛋白质建议 =====
    if protein_ratio < 10:
        suggestions.append("💪 蛋白质比例偏低，建议增加鸡蛋、肉类、豆类等高蛋白食物")
    elif protein_ratio < 15:
        suggestions.append("👍 蛋白质比例适中")
    elif protein_ratio < 30:
        suggestions.append("💪 蛋白质比例较高，适合增肌或减脂期")
    else:
        suggestions.append("⚠️ 蛋白质比例过高，注意均衡营养，适量搭配碳水")

    # ===== 碳水建议 =====
    if carbs_ratio < 30:
        suggestions.append("🌾 碳水比例偏低，如果不是生酮饮食建议适当增加主食")
    elif carbs_ratio < 55:
        suggestions.append("✅ 碳水比例适中，符合均衡饮食标准")
    elif carbs_ratio < 70:
        suggestions.append("🍚 碳水比例偏高，建议增加蛋白质和蔬菜的比例")
    else:
        suggestions.append("🔴 碳水比例过高，建议减少主食，增加蛋白质和蔬菜")

    # ===== 脂肪建议 =====
    if fat_ratio < 20:
        suggestions.append("🥑 脂肪比例偏低，适量的健康脂肪是必需的")
    elif fat_ratio < 35:
        suggestions.append("✅ 脂肪比例适中")
    elif fat_ratio < 45:
        suggestions.append("⚠️ 脂肪比例偏高，建议减少油腻食物")
    else:
        suggestions.append("🔴 脂肪比例过高，注意控制油脂摄入，避免油炸食品")

    # ===== 食物种类建议 =====
    categories = set(d.get("category", "") for d in food_details)
    if "蔬菜" not in categories and total_calories > 200:
        suggestions.append("🥬 这餐缺少蔬菜，建议搭配蔬菜补充膳食纤维和维生素")
    
    if len(categories) == 1:
        suggestions.append("🌈 食物种类比较单一，建议多样化饮食，营养更均衡")

    return suggestions


def compare_with_daily_goal(
    total_calories: float,
    daily_goal: int = 1800,
    meal_type: str = "午餐"
) -> Dict:
    """
    和每日目标对比
    
    Args:
        total_calories: 这餐的总热量
        daily_goal: 每日热量目标（默认1800，减脂期女生常见目标）
        meal_type: 餐次类型
    """
    # 各餐建议占比
    meal_ratios = {
        "早餐": 0.3,
        "午餐": 0.4,
        "晚餐": 0.3,
        "加餐": 0.1,
    }
    
    suggested_ratio = meal_ratios.get(meal_type, 0.3)
    suggested_calories = daily_goal * suggested_ratio
    
    diff = total_calories - suggested_calories
    diff_percent = round(diff / suggested_calories * 100, 1) if suggested_calories > 0 else 0
    
    remaining = daily_goal - total_calories
    
    return {
        "daily_goal": daily_goal,
        "meal_type": meal_type,
        "suggested_calories": round(suggested_calories, 1),
        "actual_calories": total_calories,
        "difference": round(diff, 1),
        "difference_percent": diff_percent,
        "remaining_today": round(max(0, remaining), 1),
        "is_over": diff > 0,
        "is_under": diff < -200
    }


if __name__ == "__main__":
    # 测试
    test_foods = [
        {
            "name": "米饭",
            "grams": 150,
            "nutrition_per_100g": {"calories": 116, "protein": 2.6, "carbs": 25.9, "fat": 0.3, "category": "主食"}
        },
        {
            "name": "鸡胸肉",
            "grams": 200,
            "nutrition_per_100g": {"calories": 133, "protein": 19.4, "carbs": 2.5, "fat": 5.0, "category": "肉类"}
        },
        {
            "name": "西兰花",
            "grams": 200,
            "nutrition_per_100g": {"calories": 36, "protein": 4.1, "carbs": 4.3, "fat": 0.6, "category": "蔬菜"}
        },
    ]
    
    result = calculate_nutrition_summary(test_foods)
    print(f"总热量: {result.total_calories} kcal")
    print(f"蛋白质: {result.total_protein}g ({result.protein_ratio}%)")
    print(f"碳水: {result.total_carbs}g ({result.carbs_ratio}%)")
    print(f"脂肪: {result.total_fat}g ({result.fat_ratio}%)")
    print()
    print("营养建议:")
    for s in result.suggestions:
        print(f"  {s}")
