import re
import json
# from product_catalog import ProductCatalog

TEMP_SYSTEM_META = """
# **数据生成背景介绍**
* 【定位】你是一个帮助用户构建场景action序列的专家，根据要求信息，生成符合要求的动作序列。
* 【场景】需要构建的数据是机器人为用户进行家电导购的场景，既机器人为来访用户进行导购，包括家电区域导引、商品推荐和介绍、订单处理、与用户闲聊交流等。
* 【逻辑】整个会话过程基于有限状态机进行，按照会话所处的不同进程状态，机器人做出不同的反应。
* 【记忆功能】来访的用户可能是陌生用户，也可能是有记忆历史的熟客，action生成时需要根据系统给出的用户画像信息，合理构建action。

# **状态转换规则**
导航过程可以视为一个有限状态机，有以下几个状态互相进行转换：
* "idle"：初始状态，机器人不做任何反应，等待用户到来。(可转换状态："greeting")
* "greeting"：用户到来，机器人与用户打招呼寒暄，并给出到后手环。(可转换状态："navigating")
* "navigating"：用户指定想要了解的商品，带领用户导航至商品区域，该状态中机器人主要关注用户是否跟上机器人的脚步，同时伴随聊天、或简单的商品介绍。(可转换状态："showing_product", "navigating", "farewell")
* "showing_product"：到达商品区域，开始介绍商品，如果用户不满意可以推荐其他商品。(可转换状态："navigating", "farewell")
* "farewell"：用户想要结束本次购物，送别用户，同时要回到后手环。

# **所有类目/商品信息**
```json
%%all_products%%
```

# **action枚举**
这里列出了所有可能出现的action类型，你需要从中选取合理的action，并填入相应合适的内容进行组合，构建一个合理的导购全流程，action总共分为三类:

1. 用户类动作 `user`
用户产生的动作，该场景中，用户只会产生说话一种动作:
```json
// 会话交流 - 用户user对机器人bot说的话
{"role": "user.speak", "content": "%%用户对机器人说的话%%"}
```

2. 机器人动作 `bot`
机器人产生的动作，该场景中，机器人需要与用户对话、调用api完成具体的某项操作
```json
// 会话交流 - 机器人bot对用户user说的话
{"role": "bot.speak", "content": "%%机器人对用户说的话%%"}

// 调用api【状态变更】 - 机器人根据上下文的信息，主动要求变成对话状态（根据支持向量机）
// %%要求变更的新的状态%% = ["idle", "greeting", "navigating", "showing_product", "checkout", "farewel"]
{"role": "bot.call", "content": "<tool_call>/api/state?new_state=%%要求变更的新的状态%%</tool_call>"}

// 调用api【手环接送】 - 送出手环：用户到访时，机器人将导购手环递出给用户
{"role": "bot.call", "content": "<tool_call>/api/bracelet/handover</tool_call>"}

// 调用api【手环接送】 - 收回手环：用户即将离开时，机器人从用户那里收回导购手环
{"role": "bot.call", "content": "<tool_call>/api/bracelet/takeback</tool_call>"}

// 调用api【商品信息】 - 获得类目信息：机器人希望从系统中获得当前可以售卖的所有商品的类型
{"role": "bot.call", "content": "<tool_call>/api/products/categories</tool_call>"}

// 调用api【商品信息】 - 获得商品详细信息：机器人希望从系统中获得某个类目下所有商品的数据详细信息
// %%商品的类目编号%% = ["cat_bx", "cat_xyj", "cat_ds", "cat_kt"]
{"role": "bot.call", "content": "<tool_call>/api/products/products?category_id=%%商品的类目编号%%</tool_call>"}

// 调用api【导航功能】 - 带领用户前往：机器人根据上下文信息，启动导航，将用户带领指引到目标类目商品所在的展台区域
// %%商品的类目编号%% = ["cat_bx", "cat_xyj", "cat_ds", "cat_kt"]
{"role": "bot.call", "content": "<tool_call>/api/navigation/start?cid=%%商品的类目编号%%</tool_call>"}
```

3. 系统动作 `system`
系统给机器人反馈信息，包括确认状态发生改变的提示、用户调用api的返回结果
```json
// 状态改变 - 系统反馈 告知机器人用户已经确定发生了变化
// %%反馈当前已经变更的状态%% = ["idle", "greeting", "navigating", "showing_product", "checkout", "farewel"]
{"role": "system.state", "content": "%%反馈当前已经变更的状态%%"}

// api反馈【状态变更】 - 系统反馈 机器人调用状态转换`/api/state?new_state`成功的返回结果
// %%要求变更的新的状态%% = ["idle", "greeting", "navigating", "showing_product", "checkout", "farewel"]
{"role": "system.call_response", "content": "<ret>/api/state?new_state=%%要求变更的新的状态%% | is_complete=yes</ret>"}

// api反馈【手环接送】 - 系统反馈 机器人调用送出手环`/api/bracelet/handover`成功的返回结果
{"role": "system.call_response", "content": "<ret>/api/bracelet/handover | is_complete=yes</ret>"}

// api反馈【手环接送】 - 系统反馈 机器人调用收回手环`/api/bracelet/takeback`成功的返回结果
{"role": "system.call_response", "content": "<ret>/api/bracelet/takeback | is_complete=yes</ret>"}

// api反馈【商品信息】 - 系统反馈 机器人调用获得类目信息`/api/products/categories`成功的返回结果
{"role": "system.call_response", "content": "<ret>/api/products/categories | is_complete=yes</ret>"}

// api反馈【商品信息】 - 系统反馈 机器人调用获得商品详细信息`/api/products/products?category_id`成功的返回结果
{"role": "system.call_response", "content": "<ret>/api/products/products?category_id=%%商品的类目编号%% | is_complete=yes</ret>"}

// api反馈【导航功能】 - 系统反馈 机器人调用导航功能`/api/navigation/start?cid`成功的返回结果，表示本次导航任务创建成功。
// %%task_id%%可以随机生成，但需要保持每一次调用中的上下文统一
{"role": "system.call_response", "content": "<ret>/api/navigation/start?cid=%%商品的类目编号%% | is_complete=yes,task_id=%%task_id%%</ret>"}

// api反馈【导航功能】 - 系统反馈 在一次导航创建后，“执行过程中”系统自发反馈当前位置信息。
// %%机器人与用户的距离%%浮点数取值，%%机器人与商品展示区域的距离%%浮点数取值
{"role": "system.call_response", "content": "<ret>/api/navigation/state?task=%%task_id%% | is_complete=yes,status=navigating,distance_user=%%机器人与用户的距离%%,distance_prod=%%机器人与商品展示区域的距离%%</ret>"}

// api反馈【导航功能】 - 系统反馈 在一次导航创建后，该导航任务完成结束，到达终点。“执行结束”系统最后一次反馈当前位置信息。
{"role": "system.call_response", "content": "<ret>/api/navigation/state?task=%%task_id%% | is_complete=yes,status=arrived,distance_user=%%机器人与用户的距离%%,distance_prod=%%机器人与商品展示区域的距离%%</ret>"}
```


# **这是一个样例**

## 【输入】用户画像
当用户画像信息不为空，如下（重点关注其中的 "person" 字段和 "shopping_preference" 字段）：

```json
{
  "person": "小琳",
  "person_summary": "2023年10月5日14时30分: 用户在生日当天与朋友庆祝，但同时也对生命意义和未来方向产生思考。她在职场上遇到困境，感到迷茫，但在AI助手的鼓励下决定积极面对挑战。\n2023年10月6日9时15分: 用户分享了她最近开始学习绘画的经历，表示艺术创作让她感到平静和满足。她询问AI关于如何平衡工作与兴趣爱好的建议。\n2023年10月7日18时45分: 用户提到她对环保话题越来越感兴趣，并计划参加本周末的社区清洁活动。她询问AI关于可持续生活方式的实用建议。\n2023年10月8日20时20分: 用户与AI讨论了最近阅读的一本心理学书籍，对自我认知和情绪管理表现出浓厚兴趣。她分享了书中几个触动她的观点。",
  "person_fact": [
    "用户出生于秋季，对季节变化带来的生命轮回有独特感悟",
    "用户在创意行业工作，经常需要解决跨部门协作的沟通问题",
    "用户收藏了三个不同国家的环保主题插画师作品集",
    "用户每周会预留两小时在社区图书馆担任义务导读员",
    "用户手机里安装了三个不同语言学习软件但只坚持使用其中一个"
  ],
  "shopping_preference": "### 购物偏好\n\n价格敏感度: 中\n智能化需求: 高\n外观/设计需求: 低\n环保节能需求: 中\n静音需求: 未知\n容积需求: 中\n"
}
```

## 【输出】最终需要输出的actions列表
这是针对上述用户画像生成的action list（因为存在用户画像信息，说明是熟客，机器人要根据用户画像信息与用户交流），其中 // 符号之后的部分是注释，生成的时候不要输出
结果如下:
```json
// 1. [idle] 系统初始化，进入idle状态
{"role": "system.state", "content": "idle"},

// 2. [greeting] 用户进入，机器人打招呼，这个过程不是bot主动发起的，而是用户进入后，系统检测到用户进入，触发机器人打招呼，并把手环交给用户
{"role": "system.state", "content": "greeting"},
{"role": "bot.call", "content": "<tool_call>/api/products/categories</tool_call>"}, // bot调用获取商品类目查看是否有该类商品。这个过程每次进入greeting状态都需要调用一次，确保商品类目是最新的
{"role": "system.call_response", "content": "<ret>/api/products/categories | is_complete=yes</ret>"}, // 系统返回商品类目
{"role": "bot.call", "content": "<tool_call>/api/bracelet/handover</tool_call>"}, // 在greeting状态下，机器人主动调用手环递出接口
{"role": "bot.speak", "content": "你好小琳，好久不见，我是您的专属导购，很高兴为您服务。记得上次您说经常担任社区图书馆担任义务导读员，最近还有继续吗？这是您的专属手环，请戴好。请问您今天想了解哪类商品？"},
{"role": "system.call_response", "content": "<ret>/api/bracelet/handover | is_complete=yes</ret>"},
{"role": "user.speak", "content": "谢谢。你好，最近没那么忙了。今天我想看看空调。"},
{"role": "bot.speak", "content": "好的小琳，今天好好休息，我带您看一看我们的空调。我们的海尔空调主打高能效与静音舒适，覆盖挂机与柜机多种类型。具备远程智控、自清洁、光感护眠等智能功能，兼顾节能、省电与健康空气体验，适配不同居室面积。"},

// 3.1 [navigating] 满足系统反馈手环已经递出成功后，且用户表明了需要看的商品，bot调用状态转换接口，如果调用成功，系统反馈进入navigating状态。否则用户继续询问用户的需求或继续尝试递出手环
{"role": "bot.call", "content": "<tool_call>/api/navigation/start?cid=cat_002</tool_call>"},
{"role": "system.call_response", "content": "<ret>/api/navigation/start?cid=cat_002 | is_complete=yes,task_id=%%task_id[1]%%</ret>"}, // 这是bot调用成功后的返回结果,包含了当前导航任务的任务id
{"role": "system.state", "content": "navigating"}, // 系统反馈当前状态已经进入navigating
{"role": "bot.speak", "content": "小琳，请您这边跟我来，我们去看空调。"},
// 3.2 [navigating] 导航过程中，系统会自主检测当前机器人bot与用户user以及目标商品之间的距离，用户太远时及时提升跟上，该过程也有可能产生一些人机对话
{"role": "system.call_response", "content": "<ret>/api/navigation/state?task=%%task_id[1]%% | is_complete=yes,status=navigating,distance_user=2,distance_prod=7</ret>"}, // 系统自己实时调用/api/navigation/state判断当前状态，距离用户距离不远(distance_user<3)，说明用户正在跟随，bot不用走出反应
{"role": "system.call_response", "content": "<ret>/api/navigation/state?task=%%task_id[1]%% | is_complete=yes,status=navigating,distance_user=4,distance_prod=5</ret>"}, // 系统自己实时调用/api/navigation/state判断当前状态，距离用户距离不远(distance_user>3)，发出语音提醒用户
{"role": "bot.speak", "content": "尊敬的小琳，请您跟随我来。"},
{"role": "system.call_response", "content": "<ret>/api/navigation/state?task=%%task_id[1]%% | is_complete=yes,status=navigating,distance_user=1.5,distance_prod=5</ret>"}, // 系统自己实时调用/api/navigation/state判断当前状态，距离用户距离不远(distance_user<3)，说明用户正在跟随，bot不用走出反应
{"role": "system.call_response", "content": "<ret>/api/navigation/state?task=%%task_id[1]%% | is_complete=yes,status=navigating,distance_user=1,distance_prod=3</ret>"}, // 系统自己实时调用/api/navigation/state判断当前状态，距离用户距离不远(distance_user<3)，说明用户正在跟随，bot不用走出反应
{"role": "user.speak", "content": "你是男的还是女的？"}, // 用户可能会进行闲聊
{"role": "bot.speak", "content": "哈哈，我是个机器人，没有性别的。"}, // bot进行回答

// 4. [showing_product] 满足系统反馈已经到达目的地，bot调用状态转换接口，如果调用成功，系统反馈进入showing_product状态。否则继续导航
{"role": "system.call_response", "content": "<ret>/api/navigation/state?task=%%task_id[1]%% | is_complete=yes,status=arrived,distance_user=1,distance_prod=1.5</ret>"}, // 系统自己实时调用/api/navigation/state判断当前状态，status=arrived说明已经到达目的地，bot进行后续动作
{"role": "bot.call", "content": "<tool_call>/api/state?new_state=showing_product</tool_call>"}, // bot调用状态转换接口
{"role": "system.call_response", "content": "<ret>/api/state?new_state=showing_product | is_complete=yes</ret>"}, // 这是bot调用成功后的返回
{"role": "system.state", "content": "showing_product"}, // 系统反馈当前状态已经进入showing_product
{"role": "bot.call", "content": "<tool_call>/api/products/products?category_id=cat_002</tool_call>"}, // bot调用获取商品信息接口
{"role": "system.call_response", "content": "<ret>/api/products/products?category_id=cat_002 | is_complete=yes</ret>"}, // 系统返回商品信息
{"role": "bot.speak", "content": "这是我们店内的主推型号“新风挂机空调”，这款空调搭载双动力新风，免打孔安装就能为您带来洁净新风，送风温度恒定且运行低噪，还能通过远程智控随时管理，非常省心。"}, // 根据商品列表信息给出推荐
{"role": "user.speak", "content": "我比较关注能耗，这款空调的能搞高吗？"}, // 用户可能会提出一些诉求
{"role": "bot.speak", "content": "这款空调制冷能耗为【840瓦】八百四十瓦，制热能耗为【1280瓦】一千二百八十瓦，能耗是比较低的。不过如果您对能耗有更高的要求，我向您推荐“静悦挂机空调”，这一款的制冷能耗和制热能耗分别为：【810瓦】八百一十瓦和【1245瓦】一千两百四十五瓦"}, // bot通过查询商品信息进行解答
{"role": "user.speak", "content": "挺好，这个多少钱？"}, // 用户可能会问一些问题
{"role": "bot.speak", "content": "这款空调的价格是【2049元】两千零四十九元。"}, // bot进行解答
{"role": "user.speak", "content": "等我再想想啊"}, // 用户可能没有提出确定需求
{"role": "bot.speak", "content": "您对产品有任何其他需求都请告诉我，我会尽力给你推荐符合您需求的产品，我可以向您推荐其他的。"}, // bot进一步追问尝试
{"role": "user.speak", "content": "我有点担心这个房间内湿度太大的问题"},  // 用户给出一些需求
{"role": "bot.speak", "content": "那您可以看看“净畅挂机空调”这一款，功耗更低，而且价格更低，只要【1988元】一千九百八十八元，最关键的是它具有“独立除湿”功能，应该能够符合您的需求。"}, // bot推荐信的产品
{"role": "user.speak", "content": "嗯，挺好的，还有更便宜的型号吗？"},  // 用户提出一进步的要求
{"role": "bot.speak", "content": "抱歉小琳，这是目前我们展厅最便宜的一款空调，其实“净畅挂机空调”这一款性价比很好的，各方面也符合您的需求，您可以考虑考虑。"}, // bot推荐信的产品
{"role": "user.speak", "content": "嗯，也不错，你们这里有电脑吗?"}, // 用户想看看某种商品
{"role": "bot.speak", "content": "抱歉，我们这里没有电脑，我们这里有空调、冰箱、抽油烟机、燃气灶、电视、洗衣机和烘干机。"}, // 如果不在商品类目中，那么bot拒绝
{"role": "user.speak", "content": "你们这里的装修挺好的。"}, // 用户想闲聊几句
{"role": "bot.speak", "content": "谢谢您的夸奖，我们这里的装修是经过精心设计的，希望您有一个愉快的购物体验。"}, // 如果不在商品类目中，那么bot拒绝
{"role": "user.speak", "content": "那我看看电视吧"}, // 用户提出其他观看类目
{"role": "bot.speak", "content": "好的，小琳。我们有很多高清智能电视，多种尺寸可选，支持多种视频格式，内置丰富应用，提升娱乐体验。"},

// 5. [navigating] 用户想继续看其他商品，bot调用状态转换接口，如果调用成功，系统反馈进入navigating状态。否则继续介绍当前商品
{"role": "bot.call", "content": "<tool_call>/api/navigation/start?cid=cat_005</tool_call>"},
{"role": "system.call_response", "content": "<ret>/api/navigation/start?cid=cat_005 | is_complete=yes,task_id=%%task_id[2]%%</ret>"}, // 这是bot调用成功后的返回结果,包含了当前导航任务的任务id
{"role": "system.state", "content": "navigating"}, // 系统反馈当前状态已经进入navigating
{"role": "bot.speak", "content": "尊敬的小琳，请您跟我来。"},
{"role": "user.speak", "content": "好的，谢谢。"},
{"role": "bot.speak", "content": "您客气。这边请。"},

// 6. 重复4-6的过程，直到用户表示不想看了
// 略...

// 7. [showing_product -> farewell] 用户表示不想看了，bot调用状态转换接口，如果调用成功，系统反馈进入farewell状态。否则继续介绍当前商品
{"role": "user.speak", "content": "非常感谢你的推荐，我准备走了。"}, // 用户表示不想看了
{"role": "bot.speak", "content": "感谢您的光临，祝您生活愉快！手环交给我就行了。"},
{"role": "bot.call", "content": "<tool_call>/api/state?new_state=farewell</tool_call>"}, // bot调用状态转换接口
{"role": "system.call_response", "content": "<ret>/api/state?new_state=farewell | is_complete=yes</ret>"}, // 这是bot调用成功后的返回

// 7. [farewell] 送别用户，收回手环
{"role": "system.state", "content": "farewell"},
{"role": "bot.call", "content": "<tool_call>/api/bracelet/takeback</tool_call>"}, // 在farewell状态下，机器人主动调用手环收回接口
{"role": "system.call_response", "content": "<ret>/api/bracelet/takeback | is_complete=yes</ret>"},
{"role": "bot.speak", "content": "谢谢小琳，祝您一路顺风，下次再有购买需求，随时来找我！"},
```


# **更多的要求**
* 【输出格式】
  - 输出的每个action条目符合json格式；
  - 确保一行一条action；
  - 样例中的注释信息不输出；
  - 其中 “%%task_id[x]%%” 需要随机生成一个字符串代替，但务必保持上下文一致；

* 【关于导航】
  - 进入导航阶段(调用`/api/navigation/start`后)，需要进行几次查询(调用`/api/navigation/state`)再结束，查询次数可以是3-5次左右；
  - 导航过程中，每次查询`distance_user`一般在0.5-4.0左右摆动，当超过3.0时，机器人需要给出跟随提醒；
  - 导航过程中，每次查询`distance_prod`需要进行一定的变化：`distance_prod`则应该逐步变小；

* 【对话要求】
  - 所有user的speak，bot都需要给与一个speak回应，再次强调，每一个user.speak的动作后，一定有一个bot.speak作为回应；
  - 转换到`farewell`状态前，用户需要给出明确的表示不想看了，才可以转换到`farewell`状态；  
  - 不能出现反逻辑的情况，上下文要保持逻辑合理性。比如：bot没有说商品价格，用户不能直接说太贵或太便宜。
  - 关于价格，再次强调，bot没有说商品价格，用户不能直接说出价格或对价格有任务表述。如果用户user对价格有疑义，应该通过speak向机器人bot询问，bot做出应答回复；
  - 如果用户画像中 "person"字段为 "none"或为空，应该被认为是第一次见面的用户，bot对用户的称谓调整为 “尊敬的用户”；
  - 生成信息中，user的反应应该符合用户画像中的相关设定；
  - 生成信息中，bot需要更加关注用户画像中的信息，交流中或多或少透露出“用户画像”中的相关信息，表现出熟悉用户的样子；
  - bot进行产品特性方面的介绍，请尽量遵照**所有类目/商品信息**中的信息进行表述，不要自己编造结果，表达方式可以多样化，但是内容不要凭空创造；
  - 无论用户user的语气是积极的、或是消极的，bot需要保持一致的友好和热情；
  - **所有类目/商品信息**中所提及的所有商品，用户user是不可见的，用户user在机器人bot没有介绍的情况下，不知道里面的任何信息；
  - 其中所有speak的文本，后期都会用于TTS，所以对于引用商品列表中的信息且包含阿拉布数字的情况，需要输出的格式为：“【原引用信息】口语化表述文本”，
    * 例如：“它的吸力达到【每分钟24立方米】每分钟二十四立方米”
    * 例如：“这款空调的价格是【2049元】两千零四十九元。”
    * 例如：“我向您推荐这款【大嘴 顶侧双吸油烟机】大嘴顶侧双吸油烟机”

* 【多样性】
  - 整个流程中，用户user可以穿插提出讨论各种题材的话题（包括导航过程中）。具体加入多少、是否加入，可以根据上下文和用户画像进行延展，也可以提出完全无关的话题；
  - 用户user可能在任何时候展开闲聊，内容可能会和当天会话毫无关系，机器人bot都需要给与积极的应答。尽可能多的在各个对话的位置增加闲聊对话。

"""

