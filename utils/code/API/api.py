import os
from openai import OpenAI
import httpx
from typing import Optional, Dict, Any, Union, Tuple
import time


# API Configuration
API_KEYS = {
    name: os.environ.get(f"{name.upper()}_API_KEY")
          or os.environ.get("OPENAI_API_KEY", "")
    for name in ("claude", "gpt", "gemini", "grok", "qwen", "deepseek", "kimi", "seed")
}

# Model Configuration
MODEL_CONFIGS = {
    "claude": {
        # "model": "claude-sonnet-4-6",
        "model": "claude-sonnet-4-6",
        "temperature": 0,
        "max_tokens": 10000,
        "proxy": os.environ.get("LLM_PROXY") or None,
    },
    "gpt": {
        "model": "gpt-5.4",
        "temperature": 1,
        "proxy": os.environ.get("LLM_PROXY") or None,
        "max_tokens": 35000,
    },
    "gemini": {
        "model": "gemini-3.1-pro-preview",
        "temperature": 0,
        "proxy": os.environ.get("LLM_PROXY") or None,
        "max_tokens": 30000,
    },
    "grok": {
        "model": "x-ai/grok-4.20-beta",
        "temperature": 0,
        "proxy": os.environ.get("LLM_PROXY") or None,
        "max_tokens": 20000,
    },
    "qwen": {
        "model": "qwen3-max",
        "temperature": 0,
        "max_tokens": 20000,
        "max_retries": 5,
        "retry_base_seconds": 3,
        "disable_env_proxy": True,
        "proxy": os.environ.get("LLM_PROXY") or None,
    },
    "deepseek": {
        "model": "deepseek-v3.2",
        "temperature": 0,
        "max_tokens": 30000,
        "max_retries": 5,
        "retry_base_seconds": 3,
        "disable_env_proxy": True,
        "proxy": os.environ.get("LLM_PROXY") or None,
    },
    "kimi": {
        "model": "kimi-k2.5",
        "temperature": 1,
        "proxy": os.environ.get("LLM_PROXY") or None,
        "max_tokens": 20000,
        "max_retries": 5,
        "retry_base_seconds": 3,
        "prefer_direct": True,
    },
    "seed": {
        "model": "doubao-seed-2-0-pro-260215",
        "temperature": 0,
        "max_tokens": 20000,
        "proxy": os.environ.get("LLM_PROXY") or None,
    }
}


# Saved experiments keep their original model metadata. Overrides affect new calls only.
for _name, _config in MODEL_CONFIGS.items():
    _config["model"] = os.environ.get(f"{_name.upper()}_MODEL", _config["model"])
    _config["proxy"] = os.environ.get("LLM_PROXY") or None


