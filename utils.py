"""
工具函数
========
图片处理等通用工具
"""

import base64
import logging
from food_detector import FoodDetector

logger = logging.getLogger(__name__)


def convert_image_to_base64_and_detect(image_bytes: bytes) -> dict | None:
    """
    将图片字节转换为 base64 并进行食物识别

    Args:
        image_bytes: 图片二进制数据

    Returns:
        识别结果字典

    Raises:
        ValueError: 图片为空
        Exception: 识别过程中的原始异常（保留给上层定位问题）
    """
    if not image_bytes:
        raise ValueError("上传的图片为空")

    base64_string = base64.b64encode(image_bytes).decode('utf-8')
    logger.info("Converted image to base64 (%d chars)", len(base64_string))

    detector = FoodDetector()
    return detector.detect_food_base64(base64_string)
