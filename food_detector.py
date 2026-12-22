"""
食物识别核心模块
================
使用阿里云通义千问主力多模态模型识别图片中的食物
（OpenAI 兼容接口，默认 qwen3.7-plus）
并给出初步的分量估算建议

从原项目 Leaf Disease Detection（Groq + Llama Vision）改造而来
替换为国内可访问、原生支持图片理解的通义千问主力模型
"""

import os
import json
import logging
import sys
from typing import Dict, Optional, List
from dataclasses import dataclass, field
from datetime import datetime

from openai import OpenAI
from dotenv import load_dotenv

from food_database import get_food_nutrition, FOOD_DATABASE
from portion_mapper import get_portion_options, estimate_portion_by_visual
from smart_estimator import smart_estimate


# Configure logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class FoodItem:
    """
    单个识别到的食物项
    
    设计理念：
    - 不强制分类，食物是什么就是什么
    - AI 用自然语言描述分量，系统智能解析成克数
    - 用户可以直接修改描述，也可以调滑块
    """
    name: str                    # 食物名称
    food_type: str = "其他"       # 食物类型（主食/肉类/蔬菜/水果/零食/饮料/菜品/调料/其他）- 仅作参考，不强制
    confidence: float = 0.0      # 识别置信度 0-100
    portion_description: str = ""  # AI 用自然语言描述的分量（如"正常一碗"、"一块手掌大的"）
    estimated_grams: float = 150.0  # 系统解析后的克数
    gram_range: tuple = (50, 500)    # 合理克数范围（用于滑块）
    nutrition_per_100g: Dict = field(default_factory=dict)  # 每100g营养数据
    is_estimated: bool = False      # 是否为智能估算（数据库没有，推算出来的）
    estimate_method: str = ""       # 估算方法说明


@dataclass
class FoodDetectionResult:
    """
    食物识别结果
    """
    is_food_image: bool                    # 是否是食物图片
    food_items: List[FoodItem]             # 识别到的食物列表
    total_estimated_calories: float = 0.0  # 初步估算总热量（按AI估算分量）
    analysis_timestamp: str = ""           # 分析时间戳
    error_message: str = ""                # 错误信息（如果有）


