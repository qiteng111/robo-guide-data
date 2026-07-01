import datetime
import os
from volcenginesdkarkruntime import Ark
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from config import machine_100_tts_output_path,machine_path,machine_100_prepare_path,machine_100_output_path,machine_prepare_a_exp,machine_a_exp_output,api_key,bot_cov_output,meta_output,data_relation_person_input,bot_cov_output,meta_path,data_relation_relation_output,data_relation_problem_input,data_relation_relation_input,model,person_fact_output,person_fact_input,client,name_filter_input_path,all_save_output2,info_prompt_path2,result1_input_path,result9_input_path,result_output_path,info_prompt_path,name_filter_output_path,rename_input_path,rename_output_path,timechange_input_path,person_input_path,problem_input_path,all_info_output_path,all_info_path,all_save_output
from model.roles import gen_cov,AsyncGenCov
from utils.cov_generator import sp_name,set_id,person_shopping,out_action_process_no_person,data_prepare_machine_cov_action_no_person,out_action_process,data_prepare_machine_cov_action,generate_id_categories_scene_prepare,data_prepare_machine_cov_tree,data_prepare_machine_cov,data_prepare_machine,data_prepare_machine_exa,data_prepare_machine,data_prepare_meta,data_relation_allinfo,data_prepare_combine_relation,data_prepare_person_fact,get_all_info,data_prepare_combine,data_prepare_combine_bot_start,time_change,process_result,process_output_one,save_result,save_data,name_filter,generate_random_name,rename,data_prepare
from prompt.prompt import machine_tts_date_discount,person_shopping_prompt,cov_bot_05,cov_bot_04,machine_tts_describ,cov_bot_03,cov_bot_02,machine_tts,machine_perosonal,bot_cov,cov_relation, cov_relation2,cov_relation_yyq, TTs_cov,TTs_cov_bot_start
import asyncio
import httpx
import json
import time

machine_a_exp_output = '/mnt/common/intern/qt/8w_project/machine_data/shuma/output/machinea_a_exp_output.json'

machine_path  = "/mnt/common/intern/qt/8w_project/machine_data/shuma/input/shuma.json"
machine_prepare_a_exp =  "/mnt/common/intern/qt/8w_project/machine_data/shuma/input/shuma_a_exp.json"
# #1、machine_a_exp
# data_prepare_sp_exa(machine_path,machine_prepare_a_exp,"数码产品")

# all_data = get_all_info(machine_prepare_a_exp)
# all_output = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{machine_perosonal}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)


# #并发调用
# with ThreadPoolExecutor(max_workers=500) as executor:
#     futures = []
#     for i, msg in enumerate(all_data):
#         context_id = context_id 
#         futures.append(executor.submit(gen.pre_api, context_id, f"{msg}"))

#     for future in as_completed(futures):
#         try:
#             a_response = future.result()
#             data_json = process_output_one(a_response)
#             all_output.append(data_json)

#             # print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")


# save_data(machine_a_exp_output,all_output)




# # 3、循环

# for run_num in range(0,50):
#     machine_100_output_path = f'/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/machine_100_output_{run_num}.json'
#     machine_100_prepare_path = f'/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_prepare/machine_100_prepare_{run_num}.json'

#     # 第一次运行时准备路径
#     if run_num == 0:
#         machine_a_exp_output = '/mnt/common/intern/qt/8w_project/machine_data/shuma/output/machinea_a_exp_output.json'
#         machine_100_output_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/machine_100_output_0.json'


#     # 调用数据准备函数
#     data_prepare_machine(machine_path, machine_a_exp_output, machine_100_prepare_path,"数码产品",14)

#     all_data2 = get_all_info(machine_100_prepare_path)
#     all_output2 = []

#     # 构造前缀缓存，存id
#     prefix = [
#         {"role": "user", "content": f"{machine_perosonal}"},
#     ]
#     gen = gen_cov(model, client)
#     context_id = gen.create_prefix_cache(prefix)
#     temperature = 1

#     # 并发调用
#     with ThreadPoolExecutor(max_workers=500) as executor:
#         futures2 = []
#         for i, msg in enumerate(all_data2):
#             futures2.append(executor.submit(gen.pre_api, context_id, f"{msg}", temperature))

#         for future in as_completed(futures2):
#             try:
#                 a_response = future.result()
#                 data_json = process_output_one(a_response)
#                 all_output2.append(data_json)
#             except Exception as e:
#                 print(f"API Call Error: {e}")