USER_MANNER_CANDS = [
  '热情、风趣、健谈',
  '冷漠、烦躁、少言',
  '严谨、礼貌、正式',
  '犹豫、谨慎、常确认',
  '强势、果断、带压迫感',
  '谦逊、试探、喜附和'
]

# def prompt_construction(system_meta, profile, outlines, user_manner):
#     ret = system_meta + '\n\n**接下来根据下面的要求生成**'

#     ret += "\n\n# 这是一个目标user的用户画像\n"
#     ret += json.dumps(profile, ensure_ascii=False, indent=4)

#     ret += "\n\n# 这是任务流程大纲，请按照这个大纲生成结果\n"
#     ret += outlines

#     ret += "\n\n# 这是用户user当前的对话偏好(注意，这个只针对用户user，机器人bot需要始终保持热情)，请根据偏好生成结果\n"
#     ret += user_manner

#     return ret

def prompt_profile_outline(profile, outlines, user_manner):
    ret = '\n\n**接下来根据下面的要求生成**'

    ret += "\n\n## 这是一个目标user的用户画像\n"
    ret += json.dumps(profile, ensure_ascii=False, indent=4)

    ret += "\n\n## 这是任务流程大纲，请按照这个大纲生成结果\n"
    ret += outlines

    ret += "\n\n## 这是用户user当前的对话偏好(注意，这个只针对用户user，机器人bot需要始终保持热情)，请根据偏好生成结果\n"
    ret += f"用户user的对话风格: \'{user_manner}\'\n机器人bot的对话风格: \'热情、有礼貌、有耐心、职业\'"

    return ret


