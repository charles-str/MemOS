from memos.configs.mem_os import MOSConfig

# init MOSConfig
mos_config = MOSConfig.from_json_file("/mnt/GeneralModel/cuishugang/project/MemOS/examples/data/config/simple_memos_config.json")
# print(mos_config)
# import debugpy; 
# debugpy.connect(('10.119.24.146', 5678))
# print("Debugger is attached, waiting for client...")
# debugpy.wait_for_client()  # 等待 VS Code 连接

import uuid
from memos.mem_os.main import MOS

mos = MOS(mos_config)

# Generate a unique user ID
user_id = str(uuid.uuid4())

# Create the user
mos.create_user(user_id=user_id)

# Register a simple memory cube for this user
mos.register_mem_cube("/mnt/GeneralModel/cuishugang/project/MemOS/examples/data/mem_cube_2", user_id=user_id)
# Add some conversational history
mos.add(
    messages=[
        {"role": "user", "content": "I love playing games."},
        {"role": "assistant", "content": "That's awesome! "}
    ],
    user_id=user_id
)
# Search for memories related to your query
result = mos.search(
  query="What does the user love?",
  user_id=user_id
)

print("Memories found:", result["text_mem"])

# # Save your memory cube
# mos.dump("tmp/my_mem_cube")

# # Later, you can load it back
# mos.load("tmp/my_mem_cube")
