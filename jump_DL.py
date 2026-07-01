import random
import json
import copy

# 载入原子集（假设原子集数据已经存储为JSON文件）
with open("dao_lan/input/yuanzi.json", "r", encoding="utf-8") as f:
    yuanzi = json.load(f)

# 加载场景信息
with open("dao_lan/input/scene_input.json", 'r', encoding='utf-8') as f:
    scene_data = json.load(f)

# print(len(scene_data))
# 节点结构和节点动作
node_structure = {
    #开始不询问，直接走
    "KS":[("DHCJ",500)],  


    ##询问要不要去下一个展区（从第二个展区开始的节点设计：因为第一个展区不需要询问）
    "YNDH":[("YDH",100),("NDH",5)],    
    "YNDH_new":[("YDH",100),("NDH",1)],    
    #去的话创建导航
    "YDH":[("DHCJ",500)],
    "DHCJ":[("DHFK",500)],
    "DHFK":[("DHJS",500)],
    #不去就继续闲聊，加重新询问的节点：YNDH_new，这个节点前的delay更大（bot等x秒，如果没有对话，就重新询问去不去写一个展区）
    "NDH":[("YNDH_new",10),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],
    "BOT":[("YNDH_new",50),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],
    "XL":[("YNDH_new",50),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],
    "MXL":[("YNDH_new",50),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],
    "SPLM":[("YNDH_new",50),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],
    "NDD":[("YNDH_new",50),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],
    "YNYH":[("YNDH_new",50),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],
    "DZH":[("YNDH_new",50),("BOT",10),("XL",10),("MXL",10),("SPLM",10),("NDD",10),("YNYH",10),("DZH",10)],

    #到达展区
    "DHJS":[("JS",500)],
    #开始介绍
    "JS":[("JSEND",500)],
    #介绍完调有没有机器人，一半概率有，一半概率没有
    "JSEND":[("YJQR",500),("NJQR",500)],
    #有机器人就调用
    "YJQR":[("YJQREND",500)],
    "YJQREND":[("KONG",500)],
    #没机器人就结束
    "NJQR":[("KONG",500)],

    "KONG":[],


    #展区介绍完了，询问要不要去起始点
    "YNEND":[("END",100),("NEND",5)],

    #不去起始点，继续闲聊，加重新询问的节点：YNEND_new，这个节点前的delay更大（bot等x秒，如果没有对话，就询问去不去起始点）
    "YNEND_new":[("END",500),("NEND",10),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],

    "NEND":[("YNEND_new",10),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],
    "ENDBOT":[("YNEND_new",50),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],
    "ENDXL":[("YNEND_new",50),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],
    "ENDMXL":[("YNEND_new",50),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],
    "ENDSPLM":[("YNEND_new",50),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],
    "ENDNDD":[("YNEND_new",50),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],
    "ENDYNYH":[("YNEND_new",50),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],
    "ENDDZH":[("YNEND_new",50),("ENDBOT",10),("ENDXL",10),("ENDMXL",10),("ENDSPLM",10),("ENDNDD",10),("ENDYNYH",10),("ENDDZH",10)],

    #去的话创建导航
    "END":[("ENDCJ",500)],
    "ENDCJ":[("ENDFK",500)],
    "ENDFK":[("ENDJS",500)],
    "ENDJS":[("KONG",500)]

}