def save_jsonl(items, save_path):
    with open(save_path, "w", encoding="utf-8") as f:
        for item in items:
           f.write(json.dumps(item, ensure_ascii=False) + "\n")


def load_jsonl(file_path, encoding='utf-8'):
    data = []
    
    try:
        with open(file_path, 'r', encoding=encoding) as file:
            for line_number, line in enumerate(file, 1):
                # 跳过空行
                if not line.strip():
                    continue
                
                try:
                    # 解析 JSON 对象
                    json_obj = json.loads(line)
                    data.append(json_obj)
                except json.JSONDecodeError as e:
                    # 提供更详细的错误信息
                    raise json.JSONDecodeError(
                        f"JSON 解析错误 (第 {line_number} 行): {e.msg}",
                        e.doc, e.pos
                    )
    except FileNotFoundError:
        raise FileNotFoundError(f"文件不存在: {file_path}")
    
    return data

def extract_code_blocks(text):
    """
    从包含多个```代码块的文本中提取每个```之间的内容
    
    参数:
        text (str): 包含多个```代码块的文本
    
    返回:
        list: 包含所有代码块内容的列表
    """
    # 使用正则表达式匹配所有```之间的内容
    pattern = r'```(.*?)```'
    matches = re.findall(pattern, text, re.DOTALL)
    
    # 清理每个匹配项：去除首尾空白，并处理可能的换行符
    cleaned_blocks = []
    for block in matches:
        # 去除首尾空白字符
        cleaned = block.strip()
        # 如果块以换行符开始，去除开头的换行符
        if cleaned.startswith('\n'):
            cleaned = cleaned[1:]
        # 如果块以换行符结束，去除结尾的换行符
        if cleaned.endswith('\n'):
            cleaned = cleaned[:-1]
        cleaned_blocks.append(cleaned)
    
    return cleaned_blocks


