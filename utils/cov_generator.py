import os
import sys 
import json
import random
import re


#加载数据
def get_all_info(path):
    with open(path,'r',encoding='utf-8') as f:
        data = json.load(f)
    return data

#处理输出的数据，保存到json文件
def process_output_one(dd):
    if dd.startswith("```json"):
         dd = dd.replace("```json",'').strip()
    if dd.endswith("```"):
        dd = dd[:-3].strip()  

    try:
        json_obj = json.loads(dd)
        return json_obj
    except json.JSONDecodeError:
        return None

def save_data(path,all_data):
    with open(path,'w',encoding='utf-8') as f:
        json.dump(all_data,f,ensure_ascii=False,indent=2)

def data_prepare_scene_exa(scene_path,save_path):
    with open(scene_path, 'r', encoding='utf-8') as f:
        scene_data = json.load(f)

    all_info = []  # 保存所有组数据

    for key in scene_data["场景"]:
        scene = key["scene"]

        prompt = f'''
请根据以下要求，为该场景生成该场景中20个不同区域的内容介绍，并确保输出的格式符合要求。

**场景**：  
- {scene}
**参数要求**：每个区域包括该区域的名称（name），该区域的描述（description），以及该区域内一个展示机器人的名称（robot_name）
**生成要求**：
任务：生成该场景下20个不同区域的信息
- 每个区域的名称（name）应符合当前场景的主题。
- 描述需要简要概述该区域展示的内容，字数要求大于600字（注意，每个展区的description字数一定要大于600字，不够就补充）。
- 机器人会在展区进行功能展示，机器人名字和功能应该贴合该区域展示内容的特点，名称为2-4个字的中文名字，功能为简短的一句话描述该机器人主要展示内容。
- 讲机器人的id设置为：robot_1/robot_2/robot_3中的一个。

注意：
-一步一步来，确保每个区域的字数要求是符合的后在生成下一个区域信息，每个区域的description的字数要求：大于600字
-description为纯文本，不需要在（）中添加其他说明。生成时，请根据实际内容合理编写，不必偏向科技类内容，即使场景信息涉及机器人。
-description字段不需要考虑机器人特点，在生成描述时，请专注于区域内容本身。之后再为机器人命名。


### **输出格式**
确保产品的输出信息符合以下json格式，包括场景名字、20个完整的展区信息。**必须严格使用 JSON 格式输出**，且不要在 JSON 前后添加任何解释或额外文字，以下面为例：


```json
{{
    "{scene}": [{{
        "name": "区域名称",
        "description": "区域描述",（字数要求：大于600字）
        "robot": [
            {{
                "id": "机器人id",
                "name": "机器人名字",
                "functions": "列举机器人展示的功能："..../..../....""
            }}
        ]
    }},
    ...（其余19个不同的区域）
    ]
}}
```
'''
        print(prompt)
        all_info.append(prompt)

    # 保存到文件
    with open(save_path, 'w', encoding='utf-8') as f:
        json.dump(all_info, f, ensure_ascii=False, indent=2)

    print(f"已成功生成 {len(all_info)} 条最终信息，保存到 {save_path}")

#有100个场景，每个场景有15个区域。每次遍历100个场景，随机取1-3个区域作为一个场景。遍历n次。共100n条数据
def n_scene_prepare(all_area_id,scene_save_path,n):
    
     #构建n个场景
    with open(all_area_id,'r',encoding='utf-8') as f:
      all_data = json.load(f)
    all_shop = []  

    a_shop_id = 0        
    for scene,data in all_data.items():
        for i in range(n):

            all_cat_info  =  random.sample(data["areas"],random.randint(6,8))        
            a_show = {}
            a_show["scene_name"] = scene  # 场景名字

            a_show["scene_id"] = a_shop_id  # 为场景添加唯一 ID

            a_shop_id  += 1
            a_show["scene_info"] = {}   

            for cat in all_cat_info:
                a_show["scene_info"][cat["name"]]= {
                    "category_id":cat["category_id"],  # 类目ID
                    "description":cat["description"],  # 类目ID
                    "robots": cat["robot"] 
                }
            all_shop.append(a_show)  

    with open(scene_save_path, 'w', encoding='utf-8') as f:
        json.dump(all_shop, f, ensure_ascii=False, indent=4)


