import json
import random
import os
import math

#    base_url="http://111.31.225.53:15675/v1",

from openai import OpenAI

openai_api_key = "EMPTY"
openai_api_base = (
    "http://10.210.6.10:7832/v1"  # /mnt/afs/gaomengya/model/senseauto-chat-v0.2.0
)
client = OpenAI(
    api_key=openai_api_key,
    base_url=openai_api_base,
)



messages = [{
    "role": "user",
    "content": "什么是大模型",
}]
chat_response = client.chat.completions.create(
        # model="/mnt/general/cuishugang/exp_output/qwen3/lora/exp32/hf_model/iter_9360",
    model="/mnt/GeneralModel/share/model/Qwen/Qwen3-8B",
    messages=messages,
    max_tokens=2000,  #
    temperature=0.00001,
    top_p=0.8,
    stream=False,
    extra_body={
            "chat_template_kwargs": {"enable_thinking": False},
        },
)
    # print(chat_response.choices[0].message)
reply = chat_response.choices[0].message.content
    # print(reply)
print(reply)