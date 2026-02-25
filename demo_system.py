#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
演示系统核心功能
"""

import os
import pandas as pd
from datetime import datetime

print("=== 规划文本PPT自动生成系统演示 ===")
print(f"当前时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# 1. 展示项目结构
print("1. 项目结构")
print("-" * 50)
dirs = ['data', 'templates', 'output', 'src', 'app']
for d in dirs:
    if os.path.exists(d):
        print(f"✓ {d}/")
        # 显示目录内容
        try:
            items = os.listdir(d)
            for item in items[:5]:  # 只显示前5个项目
                print(f"  - {item}")
            if len(items) > 5:
                print(f"  ... 等{len(items) - 5}个项目")
        except:
            pass
    else:
        print(f"✗ {d}/ (不存在)")
print()

# 2. 展示示例数据
print("2. 示例数据")
print("-" * 50)
sample_data_path = os.path.join("data", "示例规划指标.xlsx")
if os.path.exists(sample_data_path):
    try:
        df = pd.read_excel(sample_data_path)
        print(f"✓ 示例数据加载成功 ({len(df)} 行 × {len(df.columns)} 列)")
        print("\n数据预览:")
        print(df.head())
    except Exception as e:
        print(f"✗ 数据加载失败: {e}")
else:
    print("✗ 示例数据文件不存在")
print()

# 3. 展示核心模块
print("3. 核心模块")
print("-" * 50)
modules = [
    "data_manager.py",
    "template_manager.py",
    "content_generator.py",
    "ppt_generator.py"
]
for module in modules:
    module_path = os.path.join("src", module)
    if os.path.exists(module_path):
        print(f"✓ {module}")
        # 显示模块的主要功能
        try:
            with open(module_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # 提取类名和主要方法
                import re
                class_name = re.search(r'class\s+(\w+)', content)
                if class_name:
                    print(f"  - 类: {class_name.group(1)}")
                # 提取主要方法
                methods = re.findall(r'def\s+(\w+)\s*\(', content)
                if methods:
                    print(f"  - 主要方法: {', '.join(methods[:5])}")
                    if len(methods) > 5:
                        print(f"  - 等{len(methods) - 5}个方法")
        except:
            pass
    else:
        print(f"✗ {module} (不存在)")
print()

# 4. 展示用户界面
print("4. 用户界面")
print("-" * 50)
ui_file = os.path.join("app", "main.py")
if os.path.exists(ui_file):
    print("✓ Streamlit用户界面")
    print("  - 功能: 项目信息输入、数据上传、模板选择、PPT生成")
    print("  - 启动命令: streamlit run app/main.py")
else:
    print("✗ 用户界面文件不存在")
print()

# 5. 展示使用流程
print("5. 使用流程")
print("-" * 50)
steps = [
    "1. 准备规划指标数据文件 (Excel格式)",
    "2. 启动系统: streamlit run app/main.py",
    "3. 在界面中填写项目基本信息",
    "4. 上传指标数据文件或使用示例数据",
    "5. 选择合适的PPT模板",
    "6. 点击'生成PPT'按钮",
    "7. 等待系统自动生成PPT",
    "8. 下载生成的PPT文件"
]
for step in steps:
    print(step)
print()

print("=== 演示完成 ===")
print("系统已就绪，您可以按照上述流程使用系统生成规划文本PPT。")