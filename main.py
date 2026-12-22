"""
FastAPI 后端服务
================
提供食物识别和热量计算的 API 接口
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import logging
from pydantic import BaseModel
from typing import List, Dict

from utils import convert_image_to_base64_and_detect
from nutrition_calculator import calculate_nutrition_summary

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="CalorieTrack AI - 智能热量追踪 API", version="1.0.0")

# CORS 配置（允许前端跨域访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class FoodItemRequest(BaseModel):
    """用户确认的食物项"""
    name: str
    grams: float
    nutrition_per_100g: Dict


class CalculateRequest(BaseModel):
    """热量计算请求"""
    food_items: List[FoodItemRequest]


@app.post('/detect-food')
async def detect_food(file: UploadFile = File(...)):
    """
    识别图片中的食物
    接收上传的图片，返回识别到的食物列表和初步分量估算
    """
    try:
        logger.info("Received image for food detection")
        contents = await file.read()
        if not contents:
            raise HTTPException(status_code=400, detail="上传的图片为空")
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="请上传图片文件（jpg/png）")

        result = convert_image_to_base64_and_detect(contents)
        logger.info("Food detection completed successfully")
        return JSONResponse(content=result)

    except HTTPException:
        raise
    except Exception as e:
        logger.exception("Error in food detection")
        raise HTTPException(status_code=500, detail=f"识别失败：{type(e).__name__}: {str(e)}")


@app.post('/calculate-nutrition')
async def calculate_nutrition(request: CalculateRequest):
    """
    根据用户确认的食物分量计算营养汇总
    用户在前端调整完分量后，调用这个接口计算最终结果
    """
    try:
        logger.info("Received nutrition calculation request")
        
        food_items = [item.dict() for item in request.food_items]
        result = calculate_nutrition_summary(food_items)
        
        logger.info("Nutrition calculation completed successfully")
        return JSONResponse(content={
            "total_calories": result.total_calories,
            "total_protein": result.total_protein,
            "total_carbs": result.total_carbs,
            "total_fat": result.total_fat,
            "protein_ratio": result.protein_ratio,
            "carbs_ratio": result.carbs_ratio,
            "fat_ratio": result.fat_ratio,
            "food_details": result.food_details,
            "suggestions": result.suggestions
        })
        
    except Exception as e:
        logger.error(f"Error in nutrition calculation: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "CalorieTrack AI - 智能热量追踪 API",
        "version": "1.0.0",
        "description": "AI 食物识别 + 生活化量词分量确认 + 精准热量计算",
        "endpoints": {
            "detect_food": "/detect-food (POST, 上传图片识别食物)",
            "calculate_nutrition": "/calculate-nutrition (POST, 计算营养汇总)"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
