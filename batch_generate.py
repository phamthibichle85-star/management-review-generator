import os
import json
from datetime import datetime

# ===== 请修改为你的 Obsidian 库根目录（例如 D:\Obsidian核心知识库） =====
OBSIDIAN_ROOT = r"D:\Obsidian核心知识库"   # 改这里
# =================================================================

# 获取当前脚本所在目录
script_dir = os.path.dirname(os.path.abspath(__file__))
questions_path = os.path.join(script_dir, "questions.json")

if not os.path.exists(questions_path):
    print(f"❌ 错误：找不到 {questions_path}")
    print("请确保 questions.json 和本脚本放在同一个文件夹里。")
    exit(1)

with open(questions_path, "r", encoding="utf-8") as f:
    questions = json.load(f)

print(f"📚 共加载 {len(questions)} 道题目")

for idx, q in enumerate(questions):
    person = q.get("person", "未知")
    question_text = q.get("question", "无题干")
    options = q.get("options", [])
    correct = q.get("correct", 0)
    exam_explanation = q.get("exam_explanation", "暂无解析")
    subject = q.get("subject", "未分类")
    source_url = q.get("source_url", "")

    # 目标文件夹：Obsidian根目录 / 学科名
    target_dir = os.path.join(OBSIDIAN_ROOT, subject)
    os.makedirs(target_dir, exist_ok=True)

    # 生成文件名：避免重复（加上题目前几个字或序号）
    # 如果 person 是“本章概念”，则用题干前几个字
    if person == "本章概念" or person == "未知":
        name_part = question_text[:10].replace("/", "_").replace(" ", "_")
    else:
        name_part = person
    filename = f"{name_part}_复习卡片.md"
    filepath = os.path.join(target_dir, filename)

    # 构建 Markdown 内容
    content = f"""---
tags: [{subject}, Review]
date: {datetime.now().strftime('%Y-%m-%d')}
---
# {person}：{question_text}

**正确答案**：{options[correct] if options else "无选项"}

**考试解析**：{exam_explanation}

**选项列表**：
"""
    if options:
        for i, opt in enumerate(options, 1):
            content += f"{i}. {opt}\n"
    else:
        content += "（无选项）\n"

    content += "\n## 我的思考\n（在这里写下你的理解）\n"

    if source_url:
        content += f"\n**来源**：[{source_url}]({source_url})\n"
    content += "\n---\n*本卡片由张昊宇的管理学复习系统自动生成。*"
    # 写入文件
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ 已生成：{filepath}")

print(f"\n🎉 成功生成 {len(questions)} 篇笔记，存放在 {OBSIDIAN_ROOT} 下的学科子文件夹中。")
print("如果 Obsidian 中没有立即显示，请按 Ctrl+P 输入「重新加载」刷新，或重启 Obsidian。")