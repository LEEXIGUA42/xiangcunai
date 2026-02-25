#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查依赖包是否正常安装
"""

print("检查Python是否正常工作...")
print("Hello, Python!")

print("\n检查依赖包...")
try:
    import pandas
    print("✓ pandas 安装成功")
except ImportError:
    print("✗ pandas 未安装")

try:
    from pptx import Presentation
    print("✓ python-pptx 安装成功")
except ImportError:
    print("✗ python-pptx 未安装")

try:
    import streamlit
    print("✓ streamlit 安装成功")
except ImportError:
    print("✗ streamlit 未安装")

try:
    import matplotlib
    print("✓ matplotlib 安装成功")
except ImportError:
    print("✗ matplotlib 未安装")

try:
    from PIL import Image
    print("✓ Pillow 安装成功")
except ImportError:
    print("✗ Pillow 未安装")

print("\n检查完成！")