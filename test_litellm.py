import litellm

messages = [
        {
            "role": "user",
            "content": "what llm are you"
        }
    ]

api_base = "http://129.153.235.109:20003/v1"

response = litellm.completion(
            model="hosted_vllm/Alibaba-NLP/Tongyi-DeepResearch-30B-A3B", # pass the vllm model name
            messages=messages,
            api_base=api_base,
            temperature=0.6,
            max_tokens=8096,
)

print(response.choices[0].message.content)