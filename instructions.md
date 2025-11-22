# Preparation
## python version
3.10

## Installation


```bash
pip install -r requirements.txt
```

```bash
# Copy the example environment file
cp .env.copy .env
```
记得申请自己的jina api和serper api。
## inference
可以参考task.jsonl的书写格式，可以指定答案，用与后面的evaluation。
```bash
python -u inference/run_multi_react.py --dataset task.jsonl --output out --model Alibaba-NLP/Tongyi-DeepResearch-30B-A3B
```

## evaluate
```bash
python evaluation/evaluate_deepsearch_official.py  --input_folder out/Tongyi-DeepResearch-30B-A3B_sglang/task.jsonl  --dataset mytask  --restore_result_path summary.jsonl
```