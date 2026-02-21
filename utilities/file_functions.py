from consts import SINGLE_JSON_PATH,ALL_RESPONSES_JSON
import json
import os 
import sys 
#WRITE DATA TO JSON FILE : WILL EVERWRITE EVERYTHING ELSE 
def write_data_to_json(file_path=SINGLE_JSON_PATH,data={},create_new_file=False):
    if not file_path: 
        raise Exception("not a valid json file path")
    if not data : 
        # i will create something interactive so the user can indeed select if he wants to overwrite everything
        pass 
    file_exists = os.path.exists(file_path)
    if file_exists or create_new_file:
        with open(file_path,'w') as f: 
            json.dump(data,f)
        return True 
    else : 
        print('aborting write ! the file doesnt exists , or tried to create a new file ')
#READ JSON FILE 
def read_json_data_from_file(file_path=SINGLE_JSON_PATH):
    if not file_path: 
        raise Exception("not a valid json file path")
    file_exists = os.path.exists(file_path)
    is_initialized =  not os.path.getsize(file_path) == 0
    if file_exists and is_initialized:
        with open(file_path,'r') as f: 
            data = json.load(f)
    else : 
        data = False
    return data 
#APPEND TO JSON FILE 
def append_json_data_to_file(file_path=ALL_RESPONSES_JSON,data={}):
    if not file_path: 
        raise Exception("not a valid json path ")
    if not data : 
        print('not data case')
        return False
    existing_data = read_json_data_from_file(file_path)
    # print('existing data : ',existing_data)
    # sys.exit()
    if existing_data == False: 
        print('json file was empty of file_path didnt exists whatever ')
        return False 
    if not isinstance(existing_data,list): 
        print('existing data arent a list ! wrong file json format')
        return False 
    new_data = existing_data + [data]
    with open(file_path,'w') as f: 
        json.dump(new_data,f) 
        return True 
    

    
