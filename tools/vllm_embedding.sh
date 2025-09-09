export LANG=zh_CN.UTF-8
export LC_ALL=zh_CN.UTF-8
export VLLM_USE_V1=0
CUDA_VISIBLE_DEVICES=0 \
vllm serve /mnt/GeneralModel/share/model/Qwen/Qwen3-Embedding-0.6B \
--tensor-parallel-size 1 \
--gpu-memory-utilization=0.95 \
--port 8001