node_action = {
    "START": [
        "bot.speak.START",
        "bot.call.LM"
    ],
    "S": [
        "system.call_response.LM",
        "bot.call.DH" 
    ],
    "KS": [
    ],

    "YNDH": [
        "bot.speak.YNDH" 
    ],
    "YNDH_new": [
        "bot.speak.YNDH_new" 
    ],
    "NDH": [
        "user.speak.NDH",
        "bot.speak.NDH" 
    ],
    "YDH": [
        "user.speak.YDH", 
        "bot.call.DH" 
    ],
    "DHCJ": [
        "system.call_response.DHCJ",  
        "bot.speak.DHCJ" 
    ],
    "DHFK": [
        "system.call_response.DHFK"  
    ],
    "DHJS": [
        "system.call_response.DHJS",  
        "bot.call.SP",
        "system.call_response.SP",
        "bot.speak.DHJS"
    ],
    "JS": [],
    "JSEND": [
        "bot.speak.JSEND",
        "bot.call.JQR"
    ],

    "YJQR":[
        "system.call_response.YJQR",
        "bot.call.YJQRS",
        "system.call_response.YJQRS",
        "bot.speak.YJQRS"
    ],
    "NJQR":[
        "system.call_response.NJQR"
    ],

    "YJQREND":[
        "system.call_response.YJQREND"
    ],


    "YNEND":[
        "bot.speak.YNEND"
    ],

    "YNEND_new":[
        "bot.speak.YNEND_new"
    ],
    "END": [
        "user.speak.END", 
        "bot.call.END"
    ],
    "NEND": [
        "user.speak.NEND", 
        "bot.speak.NEND",   
    ],
    "ENDCJ": [
        "system.call_response.ENDCJ",  
        "bot.speak.END" 
    ],
    "ENDFK": [
        "system.call_response.ENDFK" 
    ],
    "ENDJS": [
        "system.call_response.ENDJS",
        "bot.speak.HOME"
    ],
    


    "XL": [
        "user.speak.XL",  
        "bot.speak.XL"  
    ],
    "MXL": [
        "user.speak.MXL1",  
        "bot.speak.MXL1",
        "user.speak.MXL2",  
        "bot.speak.MXL2",
        "user.speak.MXL3",  
        "bot.speak.MXL3"  
    ],
    "BOT": [
        "user.speak.BOT",  
        "bot.speak.BOT" 
    ],
    "SPLM": [
        "user.speak.SPLM", 
        "bot.speak.SPLM"  
    ],
    "JSSP": [
        "user.speak.JSSP", 
        "bot.speak.JSSP"  
    ],
    "NDD": [
        "user.speak.NDD", 
        "bot.speak.NDD"  
    ],
    "YNYH": [
        "user.speak.YNYH",  
        "bot.speak.YNYH" 
    ],
    "DZH": [
        "user.speak.DZH",  
        "bot.speak.DZH"  
    ],
    "NSPGN": [
        "user.speak.NSPGN",  
        "bot.speak.NSPGN" 
    ],
    "DB": [
        "user.speak.DB",  
        "bot.speak.DB" 
    ],


    "ENDXL": [
        "user.speak.XL",  
        "bot.speak.XL"  
    ],
    "ENDMXL": [
        "user.speak.MXL1",  
        "bot.speak.MXL1",
        "user.speak.MXL2",  
        "bot.speak.MXL2",
        "user.speak.MXL3",  
        "bot.speak.MXL3"  
    ],
    "ENDBOT": [
        "user.speak.BOT",  
        "bot.speak.BOT" 
    ],
    "ENDSPLM": [
        "user.speak.SPLM", 
        "bot.speak.SPLM"  
    ],
    "ENDNDD": [
        "user.speak.NDD", 
        "bot.speak.NDD"  
    ],
    "ENDYNYH": [
        "user.speak.YNYH",  
        "bot.speak.YNYH" 
    ],
    "ENDDZH": [
        "user.speak.DZH",  
        "bot.speak.DZH"  
    ],



    "ENDXL": [
        "user.speak.XL",  
        "bot.speak.XL"  
    ],
    "ENDMXL": [
        "user.speak.MXL1",  
        "bot.speak.MXL1",
        "user.speak.MXL2",  
        "bot.speak.MXL2",
        "user.speak.MXL3",  
        "bot.speak.MXL3"  
    ],
    "ENDBOT": [
        "user.speak.BOT",  
        "bot.speak.BOT" 
    ],
    "ENDSPLM": [
        "user.speak.SPLM", 
        "bot.speak.SPLM"  
    ],

    "ENDNDD": [
        "user.speak.NDD", 
        "bot.speak.NDD"  
    ]
}