#     # 保存输出数据到新的路径
#     save_data(machine_100_output_path, all_output2)
#     print(f"第{run_num}轮已完成")

#     # 更新下一次的输入路径为当前的输出路径
#     machine_a_exp_output = machine_100_output_path


#3.5,在cir_output文件夹运行pp.py里的第一个函数把json文件合并
# merge_json_files  #把输出的文件内容整理到一起


# # #4、machine_tts
# with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/merged_data.json' , 'r', encoding='utf-8') as f:
#         all_data3 = json.load(f)

# all_output3 = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{machine_tts}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)

# #并发调用
# with ThreadPoolExecutor(max_workers=500) as executor:
#     futures3 = []
#     for i, msg in enumerate(all_data3):
#         context_id = context_id 
#         futures3.append(executor.submit(gen.pre_api, context_id, f"{msg}"))

#     for future in as_completed(futures3):
#         try:
#             a_response = future.result()
#             data_json = process_output_one(a_response)
#             all_output3.append(data_json)
#             print(data_json)

#             # print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")

# save_data('/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/merge_tts.json',all_output3)



# # #4.5、machine_tts 后加个describtion
# with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/merge_tts.json', 'r', encoding='utf-8') as f:
#         all_data3 = json.load(f)

# all_output3 = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{machine_tts_describ}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)

# #并发调用
# with ThreadPoolExecutor(max_workers=500) as executor:
#     futures3 = []
#     for i, msg in enumerate(all_data3):
#         context_id = context_id 
#         futures3.append(executor.submit(gen.pre_api, context_id, f"{msg}"))

#     for future in as_completed(futures3):
#         try:
#             a_response = future.result()
#             data_json = process_output_one(a_response)
#             all_output3.append(data_json)
#             print(data_json)

#             # print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")

# save_data('/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/merge_tts_describ.json',all_output3)


# # #4.6、machine_tts 后加个上市日期和促销价
# with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/merge_tts_describ.json', 'r', encoding='utf-8') as f:
#         all_data3 = json.load(f)

# all_output3 = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{machine_tts_date_discount}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)

# #并发调用
# with ThreadPoolExecutor(max_workers=500) as executor:
#     futures3 = []
#     for i, msg in enumerate(all_data3):
#         context_id = context_id 
#         futures3.append(executor.submit(gen.pre_api, context_id, f"{msg}"))

#     for future in as_completed(futures3):
#         try:
#             a_response = future.result()
#             data_json = process_output_one(a_response)
#             all_output3.append(data_json)
#             print(data_json)

#             # print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")

# save_data('/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/merge_tts_date_discount.json',all_output3)



#4.75,在cir_output文件夹运行pp.py里的函数把json文件合并
# regular #把tts后的数据,按类目整理到一起



all_machine = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_machine_crib.json' 
all_machine_id = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_id_machine_crib_new_end.json'

all_machine_name = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_machine_crib_name.json' 
all_machine_id_name = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_id_machine_crib_new_end_name.json'

#4.8
#NOTE 构造id，运行一次后不能重新运行！！！运行后在all_machine_id手动添加类目的decrib
# set_id(all_machine,all_machine_id)    


# 4.9 把所有产品后加上具体的类目
# sp_name(all_machine,all_machine_id,all_machine_name,all_machine_id_name)


#二、构造数据

# # 5、machine_cov_prepare  
all_machine_name = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_machine_crib.json' 
person_fact = '/mnt/common/intern/qt/8w_project/machine_data/input/person_fact_id_2000.json'
bot_meta = '/mnt/common/intern/qt/8w_project/machine_data/input/bot_meta_id_1000.json'
bot_cov = '/mnt/common/intern/qt/8w_project/machine_data/input/cov_filtered_new（55）.json'
save_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/input/cov_action_prepare.json'
all_machine_id_name = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_id_machine_crib_new_end_name.json'
scene_save_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_id_scene_machine_crib_descrb_new.json'
# scene_save_path_person = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/n_scene_person.json'

person_fact_shuma = '/mnt/common/intern/qt/8w_project/machine_data/input/person_fact_shuma_id_2000.json'

# 5.为tts后的商品和类目设置唯一id,并设置n个场景。每个场景的类目数量和商品数量在函数里设置
# generate_id_categories_scene_prepare(all_machine_id_name,scene_save_path,2300)


##6、在jump构造data和对应action_list

# #已经添加过，不需要再运行了
# # 6.5、为person_fact添加购买商品的summary
# person_shopping(person_fact,'/mnt/common/intern/qt/8w_project/machine_data/shuma/input/shuma.json','/mnt/common/intern/qt/8w_project/machine_data/input/person_fact_shuma_id_2000_prepare.json')