# 构建每个场景下的m个不同outline
def data_prepare_daolan_cov_action(scene_save_path,bot_meta,bot_cov,save_path,m):
    all_info = []  # 保存所有组数据
    emotions = [
        "愉快", "焦虑", "失望", "惊讶", "不耐烦", "高兴", "沮丧", "满足", "困惑", "期待",
        "厌烦", "愤怒", "满意", "惶恐", "悲伤", "疑虑", "期待", "惊喜", "犹豫", 
        "失落", "兴奋", "迷茫", "愤慨", "放心", "无聊", "兴奋", "决策困难", "购物冲动", 
        "放松", "矛盾", "善意", "冷淡", "急躁", "欣赏", "怀疑", "购物疲劳", "选择困难", 
         "预算压力", "困扰", "自信", "满足", "感激"
    ]


    with open (scene_save_path,'r',encoding='utf-8') as f:
        scene_data = json.load(f)


    for i in range(m):
        for scene in scene_data:
            data ={
                "scene":scene["scene"],
                "scene_name":scene["scene_name"],
                "data":scene["data"]
            }

            action = scene["action"]

            #机器人信息：随机取一个
            with open(bot_meta,'r',encoding='utf-8') as f:
                bot_info = json.load(f)
            bot = random.choice(bot_info)

            #人物情绪
            emotion = random.choice(emotions)


            #闲聊：随机取3个
            with open(bot_cov,'r',encoding='utf-8') as f:
                cov_info = json.load(f)
            q1 = random.choice(random.choice(cov_info))
            q2 = random.choice(random.choice(cov_info))
            q3 = random.choice(random.choice(cov_info))

            prompt = f'''
当前输入数据：
1. **机器人信息**：
{bot}
2. **场景信息（一个场景中多个展区的具体描述和对应的机器人信息）**：
{data}
3. **action**：
{action}
4. **闲聊对话参考**：
{q1}
{q2}
{q3}
5. **参观者的情绪**:
{emotion}
'''      
            # print(prompt)
            all_info.append(prompt)

    # 保存到文件
    with open(save_path, 'w', encoding='utf-8') as f:
        json.dump(all_info, f, ensure_ascii=False, indent=2)

    print(f"已成功生成 {len(all_info)} 条最终信息，保存到 {save_path}")



