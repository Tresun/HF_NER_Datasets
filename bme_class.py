import json
import random

def convert_to_bme_format(data_list):
    """
    将嵌套列表数据转换为BME格式的字符串
    """
    bme_lines = []

    for sentence in data_list:
        # 处理每个句子中的每个词-标签对
        for word_tag in sentence:
            word = word_tag[0] if word_tag else ''

            # 获取第二个字符及之后的部分
            tag = word_tag[1:] if len(word_tag) > 1 else ''
            bme_lines.append(f"{word} {tag}")

        # 句子结束后添加空行
        bme_lines.append("")

    # 连接所有行，用换行符分隔
    bme_text = "\n".join(bme_lines)

    return bme_text


def save_bme_to_file(bme_text, filename):
    """
    将BME格式文本保存到文件
    """
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(bme_text)
    print(f"数据已保存到 {filename}")


# 您的数据
data_files = "./raw_data/new_data.json"
with open(data_files, 'r', encoding='utf-8') as file:
    data = json.load(file)

random.shuffle(data)
train = data[:315]
val = data[315:380]
test = data[380:]

# 转换为BME格式
train_result = convert_to_bme_format(train)
val_result = convert_to_bme_format(val)
test_result = convert_to_bme_format(test)



# 保存到文件
save_bme_to_file(train_result,"train.char.bmes")
save_bme_to_file(val_result,"dev.char.bmes")
save_bme_to_file(test_result,"test.char.bmes")

