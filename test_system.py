#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试系统功能
"""

import os
import pandas as pd
from src.data_manager import DataManager
from src.template_manager import TemplateManager
from src.content_generator import ContentGenerator
from src.ppt_generator import PPTGenerator


def test_system():
    """
    测试系统核心功能
    """
    print("=== 测试系统功能 ===")
    
    # 初始化管理器
    print("1. 初始化管理器...")
    data_manager = DataManager()
    template_manager = TemplateManager()
    content_generator = ContentGenerator()
    ppt_generator = PPTGenerator()
    print("✓ 管理器初始化成功")
    
    # 加载示例数据
    print("\n2. 加载示例数据...")
    sample_data_path = os.path.join("data", "示例规划指标.xlsx")
    if os.path.exists(sample_data_path):
        try:
            indicator_data = pd.read_excel(sample_data_path)
            data_manager.set_indicator_data(indicator_data)
            print("✓ 示例数据加载成功")
            print(f"  - 数据行数: {len(indicator_data)}")
            print(f"  - 数据列数: {len(indicator_data.columns)}")
        except Exception as e:
            print(f"✗ 数据加载失败: {str(e)}")
            return False
    else:
        print(f"✗ 示例数据文件不存在: {sample_data_path}")
        return False
    
    # 收集项目信息
    print("\n3. 收集项目信息...")
    project_info = {
        "project_name": "测试规划项目",
        "project_location": "测试地区",
        "project_area": "100公顷",
        "project_purpose": "测试项目目的"
    }
    data_manager.set_project_info(project_info)
    print("✓ 项目信息设置成功")
    
    # 生成内容
    print("\n4. 生成内容...")
    try:
        content = content_generator.generate_all_content(
            project_info, 
            data_manager.indicator_data
        )
        print("✓ 内容生成成功")
        print(f"  - 生成的内容部分: {list(content.keys())}")
    except Exception as e:
        print(f"✗ 内容生成失败: {str(e)}")
        return False
    
    # 加载模板
    print("\n5. 加载模板...")
    available_templates = template_manager.get_available_templates()
    if available_templates:
        selected_template = available_templates[0]
        template = template_manager.load_template(selected_template)
        if template:
            print(f"✓ 模板加载成功: {selected_template}")
        else:
            print("✗ 模板加载失败")
            return False
    else:
        print("✗ 暂无可用模板")
        return False
    
    # 生成PPT
    print("\n6. 生成PPT...")
    try:
        output_filename = f"test_{os.path.basename(sample_data_path).replace('.xlsx', '.pptx')}"
        output_path = ppt_generator.generate_ppt(
            template, 
            project_info, 
            content, 
            data_manager.indicator_data, 
            output_filename
        )
        if output_path:
            print(f"✓ PPT生成成功: {output_path}")
            print(f"  - 文件大小: {os.path.getsize(output_path) / 1024:.2f} KB")
        else:
            print("✗ PPT生成失败")
            return False
    except Exception as e:
        print(f"✗ PPT生成失败: {str(e)}")
        return False
    
    print("\n=== 测试完成 ===")
    print("系统核心功能测试通过！")
    return True


if __name__ == "__main__":
    test_system()