class UnifiedModelAPI:
    """
    统一的模型API调用类，支持多种大语言模型
    """
    
    def __init__(self):
        self.clients = {}
        self.kimi_clients = {}
        self._initialize_clients()

    def _build_kimi_client(self, proxy: Optional[str] = None) -> OpenAI:
        """构建Kimi客户端；默认直连，传入proxy时显式走指定代理。"""
        http_client_kwargs: Dict[str, Any] = {
            "timeout": 300.0,
            "trust_env": False,
        }
        if proxy:
            http_client_kwargs["transport"] = httpx.HTTPTransport(proxy=proxy)
        return OpenAI(
            api_key=API_KEYS["kimi"],
            base_url="https://api.moonshot.cn/v1",
            http_client=httpx.Client(**http_client_kwargs),
            timeout=httpx.Timeout(3600.0),
        )
    
    def _initialize_clients(self):
        """Create only configured clients; importing this module makes no API call."""
        for name, config in MODEL_CONFIGS.items():
            if not API_KEYS[name]:
                continue
            default_url = ("https://openrouter.ai/api/v1" if name == "grok"
                           else "https://api.uniapi.io/v1")
            base_url = (os.environ.get(f"{name.upper()}_BASE_URL")
                        or os.environ.get("OPENAI_BASE_URL") or default_url)
            client = OpenAI(
                api_key=API_KEYS[name], base_url=base_url,
                http_client=httpx.Client(
                    transport=httpx.HTTPTransport(proxy=config["proxy"]),
                    timeout=3600.0,
                ),
                timeout=httpx.Timeout(3600.0),
            )
            self.clients[name] = client
            if name == "kimi":
                self.kimi_clients["direct"] = client

    def generate(
        self,
        model_name: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        **kwargs,
    ) -> Union[str, Tuple[str, Any]]:
        """
        统一的模型生成接口
        
        Args:
            model_name: 模型名称 (claude, gpt, gemini, grok, qwen, deepseek, kimi, seed)
            prompt: 输入提示词
            system_prompt: 系统提示词，会覆盖默认配置
            **kwargs: 额外的参数，如temperature等
        
        Returns:
            - 默认返回 str: 模型生成的文本
            - 若传入 logprobs=True 且模型支持，则返回 (text, logprobs)
        """
        if model_name not in MODEL_CONFIGS:
            raise ValueError(f"不支持的模型: {model_name}. 支持的模型: {list(MODEL_CONFIGS.keys())}")
        
        if model_name not in self.clients:
            raise ValueError(
                f"Set {model_name.upper()}_API_KEY (or OPENAI_API_KEY) before making model calls."
            )

        # 获取配置
        config = MODEL_CONFIGS[model_name].copy()
        config.update(kwargs)  # 允许用户覆盖配置
        
        # 如果提供了system_prompt参数，则覆盖默认配置
        if system_prompt is not None:
            config["system_prompt"] = system_prompt
        if "system_prompt" not in config:
            config["system_prompt"] = ""
        
        # 根据模型类型调用相应的生成方法
        if model_name == "claude":
            return self._generate_claude(prompt, config)
        elif model_name == "gpt":
            return self._generate_gpt(prompt, config)
        elif model_name == "gemini":
            return self._generate_gemini(prompt, config)
        elif model_name == "grok":
            return self._generate_grok(prompt, config)
        elif model_name == "qwen":
            return self._generate_qwen(prompt, config)
        elif model_name == "deepseek":
            return self._generate_deepseek(prompt, config)
        elif model_name == "kimi":
            return self._generate_kimi(prompt, config)
        elif model_name == "seed":
            return self._generate_seed(prompt, config)
    
    def _generate_claude(self, prompt: str, config: Dict[str, Any]) -> str:
        """Claude模型生成"""
        flag = True
        while flag:
            try:
                req_kwargs: Dict[str, Any] = dict(
                    model=config["model"],
                    messages=[
                        {"role": "system", "content": config["system_prompt"]},
                        {"role": "user", "content": prompt},
                    ],
                    temperature=config["temperature"],
                    max_tokens=config["max_tokens"],
                )

                response = self.clients["claude"].chat.completions.create(**req_kwargs)
                flag = False
            except Exception as e:
                print(f"Claude网络连接错误：{e}")
                time.sleep(120)
        return response.choices[0].message.content
    
    def _generate_gpt(self, prompt: str, config: Dict[str, Any]) -> str:
        """GPT模型生成"""
        max_retries = int(config.get("max_retries", 5))
        retry_base_seconds = float(config.get("retry_base_seconds", 3))
        last_error = None
        for attempt in range(max_retries):
            try:
                wait_s = retry_base_seconds * (2 ** attempt)
                req_kwargs: Dict[str, Any] = dict(
                    model=config["model"],
                    messages=[
                        {"role": "system", "content": config["system_prompt"]},
                        {"role": "user", "content": prompt},
                    ],
                    stream=False,
                    temperature=config["temperature"],
                    # max_tokens=config["max_tokens"]
                )
                response = self.clients["gpt"].chat.completions.create(**req_kwargs)
                return response.choices[0].message.content
            except Exception as e:
                last_error = e
                print(f"GPT网络连接错误（第 {attempt + 1}/{max_retries} 次）: {e}。"
                    f"{wait_s:.0f}s 后重试...")
                time.sleep(wait_s)
        raise RuntimeError(
            f"GPT连续重试{max_retries}次仍失败，最后错误: {last_error}"
        )
    
    def _generate_gemini(self, prompt: str, config: Dict[str, Any]) -> str:
        """Gemini模型生成"""
        max_retries = int(config.get("max_retries", 5))
        retry_base_seconds = float(config.get("retry_base_seconds", 3))
        last_error = None
        for attempt in range(max_retries):
            try:
                wait_s = retry_base_seconds * (2 ** attempt)
                req_kwargs: Dict[str, Any] = dict(
                    model=config["model"],
                    messages=[
                        {"role": "system", "content": config["system_prompt"]},
                        {"role": "user", "content": prompt}
                    ],
                    stream=False,
                    temperature=config["temperature"],
                    max_tokens=config["max_tokens"]
                )
                response = self.clients["gemini"].chat.completions.create(**req_kwargs)
                return response.choices[0].message.content
            except Exception as e:
                last_error = e
                print(f"Gemini网络连接错误（第 {attempt + 1}/{max_retries} 次）: {e}。"
                    f"{wait_s:.0f}s 后重试...")
                time.sleep(wait_s)
        raise RuntimeError(
            f"Gemini连续重试{max_retries}次仍失败，最后错误: {last_error}"
        )
    
    def _generate_grok(self, prompt: str, config: Dict[str, Any]) -> str:
        """Grok模型生成"""
        flag = True
        while flag:
            try:
                completion = self.clients["grok"].chat.completions.create(
                    model=config["model"],
                    messages=[
                        {"role": "system", "content": config["system_prompt"]},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=config["temperature"],
                    max_tokens=config["max_tokens"]
                )
                flag = False
            except Exception as e:
                print(f"Grok网络连接错误：{e}")
        return completion.choices[0].message.content
    
    def _generate_qwen(self, prompt: str, config: Dict[str, Any]) -> str:
        """Qwen模型生成"""
        messages = [
            {'role': 'system', 'content': config["system_prompt"]},
            {'role': 'user', 'content': prompt}
        ]
        max_retries = int(config.get("max_retries", 5))
        retry_base_seconds = float(config.get("retry_base_seconds", 3))
        disable_env_proxy = bool(config.get("disable_env_proxy", True))
        proxy_env_keys = [
            "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy",
            "NO_PROXY", "no_proxy",
        ]
        last_error = None
        for attempt in range(max_retries):
            try:
                saved_env = {}
                if disable_env_proxy:
                    # 局部禁用代理：即使shell设置了全局代理，Qwen调用也走直连
                    saved_env = {k: os.environ.get(k) for k in proxy_env_keys}
                    for k in proxy_env_keys:
                        os.environ.pop(k, None)
                    os.environ["NO_PROXY"] = "dashscope.aliyuncs.com,localhost,127.0.0.1"
                    os.environ["no_proxy"] = "dashscope.aliyuncs.com,localhost,127.0.0.1"
                try:
                    response = self.clients["qwen"].chat.completions.create(
                        model=config["model"],
                        messages=messages,
                        temperature=config["temperature"],
                        max_tokens=config.get("max_tokens", 20000),
                    )
                finally:
                    if disable_env_proxy:
                        for k, v in saved_env.items():
                            if v is None:
                                os.environ.pop(k, None)
                            else:
                                os.environ[k] = v
                return response.choices[0].message.content
            except Exception as e:
                last_error = e
                wait_s = retry_base_seconds * (2 ** attempt)
                print(
                    f"Qwen网络连接错误（第 {attempt + 1}/{max_retries} 次）: {e}。"
                    f"{wait_s:.0f}s 后重试..."
                )
                time.sleep(wait_s)
        raise RuntimeError(
            f"Qwen连续重试{max_retries}次仍失败，最后错误: {last_error}"
        )
    
    def _generate_deepseek(self, prompt: str, config: Dict[str, Any]) -> str:
        """DeepSeek模型生成"""
        messages = [
            {'role': 'system', 'content': config["system_prompt"]},
            {'role': 'user', 'content': prompt}
        ]
        max_retries = int(config.get("max_retries", 5))
        retry_base_seconds = float(config.get("retry_base_seconds", 3))
        disable_env_proxy = bool(config.get("disable_env_proxy", True))
        proxy_env_keys = [
            "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy",
            "NO_PROXY", "no_proxy",
        ]
        last_error = None
        for attempt in range(max_retries):
            try:
                saved_env = {}
                if disable_env_proxy:
                    # 局部禁用代理：即使shell设置了全局代理，DeepSeek调用也走直连
                    saved_env = {k: os.environ.get(k) for k in proxy_env_keys}
                    for k in proxy_env_keys:
                        os.environ.pop(k, None)
                    os.environ["NO_PROXY"] = "dashscope.aliyuncs.com,localhost,127.0.0.1"
                    os.environ["no_proxy"] = "dashscope.aliyuncs.com,localhost,127.0.0.1"
                try:
                    response = self.clients["deepseek"].chat.completions.create(
                        model=config["model"],
                        messages=messages,
                        temperature=config["temperature"],
                        max_tokens=config.get("max_tokens", 20000),
                    )
                finally:
                    if disable_env_proxy:
                        for k, v in saved_env.items():
                            if v is None:
                                os.environ.pop(k, None)
                            else:
                                os.environ[k] = v
                # DashScope返回异常状态时，统一走重试逻辑
                status_code = getattr(response, "status_code", None)
                if status_code is not None and status_code != 200:
                    raise RuntimeError(f"DeepSeek API status={status_code}, response={response}")
                return response.choices[0].message.content
            except Exception as e:
                last_error = e
                wait_s = retry_base_seconds * (2 ** attempt)
                print(
                    f"DeepSeek网络连接错误（第 {attempt + 1}/{max_retries} 次）: {e}。"
                    f"{wait_s:.0f}s 后重试..."
                )
                time.sleep(wait_s)
        raise RuntimeError(
            f"DeepSeek连续重试{max_retries}次仍失败，最后错误: {last_error}"
        )
    
    def _generate_kimi(self, prompt: str, config: Dict[str, Any]) -> str:
        """Kimi模型生成"""
        messages = [
            {'role': 'system', 'content': config["system_prompt"]},
            {'role': 'user', 'content': prompt}
        ]
        max_retries = int(config.get("max_retries", 5))
        retry_base_seconds = float(config.get("retry_base_seconds", 3))
        disable_env_proxy = bool(config.get("disable_env_proxy", True))
        proxy_env_keys = [
            "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy",
            "NO_PROXY", "no_proxy",
        ]
        last_error = None
        for attempt in range(max_retries):
            try:
                saved_env = {}
                if disable_env_proxy:
                    # 局部禁用代理：即使shell设置了全局代理，DeepSeek调用也走直连
                    saved_env = {k: os.environ.get(k) for k in proxy_env_keys}
                    for k in proxy_env_keys:
                        os.environ.pop(k, None)
                    os.environ["NO_PROXY"] = "dashscope.aliyuncs.com,localhost,127.0.0.1"
                    os.environ["no_proxy"] = "dashscope.aliyuncs.com,localhost,127.0.0.1"
                try:
                    response = self.clients["kimi"].chat.completions.create(
                        model=config["model"],
                        messages=messages,
                        temperature=config["temperature"],
                        max_tokens=config.get("max_tokens", 20000),
                    )
                finally:
                    if disable_env_proxy:
                        for k, v in saved_env.items():
                            if v is None:
                                os.environ.pop(k, None)
                            else:
                                os.environ[k] = v
                status_code = getattr(response, "status_code", None)
                if status_code is not None and status_code != 200:
                    raise RuntimeError(f"Kimi API status={status_code}, response={response}")
                return response.choices[0].message.content
            except Exception as e:
                last_error = e
                wait_s = retry_base_seconds * (2 ** attempt)
                print(
                    f"Kimi网络连接错误（第 {attempt + 1}/{max_retries} 次）: {e}。"
                    f"{wait_s:.0f}s 后重试..."
                )
                time.sleep(wait_s)
        raise RuntimeError(
            f"Kimi连续重试{max_retries}次仍失败，最后错误: {last_error}"
        )
    
    def _generate_seed(self, prompt: str, config: Dict[str, Any]) -> str:
        """Seed模型生成"""
        flag = True
        while flag:
            try:
                req_kwargs: Dict[str, Any] = dict(
                    model=config["model"],
                    messages=[
                        {"role": "system", "content": config["system_prompt"]},
                        {"role": "user", "content": prompt},
                    ],
                    temperature=config["temperature"],
                    max_tokens=config["max_tokens"],
                )

                response = self.clients["seed"].chat.completions.create(**req_kwargs)
                flag = False
            except Exception as e:
                print(f"Seed网络连接错误：{e}")
                time.sleep(120)
        return response.choices[0].message.content


# 创建全局实例
api = UnifiedModelAPI()


# 便捷函数 - 保持向后兼容
def generate_text(
    model_name: str,
    prompt: str,
    system_prompt: Optional[str] = None,
    **kwargs,
) -> Union[str, Tuple[str, Any]]:
    """
    便捷的文本生成函数
    
    Args:
        model_name: 模型名称
        prompt: 输入提示词
        system_prompt: 系统提示词
        **kwargs: 额外参数
    
    Returns:
        - 默认返回 str
        - 若传入 logprobs=True 且模型支持，则返回 (text, logprobs)
    """
    return api.generate(model_name, prompt, system_prompt=system_prompt, **kwargs)


# 为每个模型提供便捷函数（保持向后兼容）
def ClaudGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("claude", prompt, system_prompt=system_prompt, **kwargs)

def GPTGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("gpt", prompt, system_prompt=system_prompt, **kwargs)

def GeminiGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("gemini", prompt, system_prompt=system_prompt, **kwargs)

def GrokGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("grok", prompt, system_prompt=system_prompt, **kwargs)

def QwenGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("qwen", prompt, system_prompt=system_prompt, **kwargs)

def DeepseekGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("deepseek", prompt, system_prompt=system_prompt, **kwargs)

def KimiGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("kimi", prompt, system_prompt=system_prompt, **kwargs)

def SeedGenerate(prompt, system_prompt=None, **kwargs):
    return api.generate("seed", prompt, system_prompt=system_prompt, **kwargs)

if __name__ == "__main__":
    prompt = "你好，你是谁？"
    result = generate_text("kimi", prompt, system_prompt="你是一个专家。")
    print(result)