class FoodDetector:
    """
    AI 食物识别器（通义千问主力多模态版）
    
    使用阿里云通义千问主力模型（默认 qwen3.7-plus，原生支持图片理解）
    识别图片中的食物种类，并给出初步的分量估算建议。用户可以在前端调整分量。
    
    设计思路（产品亮点）：
    - AI 只负责"识别是什么食物"，不直接算热量（因为分量估不准）
    - AI 给出一个初步分量估算作为默认选项
    - 用户通过"生活化量词"来确认/调整分量
    - 最后由系统根据用户确认的分量计算精确热量
    """

    # 默认模型与 .env.example / 前端文案保持一致
    MODEL_NAME = "qwen3.7-plus"
    # 阿里云百炼 OpenAI 兼容接口地址（北京地域）
    BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    DEFAULT_TEMPERATURE = 0.2
    DEFAULT_MAX_TOKENS = 1024

    def __init__(self, api_key: Optional[str] = None):
        load_dotenv()
        self.api_key = api_key or os.environ.get("DASHSCOPE_API_KEY")
        if not self.api_key:
            raise ValueError("DASHSCOPE_API_KEY not found in environment variables")

        # .env 此时才加载完成，配置在这里读取才生效
        self.MODEL_NAME = os.environ.get("MODEL_NAME", self.MODEL_NAME)
        self.DEFAULT_TEMPERATURE = float(os.environ.get("MODEL_TEMPERATURE", self.DEFAULT_TEMPERATURE))
        self.DEFAULT_MAX_TOKENS = int(os.environ.get("MAX_COMPLETION_TOKENS", self.DEFAULT_MAX_TOKENS))

        # 用 OpenAI 兼容客户端连接阿里云百炼（新主力模型都走这个接口）
        self.client = OpenAI(api_key=self.api_key, base_url=self.BASE_URL)
        logger.info(f"Food Detector initialized with model: {self.MODEL_NAME}")

    def create_analysis_prompt(self) -> str:
        """
        创建食物识别的 prompt
        
        核心设计理念：
        让 AI 像一个懂吃的朋友一样描述这顿饭，而不是机械地填表格。
        重点是：看实际食物、拆成具体食材、用自然语言描述分量。
        """
        # 给一些食物名称参考，帮助 AI 用准确的词
        food_examples_str = """
主食类：米饭、白米饭、炒饭、面条、拉面、米粉、米线、馒头、包子、饺子、面包、煎饼、粥、年糕
肉类：鸡排、鸡腿、鸡翅、鸡胸肉、牛肉、牛排、猪肉、五花肉、瘦肉、排骨、鱼、虾、鸡蛋、豆腐、肉丸、香肠、培根、火腿、鸭肉、羊肉
蔬菜类：西兰花、白菜、青菜、黄瓜、西红柿、胡萝卜、土豆、茄子、青椒、菠菜、生菜、蘑菇、金针菇、玉米、豆角、豌豆、洋葱、海带、木耳
调料类：番茄酱、沙拉酱、芝麻酱、辣椒油、蘑菇酱、黑椒酱、咖喱酱、照烧酱、糖醋汁、老干妈
饮品类：可乐、奶茶、咖啡、果汁、牛奶、豆浆、雪碧、拿铁、气泡水
零食类：薯片、巧克力、饼干、蛋糕、冰淇淋、酸奶、坚果、薯条、鸡块、鸡米花
水果类：苹果、香蕉、橙子、西瓜、葡萄、草莓、芒果、猕猴桃、火龙果
"""
        
        return f"""你是一个很会观察食物的人。请仔细看这张图片，描述一下这顿饭都有什么。

## 你要做的事

1. **看清楚盘子/碗/盒子里实际装的食物**
   - 不要被包装上的文字、菜名、品牌名误导！要看里面真正的食物是什么
   - 比如盒子上写着"蘑菇酱鸡排饭"，你要看清楚里面是：米饭、一块鸡排、一些酱料、可能还有配菜
   - 外卖套餐、便当一定要拆开说，不要只说一个菜名

2. **尽量拆成具体食材**
   - 好的做法：米饭、鸡排、蘑菇酱、西兰花
   - 不好的做法：蘑菇酱鸡排饭（这是菜名，不是具体食物）
   - 如果是一道混在一起的炒菜（比如宫保鸡丁），可以作为一个整体

3. **估算一下每种大概有多少**
   - 用你平时说话的方式描述，比如"正常一碗"、"手掌大一块"、"一小碟"、"中杯"
   - 再大概估一下多少克（不用很准，大概就行）

4. **给每种食物打个分**：你有多确定这是什么？（0-100分）

5. **简单分个类**：主食 / 肉类 / 蔬菜 / 水果 / 零食 / 饮料 / 菜品 / 调料 / 其他
   - 这个分类只是大概参考，不确定的话就写"其他"

## 食物名称参考（尽量用具体的名字）
{food_examples_str}

## 返回格式（纯 JSON）

{{
    "is_food_image": true,
    "food_items": [
        {{
            "name": "食物名称，越具体越好",
            "food_type": "主食/肉类/蔬菜/水果/零食/饮料/菜品/调料/其他",
            "confidence": 85,
            "portion_description": "用自然语言描述分量，比如'正常一碗'、'手掌大一块'、'一小碟'",
            "estimated_grams": 150
        }}
    ]
}}

如果图片里没有食物，返回：
{{
    "is_food_image": false,
    "food_items": [],
    "error_message": "图片中未识别到食物"
}}

## 注意
- 最多列 8 种最主要的食物
- 只返回 JSON，不要别的话
- 不确定的食物就把 confidence 写低一点
- 酱料也要单独列出来，如果能看到的话
"""

    def detect_food_base64(self, base64_image: str,
                           temperature: float = None,
                           max_tokens: int = None) -> Dict:
        """
        识别 base64 编码图片中的食物
        
        Args:
            base64_image: base64 编码的图片数据（不带 data:image 前缀）
            
        Returns:
            识别结果字典
        """
        try:
            logger.info("Starting food detection for base64 image data")

            # Validate base64 input
            if not isinstance(base64_image, str):
                raise ValueError("base64_image must be a string")
            if not base64_image:
                raise ValueError("base64_image cannot be empty")

            # Clean base64 string
            if base64_image.startswith('data:'):
                base64_image = base64_image.split(',', 1)[1]

            temperature = temperature or self.DEFAULT_TEMPERATURE
            max_tokens = max_tokens or self.DEFAULT_MAX_TOKENS

            # OpenAI 兼容接口：图片格式 data:image/jpeg;base64,xxxxxx
            image_url = f"data:image/jpeg;base64,{base64_image}"

            response = self.client.chat.completions.create(
                model=self.MODEL_NAME,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": self.create_analysis_prompt()},
                            {"type": "image_url", "image_url": {"url": image_url}}
                        ]
                    }
                ],
                temperature=temperature,
                max_tokens=max_tokens,
                top_p=0.9,
                # 关闭思考模式：食物识别是简单任务，省 token、加快响应、避免 JSON 被思考内容污染
                extra_body={"enable_thinking": False},
            )

            logger.info("API request completed successfully")
            # OpenAI 兼容接口：content 是纯字符串
            response_text = response.choices[0].message.content or ""
            result = self._parse_response(response_text)
            return result

        except Exception as e:
            logger.error(f"Food detection failed: {str(e)}")
            raise

    def _parse_response(self, response_content: str) -> Dict:
        """
        解析 API 响应，补全食物营养数据和分量选项
        """
        try:
            # Clean up response - 通义千问有时候会包 ```json 代码块
            cleaned_response = response_content.strip()
            if cleaned_response.startswith('```json'):
                cleaned_response = cleaned_response.replace(
                    '```json', '').replace('```', '').strip()
            elif cleaned_response.startswith('```'):
                cleaned_response = cleaned_response.replace('```', '').strip()

            # Parse JSON
            data = json.loads(cleaned_response)
            logger.info("Response parsed successfully as JSON")

            # 如果不是食物图片，直接返回
            if not data.get("is_food_image", False):
                return {
                    "is_food_image": False,
                    "food_items": [],
                    "total_estimated_calories": 0,
                    "analysis_timestamp": datetime.now().astimezone().isoformat(),
                    "error_message": data.get("error_message", "图片中未识别到食物")
                }

            # 补全每个食物的详细信息
            food_items = []
            total_calories = 0

            for item in data.get("food_items", []):
                name = item.get("name", "未知食物")
                food_type = item.get("food_type", "其他")
                confidence = float(item.get("confidence", 0))
                portion_description = item.get("portion_description", "")
                estimated_grams = float(item.get("estimated_grams", 150))

                # 从数据库查营养数据
                nutrition = get_food_nutrition(name)
                is_estimated = False
                estimate_method = ""
                
                if nutrition:
                    # 如果数据库里有，以数据库里的分类为准（更准确）
                    food_type = nutrition.get("category", food_type)
                else:
                    # 数据库里没有 → 用智能估算（根据食材组成推算）
                    logger.info(f"Food '{name}' not in database, using smart estimation")
                    estimated = smart_estimate(name, food_type)
                    nutrition = {
                        "calories": estimated["calories"],
                        "protein": estimated["protein"],
                        "carbs": estimated["carbs"],
                        "fat": estimated["fat"],
                        "category": estimated["category"],
                    }
                    food_type = estimated["category"]
                    is_estimated = True
                    estimate_method = estimated["estimate_method"]

                # 计算合理克数范围（用于滑块）
                gram_range = self._calc_gram_range(name, food_type, estimated_grams)

                food_item = FoodItem(
                    name=name,
                    food_type=food_type,
                    confidence=confidence,
                    portion_description=portion_description,
                    estimated_grams=estimated_grams,
                    gram_range=gram_range,
                    nutrition_per_100g=nutrition,
                    is_estimated=is_estimated,
                    estimate_method=estimate_method
                )
                food_items.append(food_item)

                # 计算初步估算热量
                factor = estimated_grams / 100.0
                total_calories += nutrition["calories"] * factor

            result = {
                "is_food_image": True,
                "food_items": [
                    {
                        "name": item.name,
                        "food_type": item.food_type,
                        "confidence": item.confidence,
                        "portion_description": item.portion_description,
                        "estimated_grams": item.estimated_grams,
                        "gram_range": list(item.gram_range),
                        "nutrition_per_100g": item.nutrition_per_100g,
                        "is_estimated": item.is_estimated,
                        "estimate_method": item.estimate_method,
                    }
                    for item in food_items
                ],
                "total_estimated_calories": round(total_calories, 1),
                "analysis_timestamp": datetime.now().astimezone().isoformat(),
                "error_message": ""
            }

            return result

        except json.JSONDecodeError:
            logger.warning("Failed to parse as JSON, attempting to extract JSON")

            import re
            json_match = re.search(r'\{.*\}', response_content, re.DOTALL)
            if json_match:
                try:
                    return self._parse_response(json_match.group())
                except Exception:
                    pass

            logger.error(f"Could not parse response as JSON. Raw response: {response_content}")
            raise ValueError(f"Unable to parse API response as JSON: {response_content[:200]}...")

    def _get_default_nutrition_by_category(self, category: str) -> dict:
        """
        当数据库里没有具体食物时，按类别给一个估算的默认营养值
        """
        defaults = {
            "主食": {"calories": 200, "protein": 5.0, "carbs": 40.0, "fat": 2.0, "category": "主食"},
            "肉类": {"calories": 200, "protein": 20.0, "carbs": 2.0, "fat": 12.0, "category": "肉类"},
            "蔬菜": {"calories": 40, "protein": 2.0, "carbs": 7.0, "fat": 0.5, "category": "蔬菜"},
            "水果": {"calories": 50, "protein": 0.5, "carbs": 12.0, "fat": 0.3, "category": "水果"},
            "零食": {"calories": 400, "protein": 5.0, "carbs": 50.0, "fat": 20.0, "category": "零食"},
            "饮料": {"calories": 50, "protein": 0.5, "carbs": 12.0, "fat": 0.2, "category": "饮料"},
            "菜品": {"calories": 150, "protein": 10.0, "carbs": 10.0, "fat": 8.0, "category": "菜品"},
            "调料": {"calories": 200, "protein": 2.0, "carbs": 20.0, "fat": 12.0, "category": "调料"},
        }
        return defaults.get(category, defaults["菜品"])

    def _calc_gram_range(self, name: str, food_type: str, estimated: float) -> tuple:
        """
        计算合理的克数范围（用于滑块）
        
        不是一刀切，而是根据食物类型给一个合理的上下限
        比如：米饭最少30g（一口），最多500g（两大碗）
        """
        # 调料范围很小
        if food_type == "调料":
            min_g = max(1, estimated * 0.2)
            max_g = max(min_g + 20, estimated * 3)
            return (round(min_g), round(max_g))
        
        # 饮料范围偏大
        if food_type == "饮料":
            min_g = max(50, estimated * 0.3)
            max_g = max(500, estimated * 2.5)
            return (round(min_g), round(max_g))
        
        # 水果范围中等
        if food_type == "水果":
            min_g = max(30, estimated * 0.3)
            max_g = max(300, estimated * 2)
            return (round(min_g), round(max_g))
        
        # 零食范围
        if food_type == "零食":
            min_g = max(10, estimated * 0.2)
            max_g = max(200, estimated * 2)
            return (round(min_g), round(max_g))
        
        # 主食、肉类、蔬菜、菜品范围
        min_g = max(20, estimated * 0.3)
        max_g = max(400, estimated * 2.5)
        return (round(min_g), round(max_g))


def main():
    """测试函数"""
    try:
        detector = FoodDetector()
        print("Food Detector (通义千问版) initialized successfully!")
        print(f"Model: {detector.MODEL_NAME}")
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