# with open('/mnt/common/intern/qt/8w_project/machine_data/input/person_fact_shuma_id_2000_prepare.json', 'r', encoding='utf-8') as f:
#     all_data00 = json.load(f)
# all_data_output00 = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{person_shopping_prompt}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)

# #并发调用
# with ThreadPoolExecutor(max_workers=500) as executor:
#     futures3 = []
#     for i, msg in enumerate(all_data00):
#         context_id = context_id 
#         futures3.append(executor.submit(gen.pre_api, context_id, f"{msg}"))

#     for future in as_completed(futures3):
#         try:
#             a_response = future.result()
#             data_json = process_output_one(a_response)
#             all_data_output00.append(data_json)
#             print(data_json)

#             # print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")

# save_data(person_fact_shuma,all_data_output00)


# 7、遍历场景文件，为每个场景构造输入数据/
# data_prepare_machine_cov_action('/mnt/common/intern/qt/8w_project/machine_data/shuma/input/action.json',person_fact_shuma,bot_meta,bot_cov,save_path,1)



# #8、machine_cov
# with open(save_path, 'r', encoding='utf-8') as f:
#         all_data3 = json.load(f)

# all_output3 = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{cov_bot_04}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)

# #并发调用
# with ThreadPoolExecutor(max_workers=500) as executor:
#     futures3 = []
#     for i, msg in enumerate(all_data3):
#         context_id = context_id 
#         futures3.append(executor.submit(gen.pre_api, context_id, f"{msg}"))

#     for future in as_completed(futures3):
#         try:
#             a_response = future.result()
#             data_json = process_output_one(a_response)
#             all_output3.append(data_json)
#             print(data_json)

#             # print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")

# save_data('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_test.json',all_output3)


# # # 9.对于输出结果，填写对应的信息
# out_action_process('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_test.json','/mnt/common/intern/qt/8w_project/machine_data/shuma/input/action.json',person_fact_shuma,bot_meta,'/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end.json')






# 二.构造没有用户信息的问答对话

# 5、machine_cov_prepare  
all_machine_name = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_machine_crib.json' 
bot_meta = '/mnt/common/intern/qt/8w_project/machine_data/input/bot_meta_id_1000.json'
bot_cov = '/mnt/common/intern/qt/8w_project/machine_data/input/cov_filtered_new（55）.json'
save_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/input/cov_action_prepare_no_person.json'
all_machine_id_name = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_id_machine_crib_new_end_name.json'
scene_save_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/cir_output/all_tts_id_scene_machine_crib_descrb_new_no_person.json'

# 5.为tts后的商品和类目设置唯一id,并设置n个场景。每个场景的类目数量和商品数量在函数里设置
# generate_id_categories_scene_prepare(all_machine_id_name,scene_save_path,2200)


# ##6、在jump_no_person构造data和对应action_list
# 将所有场景的动作序列保存到文件"/mnt/common/intern/qt/8w_project/machine_data/input/action_no_person.json"


# # 7、遍历场景文件，为每个场景构造输入数据
# data_prepare_machine_cov_action_no_person('/mnt/common/intern/qt/8w_project/machine_data/shuma/input/action_no_person.json',bot_meta,bot_cov,save_path,1)




# #8、machine_cov
# with open(save_path, 'r', encoding='utf-8') as f:
#         all_data3 = json.load(f)

# all_output3 = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{cov_bot_05}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)

# #并发调用
# with ThreadPoolExecutor(max_workers=500) as executor:
#     futures3 = []
#     for i, msg in enumerate(all_data3):
#         context_id = context_id 
#         futures3.append(executor.submit(gen.pre_api, context_id, f"{msg}"))

#     for future in as_completed(futures3):
#         try:
#             a_response = future.result()
#             data_json = process_output_one(a_response)
#             all_output3.append(data_json)
#             print(data_json)

#             # print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")

# save_data('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_test_no_person.json',all_output3)


#9.对于输出结果，填写对应的信息
# out_action_process_no_person('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_test_no_person.json','/mnt/common/intern/qt/8w_project/machine_data/shuma/input/action_no_person.json',bot_meta,'/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end_no_person.json')





# #三，把两个数据集合并，并去除id字段
# import random
# import json

# # 读取两个数据集
# with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end.json', 'r', encoding='utf-8') as f:
#     data_a = json.load(f)

