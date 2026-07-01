# 导览机器人数据生成流程

## 项目概述及流程介绍

### 1. 项目概述

本项目是一套用于导览机器人对话数据集自动化生成的完整解决方案，基于火山引擎API大模型开发，核心用途是批量生成符合真实展馆导览场景的多轮对话数据，为导览机器人的模型微调提供高质量、高真实性的训练样本。项目覆盖从场景数据构造、动作序列编排，到对话内容生成、数据后处理及合法性校验的全流程，无需人工大量标注，可高效生成符合实际应用需求的导览对话数据，助力提升导览机器人的交互自然度与场景适配能力。

项目核心适配展馆导览场景，依托100个基础场景（每个场景包含20个展区），可灵活配置单次导览的展区数量（6-8个/场景），完整模拟导览过程中的机器人开场、导航、展区讲解、机器人调度、用户交互等全环节，同时支持延迟配置、格式标准化等功能，确保生成的数据贴合真实导览场景的交互逻辑。

### 2. 数据构造流程介绍

本项目数据生成流程严格遵循"场景构造→微调数据生成→后处理校验"的逻辑，分为六大核心部分，各部分独立运行、衔接紧密，确保数据生成的规范性、可追溯性，具体流程如下：

首先通过大模型构造标准化场景数据，生成包含100个场景、每个场景20个展区的基础数据集（目前该部分已完成，无需重复运行）；其次进入核心的微调数据构造环节，从场景筛选、动作序列构造，到模型输入预处理、大模型填充对话内容，再到结果信息补全，逐步生成基础微调数据；随后对基础数据进行后处理，包括去除冗余ID字段、添加符合真实交互节奏的延迟、补充必要的call信息；最后通过合法性检查，输出格式规范、内容完整的最终数据集，用于导览机器人模型微调。

整个流程需严格按步骤分步执行，各环节输出结果作为下一环节的输入，确保数据生成的连贯性与准确性，同时通过针对性的格式检查与异常处理，降低报错概率，提升数据生成效率。

## 项目结构

```
robo-guide-data/
├── daolan.py              # 主入口文件
├── jump_DL.py             # 动作序列构造脚本
├── config.py              # 配置文件
├── README.md              # 说明文档
├── prompt/
│   └── prompt.py          # Prompt 定义
├── utils/
│   └── cov_generator.py   # 工具函数
├── model/
│   └── roles.py           # 模型调用
├── dao_lan/
│   ├── input/             # 输入目录
│   │   └── yuanzi.json    # 原子动作库
│   └── output/            # 输出目录
└── machine_data/
    ├── scene_data/        # 场景数据
    │   ├── scene_ori.json     # 原始场景数据
    │   ├── scene_a_exp_prepare.json
    │   ├── all_scene.json
    │   └── all_scene_id.json
    └── bot_data/          # 机器人数据
        ├── bot_meta.json
        └── chat_eg.json
```

## 注意事项

1. 模型配置config.py(此处为调用的火山引擎API，需要填入自己的api_key以及选择的model，见配置说明)

2. 第一部分构造场景不需要运行，剩下二至六部分每一部分分开运行，不要一起运行，除了2.2其余均在daolan.py里面

3. 2.5 如果报错了，可能是输出的数据有格式不符合要求，打开输出文件，把其中的null删掉重新运行

4. 已构造完成的部分保持注释即可，除非后面还想添加每个展区的机器人，再修改对应配置

5. 示例最终微调数据：dao_lan/output/daolan_data.jsonl

## 数据生成流程(对应daolan.py)

### 一：调用大模型构造场景数据（注意：目前场景信息已构造完成，若场景不变此部分可跳过）

#### 1. 场景和区域数据生成：100个scene，20个area

- 函数: `data_prepare_scene_exa(scene_path, save_path)`

- 输入: `machine_data/scene_data/scene_ori.json`

- 输出: `machine_data/scene_data/scene_a_exp_prepare.json`

#### 2. 调用大模型生成场景内容

- 函数: 使用 `gen_cov` 并发调用大模型

- 输入: `scene_a_exp_prepare.json`

- 输出: 大模型生成结果