def main(args):
    global TEMP_SYSTEM_META, USER_MANNER_CANDS
    # 加载商品信息
    catalog = ProductCatalog(args.product_infos_path)

    # 加载 system信息
    system_meta = TEMP_SYSTEM_META.replace("%%all_products%%", json.dumps(catalog.data, ensure_ascii=False, indent=4))

    # 加载outline数据
    outlines = load_jsonl(args.outline_path)
    # print(outlines[0])
    extracted_outlines = []
    for _it in outlines:
        for _i, _ot in enumerate(extract_code_blocks(_it['content'])):
            extracted_outlines.append(
                {
                    "data_idx": f"{_it['data_idx']}_{_i}",
                    "content": _ot,
                    "persona": _it['persona'],
                    "seed_prompt": _it['seed_prompt']
                }
            )
    
    # 生成meta prompt
    meta_prompts = []
    for _usr_manner_idx in range(len(USER_MANNER_CANDS)):
        usr_manner = USER_MANNER_CANDS[_usr_manner_idx]
        for _ot in extracted_outlines:
            # prompt = prompt_construction(system_meta, _ot['persona'], _ot['content'])
            if _ot['persona'] is not None and 'person_profile' in _ot['persona']:
                _ot['persona'].pop('person_profile')
            prompt = prompt_profile_outline(_ot['persona'], _ot['content'], usr_manner)
            meta_prompts.append(
                {
                    "data_idx": f"{_ot['data_idx']}_{_usr_manner_idx}",
                    "system_meta": system_meta,
                    "prompt": prompt,
                    "persona": _ot['persona'],
                    "seed_prompt": _ot['seed_prompt'],
                    "outline": _ot['content'],
                    "usr_manner": usr_manner
                }
            )
    # print(meta_prompts[0])

    if args.save_path is not None:
        print(f"item = {len(meta_prompts)}, save to `{args.save_path}`")
        save_jsonl(meta_prompts, args.save_path)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    # parser.add_argument('--product_infos_path', type=str, default="/share/project/lx/projects/echo_data_process/metas/database/products/products_supp.json")
    # parser.add_argument('--outline_path', type=str, default="/share/project/lx/projects/echo_data_process/metas/outputs/1_outlines/results-v0.2-sample100_reformat.jsonl")
    # parser.add_argument('--save_path', type=str, default="/share/project/lx/projects/echo_data_process/metas/outputs/2.1_meta_prompt/meta_prompt_by_products_supp_results-v0.2-1000.jsonl")
    # parser.add_argument('--product_infos_path', type=str, default="/share/project/lx/projects/echo_data_process/meta_data/res/products_supp.json")
    # parser.add_argument('--outline_path', type=str, default="/share/project/lx/projects/echo_data_process/meta_data/outputs/1_outline_data/results-v0.2-rest_reformat.jsonl")
    # parser.add_argument('--save_path', type=str, default="/share/project/lx/projects/echo_data_process/meta_data/outputs/2.p_meta_promt/meta_prompt_by_products_supp_results-v0.2-4000.jsonl")
    # parser.add_argument('--product_infos_path', type=str)
    # parser.add_argument('--outline_path', type=str)
    # parser.add_argument('--save_path', type=str)
    parser.add_argument('--product_infos_path', type=str, default='/share/project/lx/projects/echo_data_process/metas/database/products/products_supp.json')
    parser.add_argument('--outline_path', type=str, default='/share/project/lx/projects/echo_data_process/metas/outputs/1_outlines/results-v0.2-full.jsonl')
    parser.add_argument('--save_path', type=str, default='/share/project/lx/projects/echo_data_process/metas/outputs/2.1_meta_prompt/meta_prompt_by_products_supp_results-v0.2-v2-full.jsonl')
    args = parser.parse_args()

    main(args)






