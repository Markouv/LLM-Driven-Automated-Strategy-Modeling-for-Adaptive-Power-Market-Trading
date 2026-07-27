import os
import anthropic
from numpy import base_repr
from openai import OpenAI
from google import genai
from google.genai import types
import dashscope
from volcenginesdkarkruntime import Ark
import httpx
from typing import Optional, Dict, Any, Union, Tuple
import time


# API Configuration
API_KEYS = {
    "claude": "Your Claude API key here",
    "gpt": "Your GPT API key here",
    "gemini": "Your Gemini API key here",
    "grok": "Your Grok API key here",
    "qwen": "Your Qwen API key here",
    "deepseek": "Your DeepSeek API key here",
    "kimi": "Your Kimi API key here",
    "seed": "Your Seed API key here"
}

# Model Configuration
MODEL_CONFIGS = {
    "claude": {
        # "model": "claude-sonnet-4-6",
        "model": "claude-opus-4-6",
        "temperature": 0,
        "max_tokens": 10000,
        "proxy": "http://127.0.0.1:7897",
    },
    "gpt": {
        "model": "gpt-5.4",
        "temperature": 1,
        "proxy": "http://127.0.0.1:7897",
        "max_tokens": 35000,
    },
    "gemini": {
        "model": "gemini-3.1-pro-preview",
        "temperature": 0,
        "proxy": "http://127.0.0.1:7897",
        "max_tokens": 30000,
    },
    "grok": {
        "model": "x-ai/grok-4.20-beta",
        "temperature": 0,
        "proxy": "http://127.0.0.1:7897",
        "max_tokens": 20000,
    },
    "qwen": {
        "model": "qwen3.6-max-preview",
        "temperature": 0,
        "max_tokens": 20000,
        "max_retries": 5,
        "retry_base_seconds": 3,
        "disable_env_proxy": True,
        "proxy": "http://127.0.0.1:7897",
    },
    "deepseek": {
        "model": "deepseek-v3.2",
        "temperature": 0,
        "max_tokens": 30000,
        "max_retries": 5,
        "retry_base_seconds": 3,
        "disable_env_proxy": True,
        "proxy": "http://127.0.0.1:7897",
    },
    "kimi": {
        "model": "kimi-k2.5",
        "temperature": 1,
        "proxy": "http://127.0.0.1:7897",
        "max_tokens": 20000,
        "max_retries": 5,
        "retry_base_seconds": 3,
        "prefer_direct": True,
    },
    "seed": {
        "model": "doubao-seed-2-0-pro-260215",
        "temperature": 0,
        "max_tokens": 20000,
        "proxy": "http://127.0.0.1:7897",
    }
}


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
        """初始化所有模型的客户端"""
        # Claude客户端
        self.clients["claude"] = OpenAI(
            api_key=API_KEYS["claude"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["claude"]["proxy"]),
                timeout=3600.0,
            ),
            base_url="https://api.uniapi.io/v1"
        )
        
        # GPT客户端
        self.clients["gpt"] = OpenAI(
            api_key=API_KEYS["gpt"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["gpt"]["proxy"]),
                timeout=300.0,
            ),
            base_url="https://api.uniapi.io/v1"
        )
        
        # Gemini客户端
        self.clients["gemini"] = OpenAI(
            api_key=API_KEYS["gemini"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["gemini"]["proxy"]),
                timeout=360000.0,
            ),
            base_url="https://api.uniapi.io/v1"
        )
        
        # Grok客户端
        self.clients["grok"] = OpenAI(
            api_key=API_KEYS["grok"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["grok"]["proxy"]),
                timeout=3600.0,
            ),
            timeout=httpx.Timeout(3600.0),
            base_url="https://openrouter.ai/api/v1"
        )
        
        # Qwen客户端
        self.clients["qwen"] = OpenAI(
            api_key=API_KEYS["qwen"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["qwen"]["proxy"]),
                timeout=3600.0,
            ),
            base_url="https://api.uniapi.io/v1"
        )
        
        # DeepSeek客户端
        self.clients["deepseek"] = OpenAI(
            api_key=API_KEYS["deepseek"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["deepseek"]["proxy"]),
                timeout=3600.0,
            ),
            base_url="https://api.uniapi.io/v1"
        )
        
        # Kimi客户端
        self.kimi_clients["direct"] = OpenAI(
            api_key=API_KEYS["kimi"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["kimi"]["proxy"]),
                timeout=3600.0,
            ),
            base_url="https://api.uniapi.io/v1"
        )
        
        # Seed客户端
        self.clients["seed"] = OpenAI(
            api_key=API_KEYS["seed"],
            http_client=httpx.Client(
                transport=httpx.HTTPTransport(proxy=MODEL_CONFIGS["seed"]["proxy"]),
                timeout=3600.0,
            ),
            base_url="https://api.uniapi.io/v1"
        )
    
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