import json
from collections import defaultdict


def analyze_entity_categories(file_path):
    """
    分析实体与类别的对应关系，打印属于多个类别的实体
    """
    # 读取JSON文件
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    # 创建字典来存储每个实体对应的类别
    entity_to_categories = defaultdict(set)

    # 遍历数据，建立实体到类别的映射
    for item in data:
        if 'Keyword' in item and isinstance(item['Keyword'], dict):
            for category, entities in item['Keyword'].items():
                if isinstance(entities, list):
                    for entity in entities:
                        entity_to_categories[entity].add(category)
                else:
                    # 如果实体不是列表，单独处理
                    entity_to_categories[entities].add(category)

    # 统计不同实体的总数
    total_entities = len(entity_to_categories)
    print(f"总共有 {total_entities} 个不同的实体")
    print("=" * 60)

    # 找出属于2个或更多类别的实体
    multi_category_entities = {}
    for entity, categories in entity_to_categories.items():
        if len(categories) >= 2:
            multi_category_entities[entity] = categories

    # 打印结果
    if multi_category_entities:
        print(f"找到 {len(multi_category_entities)} 个实体属于2个或更多类别:")
        print("=" * 60)

        # 按类别数量从多到少排序
        sorted_entities = sorted(multi_category_entities.items(),
                                 key=lambda x: len(x[1]), reverse=True)

        for i, (entity, categories) in enumerate(sorted_entities, 1):
            print(f"{i}. 实体: {entity}")
            print(f"   所属类别数: {len(categories)}")
            print(f"   具体类别: {', '.join(categories)}")
            print("-" * 40)
    else:
        print("没有找到属于2个或更多类别的实体")

    return entity_to_categories, multi_category_entities


def print_entity_category_summary(entity_to_categories):
    """
    打印实体类别分布的统计摘要
    """
    # 统计每个实体所属的类别数量分布
    category_count_distribution = defaultdict(int)
    for categories in entity_to_categories.values():
        category_count = len(categories)
        category_count_distribution[category_count] += 1

    print("\n实体类别分布统计:")
    print("=" * 30)
    for count, entity_count in sorted(category_count_distribution.items()):
        print(f"属于 {count} 个类别的实体有 {entity_count} 个")


# 使用示例
if __name__ == "__main__":
    file_path = "raw_data/raw_data.json"  # 替换为你的文件路径

    # 执行分析
    entity_to_categories, multi_category_entities = analyze_entity_categories(file_path)

    # 打印统计摘要
    print_entity_category_summary(entity_to_categories)