# with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end_no_person.json', 'r', encoding='utf-8') as f:
#     data_b = json.load(f)

# # 合并数据集
# merged_data = data_a + data_b

# # 去掉 person 中的 person_id 和 bot 中的 bot_id，重新命名字段
# for entry in merged_data:
#     # 重命名 person 为 persona，并去除 person_id
#     if 'person' in entry:
#         entry['persona'] = entry.pop('person')  # 重命名
#         if 'person_id' in entry['persona']:
#             del entry['persona']['person_id']
    
#     # 重命名 bot 为 bot_profile，并去除 bot_id
#     if 'bot' in entry:
#         entry['bot_profile'] = entry.pop('bot')  # 重命名
#         if 'bot_id' in entry['bot_profile']:
#             del entry['bot_profile']['bot_id']

# for item in merged_data:
#     for action in item['data']:
#         if ('is_complete=yes</ret' in action["content"]) and (action["role"] == "system.call_response") and ("<ret>/api/products/products?category_id=" in action["content"]):
#             # print("Found action with is_complete=yes:","\n", action)
#             all_products = []
#             for product in action["return"]:
#                 product_info = {}
#                 product_info["id"] = product["product_id"]
#                 for key in list(product["通用参数"].keys()):
#                     product_info[key] = product["通用参数"][key]
#                 for key in list(product["必填参数"].keys()):
#                     product_info[key] = product["必填参数"][key]
#                 for key in list(product["其他参数"].keys()):
#                     product_info[key] = product["其他参数"][key]
#                 all_products.append(product_info)
#             action["return"] = all_products
# # 打乱数据集
# random.shuffle(merged_data)
# print(len(merged_data))
# # 保存到一个新的 JSON 文件
# with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end_merge.json', 'w', encoding='utf-8') as f:
#     json.dump(merged_data, f, ensure_ascii=False, indent=4)

# print("数据已合并并打乱，保存到 'cov_action_end_merge.json'")




# # 四、后处理加delay
# import json
# import random
# import re

# # 加载 JSON 文件
# def load_jsonl(file_path, encoding='utf-8'):
#     data = []
#     try:
#         with open(file_path, 'r', encoding=encoding) as file:
#             for line in file:
#                 if not line.strip():
#                     continue
#                 try:
#                     json_obj = json.loads(line)
#                     data.append(json_obj)
#                 except json.JSONDecodeError as e:
#                     raise json.JSONDecodeError(f"JSON 解析错误: {e.msg}", e.doc, e.pos)
#     except FileNotFoundError:
#         raise FileNotFoundError(f"文件不存在: {file_path}")
    
#     return data

# # 转换函数（从<ret>标签中提取信息）
# def extract_info_from_string(input_str):
#     cleaned_str = input_str.strip().strip("'")
#     cleaned_str = re.sub(r'^<ret>|</ret>$', '', cleaned_str).strip()
    
#     if '|' not in cleaned_str:
#         return cleaned_str, {}
    
#     path_part, params_part = cleaned_str.split('|', 1)
#     api_path = path_part.strip()
    
#     params_dict = {}
#     if params_part.strip():
#         pattern = r'(\w+)=([^,]+)(?=,|$)'
#         matches = re.findall(pattern, params_part)
        
#         for key, value in matches:
#             cleaned_value = value.strip()
#             params_dict[key.strip()] = convert_value_type(cleaned_value)
    
#     return api_path, params_dict

# # 将字符串值转换为适当的数据类型
# def convert_value_type(value_str):
#     if value_str.lower() in ('yes', 'true', '1'):
#         return True
#     elif value_str.lower() in ('no', 'false', '0'):
#         return False
#     try:
#         return int(value_str)
#     except ValueError:
#         pass
#     try:
#         return float(value_str)
#     except ValueError:
#         pass
#     return value_str

# # 添加随机延迟
# def _random_delay(delay_time, fluctuation_weight: float):
#     if delay_time == 0.0:
#         return 0.0
#     fluctuation_range = delay_time * fluctuation_weight
#     lower_bound = max(delay_time - fluctuation_range, 0.0)
#     upper_bound = delay_time + fluctuation_range
#     return random.uniform(lower_bound, upper_bound)

# def pre_random_delay(role, content):
#     delay = None
#     if role == 'system.call_response' and '/api/navigation/state?task=' in content:
#         delay = _random_delay(3.0, 1.0) 
#     elif role == 'system.call_response' and 'api/products/products?category_id=' in content:
#         delay = _random_delay(2.0, 0.5)  
#     elif role == 'system.call_response':
#         delay = _random_delay(1.5, 1)
#     elif role == 'user.speak':
#         delay = _random_delay(4.0, 1.5) 
    
