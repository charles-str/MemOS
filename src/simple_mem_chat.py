from memos.configs.mem_chat import MemChatConfigFactory
from memos.mem_chat.factory import MemChatFactory
from memos.mem_cube.general import GeneralMemCube


# config = MemChatConfigFactory.model_validate(
#     {
#         "backend": "simple",
#         "config": {
#             "user_id": "cui",
#             "chat_llm": {
#                 "backend": "huggingface",
#                 "config": {
#                     "model_name_or_path": "/mnt/GeneralModel/share/model/Qwen/Qwen3-1.7B",
#                     "temperature": 0.1,
#                     "remove_think_prefix": True,
#                     "max_tokens": 4096,
#                 },
#             },
#             "max_turns_window": 20,
#             "top_k": 5,
#             "enable_textual_memory": True,
#             "enable_activation_memory": False,
#             "enable_parametric_memory": False,
#         },
#     }
# )

    # config_with_think = QwenLLMConfig.model_validate(
    #         {
    #             "model_name_or_path": "qwen-test",
    #             "temperature": 0.7,
    #             "max_tokens": 100,
    #             "top_p": 0.9,
    #             "api_key": "sk-test",
    #             "api_base": "https://dashscope.aliyuncs.com/api/v1",
    #             "remove_think_prefix": False,
    #         }
    #     )

config = MemChatConfigFactory.model_validate(
    {
        "backend": "simple",
        "config": {
            "user_id": "cui",
            "chat_llm": {
                "backend": "qwen",
                "config": {
                    "model_name_or_path": "/mnt/GeneralModel/share/model/Qwen/Qwen3-8B",
                    "temperature": 0.1,
                    "remove_think_prefix": True,
                    "max_tokens": 4096,
                    "api_key": "sk-test",
                    "api_base": "http://10.210.6.10:7832/v1",
                     
                },
            },
            "max_turns_window": 20,
            "top_k": 5,
            "enable_textual_memory": True,
            "enable_activation_memory": False,
            "enable_parametric_memory": False,
        },
    }
)


mem_chat = MemChatFactory.from_config(config)
mem_chat.mem_cube = GeneralMemCube.init_from_dir("/mnt/GeneralModel/cuishugang/project/MemOS/examples/data/mem_cube_2")

mem_chat.run()

mem_chat.mem_cube.dump("tmp/mem_cube")