def out_action_process_daolan(action_out_path, scene_save_path, bot_meta, save_path):
    with open(action_out_path, 'r', encoding='utf-8') as f:
        output_data = json.load(f)
    with open(scene_save_path, 'r', encoding='utf-8') as f:
        scene_ori_data = json.load(f)
    with open(bot_meta, 'r', encoding='utf-8') as f:
        bot_info = json.load(f)

    all_data = []
    for data_index, data in enumerate(output_data):
        # try:
        # 获取person和bot的信息
        bot = next((p for p in bot_info if p["bot_id"] == data["bot_id"]), None)
        # print("bot",bot)
        # 获取scene数据
        scene_data = next((p for p in scene_ori_data if p["scene"] == data["scene"]), None)
        # print("scene_data",scene_data)
        # 检查person, bot, scene_data是否为None
        if  bot is None or scene_data is None:
            print(f"Skipping data for bot_id {data['bot_id']} due to missing person, bot, or scene_data.")
            continue  # 跳过当前数据

        # 获取action_list
        action_list = data["action_list"]
        # print("action_list",action_list)
        # 判断是否有符合跳过条件的action，如果有则跳过整个data
        skip_data = False
        for action in action_list:
            # print(type(action))  # 打印action的类型
            # print(action)
            if not action.get("content"):
                skip_data = True
                break  # 跳出当前循环，跳过整个data
            if not action.get("role"):
                skip_data = True
                break  # 跳出当前循环，跳过整个data

            if (action["role"] == "system.call_response" and 
                "<ret>/api/projects/projects?category_id=" in action["content"] and
                " | is_complete=yes</ret>" not in action["content"]):
                # 如果符合条件，标记跳过当前data
                print(f"Skipping data for  bot_id {data['bot_id']} due to matching action.")
                skip_data = True
                break  # 跳出当前循环，跳过整个data

        if skip_data:
            continue  # 跳过整个data

        for action in action_list:
            if (action["role"] == "system.call_response") and ("<ret>/api/projects/projects?category_id=" in action["content"]) and (" | is_complete=yes</ret>" in action["content"]):
                # 提取category_id
                # print(action['content'])
                category_id = action['content'].split('category_id=')[1].split(' | is_')[0]
                # print(category_id)

                # 获取该类目下的商品信息
                if scene_data and "data" in scene_data:
                    for category, info in scene_data["data"].items():
                        # print(category, info)
                        if info['category_id'] == category_id:
                            projects = info['description']  # 返回对应类目下的商品信息

                            # 格式化返回数据
                            new_action = {
                                "role": "system.call_response",
                                "call": f"/api/projects/projects?category_id={category_id}",
                                "return": {
                                    "description": projects
                                }
                            }
                            # print(new_action)

                            # 替换原有 action
                            action.update(new_action)
                            # print("action",action)
                            break
            elif (action["role"] == "system.call_response") and ("<ret>/api/robots/available?robots=" in action["content"]) and (" | is_complete=yes</ret>" in action["content"]):
                # 提取category_id
                # print(action['content'])
                category_id = action['content'].split('robots=')[1].split(' | is_')[0]
                # print(category_id)

                # 获取该类目下的商品信息
                if scene_data and "data" in scene_data:
                    for category, info in scene_data["data"].items():
                        # print(category, info)
                        if info['category_id'] == category_id:
                            robots = info['robots']  # 返回对应类目下的商品信息

                            # 格式化返回数据
                            new_action = {
                                "role": "system.call_response",
                                "call": f"/api/robots/available?robots={category_id}",
                                "return": {
                                    "is_complete":"true",
                                    "robots":robots
                                }
                            }
                            # print(new_action)

                            # 格式化返回数据
                            # print(robots)
                #NOTE：下次运行用上面的，还需要把机器人的描述数据补充
                            # ro_id = [k for k in robots[0].keys()][0]
                            # new_action = {
                            #     "role": "system.call_response",
                            #     "call": f"/api/robots/available?robots={category_id}",
                            #     "return": {
                            #         "is_complete":"true",
                            #         "robots":[
                            #             {
                            #                 "id":ro_id,
                            #                 "name":robots[0][ro_id],
                            #                 "function": None
                            #             }
                            #         ]
                            #     }
                            # }
                            # print(new_action)

                            # 替换原有 action
                            action.update(new_action)
                            # print("action",action)
                            break      

            elif (action["role"] == "system.call_response") and ("<ret>/api/robots/dispatch?robot_id=" in action["content"]) and (" | is_complete=yes" in action["content"]):
                # 提取category_id
                # print(action['content'])
                category_id = action['content'].split('robot_id=')[1].split(' | is_')[0]
                # print(category_id)

                # 获取该类目下的商品信息
                if scene_data and "data" in scene_data:
                    for category, info in scene_data["data"].items():

                        if info['category_id'] == category_id:
                            robots = info['robots']  # 返回对应类目下的商品信息
                            # print(category, info,type(info))
                            # print(info['robots'])

                            robot_id = info["robots"][0]["id"]

                            # # 格式化返回数据
                            # new_action = {
                            #     "role": "system.call_response",
                            #     "call": f"/api/robots/available?robot_id={robot_id}"
                            # }
                            # print(new_action)
                            action['content'] = action['content'].replace(category_id, robot_id)
                            # 替换原有 action
                            # action.update(new_action)
                            # action['content'] = f"<tool_call>/api/robots/dispatch?robot_id={robot_id}</tool_call>"

                            # print("action",action)
                            break      
                else:
                    print(f"Error: Missing 'data' key in scene_data for scene {data['scene']}")

            elif (action["role"] == "bot.call") and ("call>/api/robots/dispatch?robot_id=" in action["content"]) :
                # 提取category_id
                # print(action['content'])
                category_id = action['content'].split('robot_id=')[1].split('</tool_call>')[0]
                # print(category_id)

                # 获取该类目下的商品信息
                if scene_data and "data" in scene_data:
                    for category, info in scene_data["data"].items():

                        if info['category_id'] == category_id:
                            robots = info['robots']  # 返回对应类目下的商品信息
                            # print(category, info,type(info))
                            # print(info['robots'])

                            robot_id = info["robots"][0]["id"]

                            action["content"] = f"<tool_call>/api/robots/dispatch?robot_id={robot_id}</tool_call>"
                            # # 格式化返回数据
                            # new_action = {
                            #     "role": "bot.call",
                            #     "call": f"<tool_call>/api/robots/dispatch?robot_id={robot_id}</tool_call>",
                            # }
                            # # print(new_action)

                            # # 替换原有 action
                            # action.update(new_action)
                            # print("action",action)
                            break      
                else:
                    print(f"Error: Missing 'data' key in scene_data for scene {data['scene']}")

        # print("action_list",action_list)
        # 保存数据
        all_data.append({
            "bot": bot,
            "data": action_list
        })

        # except Exception as e:
        #     print(f"Error processing data for bot_id {data['bot_id']}: {e}")
        #     continue  # 跳过当前数据，继续下一个数据

    # 随机打乱所有数据
    random.shuffle(all_data)
    print(f"Total processed data entries: {len(all_data)}")

    # 将处理后的数据保存到文件
    with open(save_path, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, ensure_ascii=False, indent=4)


def process_all_scene_DL(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        all_data = json.load(f)
    category_prefixes = ["cat_", "scene_", "area_", "zone_"]


    new_data = {}
    cat_id = 0
    for item in all_data:
        for name, info in item.items():
            if name not in new_data:
                new_data[name] = {}
                
            new_data[name]["scene_cat_id"] = f"scene_cat_{cat_id}"

            all_area = [area for area in info]
            new_data[name]["areas"] = all_area
            cat_id += 1

    for scene,data  in new_data.items(): 
        for i,area in enumerate(data["areas"]):
            prefix = random.choice(category_prefixes)
            area["category_id"] = f"{prefix}{i}"


    # 将处理后的数据写入到输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=4)
