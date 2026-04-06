import os
import json
from openai import OpenAI

# 初始化客戶端：替換 Base URL 並帶入 Google AI Studio 的 API Key, 或是其他家llm provider 的url & api key
client = OpenAI(
    api_key="<YOUR_API_KPI>",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/", # or other url
)

# 指定模型名稱 (對應 Gemini 的模型命名規則)
MODEL = "gemini-2.5-flash"


# 工具調用
def special_cal(x):
    return int(x) + 100


tools = [
    {
        "type": "function",
        "function": {
            "name": "special_cal",
            "description": "特殊計算",
            "parameters": {
                "type": "object",
                "properties": {"x": {"type": "number"}},
                "required": ["x"],
            },
        },
    },
    # {
    #  skill   
    # }
]

print("=========================================")
print("步驟 1: 最簡單的 System + User")
print("=========================================")

# 建立標準的 Messages 陣列
messages1 = [
    {
        "role": "system",
        "content": "你是一台計算機，算出來的結果都要-2，若喊出小咪，則調用 special_cal",
    },
    {"role": "user", 
     "content": "10+10"},
]

response1 = client.chat.completions.create(model=MODEL, messages=messages1, tools=tools)
response1.choices[0].message.content

# 接續對話
messages2 = messages1 + [
    {"role": "assistant", "content": response1.choices[0].message.content}
]
messages2 += [{"role": "user", "content": "再*2"}]

response2 = client.chat.completions.create(model=MODEL, messages=messages2, tools=tools)
response2.choices[0].message.content
response2.choices[0].message.tool_calls

# 再接續對話，tool call範例
messages3 = messages2 + [
    {"role": "assistant", "content": response2.choices[0].message.content}
]
messages3 += [{"role": "user", "content": "小咪"}]

response3 = client.chat.completions.create(model=MODEL, messages=messages3, tools=tools)
response3.choices[0].message.content
response3.choices[0].message.tool_calls
tool_call = response3.choices[0].message.tool_calls[0].function
cal_res = eval(f"{tool_call.name}(**{tool_call.arguments})")
id = response3.choices[0].message.tool_calls[0].id
cal_res


# 串上tool執行結果，呼叫llm進行，最後輸出
new_message = {
    "role": "assistant",
    "content": None,
    "tool_calls": [response3.choices[0].message.tool_calls[0].model_dump()],
}
messages4 = messages3 + [new_message]
messages4 += [
    {"role": "tool", "tool_call_id": id, "name": "special_cal", "content": str(cal_res)}
]

response4 = client.chat.completions.create(model=MODEL, messages=messages4, tools=tools)

response4.choices[0].message.content


messages4+[{"role": "assistant", "content": response4.choices[0].message.content}]