import tiktoken

def count_tokens(model_name: str, text: str):
    try:
        encoding = tiktoken.encoding_for_model(model_name)
    except KeyError:
        # 未识别的模型名时回退到通用编码
        encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(text)
    return len(tokens)

if __name__ == "__main__":
    with open("rules/rule3_guangdong_jiaoyi/rule3_guangdong_jiaoyi_chunk3.txt", "r", encoding="utf-8") as f:
        rule_text = f.read()
    # print(list(tiktoken.model.MODEL_TO_ENCODING.keys()))
    print(count_tokens("cl100k_base", rule_text))