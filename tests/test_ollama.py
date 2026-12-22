import os
from ollama import Client


def main():
    # 讀取環境變數
    host = os.getenv(
        "OLLAMA_HOST",
        "http://ollama:11434"
    )

    model = os.getenv(
        "OLLAMA_MODEL",
        "llama3.2:1b"
    )

    # 建立 Ollama Client
    client = Client(host=host)

    print(f"Ollama Host: {host}")
    print(f"Ollama Model: {model}")

    # 呼叫 AI 模型
    response = client.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": "請簡單介紹 Python 程式語言。"
            }
        ]
    )

    # 顯示 AI 回覆
    print(response.message.content)


if __name__ == "__main__":
    main()