from langchain_core.tools import tool
from openai import OpenAI
import time
import sys
import os
import subprocess

@tool
def ask_fruit_price(fruit):
    """
    获取水果的价格
    : param fruit: 水果名称
    : return: 水果价格
    """
    if "苹果" in fruit or "apple" in fruit:
        return "苹果的价格是5元/公斤"
    elif "香蕉" in fruit or "banana" in fruit:
        return "香蕉的价格是3元/公斤"
    else:
        return "其他水果的价格是10元/公斤"

@tool
def calculate(expression):
    """
    运用计算函数进行计算并返回相应的结果
    : param expression: 数学表达式
    : return: 计算结果
    """
    result = eval(expression)                       #计算字符串的表达式
    return result

@tool
def code_generate(requirement):
    """
    python代码生成工具，根据用户的需求生成相应的python代码
    :param requirement: 用户的需求
    :return: 生成的python代码
    """
    url = "https://api.deepseek.com"    #厂商API地址
    api_key = "sk-9cc79d17dec3438e92ef90db423e20c1"   #厂商API密钥
    model_name = "deepseek-chat"        #厂商模型名称
    client = OpenAI(api_key=api_key,base_url=url)
    prompt = """
    # 一：你是一个资深的python开发工程师
    # 二：根据用户的需求，生成相应的python代码
    # 三：请不要生成任何多余的解释和注释，不要生成'''python''',只需生成代码即可
    # 四：用户的需求如下：
    """
    # query = prompt + requirement
    # result = {"role":"user","content":query}
    messages = [{"role":"system","content":"你是一个资深的python开发工程师"},
                {"role":"user","content":prompt + requirement}]
    response_cg = client.chat.completions.create(
        model = "deepseek-chat",        #厂商模型名称
        messages = messages,
        max_tokens=1024,
        temperature=0.5
    )
    result = response_cg.choices[0].message.content
    return result

@tool
def write_code(code):
    """
    
    """
    save_path = "./data/code/"
    time_current =str(int(time.time()))
    full_path = save_path + time_current + ".py"
    if not os.path.exists(save_path):
        os.makedirs(save_path)
    with open(full_path,"w",encoding="utf-8") as f:
        f.write(code)
    return full_path

@tool
def code_execute(file_path):
    """
    执行指定路径的python代码文件，并返回执行结果
    """
    try:    
        cmd = [sys.executable,file_path]
        process = subprocess.run(
            cmd,
            capture_output=True,
        )
        return "代码执行完成"
    except Exception as e:
        return "代码执行出错，错误信息：{}".format(str(e))

if __name__ == "__main__":
    requirment = "请帮我写一段python代码，使用opencv画一个小老虎并展示。"
    code = code_generate(requirment)
    file_path = write_code(code)
    result = code_generate(file_path)