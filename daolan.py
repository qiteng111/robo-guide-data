from concurrent.futures import ThreadPoolExecutor, as_completed
from config import (
    api_key, model, client,
    scene_ori_path, scene_output_path, scene_id_output_path,
    scene_input_path, prepare_data_path, action_output_path, action_end_output_path, action_merge_output_path, final_output_path,
    bot_meta_path, bot_chat_path, cov_input_path
)
from model.roles import gen_cov, AsyncGenCov
from utils.cov_generator import (
    get_all_info, process_output_one, save_data,
    data_prepare_scene_exa, process_all_scene_DL, n_scene_prepare,
    data_prepare_daolan_cov_action, out_action_process_daolan
)
from prompt.prompt import daolan_cov, scene_a_exp
import json



# # #一 ：调用大模型构造场景数据（已经构造完成，若场景不变此部分可以不运行）
# # 1、场景和区域数据生成：100 个scene，20个area
# data_prepare_scene_exa('machine_data/scene_data/scene_ori.json','machine_data/scene_data/scene_a_exp_prepare.json')

# all_data = get_all_info('machine_data/scene_data/scene_a_exp_prepare.json')
# all_output = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{scene_a_exp}"},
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

#             print(f"API Response: {a_response}")

#         except Exception as e:
#             print(f"API Call Error: {e}")

# save_data('machine_data/scene_data/all_scene.json',all_output)

# # 2、整理类目并设置对应id
pro_input_file = scene_output_path
all_area_id = scene_id_output_path
# process_all_scene_DL(pro_input_file, all_area_id)






# 二：微调数据构造
# # 1.有100个场景，每个场景有20个区域。每次遍历100个场景，随机取6-8个区域作为一个场景。遍历n次。共100n条数据
# 区域数量在函数中设置
all_area_id = scene_id_output_path
scene_save_path = scene_input_path
#下面函数的数字为n，执行后可生产100n条数据
#n_scene_prepare(all_area_id,scene_save_path,1)


# # 2. 在jump_DL构造action
# # cd .~/robo-guide-data
# # python jump_DL.py


# # 3. 遍历场景文件，为每个场景构造输入数据
bot_meta = bot_meta_path
bot_chat = bot_chat_path
save_path = prepare_data_path
#data_prepare_daolan_cov_action('dao_lan/input/action_list.json',bot_meta,bot_chat,save_path,1)



# #4. 调用大模型填充action_list
# with open(save_path, 'r', encoding='utf-8') as f:
#         all_data3 = json.load(f)

# all_output3 = []

# # 构造前缀缓存，存id
# prefix = [
#     {"role": "user", "content": f"{daolan_cov}"},
# ]
# gen = gen_cov(model, client)
# context_id = gen.create_prefix_cache(prefix)

# #并发调用
# with ThreadPoolExecutor(max_workers=100) as executor:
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

# save_data('dao_lan/output/data_output_original.json',all_output3)


# # 5.首先检查上一步生成的data_output_original.json里面是否有null字段，如果有应去除后再运行下面的程序
# 对于输出结果，填写对应的信息
#out_action_process_daolan('dao_lan/output/data_output_original.json','dao_lan/input/action_list.json',bot_meta,'dao_lan/output/data_output.json')





# #三，去除id字段
# import random
# import json

# # 读取两个数据集
# with open('dao_lan/output/data_output.json', 'r', encoding='utf-8') as f:
#     data_a = json.load(f)


# # 合并数据集
# merged_data = data_a

# # 去掉 person 中的 person_id 和 bot 中的 bot_id，重新命名字段
# for entry in merged_data:
#     # 重命名 bot 为 bot_profile，并去除 bot_id
#     if 'bot' in entry:
#         entry['bot_profile'] = entry.pop('bot')  # 重命名
#         if 'bot_id' in entry['bot_profile']:
#             del entry['bot_profile']['bot_id']
#         entry['bot_profile'] = entry['bot_profile']["bot_meta"]

# # # 打乱数据集
# random.shuffle(merged_data)

# # 保存到一个新的 JSON 文件
# with open('dao_lan/output/cov_action_end_merge.json', 'w', encoding='utf-8') as f:
#     json.dump(merged_data, f, ensure_ascii=False, indent=4)

# print("数据已合并并打乱，保存到 'cov_action_end_merge.json'")


# # 四、后处理加delay
# import json
# import re
# import random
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