#### 3. 整理类目并设置对应id

- 函数: `process_all_scene_DL(pro_input_file, all_area_id)`

- 输入: `machine_data/scene_data/all_scene.json`

- 输出: `machine_data/scene_data/all_scene_id.json`

---

### 二：微调数据构造（核心步骤）

运行说明：2.1 -> 2.2(转到jump_DL.py运行) -> 2.3 -> 2.4 -> 检查是否有null字段 -> 2.5

#### 1. 构造每次导览的场景信息

- 函数: `n_scene_prepare(all_area_id, scene_save_path, n)`

- 输入: `machine_data/scene_data/all_scene_id.json`

- 输出: `dao_lan/input/scene_input.json`

- 说明: 有100个场景，每个场景20个区域，每次随机取6-8个区域作为导览场景，遍历n次，共100n条数据

#### 2. 在jump_DL.py构造action序列

- 运行: `python jump_DL.py`

- 输入: `dao_lan/input/scene_input.json` + `dao_lan/input/yuanzi.json`

- 输出: `dao_lan/input/action_list.json`

- 说明: 为每个导览场景构造对应的action序列

#### 3. 构造模型输入数据

- 函数: `data_prepare_daolan_cov_action(scene_save_path, bot_meta, bot_chat, save_path, m)`

- 输入: `dao_lan/input/action_list.json` + `machine_data/bot_data/bot_meta.json` + `machine_data/bot_data/chat_eg.json`

- 输出: `dao_lan/input/prepare_data.json`

#### 4. 调用大模型填充action_list

- 说明: 使用前缀缓存加速，并发调用大模型

- 输入: `dao_lan/input/prepare_data.json`

- 输出: `dao_lan/output/data_output_original.json`

注意: 首先检查上一步生成的data_output_original.json是否有null字段，若有需删除后再执行下一步

#### 5. 完善输出数据

- 函数: `out_action_process_daolan(action_out_path, scene_save_path, bot_meta, save_path)`

- 输入: `dao_lan/output/data_output_original.json` + `dao_lan/input/action_list.json` + `machine_data/bot_data/bot_meta.json`

- 输出: `dao_lan/output/data_output.json`

- 说明: 填充展区、机器人相关信息，完善action内容

---

### 三：去除id字段

- 说明: 去掉person中的person_id和bot中的bot_id，重新命名字段

- 输入: `dao_lan/output/data_output.json`

- 输出: `dao_lan/output/cov_action_end_merge.json`

---

### 四：后处理加delay

- 说明: 为各个action添加合适的delay时间，贴合真实交互节奏

- 输入: `dao_lan/output/cov_action_end_merge.json`

- 输出: 添加delay后的文件

---

### 五：检查并补充call信息

- 说明: 检查delay处理后的文件，补充必要的call信息，确保格式规范

- 输入: 加delay后的文件

- 输出: 补充call后的完整文件

---

### 六：合法性检查

运行说明: 6.1 -> 6.2

- 说明: 对最终文件进行格式和内容合法性校验，确保符合大模型调用及导览场景需求

- 输入: 补充call后的文件

- 输出: 最终可用于模型微调的导览对话数据

---

## 配置说明

配置文件 `config.py` 包含以下主要路径及模型配置，可根据实际需求修改：

```python
# 场景数据路径
scene_data_dir = "machine_data/scene_data"
scene_ori_path = f"{scene_data_dir}/scene_ori.json"
scene_output_path = f"{scene_data_dir}/all_scene.json"
scene_id_output_path = f"{scene_data_dir}/all_scene_id.json"

# 导览输入输出路径
dao_lan_input_dir = "dao_lan/input"
dao_lan_output_dir = "dao_lan/output"

# 机器人数据路径
bot_data_dir = "machine_data/bot_data"
bot_meta_path = f"{bot_data_dir}/bot_meta.json"
bot_chat_path = f"{bot_data_dir}/chat_eg.json"

# 模型配置(火山引擎API)
api_key = '你的api_key'
model = "你的model"
```


## 导览流程说明

### 整个流程中导航反馈的数量：4-7条（jump_DL.py）

