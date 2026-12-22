"""
CalorieTrack AI - 智能热量追踪前端
====================================
Streamlit 多步骤交互界面

产品设计亮点：
1. AI 拍照识别食物（只识别种类，不硬算热量，避免误差）
2. 用"生活化量词"让用户轻松确认分量（不用懂克数）
3. 生成精准的热量和营养分析

交互流程：
- 步骤 1：上传食物图片 → AI 识别
- 步骤 2：用户确认食物种类，用生活化量词调整分量
- 步骤 3：展示总热量、营养成分分析、健康建议
"""

import streamlit as st
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
# 页脚展示实际生效的模型名，避免文案与实际调用不一致
DISPLAY_MODEL = os.environ.get("MODEL_NAME", "qwen3.7-plus")

# ============================================================
# 页面配置
# ============================================================
st.set_page_config(
    page_title="CalorieTrack AI - 智能热量追踪",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# 样式
# ============================================================
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #fff5f5 0%, #f0f9ff 50%, #f0fdf4 100%);
    }
    .main-card {
        background: rgba(255,255,255,0.95);
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.08);
        padding: 2em;
        margin-bottom: 1.5em;
    }
    .step-indicator {
        display: flex;
        justify-content: center;
        margin-bottom: 2em;
        gap: 1em;
    }
    .step-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5em;
        padding: 0.5em 1.2em;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.95em;
    }
    .step-active {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
    }
    .step-done {
        background: #d1fae5;
        color: #065f46;
    }
    .step-pending {
        background: #f3f4f6;
        color: #9ca3af;
    }
    .food-card {
        background: white;
        border-radius: 14px;
        padding: 1.2em;
        margin-bottom: 1em;
        border: 2px solid #e5e7eb;
        transition: all 0.2s;
    }
    .food-card:hover {
        border-color: #667eea;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.15);
    }
    .calorie-big {
        font-size: 3em;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }
    .calorie-label {
        text-align: center;
        color: #6b7280;
        font-size: 1.1em;
        margin-bottom: 1em;
    }
    .nutrient-bar {
        height: 12px;
        border-radius: 6px;
        margin-top: 0.3em;
        overflow: hidden;
        background: #f3f4f6;
    }
    .nutrient-fill {
        height: 100%;
        border-radius: 6px;
        transition: width 0.5s ease;
    }
    .suggestion-item {
        padding: 0.6em 1em;
        background: #f0f9ff;
        border-radius: 10px;
        margin-bottom: 0.5em;
        border-left: 4px solid #3b82f6;
    }
    .portion-btn {
        display: inline-block;
        padding: 0.5em 1em;
        margin: 0.3em;
        border-radius: 10px;
        border: 2px solid #e5e7eb;
        cursor: pointer;
        transition: all 0.2s;
        text-align: center;
    }
    .portion-btn:hover {
        border-color: #667eea;
        background: #f5f3ff;
    }
    .portion-btn.selected {
        border-color: #667eea;
        background: linear-gradient(135deg, #667eea20, #764ba220);
        font-weight: 600;
    }
    .hero-title {
        font-size: 2.5em;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2em;
    }
    .hero-subtitle {
        text-align: center;
        color: #6b7280;
        font-size: 1.15em;
        margin-bottom: 2em;
    }
    .confidence-tag {
        display: inline-block;
        padding: 0.2em 0.6em;
        border-radius: 6px;
        font-size: 0.8em;
        font-weight: 600;
    }
    .conf-high { background: #d1fae5; color: #065f46; }
    .conf-mid { background: #fef3c7; color: #92400e; }
    .conf-low { background: #fee2e2; color: #991b1b; }
    
    /* 智能估算标签 */
    .estimated-tag {
        display: inline-block;
        background: linear-gradient(135deg, #f59e0b, #ef4444);
        color: white !important;
        padding: 2px 8px;
        border-radius: 10px;
        font-size: 0.7em;
        font-weight: 600;
        margin-left: 8px;
        vertical-align: middle;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================
# 初始化 session state
# ============================================================
if "step" not in st.session_state:
    st.session_state.step = 1  # 1: 上传  2: 确认分量  3: 结果
if "detection_result" not in st.session_state:
    st.session_state.detection_result = None
if "confirmed_foods" not in st.session_state:
    st.session_state.confirmed_foods = []
if "nutrition_result" not in st.session_state:
    st.session_state.nutrition_result = None

# API 地址（本地后端）
API_URL = "http://localhost:8000"


# ============================================================
# 辅助函数
# ============================================================
def get_confidence_class(confidence: float) -> str:
    if confidence >= 80:
        return "conf-high"
    elif confidence >= 50:
        return "conf-mid"
    else:
        return "conf-low"


def go_to_step(step: int):
    st.session_state.step = step
    st.rerun()


def calculate_and_go(foods):
    """计算营养汇总并跳转到结果页（两处入口共用，避免遗漏 nutrition_result）"""
    with st.spinner("计算中..."):
        try:
            response = requests.post(
                f"{API_URL}/calculate-nutrition",
                json={"food_items": foods}
            )
            if response.status_code == 200:
                st.session_state.confirmed_foods = foods
                st.session_state.nutrition_result = response.json()
                go_to_step(3)
            else:
                st.error(f"计算失败：{response.status_code} - {response.text[:200]}")
        except Exception as e:
            st.error(f"连接后端失败：{str(e)}")
            st.info("💡 提示：请先在终端运行 `python main.py` 启动后端 API")


def reset_all():
    st.session_state.step = 1
    st.session_state.detection_result = None
    st.session_state.confirmed_foods = []
    st.session_state.nutrition_result = None
    st.rerun()


# ============================================================
# 顶部标题
# ============================================================
st.markdown("""
    <div style='text-align: center; margin-top: 1em;'>
        <div class='hero-title'>🍽️ CalorieTrack AI</div>
        <div class='hero-subtitle'>拍张照，轻松记录每一餐的热量<br>AI 识别 + 生活化量词确认，比纯 AI 更准，比手动输入更方便</div>
    </div>
""", unsafe_allow_html=True)

# 步骤指示器
step_labels = {1: "📷 上传图片", 2: "⚖️ 确认分量", 3: "📊 查看结果"}
steps_html = '<div class="step-indicator">'
for i in [1, 2, 3]:
    if st.session_state.step == i:
        cls = "step-active"
    elif st.session_state.step > i:
        cls = "step-done"
    else:
        cls = "step-pending"
    steps_html += f'<span class="step-badge {cls}">{step_labels[i]}</span>'
steps_html += "</div>"
st.markdown(steps_html, unsafe_allow_html=True)


# ============================================================
# 步骤 1：上传图片
# ============================================================
if st.session_state.step == 1:
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="main-card">', unsafe_allow_html=True)
        st.markdown("### 📷 上传你的美食照片")
        st.markdown("拍一张你食物的照片，AI 会自动识别里面的食物种类")
        
        uploaded_file = st.file_uploader(
            "选择图片", 
            type=["jpg", "jpeg", "png"],
            label_visibility="collapsed"
        )
        
        if uploaded_file is not None:
            st.image(uploaded_file, caption="预览", use_column_width=True)
            
            if st.button("🔍 开始识别食物", type="primary", use_container_width=True):
                with st.spinner("AI 正在识别食物中..."):
                    try:
                        files = {
                            "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
                        }
                        response = requests.post(f"{API_URL}/detect-food", files=files)
                        
                        if response.status_code == 200:
                            result = response.json()
                            st.session_state.detection_result = result
                            
                            if not result.get("is_food_image", False):
                                st.error(result.get("error_message", "未识别到食物"))
                            else:
                                # 初始化分量确认
                                confirmed = []
                                for item in result["food_items"]:
                                    confirmed.append({
                                        "name": item["name"],
                                        "food_type": item.get("food_type", "其他"),
                                        "grams": item["estimated_grams"],
                                        "gram_range": item.get("gram_range", [20, 500]),
                                        "portion_description": item.get("portion_description", ""),
                                        "nutrition_per_100g": item["nutrition_per_100g"],
                                        "base_nutrition": item["nutrition_per_100g"],  # 原始营养，油量调整基于它
                                        "oil_level": "正常",  # 少油/正常/多油
                                        "confidence": item.get("confidence", 0),
                                        "is_estimated": item.get("is_estimated", False),
                                        "estimate_method": item.get("estimate_method", ""),
                                    })
                                st.session_state.confirmed_foods = confirmed
                                go_to_step(2)
                        else:
                            try:
                                detail = response.json().get("detail", response.text)
                            except Exception:
                                detail = response.text
                            st.error(f"识别失败（{response.status_code}）：{detail}")
                    except Exception as e:
                        st.error(f"连接后端失败，请确保后端服务已启动：{str(e)}")
                        st.info("💡 提示：请先在终端运行 `python main.py` 启动后端 API")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # 产品特点介绍
        st.markdown("""
            <div style="margin-top: 2em;">
                <h3 style="text-align: center; color: #374151;">✨ 为什么我们更准？</h3>
                <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1em; margin-top: 1em;">
                    <div class="main-card" style="text-align: center; padding: 1.5em;">
                        <div style="font-size: 2em;">🤖</div>
                        <div style="font-weight: 700; margin: 0.5em 0; color: #667eea;">AI 识别种类</div>
                        <div style="color: #6b7280; font-size: 0.9em;">AI 擅长识别"是什么"<br>不擅长估算"有多少"</div>
                    </div>
                    <div class="main-card" style="text-align: center; padding: 1.5em;">
                        <div style="font-size: 2em;">👋</div>
                        <div style="font-weight: 700; margin: 0.5em 0; color: #764ba2;">你确认分量</div>
                        <div style="color: #6b7280; font-size: 0.9em;">用"一碗""一块"等<br>生活化量词轻松确认</div>
                    </div>
                    <div class="main-card" style="text-align: center; padding: 1.5em;">
                        <div style="font-size: 2em;">🎯</div>
                        <div style="font-weight: 700; margin: 0.5em 0; color: #f093fb;">精准计算</div>
                        <div style="color: #6b7280; font-size: 0.9em;">人机协作各展所长<br>热量计算更准确</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)


# ============================================================
# 步骤 2：确认食物和分量
# ============================================================
elif st.session_state.step == 2:
    result = st.session_state.detection_result
    foods = st.session_state.confirmed_foods
    
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    st.markdown("### ⚖️ 看看 AI 估的准不准")
    st.markdown("AI 已经看了这顿饭，大概是这些东西。觉得差不多就直接确认，哪里不对就调一调～")
    
    # 一键确认全部按钮
    total_cal_preview = 0
    for f in foods:
        nutri = f.get("nutrition_per_100g", {})
        cal_per_100g = nutri.get("calories", 0)
        total_cal_preview += cal_per_100g * f["grams"] / 100
    
    col_btn1, col_btn2 = st.columns([2, 1])
    with col_btn1:
        if st.button(f"✅ 差不多，直接看结果（约 {total_cal_preview:.0f} 千卡）", type="primary", use_container_width=True):
            calculate_and_go(foods)
    with col_btn2:
        st.caption(f"共 {len(foods)} 种食物")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("##### 👇 想微调的话，在这里改：")
    
    # 每种食物一张卡片
    for idx, food in enumerate(foods):
        with st.container():
            st.markdown('<div class="food-card">', unsafe_allow_html=True)
            
            col_name, col_conf = st.columns([3, 1])
            with col_name:
                name_display = f"🍴 {food['name']}"
                if food.get("is_estimated", False):
                    name_display += ' <span class="estimated-tag">🧡 智能估算</span>'
                st.markdown(name_display, unsafe_allow_html=True)
                # 类型只做个小标签，不喧宾夺主
                food_type = food.get("food_type", "其他")
                type_emoji = {
                    "主食": "🍚", "肉类": "🍗", "蔬菜": "🥦", "水果": "🍎",
                    "零食": "🍪", "饮料": "🥤", "菜品": "🍲", "调料": "🧂", "其他": "❓"
                }.get(food_type, "❓")
                st.caption(f"{type_emoji} {food_type}")
                if food.get("estimate_method"):
                    st.caption(f"💡 {food['estimate_method']}")
            with col_conf:
                conf = food.get("confidence", 0)
                conf_cls = get_confidence_class(conf)
                st.markdown(
                    f'<span class="confidence-tag {conf_cls}">{conf:.0f}% 确定</span>',
                    unsafe_allow_html=True
                )
            
            # AI 是怎么描述的
            ai_desc = food.get("portion_description", "")
            if ai_desc:
                st.info(f"🤖 AI 觉得大概是：**{ai_desc}**（约 {food['grams']:.0f}g）")

            # ===== 生活化量词选择（核心交互：点量词而非填克数）=====
            from portion_mapper import get_portion_options
            portion_options = get_portion_options(food["name"], food.get("food_type", "其他"))
            if portion_options:
                labels = [opt["label"] for opt in portion_options]
                gram_by_label = {opt["label"]: opt["grams"] for opt in portion_options}

                # 找出当前克数最接近的量词，作为默认选中项
                def _nearest_label(g):
                    return min(labels, key=lambda lb: abs(gram_by_label[lb] - g))

                portion_key = f"portion_{idx}"
                current_label = _nearest_label(food["grams"])
                picked = st.pills(
                    "选个你熟悉的量（点一下就行）",
                    labels,
                    default=current_label,
                    key=portion_key,
                    help="不知道多少克？直接选'正常一碗''一大盘'这种说法",
                )
                if picked and gram_by_label[picked] != food["grams"]:
                    # 用户点了量词 → 换算成克数，同步给滑块和输入框
                    picked_g = float(gram_by_label[picked])
                    foods[idx]["grams"] = picked_g
                    st.session_state.confirmed_foods = foods
                    st.session_state[f"slider_{idx}"] = max(
                        int(gram_range[0]), min(int(gram_range[1]), picked_g))
                    st.session_state[f"input_g_{idx}"] = picked_g

            # ===== 用油量选择（只对手做菜/肉类有意义）=====
            from nutrition_calculator import apply_oil_level, OIL_LEVEL_LABELS, OIL_LEVEL_ADJUST
            if food_type in ("菜品", "肉类") or food.get("is_estimated", False):
                oil_key = f"oil_{idx}"
                cur_oil = food.get("oil_level", "正常")
                oil_labels = [OIL_LEVEL_LABELS[k] for k in OIL_LEVEL_ADJUST]
                label_to_level = {OIL_LEVEL_LABELS[k]: k for k in OIL_LEVEL_ADJUST}
                picked_oil_label = st.pills(
                    "这道菜油多吗？",
                    oil_labels,
                    default=OIL_LEVEL_LABELS[cur_oil],
                    key=oil_key,
                    help="油直接影响热量：少油约减36千卡/100g，多油约加54千卡/100g",
                )
                if picked_oil_label:
                    picked_level = label_to_level[picked_oil_label]
                    if picked_level != cur_oil:
                        foods[idx]["oil_level"] = picked_level
                        # 基于原始营养重算，避免多次切换叠加
                        base = food.get("base_nutrition", food["nutrition_per_100g"])
                        foods[idx]["nutrition_per_100g"] = apply_oil_level(base, picked_level)
                        foods[idx]["base_nutrition"] = base
                        st.session_state.confirmed_foods = foods

            # 滑块微调
            gram_range = food.get("gram_range", [20, 500])
            min_g, max_g = int(gram_range[0]), int(gram_range[1])
            current_g = int(food["grams"])
            
            # 确保当前值在范围内
            current_g = max(min_g, min(max_g, current_g))
            
            # 在创建 widget 之前做双向同步
            # 原理：先看 session_state 里哪个控件的值变了，就以它为准，同步另一个
            slider_key = f"slider_{idx}"
            input_key = f"input_g_{idx}"
            
            slider_state_val = st.session_state.get(slider_key, current_g)
            input_state_val = st.session_state.get(input_key, current_g)
            
            if slider_state_val != current_g:
                # 用户拖了滑块 → 更新数据，同步输入框
                foods[idx]["grams"] = float(slider_state_val)
                st.session_state[input_key] = slider_state_val
                st.session_state.confirmed_foods = foods
                current_g = slider_state_val
            elif input_state_val != current_g:
                # 用户改了输入框 → 更新数据，同步滑块
                foods[idx]["grams"] = float(input_state_val)
                st.session_state[slider_key] = max(min_g, min(max_g, input_state_val))
                st.session_state.confirmed_foods = foods
                current_g = input_state_val
            else:
                # 都没变，确保两个控件的值是对的
                st.session_state[slider_key] = current_g
                st.session_state[input_key] = current_g
            
            slider_val = st.slider(
                "调整一下分量",
                min_value=min_g,
                max_value=max_g,
                value=current_g,
                step=5,
                key=slider_key,
                help=f"范围 {min_g}g - {max_g}g"
            )
            
            # 直接输入克数
            col_input, col_cal = st.columns([1, 2])
            with col_input:
                direct_grams = st.number_input(
                    "直接输入克数",
                    min_value=1,
                    max_value=5000,
                    value=current_g,
                    step=1,
                    key=input_key
                )
            with col_cal:
                nutri = food["nutrition_per_100g"]
                cal = nutri.get("calories", 0) * food["grams"] / 100
                st.metric("这份热量", f"{cal:.0f} 千卡")
            
            # 实时显示生活化描述（用最新的克数）
            from portion_mapper import grams_to_description
            actual_grams = food["grams"]
            desc = grams_to_description(actual_grams, food["name"], food.get("food_type", "其他"))
            st.info(f"💡 现在大约是：**{desc}**（{actual_grams:.0f} 克）")
            
            # 每100g营养信息
            st.caption(
                f"每100g：{nutri.get('calories', 0)} 千卡 | "
                f"蛋白质 {nutri.get('protein', 0)}g | "
                f"碳水 {nutri.get('carbs', 0)}g | "
                f"脂肪 {nutri.get('fat', 0)}g"
            )
            
            # 删除按钮
            if st.button("🗑️ 移除这个食物", key=f"remove_{idx}"):
                foods.pop(idx)
                st.session_state.confirmed_foods = foods
                st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    # 添加食物按钮
    with st.expander("➕ 添加识别遗漏的食物"):
        from food_database import search_food
        
        search_keyword = st.text_input("搜索食物名称", key="search_food")
        if search_keyword:
            matches = search_food(search_keyword)
            if matches:
                st.write(f"找到 {len(matches)} 个结果：")
                for name, nutri in matches[:10]:
                    if st.button(f"➕ 添加 {name}", key=f"add_{name}"):
                        # 给一个默认分量（100g）和合理范围
                        default_grams = 100
                        cat = nutri.get("category", "其他")
                        if cat == "调料":
                            default_grams = 20
                            gram_range = [5, 80]
                        elif cat == "饮料":
                            default_grams = 300
                            gram_range = [100, 800]
                        elif cat == "水果":
                            default_grams = 150
                            gram_range = [50, 500]
                        elif cat == "零食":
                            default_grams = 50
                            gram_range = [10, 300]
                        else:
                            default_grams = 150
                            gram_range = [30, 500]
                        
                        foods.append({
                            "name": name,
                            "food_type": cat,
                            "grams": default_grams,
                            "gram_range": gram_range,
                            "portion_description": "手动添加",
                            "nutrition_per_100g": nutri,
                            "base_nutrition": nutri,
                            "oil_level": "正常",
                            "confidence": 100,
                            "is_estimated": False,
                            "estimate_method": "",
                        })
                        st.session_state.confirmed_foods = foods
                        st.rerun()
            else:
                st.info("没有找到匹配的食物")
    
    # 底部操作按钮
    st.markdown("---")
    col_back, _, col_next = st.columns([1, 2, 1])
    
    with col_back:
        if st.button("← 返回重新上传", use_container_width=True):
            go_to_step(1)
    
    with col_next:
        if len(foods) == 0:
            st.warning("至少需要一种食物")
        else:
            if st.button("下一步：查看热量分析 →", type="primary", use_container_width=True):
                calculate_and_go(foods)


# ============================================================
# 步骤 3：查看结果
# ============================================================
elif st.session_state.step == 3:
    result = st.session_state.nutrition_result
    if not result:
        st.warning("还没有计算结果，请先上传图片并确认食物")
        go_to_step(1)
    foods = st.session_state.confirmed_foods
    
    # 总热量大卡片
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="main-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="calorie-big">{result["total_calories"]}</div>', unsafe_allow_html=True)
        st.markdown('<div class="calorie-label">千卡（kcal）</div>', unsafe_allow_html=True)
        
        # 三大营养素占比
        st.markdown("### 三大营养素供能比")
        
        protein_ratio = result["protein_ratio"]
        carbs_ratio = result["carbs_ratio"]
        fat_ratio = result["fat_ratio"]
        
        col_p, col_c, col_f = st.columns(3)
        with col_p:
            st.metric("蛋白质", f"{result['total_protein']}g", f"{protein_ratio}%")
        with col_c:
            st.metric("碳水化合物", f"{result['total_carbs']}g", f"{carbs_ratio}%")
        with col_f:
            st.metric("脂肪", f"{result['total_fat']}g", f"{fat_ratio}%")
        
        # 可视化占比条
        st.markdown("""
            <div style="display: flex; height: 20px; border-radius: 10px; overflow: hidden; margin-top: 0.5em;">
        """, unsafe_allow_html=True)
        
        if protein_ratio > 0:
            st.markdown(
                f'<div style="width: {protein_ratio}%; background: #3b82f6;"></div>',
                unsafe_allow_html=True
            )
        if carbs_ratio > 0:
            st.markdown(
                f'<div style="width: {carbs_ratio}%; background: #10b981;"></div>',
                unsafe_allow_html=True
            )
        if fat_ratio > 0:
            st.markdown(
                f'<div style="width: {fat_ratio}%; background: #f59e0b;"></div>',
                unsafe_allow_html=True
            )
        
        st.markdown("</div>", unsafe_allow_html=True)
        st.caption("🟦 蛋白质  🟩 碳水  🟧 脂肪")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # 食物明细
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    st.markdown("### 📋 食物明细")
    
    for detail in result["food_details"]:
        col_name, col_grams, col_cal, col_ratio = st.columns([3, 2, 2, 2])
        with col_name:
            st.markdown(f"**{detail['name']}**")
            st.caption(detail["category"])
        with col_grams:
            st.metric("分量", f"{detail['grams']}g")
        with col_cal:
            st.metric("热量", f"{detail['calories']} kcal")
        with col_ratio:
            st.metric("占比", f"{detail['calorie_ratio']}%")
        
        # 热量条
        st.markdown(
            f'<div class="nutrient-bar"><div class="nutrient-fill" style="width: {detail["calorie_ratio"]}%; background: linear-gradient(90deg, #667eea, #764ba2);"></div></div>',
            unsafe_allow_html=True
        )
        st.markdown("")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 营养建议
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    st.markdown("### 💡 营养建议")
    
    for suggestion in result["suggestions"]:
        st.markdown(f'<div class="suggestion-item">{suggestion}</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 底部操作
    col_back, _, col_again = st.columns([1, 2, 1])
    with col_back:
        if st.button("← 调整分量", use_container_width=True):
            go_to_step(2)
    with col_again:
        if st.button("🔄 记录下一餐", type="primary", use_container_width=True):
            reset_all()


# ============================================================
# 底部信息
# ============================================================
st.markdown(f"""
    <div style="text-align: center; margin-top: 3em; color: #9ca3af; font-size: 0.9em;">
        <p>CalorieTrack AI · 让热量记录更简单准确</p>
        <p style="font-size: 0.8em;">基于 通义千问 {DISPLAY_MODEL} · 数据仅供参考</p>
    </div>
""", unsafe_allow_html=True)