#     if delay is not None:
#         return {'role': 'delay', 'content': delay}
#     return None

# # elif role == 'system.call_response' and '/api/navigation/start?cid=' in content:
# #     delay = _random_delay(0.5, 1.0)  
# # 处理每个数据项
# def process_item(item):
#     new_data = []
    
#     for action in item['data']:
#         if action['role'] == 'system.call_response':
#             content = action['content']

#             if '<ret>' in content and '</ret>' in content and '/api/products/categories' in content:
#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 # 添加延迟
#                 # print(action['role'])
#                 pre_delay = pre_random_delay(action['role'], content)
#                 if pre_delay:
#                     # print(pre_delay)
#                     new_data.append(pre_delay)


#             if '<ret>' in content and '</ret>' in content and '/api/products/products?category_id=' in content:
#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 # 添加延迟
#                 # print(action['role'])
#                 pre_delay = pre_random_delay(action['role'], content)
#                 if pre_delay:
#                     # print(pre_delay)
#                     new_data.append(pre_delay)

            
#             if '<ret>' in content and '</ret>' in content and '/api/products/categories' not in content and '/api/products/products?category_id=' not in content:
#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 new_action = {
#                     "role": "system.call_response",
#                     "call": api_path,
#                     "return": params
#                 }
                
#                 # 添加延迟
#                 pre_delay = pre_random_delay(action['role'], content)
#                 if pre_delay:
#                     new_data.append(pre_delay)
                
#                 new_data.append(new_action)
#             else:
#                 new_data.append(action)
#         # 处理 user.speak 类型，添加延迟
#         elif action['role'] == 'user.speak':
#             # 在 user.speak 动作前添加延迟
#             pre_delay = pre_random_delay(action['role'], action['content'])
#             if pre_delay:
#                 new_data.append(pre_delay)
            
#             new_data.append(action)

#         else:
#             new_data.append(action)

#     item['data'] = new_data
#     return item


# # 主函数：加载数据、处理并保存
# def main(input_path, output_path):    
#     with open(input_path, 'r', encoding='utf-8') as f:
#         data = json.load(f)

#     processed_data = []
#     for item in data:
#         processed_item = process_item(item)
#         processed_data.append(processed_item)
    
#     # 保存为 JSONL 格式
#     with open(output_path, 'w', encoding='utf-8') as f:
#         for item in processed_data:
#             f.write(json.dumps(item, ensure_ascii=False) + "\n")

# # 调用主函数
# input_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end_merge.json'
# output_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end_merge_delay.jsonl'
# main(input_path, output_path)



# #五，对最后的delay文件做个检查，加call
# import json

# # 读取原始文件
# with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/cov_action_end_merge_delay.jsonl', 'r', encoding='utf-8') as f:
#     lines = f.readlines()
# # 读取原始文件
# # with open('/mnt/common/intern/qt/8w_project/machine_data/shuma/output/test.jsonl', 'r', encoding='utf-8') as f:
# #     lines = f.readlines()

# # 创建一个新的文件来保存处理后的数据
# output_file_path = '/mnt/common/intern/qt/8w_project/machine_data/shuma/output/processed_cov_action_end_merge_delay.jsonl'

# with open(output_file_path, 'w', encoding='utf-8') as out_f:
#     for line in lines:
#         item = json.loads(line)  # 将每一行解析为JSON对象
#         # print(item)  # 调试输出原始数据
#         bot = item['bot_profile']["bot_meta"]
#         item['bot_profile'] = bot
#         # 遍历 'data' 中的每一个 action
#         for action in item['data']:
            
#             if action.get("content", None):

#                 if (action["role"] == "system.call_response") and ("<ret>/api/products/categories | is_complete=yes</ret>" in action["content"]):
#                     cat = action["return"]

#                     # 格式化返回数据
#                     new_action = {
#                         "role": "system.call_response",
#                         "call": f"/api/products/categories",
#                         "return": cat
#                     }

#                     # # 打印调试
#                     # print("action before update:", action)
#                     # print("new_action:", new_action)

#                     # 更新 action 字典
#                     action.update(new_action)
#                     # print("action after update:", action)

#         # 将处理后的 item 写入新的文件中，每个 item 对应一行
#         out_f.write(json.dumps(item, ensure_ascii=False) + '\n')

# print("Processing complete. The updated data has been saved to", output_file_path)

