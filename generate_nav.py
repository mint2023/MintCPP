#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re

def get_course_files(directory):
    """获取目录下的课程文件，按课程号排序"""
    course_files = []
    
    # 遍历目录下的所有文件
    for filename in os.listdir(directory):
        if filename.endswith('.md') and filename != 'index.md' and '修改报告' not in filename:
            # 提取课程号，用于排序
            match = re.search(r'第(\d+)课', filename)
            if match:
                course_num = int(match.group(1))
                course_files.append((course_num, filename))
    
    # 按课程号排序
    course_files.sort()
    
    return course_files

def generate_nav():
    """生成导航配置"""
    # 阶段目录
    stages = [
        "第一阶段-C++基础与基本算法",
        "第二阶段-进阶算法与STL",
        "第三阶段-动态规划与数据结构",
        "第四阶段-冲刺复习"
    ]
    
    nav_config = "# 导航结构\nnav:\n  - 首页: index.md\n  - CSP-J/S学习计划: CSP-J和CSP-S学习计划.md\n  - CSP-J详细课程计划: CSP-J详细课程计划.md\n  - 课程阶段:\n"
    
    for stage in stages:
        # 阶段名称
        stage_name = stage.replace('-', '：', 1)
        nav_config += f"    - {stage_name}:\n"
        nav_config += f"      - 阶段首页: {stage}/index.md\n"
        
        # 获取课程文件
        stage_dir = os.path.join("docs", stage)
        course_files = get_course_files(stage_dir)
        
        # 添加课程到导航
        course_dict = {}
        
        # 先将所有课程文件分类
        for course_num, filename in course_files:
            course_title = filename[:-3]
            if "-笔记" in course_title:
                # 笔记文件
                main_course_title = course_title.replace("-笔记", "")
                if main_course_title not in course_dict:
                    course_dict[main_course_title] = {"main": None, "note": None}
                course_dict[main_course_title]["note"] = filename
            else:
                # 主要课程文件
                if course_title not in course_dict:
                    course_dict[course_title] = {"main": None, "note": None}
                course_dict[course_title]["main"] = filename
        
        # 按课程号排序并添加到导航
        for course_title in sorted(course_dict.keys()):
            course_info = course_dict[course_title]
            # 检查是否同时有课程内容和笔记
            if course_info["main"] and course_info["note"]:
                # 同时有课程内容和笔记，使用嵌套结构
                nav_config += f"      - {course_title}:\n"
                nav_config += f"        - 课程内容: {stage}/{course_info['main']}\n"
                nav_config += f"        - 课程笔记: {stage}/{course_info['note']}\n"
            elif course_info["main"]:
                # 只有课程内容
                nav_config += f"      - {course_title}: {stage}/{course_info['main']}\n"
            elif course_info["note"]:
                # 只有笔记
                nav_config += f"      - {course_title}-笔记: {stage}/{course_info['note']}\n"
    
    nav_config += "  - 工作进度记录: 工作进度记录.md\n"
    
    return nav_config

def update_mkdocs_yml():
    """更新mkdocs.yml文件"""
    # 生成导航配置
    nav_config = generate_nav()
    
    # 读取原文件内容
    with open("mkdocs.yml", "r", encoding="utf-8") as f:
        content = f.read()
    
    # 替换导航部分
    new_content = re.sub(r'# 导航结构[\s\S]*?# 额外配置', nav_config + "\n# 额外配置", content)
    
    # 添加搜索配置
    search_config = "\n# 搜索配置\nplugins:\n  - search:\n      lang: zh\n      separator: '\\\\s+'\n      prebuild_index: true\n"
    new_content = re.sub(r'# 插件配置[\s\S]*?# 自定义CSS和JavaScript', "# 插件配置\n" + search_config + "\n# 自定义CSS和JavaScript", new_content)
    
    # 写入更新后的内容
    with open("mkdocs.yml", "w", encoding="utf-8") as f:
        f.write(new_content)
    
    print("mkdocs.yml文件已更新！")

if __name__ == "__main__":
    update_mkdocs_yml()