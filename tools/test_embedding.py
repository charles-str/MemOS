from openai import OpenAI
 
# client = OpenAI(base_url="http://localhost:8001/v1", api_key="any")  # 无校验时随便填

client = OpenAI(base_url="http://10.210.6.10:7232/v1", api_key="any")  # 无校验时随便填
 
resp = client.embeddings.create(
 
    model="/mnt/GeneralModel/share/model/Qwen/Qwen3-Embedding-0.6B",
 
    input=["这是一个测试"]
 
)
embeddings = [item.embedding for item in resp.data]
print(embeddings)
# print(resp.data), len(resp.data[0].embedding)
# print(resp.data[0].embedding)