# #注意其他的delay时间设置，不能超过user.speak说现在，要不要带你去...  的时间
# def pre_random_delay(role, content):
#     delay = None
#     if role == 'system.call_response' and '/api/navigation/state?task=' in content:
#         delay = _random_delay(5, 0.5) 
#     elif role == 'system.call_response' and 'api/projects/projects?category_id=' in content:
#         delay = _random_delay(2.0, 0.5)  
#     elif role == 'system.call_response' and '/api/robots/dispatch?task=' in content:
#         delay = _random_delay(6.0, 0.5)  
#     elif role == 'system.call_response':
#         delay = _random_delay(1.5, 1.0)
#     elif role == 'bot.speak' and "现在，我可以带您" in content:
#         delay = _random_delay(10.0, 0) 
#     elif role == 'user.speak' :
#         delay = _random_delay(3.0, 1) 
    
#     if delay is not None:
#         return {'role': 'delay', 'content': delay}
#     return None

# # elif role == 'system.call_response' and '/api/navigation/start?cid=' in content:
# #     delay = _random_delay(0.5, 1.0)  
# # 处理每个数据项
# def process_item(item):
#     new_data = []
    
#     tag = 1  # 标记user.speak的位置，在展区不插入delay

#     for action in item['data']:
#         if action['role'] == 'system.call_response':
#             content = action['content']

#             if '<ret>' in content and '</ret>' in content and '/api/projects/categories' in content:
#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 # 添加延迟
#                 # print(action['role'])
#                 pre_delay = pre_random_delay(action['role'], content)
#                 if pre_delay:
#                     # print(pre_delay)
#                     new_data.append(pre_delay)
#                     new_data.append(action)

#             # elif '<ret>' in content and '</ret>' in content and '/api/navigation/state?task=' in content:
#             #     tag = 0  

#             #     # 提取调用路径和参数
#             #     api_path, params = extract_info_from_string(content)
                
#             #     # 添加延迟
#             #     # print(action['role'])
#             #     pre_delay = pre_random_delay(action['role'], content)
#             #     if pre_delay:
#             #         # print(pre_delay)
#             #         new_data.append(pre_delay)
#             #         new_data.append(action)


#             elif '<ret>' in content and '</ret>' in content and '/api/projects/projects?category_id=' in content:
#                 tag = 0  

#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 # 添加延迟
#                 # print(action['role'])
#                 pre_delay = pre_random_delay(action['role'], content)
#                 if pre_delay:
#                     # print(pre_delay)
#                     new_data.append(pre_delay)
#                     new_data.append(action)

#             elif '<ret>' in content and '</ret>' in content and 'api/robots/available?robots=' in content  and "none" not in content:
#                 tag = 1
#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 # 添加延迟
#                 # print(action['role'])
#                 pre_delay = pre_random_delay(action['role'], content)
#                 if pre_delay:
#                     # print(pre_delay)
#                     new_data.append(pre_delay)
#                     new_data.append(action)

#             elif '<ret>' in content and '</ret>' in content and 'api/robots/available?robots=' in content  and "none" in content:
#                 tag = 1

#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 # 添加延迟
#                 # print(action['role'])
#                 pre_delay = pre_random_delay(action['role'], content)
    
#                 new_action = {
#                     "role": "system.call_response",
#                     "call": api_path,
#                      "return": {
#                         "is_complete": "true",
#                         "robots": None
#                     }
#                 }
                
#                 if pre_delay:
#                     new_data.append(pre_delay)
                
#                 new_data.append(new_action)

#             elif '<ret>' in content and '</ret>' in content and '/api/robots/dispatch?task=' in content:
#                 # 提取调用路径和参数
#                 api_path, params = extract_info_from_string(content)
                
#                 # 添加延迟
#                 # print(action['role'])
#                 pre_delay = pre_random_delay(action['role'], content)

#                 new_action = {
#                     "role": "system.call_response",
#                     "call": api_path,
#                      "return": {
#                         "is_complete": "true",
#                         "status": "completed"
#                     }
#                 }

#                 if pre_delay:
#                     new_data.append(pre_delay)
                
#                 new_data.append(new_action)
                    

#             elif '<ret>' in content and '</ret>' in content and '/api/projects/categories' not in content and '/api/projects/projects?category_id=' not in content and '/api/robots/available?robots' not in content :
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
#         elif action['role'] == 'user.speak' and tag == 1 :
#             # 在 user.speak 动作前添加延迟
#             pre_delay = pre_random_delay(action['role'], action['content'])
#             if pre_delay:
#                 new_data.append(pre_delay)
            