def build_action_sequence(zhanqu_index,node_name, Now_cat_id, Want_cat_id,current_description=""):
    action_sequence = []
    # print("build_node_name",node_name)
    # 根据节点类型，处理动作（包含导航和其他类型）
    if node_name == "DHFK":
        # print(len(action_sequence))
        for i in range(random.randint(4, 7)):
            action_sequence.append(yuanzi["system.call_response"]["DHFK"]["action"])


        num_of_qa = random.randint(0, 2)  # 控制插入 0 到 2 个问答
        if zhanqu_index == 1:
           can_yuanzi = ["XL","BOT","SPLM","NDD","YNYH","DZH","DB","JSSP"]
           p = [300,50,100,50,50,50,50,300]
        if zhanqu_index == 0:
           can_yuanzi = ["XL","BOT","SPLM","NDD","YNYH","DZH","DB"]
           p = [300,100,100,100,100,100,100]
        insert_index = 0
        for _ in range(num_of_qa):  # 循环插入问答
            # print("insert_index",insert_index)

            random_index_Q = random.randint(insert_index, len(action_sequence) - 1)
            random_index_A = random_index_Q + 1
            # print("random_index_Q",random_index_Q)
            # print("random_index_A",random_index_A)

            insert_index = random_index_A +1

            yuanzi_insert = random.choices(can_yuanzi, weights=p, k=1)[0]
            # print("yuanzi_insert",yuanzi_insert)
            # 插入问答：用户说和机器人说
            action_sequence.insert(random_index_Q, yuanzi["user.speak"][yuanzi_insert]["action"])
            action_sequence.insert(random_index_A, yuanzi["bot.speak"][yuanzi_insert]["action"])


    elif node_name == "JS":
        # print(len(action_sequence))
        # for i in range(random.randint(4, 7)):
        #     action_sequence.append(yuanzi["bot.speak"]["JS"]["action"])

        # 统计当前展区description中的句号数量
        if current_description:
            period_count = current_description.count("。")
            # 确保至少插入1个（防止description没有句号的情况）
            insert_count = max(1, period_count)
        else:
            # 如果没有description，使用默认值4
            insert_count = 4
        
        # 生成JS动作 + 延迟（除最后一个JS外）
        for i in range(insert_count):
            # 1. 添加JS动作（bot.speak.JS）
            action_sequence.append(yuanzi["bot.speak"]["JS"]["action"])
            
            # 2. 除最后一个JS动作外，添加1-2秒随机延迟（匹配指定格式）
            if i != insert_count - 1:
                # 生成1-2秒的随机延迟（保留多位小数，和示例格式一致）
                random_delay = random.uniform(0, 1)
                # 构造指定格式的延迟动作
                delay_action = {
                    "role": "delay",
                    "content": random_delay
                }
                action_sequence.append(delay_action)

        num_of_qa = random.randint(0, 2)  # 控制插入 0 到 2 个问答
        can_yuanzi = ["XL","BOT","SPLM","NDD","YNYH","DZH","NSPGN"]
        p = [300,80,100,50,50,50,500]

        insert_index = 1
        for _ in range(num_of_qa):  # 循环插入问答
            # print("insert_index",insert_index)

            random_index_Q = random.randint(insert_index, len(action_sequence) - 1)
            random_index_A = random_index_Q + 1
            # print("random_index_Q",random_index_Q)
            # print("random_index_A",random_index_A)

            insert_index = random_index_A +1

            yuanzi_insert = random.choices(can_yuanzi, weights=p, k=1)[0]
            # print("yuanzi_insert",yuanzi_insert)
            # 插入问答：用户说和机器人说
            action_sequence.insert(random_index_Q, yuanzi["user.speak"][yuanzi_insert]["action"])
            action_sequence.insert(random_index_A, yuanzi["bot.speak"][yuanzi_insert]["action"])


    # if node_name == "YNEND":
    #     # print(len(action_sequence))
    #     action_sequence.append(yuanzi["bot.speak"]["DLJS"]["action"])

    #     # 插入 0 到 2 个问答
    #     num_of_qa = random.randint(0, 1)  # 控制插入 0 到 1 个问答
    #     can_yuanzi = ["XL","BOT","SPLM","NDD"]

    #     for _ in range(num_of_qa):  # 循环插入问答
    #         yuanzi_insert = random.choice(can_yuanzi)

    #         # 插入问答：用户说和机器人说
    #         action_sequence.append(yuanzi["user.speak"][yuanzi_insert]["action"])
    #         action_sequence.append(yuanzi["bot.speak"][yuanzi_insert]["action"])


    elif node_name == "ENDFK":
        for i in range(random.randint(6, 10)):
            action_sequence.append(yuanzi["system.call_response"]["ENDFK"]["action"])
    
    
        num_of_qa = random.randint(0, 2)  # 控制插入 0 到 2 个问答
        can_yuanzi = ["XL","BOT","SPLM","NDD","YNYH","DZH","DB"]
        p = [500,100,100,100,100,100,100]

        insert_index = 0
        for _ in range(num_of_qa):  # 循环插入问答
            # print("insert_index",insert_index)

            random_index_Q = random.randint(insert_index, len(action_sequence) - 1)
            random_index_A = random_index_Q + 1
            # print("random_index_Q",random_index_Q)
            # print("random_index_A",random_index_A)

            insert_index = random_index_A +1

            yuanzi_insert = random.choices(can_yuanzi, weights=p, k=1)[0]
            # print("yuanzi_insert",yuanzi_insert)
            # 插入问答：用户说和机器人说
            action_sequence.insert(random_index_Q, yuanzi["user.speak"][yuanzi_insert]["action"])
            action_sequence.insert(random_index_A, yuanzi["bot.speak"][yuanzi_insert]["action"])

    else:
        for action_key in node_action[node_name]:
            if action_key.startswith("user.speak"):
                action_type = action_key.split("user.speak.")[1]
                action = yuanzi["user.speak"][action_type]
                temple = copy.deepcopy(action)
                # action["action"]["node"] = node_name

                # if "cat的id" in action["action"]["content"]:

                #     category_id =category_ids[Now_cat_id]
                #     print(Want_cat_id)
                #     print(temple["action"]["content"])

                #     temple["action"]["content"] = temple["action"]["content"].replace("cat的id", category_id)
                #     # print(temple["action"]["content"])
                #     Want_cat_id = category_id + 1



                action_sequence.append(temple["action"])

            elif action_key.startswith("bot.speak"):
                action_type = action_key.split("bot.speak.")[1]
                action = yuanzi["bot.speak"][action_type]
                # action["action"]["node"] = node_name
                temple = copy.deepcopy(action)
                # print("temple",temple)

                if "cat的ID" in action["action"]["content"]:

                    category_id =category_ids[Now_cat_id+1]

                    temple = copy.deepcopy(action)

                    temple["action"]["content"] = temple["action"]["content"].replace("cat的ID", category_id)
                    # print(temple["action"]["content"])
                    # print("Want_cat_id",Want_cat_id)
                    Want_cat_id = Now_cat_id+1

                action_sequence.append(temple["action"])


            elif action_key.startswith("system.call_response"):
                action_type = action_key.split("system.call_response.")[1]
                action = yuanzi["system.call_response"][action_type]
                temple = copy.deepcopy(action)
                # action["action"]["node"] = node_name

                if "status=arrived," in action["action"]["content"]:
                    # temple["action"]["content"] = temple["action"]["content"].replace("status=arrived,", f"status=arrived_{Want_cat_id},")
                    Now_cat_id = Want_cat_id


                if "categories | is_complete=yes" in action["action"]["content"]:
                    temple["action"]["return"] = all_cat_data

                if "category_id=%%商品的类目编号%%" in action["action"]["content"]:
                    temple["action"]["content"] = temple["action"]["content"].replace("category_id=%%商品的类目编号%%", f"category_id={category_ids[Now_cat_id]}")
                
                if "cid=%%商品的类目编号%%" in action["action"]["content"]:
                    if Want_cat_id == "kong":
                        temple["action"]["content"] = temple["action"]["content"].replace("cid=%%商品的类目编号%%", f"cid={category_ids[0]}")
                        print(temple["action"]["content"])
                    else :
                        temple["action"]["content"] = temple["action"]["content"].replace("cid=%%商品的类目编号%%", f"cid={category_ids[Want_cat_id]}")
                
                if "%%可用机器人robot_id%%" in action["action"]["content"]:
                    temple["action"]["content"] = temple["action"]["content"].replace("%%可用机器人robot_id%%", f"{category_ids[Now_cat_id]}")
                


                action_sequence.append(temple["action"])

            elif action_key.startswith("bot.call"):
                action_type = action_key.split("bot.call.")[1]
                # print(action_type)
                action = yuanzi["bot.call"][action_type]
                # action["action"]["node"] = node_name
                temple = copy.deepcopy(action)

                if "cid" in action["action"]["content"]:
                    if Want_cat_id == "kong":
                        temple["action"]["content"] = temple["action"]["content"].replace("%%商品的类目编号%%", category_ids[0])
                    else :
                        temple["action"]["content"] = temple["action"]["content"].replace("%%商品的类目编号%%", category_ids[Want_cat_id])

                if "category_id" in action["action"]["content"]:
                    # category_id = Now_cat_id
                    # print(Now_cat_id)
                    temple["action"]["content"] = temple["action"]["content"].replace("%%商品的类目编号%%", category_ids[Now_cat_id])
                    # Want_cat_id = category_id

                if "%%可用机器人robot_id%%" in action["action"]["content"]:
                    temple["action"]["content"] = temple["action"]["content"].replace("%%可用机器人robot_id%%", category_ids[Now_cat_id])
                  
                action_sequence.append(temple["action"])
    #print(action_sequence)

    return action_sequence, Now_cat_id, Want_cat_id



