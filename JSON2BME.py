import json
import re


def bme_label(question, keywords):
    """
    对句子进行 BME (BMESO) 标注。
    输入:
    - question: 带 [entity] 标记的句子字符串。
    - keywords: 字典，键为类别，值为实体列表。
    输出:
    - 列表，每项为 "字符 标签" 的字符串。
    """
    # 构建实体到类别的映射
    entity_to_cat = {}
    for cat, ents in keywords.items():
        for ent in ents:
            entity_to_cat[ent] = cat

    # 解析句子，去除 [ ] 并记录实体位置
    text = ''
    positions = []  # (start, end, entity, category)
    i = 0
    while i < len(question):
        if question[i] == '[':
            j = question.find(']', i + 1)
            if j == -1:
                break
            ent = question[i + 1:j]
            cat = entity_to_cat.get(ent)
            if cat:
                start = len(text)
                text += ent
                end = len(text)
                positions.append((start, end, ent, cat))
            else:
                # 如果实体不在 keywords 中，保留原样（但本任务中不应发生）
                text += '[' + ent + ']'
            i = j + 1
        else:
            text += question[i]
            i += 1

    # 初始化标签为 O
    labels = ['O'] * len(text)

    # 应用 BMES 标签
    for start, end, ent, cat in positions:
        length = end - start
        if length == 1:
            labels[start] = f'S-{cat}'
        elif length > 1:
            labels[start] = f'B-{cat}'
            for k in range(start + 1, end - 1):
                labels[k] = f'M-{cat}'
            labels[end - 1] = f'E-{cat}'

    # 组合成输出列表
    result = [f"{char} {label}" for char, label in zip(text, labels)]
    return result


# 示例使用（基于提供的 JSON 数据）
if __name__ == "__main__":
    datas_files ="./raw_data/raw_data.json"
    with open(datas_files, 'r', encoding='utf-8') as file:
        datas = json.load(file)
    bme_data=[]
    for data in datas:
        labels = bme_label(data["question"], data["Keyword"])
        bme_data.append(labels)
    for bme in bme_data:
        print(bme)
    print(len(bme_data))
    new_datas_files = "./raw_data/new_data.json"
    with open(new_datas_files, 'w', encoding='utf-8') as file:
        json.dump(bme_data, file, ensure_ascii=False, indent=4)