#             new_data.append(action)

#         # 处理 bot.speak 类型，添加延迟，如果10s没有回复就重新提问
#         elif action['role'] == 'bot.speak' and tag == 1 :
#             # 在 bot.speak 动作前添加延迟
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
#     print("Processing complete. The updated data has been saved to", output_path)


# # 调用主函数
# input_path = 'dao_lan/output/cov_action_end_merge.json'
# output_path = 'dao_lan/output/cov_action_end_merge_delay.jsonl'
# main(input_path, output_path)



# #五，对最后的delay文件做个检查，加call
# import json

# # 读取原始文件
# with open('dao_lan/output/cov_action_end_merge_delay.jsonl', 'r', encoding='utf-8') as f:
#     lines = f.readlines()


# # 创建一个新的文件来保存处理后的数据
# output_file_path = 'dao_lan/output/processed_cov_action_end_merge_delay.jsonl'

# with open(output_file_path, 'w', encoding='utf-8') as out_f:
#     for line in lines:
#         item = json.loads(line)  # 将每一行解析为JSON对象
#         # print(item)  # 调试输出原始数据
#         # 遍历 'data' 中的每一个 action
#         for action in item['data']:
            
#             if action.get("content", None):

#                 if (action["role"] == "system.call_response") and ("<ret>/api/projects/categories | is_complete=yes</ret>" in action["content"]):
#                     cat = action["return"]

#                     # 格式化返回数据
#                     new_action = {
#                         "role": "system.call_response",
#                         "call": f"/api/projects/categories",
#                         "return": cat
#                     }

#                     # # 打印调试
#                     # print("action before update:", action)
#                     # print("new_action:", new_action)

#                     # 更新 action 字典
#                     action.update(new_action)
#                     # print("action after update:", action)
#                     del action["content"]


#                 elif (action["role"] == "system.call_response") and ("api/projects/projects?category_id=" in action["content"]) and ("s_complete=yes</ret" in action["content"]):
#                     del action["content"]
#                 elif (action["role"] == "system.call_response") and ("api/robots/available?robots=" in action["content"]) and ("s_complete=yes</ret" in action["content"]):
#                     del action["content"]

#         # 将处理后的 item 写入新的文件中，每个 item 对应一行
#         out_f.write(json.dumps(item, ensure_ascii=False) + '\n')

# print("Processing complete. The updated data has been saved to", output_file_path)


# #六、合法性检查
# 6.1 确保每个system.call_response都有return字段
# output_file_path = 'dao_lan/output/processed_cov_action_end_merge_delay.jsonl'
# output_file_path_filter = 'dao_lan/output/action_end_filter.jsonl'

# with open(output_file_path, 'r', encoding='utf-8') as f:
#     lines = f.readlines()

# # 创建一个新的文件来保存过滤后的数据
# with open(output_file_path_filter, 'w', encoding='utf-8') as out_f:
#     for line in lines:
#         item = json.loads(line) 

#         # 过滤掉没有call字段的system.call_response
#         item['data'] = [action for action in item['data']
#                         if not (action['role'] == 'system.call_response' and 'return' not in action)]

#         out_f.write(json.dumps(item, ensure_ascii=False) + '\n')

# print("Processing complete. The filtered data has been saved to", output_file_path_filter)

# # 6.2 检查delay格式，有些delay格式不正确
# import json

# input_path = "dao_lan/output/action_end_filter.jsonl"
# output_path = "dao_lan/daolan_data.jsonl"

# total_samples = 0
# kept_samples = 0
# deleted_samples = 0

# with open(input_path, "r", encoding="utf-8") as f_in, \
#      open(output_path, "w", encoding="utf-8") as f_out:

#     for line in f_in:
#         total_samples += 1
#         sample = json.loads(line)

#         has_invalid = False

#         for item in sample["data"]:
#             # 异常结构
#             if "delay" in item and "role" in item and "content" in item:
#                 has_invalid = True
#                 break

#         if has_invalid:
#             deleted_samples += 1
#             continue  # 整条样本丢弃

#         # 合法样本写入新文件
#         kept_samples += 1
#         f_out.write(json.dumps(sample, ensure_ascii=False) + "\n")

# print("===== 清洗统计结果 =====")
# print(f"原始样本数: {total_samples}")
# print(f"保留样本数: {kept_samples}")
# print(f"删除样本数: {deleted_samples}")
# print(f"删除比例: {deleted_samples / total_samples:.4%}")