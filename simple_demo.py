#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化版系统演示，展示核心功能
"""

import os
import pandas as pd
from datetime import datetime

print("\n" + "="*60)
print("规划文本PPT自动生成系统演示")
print("="*60)
print(f"当前时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# 1. 检查系统完整性
print("1. 系统完整性检查")
print("-"*50)

# 检查目录结构
required_dirs = ['data', 'templates', 'output', 'src', 'app']
for dir_name in required_dirs:
    if os.path.exists(dir_name):
        print(f"✓ {dir_name}/ 目录存在")
    else:
        print(f"✗ {dir_name}/ 目录缺失")

# 检查核心文件
required_files = [
    'app/main.py',
    'src/data_manager.py',
    'src/template_manager.py',
    'src/content_generator.py',
    'src/ppt_generator.py',
    'data/示例规划指标.xlsx',
    'requirements.txt'
]

print()
print("2. 核心文件检查")
print("-"*50)
for file_path in required_files:
    if os.path.exists(file_path):
        print(f"✓ {file_path} 文件存在")
    else:
        print(f"✗ {file_path} 文件缺失")

# 3. 示例数据预览
print()
print("3. 示例数据预览")
print("-"*50)
sample_data_path = 'data/示例规划指标.xlsx'
if os.path.exists(sample_data_path):
    try:
        df = pd.read_excel(sample_data_path)
        print(f"✓ 示例数据加载成功")
        print(f"  数据行数: {len(df)}")
        print(f"  数据列数: {len(df.columns)}")
        print("\n数据前5行预览:")
        print(df.head())
    except Exception as e:
        print(f"✗ 数据加载失败: {e}")
else:
    print("✗ 示例数据文件不存在")

# 4. 系统功能介绍
print()
print("4. 系统功能介绍")
print("-"*50)

functions = [
    "数据管理: 支持Excel格式的规划指标数据上传和管理",
    "模板管理: 提供默认PPT模板，支持自定义模板添加",
    "内容生成: 基于项目信息和指标数据自动生成专业内容",
    "PPT生成: 将生成的内容填充到PPT模板中，自动生成完整PPT",
    "可视化: 自动生成指标对比图表，增强PPT的可视化效果"
]

for i, func in enumerate(functions, 1):
    print(f"{i}. {func}")

# 5. 使用流程
print()
print("5. 使用流程")
print("-"*50)

steps = [
    "1. 安装依赖: pip install -r requirements.txt",
    "2. 启动系统: streamlit run app/main.py",
    "3. 输入项目信息: 在侧边栏填写项目基本信息",
    "4. 上传数据: 上传规划指标数据文件或使用示例数据",
    "5. 选择模板: 选择合适的PPT模板",
    "6. 生成PPT: 点击'生成PPT'按钮",
    "7. 下载结果: 点击下载链接获取生成的PPT文件"
]

for step in steps:
    print(step)

# 6. 系统优势
print()
print("6. 系统优势")
print("-"*50)

advantages = [
    "自动化程度高: 从数据输入到PPT生成的全过程自动化",
    "内容专业: 基于规划专业知识自动生成内容",
    "可视化效果好: 自动生成指标对比图表",
    "用户友好: 直观的Web界面，操作简单易用",
    "可扩展性强: 模块化设计，便于后续功能扩展和定制"
]

for adv in advantages:
    print(f"• {adv}")

print()
print("="*60)
print("演示完成！系统已就绪，可以按照上述流程使用。")
print("="*60)