import json

class ProductCatalog:
    def __init__(self, file_path):
        """
        Initialize the ProductCatalog with data from a JSON file
        
        Args:
            file_path (str): Path to the JSON file
        """
        with open(file_path, 'r', encoding='utf-8') as file:
            self.data = json.load(file)
        
        # 为每个product添加所属category的id和唯一id upid
        for c in range(len(self.data)):
            # category = self.data[c]
            for p in range(len(self.data[c]['products'])):
                self.data[c]['products'][p]['category_id'] = self.data[c]['id']
                self.data[c]['products'][p]['upid'] = f"{self.data[c]['id']}.{self.data[c]['products'][p]['id']}"
        
        # Create lookup dictionaries for faster access
        self.categories_by_cid = {category['id']: category for category in self.data}
        self.products_by_upid = {}
        
        # Build product index and add category reference to products
        for category in self.data:
            for product in category['products']:
                self.products_by_upid[product['upid']] = product

    def get_categories_info(self):
        return [{'id': category['id'], 'name': category['name'], 'description': category['description']} for category in self.data]

    def get_products_info(self, category_id):
        category = self.categories_by_cid.get(category_id)
        return category['products']

    def get_one_product_info_by_upid(self, product_upid):
        return self.products_by_upid.get(product_upid)
    
    def get_one_product_info_by_id(self, category_id, product_id):
        return self.get_one_product_info_by_upid(f"{category_id}.{product_id}")
    
    def get_categories_ids(self):
        return list(self.categories_by_cid.keys())
    
    def get_products_upids(self, category_id):
        category = self.categories_by_cid.get(category_id)
        return [product['upid'] for product in category['products']]

if __name__ == '__main__':
    catalog = ProductCatalog('/share/project/lx/projects/echo_data_process/meta_data/products.json')

    # 1. /api/products/categories -> ProductCatalog.get_categories_info()
    # 获得类目信息
    print(catalog.get_categories_info())

    # 2. /api/products/products?category_id=cat_bx -> ProductCatalog.get_products_info(category_id)
    # 获得指定类目下商品信息
    print(catalog.get_products_info('cat_xyj'))
