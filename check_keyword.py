import json
from collections import defaultdict


def count_real_keyword_entities(file_path):
    """
    统计JSON文件中每个Keyword类别对应的真实实体数量（不去重），并按实体数量从大到小排序
    """
    # 读取JSON文件
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    # 使用字典存储每个类别对应的实体数量
    category_counts = defaultdict(int)
    # 存储每个类别对应的所有实体（用于显示详情）
    category_entities = defaultdict(list)

    # 遍历数据，统计实体数量
    for item in data:
        if 'Keyword' in item and isinstance(item['Keyword'], dict):
            for category, entities in item['Keyword'].items():
                if isinstance(entities, list):
                    # 统计实体数量（不去重）
                    entity_count = len(entities)
                    category_counts[category] += entity_count
                    # 保存所有实体
                    category_entities[category].extend(entities)
                else:
                    # 如果实体不是列表，按1个计数
                    category_counts[category] += 1
                    category_entities[category].append(entities)

    # 按实体数量从大到小排序[2,6](@ref)
    sorted_categories = sorted(category_counts.items(), key=lambda x: x[1], reverse=True)

    # 打印统计结果
    print("=" * 60)
    print("Keyword类别及实体真实数量统计（按数量降序排列）")
    print("=" * 60)

    total_entities = 0
    for i, (category, count) in enumerate(sorted_categories, 1):
        entities_list = category_entities[category]
        print(f"\n{i}. 类别: {category}")
        print(f"   实体数量: {count}")
        print(f"   所有实体: {', '.join(map(str, entities_list))}")
        total_entities += count

    print(f"\n统计摘要:")
    print(f"总类别数: {len(category_counts)}")
    print(f"总实体数: {total_entities}")

    return dict(category_counts), dict(category_entities)


def count_unique_keyword_entities(file_path):
    """
    统计JSON文件中每个Keyword类别对应的去重实体数量，并按去重后的实体数量从大到小排序
    """
    # 读取JSON文件[6](@ref)
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    # 使用字典存储每个类别对应的去重实体
    category_unique_entities = defaultdict(set)
    # 存储每个类别对应的去重实体数量
    category_unique_counts = defaultdict(int)

    # 遍历数据，统计去重实体[4,7](@ref)
    for item in data:
        if 'Keyword' in item and isinstance(item['Keyword'], dict):
            for category, entities in item['Keyword'].items():
                if isinstance(entities, list):
                    # 将实体添加到集合中自动去重[4](@ref)
                    category_unique_entities[category].update(entities)
                else:
                    # 如果实体不是列表，直接添加到集合
                    category_unique_entities[category].add(entities)

    # 计算每个类别的去重实体数量
    for category, entities_set in category_unique_entities.items():
        category_unique_counts[category] = len(entities_set)

    # 按去重实体数量从大到小排序[2](@ref)
    sorted_unique_categories = sorted(category_unique_counts.items(), key=lambda x: x[1], reverse=True)

    # 打印去重统计结果
    print("\n" + "=" * 60)
    print("Keyword类别及去重实体数量统计（按数量降序排列）")
    print("=" * 60)

    total_unique_entities = 0
    for i, (category, count) in enumerate(sorted_unique_categories, 1):
        unique_entities_list = list(category_unique_entities[category])
        print(f"\n{i}. 类别: {category}")
        print(f"   去重实体数量: {count}")
        print(f"   去重后实体: {', '.join(map(str, unique_entities_list))}")
        total_unique_entities += count

    print(f"\n去重统计摘要:")
    print(f"总类别数: {len(category_unique_counts)}")
    print(f"总去重实体数: {total_unique_entities}")

    return dict(category_unique_counts), dict(category_unique_entities)


def compare_entity_counts(file_path):
    """
    比较不去重和去重后的实体数量差异
    """
    # 获取不去重统计结果
    real_counts, real_entities = count_real_keyword_entities(file_path)

    # 获取去重统计结果
    unique_counts, unique_entities = count_unique_keyword_entities(file_path)

    # 比较并打印差异
    print("\n" + "=" * 60)
    print("不去重 vs 去重 实体数量对比")
    print("=" * 60)

    for category in real_counts:
        real_count = real_counts[category]
        unique_count = unique_counts.get(category, 0)
        difference = real_count - unique_count

        if difference > 0:
            print(f"类别 '{category}': 不去重={real_count}, 去重={unique_count}, 重复数={difference}")
        else:
            print(f"类别 '{category}': 不去重={real_count}, 去重={unique_count}, 无重复")


if __name__ == "__main__":
    # 替换为你的JSON文件路径
    file_path = "raw_data/raw_data.json"

    # 使用不去重版本
    # print("开始统计不去重实体...")
    # counts, entities = count_real_keyword_entities(file_path)

    # 使用去重版本
    print("\n开始统计去重实体...")
    unique_counts, unique_entities = count_unique_keyword_entities(file_path)

    # 比较两者差异
   # compare_entity_counts(file_path)