# 修改 traverse_tree_randomly 只返回节点路径（不生成action_list）
def traverse_tree_a_cat(node_name):
    next_nodes = node_structure.get(node_name, [])
    if not next_nodes:
        return []
    
    next_node = random.choices([node[0] for node in next_nodes], [node[1] for node in next_nodes])[0]
    
    return [node_name] + traverse_tree_a_cat(next_node)



# 遍历节点路径并构建最终的动作序列
def process_nodes(zhanqu_index,node_list, Now_cat_id, Want_cat_id, area_description):
    final_action_sequence = []
    # 节点记录列表
    for node in node_list:
        # print("node",node)
        # 传递当前展区的description到build_action_sequence
        action_sequence, Now_cat_id, Want_cat_id = build_action_sequence(zhanqu_index,node, Now_cat_id, Want_cat_id, area_description)
        # print("action_list",action_sequence)

        final_action_sequence.extend(action_sequence)
    return final_action_sequence, Now_cat_id, Want_cat_id


# 遍历所有场景数据并构建最终的动作序列
end_json_data = []
for scene in scene_data:
    Now_cat_id = 0
    Want_cat_id = 0

    scene_info = scene["scene_info"]  # 商品类目ID
    category_ids = [area_info["category_id"] for area_info in scene_info.values()]

    # all_cat_data = [{"id": scene_info[area]["category_id"], "name": area ,"description": scene_info[area]["description"]} for area in scene_info.keys()]
    all_cat_data = [{"id": scene_info[area]["category_id"], "name": area } for area in scene_info.keys()]

    area_num = len([i for i in scene_info.keys()])

    # 先获取节点路径列表
    node_list = ["START","S"]
    node_list += traverse_tree_a_cat("KS")

    # 存储所有展区的动作序列
    scene_action_sequence = []
    
    # 遍历每个展区，传递对应的description
    area_descriptions = [scene_info[area]["description"] for area in scene_info.keys()]
    
    # 处理第一个展区
    first_area_nodes = node_list
    zhanqu_index = 0
    first_area_actions, Now_cat_id, Want_cat_id = process_nodes(zhanqu_index,
        first_area_nodes, Now_cat_id, Want_cat_id, area_descriptions[0]
    )
    scene_action_sequence.extend(first_area_actions)
    zhanqu_index = 1
    # 处理剩余展区
    for i in range(1, area_num):
        area_nodes = traverse_tree_a_cat("YNDH")
        area_actions, Now_cat_id, Want_cat_id = process_nodes(zhanqu_index,
            area_nodes, Now_cat_id, Want_cat_id, area_descriptions[i]
        )
        scene_action_sequence.extend(area_actions)

    # 处理最后询问是否去起始点的节点
    end_nodes = traverse_tree_a_cat("YNEND")
    end_actions, _, _ = process_nodes(zhanqu_index,
        end_nodes, Now_cat_id, Want_cat_id, ""  # 最后阶段无特定description
    )
    scene_action_sequence.extend(end_actions)

    # print("scene_action", scene_action_sequence)

    a_scene = {
        "scene": scene["scene_id"],
        "scene_name": scene["scene_name"],
        "data": scene_info,
        "action": scene_action_sequence
    }
    end_json_data.append(a_scene)

# 将所有场景的动作序列保存到文件
output_file_path = "dao_lan/input/action_list.json"

with open(output_file_path, 'w', encoding='utf-8') as f:
    json.dump(end_json_data, f, ensure_ascii=False, indent=4)

print(f"动作序列已成功写入 {output_file_path}")