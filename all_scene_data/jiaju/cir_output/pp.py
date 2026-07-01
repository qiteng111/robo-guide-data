import os
import json

def merge_json_files(input_folder, output_file):
    merged_data = []

    for filename in os.listdir(input_folder):
        if filename.startswith('machine_100_outpu'):
            file_path = os.path.join(input_folder, filename)
            with open(file_path, 'r', encoding='utf-8') as f:
                try:
                    data = json.load(f)
                    for d in data:
                        merged_data.append(d)
                except json.JSONDecodeError:
                    print(f"Error decoding JSON from file: {filename}")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(merged_data, f, ensure_ascii=False, indent=2)
    print(f"All JSON files have been merged and saved to {output_file}")

def regular(input_file,output_file):
    with open(input_file,'r',encoding='utf-8') as f:
        machine_data = json.load(f)

    new_data = {}

    for item in machine_data:
        for name,info in item.items():
            if name not in new_data:
                new_data[name] = []
            new_data[name].append(info)

    with open(output_file,'w',encoding='utf-8') as f:
        json.dump(new_data,f,ensure_ascii=False,indent=4)

import random
def per(input_file,output_file):
    with open(input_file,'r',encoding='utf-8') as f:
        all_data = json.load(f)

    categary = list(all_data.keys())
    
    a_shop_categary = random.sample(categary,random.randint(4,6))
    a_shop = {}

    for categary in a_shop_categary:
        a_shop[categary] = random.sample(all_data[categary],random.randint(0,4))
    
    with open(output_file,'w',encoding='utf-8') as f:
        json.dump(a_shop,f,ensure_ascii=False,indent=4)


from datetime import datetime, timedelta

def generate_random_date(start_date, end_date):
    """生成在start_date和end_date之间的随机日期"""
    time_delta = end_date - start_date
    random_days = random.randint(0, time_delta.days)  # 随机生成天数
    random_date = start_date + timedelta(days=random_days)
    return random_date.strftime('%Y年%m月%d日')  # 格式化为 "2024年03月15日" 的形式

def date_none_discount(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        machine_data = json.load(f)

    all_data = []

    # 设置日期范围
    start_date = datetime(2024, 1, 1)  # 开始日期
    end_date = datetime(2025, 12, 25)  # 结束日期

    for item in machine_data:
        new_data = {}
        for name, info in item.items():
            # 生成随机的发布日期
            launch_date = generate_random_date(start_date, end_date)
            info["通用参数"]["launch_date"] = launch_date  # 更新 launch_date

            # 随机决定是否将 discounted_price 设置为 None
            if random.random() < 0.3:  # 30%的概率将 discounted_price 设置为 None
                info["通用参数"]["discounted_price"] = "none"

            all_data.append(item)  # 追加新的数据

    # 输出新的数据
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, ensure_ascii=False, indent=4)


# 设置文件夹路径和输出文件路径
me_input_folder = '/mnt/common/intern/qt/8w_project/machine_data/jiaju/cir_output'  
me_output_file = '/mnt/common/intern/qt/8w_project/machine_data/jiaju/cir_output/merged_data.json'  


pre_input_file = '/mnt/common/intern/qt/8w_project/machine_data/jiaju/cir_output/merge_tts_date_discount.json'
date_file = '/mnt/common/intern/qt/8w_project/machine_data/jiaju/cir_output/merge_tts_rand_date_discount.json'
pre_output_file = '/mnt/common/intern/qt/8w_project/machine_data/jiaju/cir_output/all_tts_machine_crib.json'

per_input_file = '/mnt/common/intern/qt/8w_project/machine_data/jiaju/cir_output/all_tts_machine.json'
per_output_file = '/mnt/common/intern/qt/8w_project/machine_data/jiaju/cir_output/all_machine_per.json'


# merge_json_files(me_input_folder, me_output_file)  #把输出的文件内容整理到一起
# date_none_discount(pre_input_file, date_file)  #给数据设置随机日期,将其中的一些diacount设置为none
regular(date_file,pre_output_file)  #把tts后的数据,按类目整理到一起
# 

# per(per_input_file,per_output_file)  #不需要,写到函数里// 构造每个场景下的家电