```python
if node_name == "DHFK":
    # print(len(action_sequence))
    for i in range(random.randint(4, 7)):
        action_sequence.append(yuanzi["system.call_response"]["DHFK"]["action"])
```

### 核心流程

#### 1、机器人打招呼、自我介绍、告知用户我来带您参观各个展区

#### 2、创建第一个展区的导航，告知用户我将带您参观...（jump_DL.py）
- 导航过程插入0-2条：闲聊、打招呼、询问机器人、询问展区类目、三类拒答（你认识我吗、不存在的地点、对比展区）
- 若为第一个展区不加入用户对上一个展区的提问，非第一个展区加入用户对上一个展区相关知识的提问

```python
num_of_qa = random.randint(0, 2)  # 控制插入 0 到 2 个问答
if zhanqu_index == 1:
    can_yuanzi = ["XL","BOT","SPLM","NDD","YNYH","DZH","DB","JSSP"]
    p = [300,50,100,50,50,50,50,300]
if zhanqu_index == 0:
    can_yuanzi = ["XL","BOT","SPLM","NDD","YNYH","DZH","DB"]
    p = [300,100,100,100,100,100,100]
```

#### 3、到达展区后告知用户已经到达

#### 4、开始介绍展区（jump_DL.py）
- 根据description中句子的数量规定插入bot.speak的数量
- 除导航过程中有的闲聊种类外，还添加了：
  - ①拒答基于展区描述无法回答的，或者过于专业很深奥的问题
  - ②请机器人重新介绍一下刚才介绍过的某个内容

```python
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
```

#### 5、介绍结束，告知用户以上就是该展区的所有介绍

#### 6、call当前展区的可用robot
- Ⅰ、如果**有**可用机器人：当前最多可用的机器人数量都是一个
  - ①就call机器人
  - ②告知用户让（机器人名字）给大家展示一下（机器人功能）
  - ③等机器人展示结束询问用户可以带您去下一个展区吗（sys.response返回completed）
- Ⅱ、如果**没有**可用机器人，直接询问用户可以带您去下一个展区吗

#### 7、用户告知是否要去下一个展区
- Ⅰ、用户说**好的**，机器人就创建下一个展区的导航，告知用户请跟我来
- Ⅱ、用户说**不去**，机器人回复：好的，询问用户还想了解哪些信息，我来为您介绍
  - ①、之后，会有闲聊
  - ②、如果10s没有用户再说话，机器人询问：现在需要我带您去下一个展区吗
  - ③、用户可能说好的，就开始导航
- 后续接着上述展区导览的流程遍历所有（6-8）个展区...

#### 8、最后一个展区的机器人展示结束后（如果有的话），告知"我已带您参观完所有展区，需要我带您返回起始点吗？"
- Ⅰ、用户说好的，创建home的导航，插入闲聊
- Ⅱ、用户说不用
  - ①插入闲聊
  - ②如果10s没有用户再说话，机器人询问：现在需要我带返回起始点吗...

### 补充说明：delay时间的设置

#### 介绍展区时bot.speak后面加入1~2s延迟（jump_DL.py）
```python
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
```

#### 其他delay设置（daolan.py）
- 导航反馈：2.5-7.5s
- 获得展区信息：1-3s
- 调用机器人后，机器人展示时间：3-9s
- 用户未说话，机器人重新询问导航时间：10s
- 其他系统反馈：0-3s

```python
def pre_random_delay(role, content):
    delay = None
    if role == 'system.call_response' and '/api/navigation/state?task=' in content:
        delay = _random_delay(5, 0.5) 
    elif role == 'system.call_response' and 'api/products/products?category_id=' in content:
        delay = _random_delay(2.0, 0.5)  
    elif role == 'system.call_response' and '/api/robots/dispatch?task=' in content:
        delay = _random_delay(6.0, 0.5)  
    elif role == 'system.call_response':
        delay = _random_delay(1.5, 1.0)
    elif role == 'bot.speak' and "现在，我可以带您" in content:
        delay = _random_delay(10.0, 0) 
    elif role == 'user.speak' :
        delay = _random_delay(3.0, 1) 
```