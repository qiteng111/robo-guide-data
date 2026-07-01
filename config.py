from volcenginesdkarkruntime import Ark

api_key = '你的api_key'  
model = "你的odel"
client = Ark(api_key=api_key)

scene_data_dir = "machine_data/scene_data"
scene_ori_path = f"{scene_data_dir}/scene_ori.json"
scene_output_path = f"{scene_data_dir}/all_scene.json"
scene_id_output_path = f"{scene_data_dir}/all_scene_id.json"

dao_lan_input_dir = "dao_lan/input"
dao_lan_output_dir = "dao_lan/output"
scene_input_path = f"{dao_lan_input_dir}/scene_input.json"
prepare_data_path = f"{dao_lan_input_dir}/prepare_data.json"
action_output_path = f"{dao_lan_output_dir}/cov_action_test.json"
action_end_output_path = f"{dao_lan_output_dir}/cov_action_end.json"
action_merge_output_path = f"{dao_lan_output_dir}/cov_action_end_merge.json"
final_output_path = f"{dao_lan_output_dir}/action_daolan.jsonl"

bot_data_dir = "machine_data/bot_data"
bot_meta_path = f"{bot_data_dir}/bot_meta.json"
bot_chat_path = f"{bot_data_dir}/chat_eg.json"

cov_input_path = "machine_data/input/cov_action_prepare.json"