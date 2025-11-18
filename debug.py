from openai import OpenAI

client = OpenAI(
    api_key="EMPTY",
    base_url="http://129.153.235.109:20003/v1",
    timeout=60.0,
)

try:
    models = client.models.list()
    print("=== models on server ===")
    for m in models.data:
        print("-", m.id)
except Exception as e:
    print("list models error:", e)
