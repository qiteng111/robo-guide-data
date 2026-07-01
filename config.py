from volcenginesdkarkruntime import Ark

api_key = '你的api_key'
model = "你的model"





client = Ark(api_key=api_key)

name_filter_input_path = r'./all_scene_datache//data/55_ori.json'
name_filter_output_path = r'./all_scene_datache//data/55_filterted.json'

rename_input_path = name_filter_output_path
rename_output_path = r'./all_scene_datache//data/55_finall.json'

timechange_input_path = r"./all_scene_datache//data/55_finall.json"

problem_input_path = r'./all_scene_datache//data/cov_filtered_20k.json'
person_input_path = r'./all_scene_datache//data/55_finall_timechange.json'

info_prompt_path = r"./all_scene_datache//data_output/info_prompt.jsonl"
info_prompt_path2 = r"./all_scene_datache//data_output/info_prompt_bot_start.jsonl"

all_info_output_path = r'/share/project/xzfanag/qiteng_data/8w_project/data/all_info.json'

all_save_output = r"./all_scene_datache//data_output/relationn_output.json"
all_save_output2 = r"./all_scene_datache//data_output/output2.json"

all_info_path = r"./all_scene_datache//data/all_info_person_relation.json"

result9_input_path = r"./all_scene_datache//data_output/results (14).jsonl"
result1_input_path = r'./all_scene_datache//data_output/results (15).jsonl'

result_output_path = r'./all_scene_datache//data_output/500.jsonl'

person_fact_input = r'./all_scene_datache//data/1000_finall_timechange.json'
person_fact_output = r"./all_scene_datache//data_output/person_fact_prompt.jsonl"

data_relation_person_input = r'./all_scene_datache//data/person_fact_2000.json'
data_relation_problem_input = r'./all_scene_datache//data/cov_filtered_relation.json'
data_relation_relation_input = r'./all_scene_datache//data/relation_date.json'
data_relation_relation_output = r'./all_scene_datache//data_output/person_relation_prompt_5000.jsonl'

meta_path = "./all_scene_datache//data/bot_meta_1000.json"
meta_output = "./all_scene_datache//data/cov_meta_20000.json"
bot_cov_output = "./all_scene_datache//data_output/bot_cov_output_20000.json"

machine_prepare_a_exp = "./all_scene_datache//machine_data/input/machine_a_exp.json"
machine_prepare = "./all_scene_datache//data/machine_exp.json"

machine_path = './all_scene_datache//machine_data/input/machine_dianqi.json'
machine_a_exp_output = './all_scene_datache//machine_data/output/machinea_a_exp_output.json'

machine_100_prepare_path = './all_scene_datache//machine_data/output/machine_100_prepare.json'

machine_100_output_path = './all_scene_datache//machine_data/output/machine_100_output.json'
machine_100_tts_output_path = './all_scene_datache//data_output/machine_100_tts_output.json'
docx_api_output_path = r'./all_scene_datache//docx_pdf/doc_output/doc_api_output.jsonl'
