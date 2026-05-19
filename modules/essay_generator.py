import requests
from collections import defaultdict
import json
import time


class EssayGenerator:
    def __init__(self, prompt, keys_file='KEYS.json'):
        self.prompt = prompt
        self.keys_file = keys_file
        self.load_keys()

    def load_keys(self):
        """Load API keys from JSON file"""
        try:
            with open(self.keys_file, 'r') as f:
                self.all_keys = json.load(f)
        except FileNotFoundError:
            raise RuntimeError(f"Keys file not found: {self.keys_file}")
        except json.JSONDecodeError as e:
            raise RuntimeError(f"Failed to parse keys file '{self.keys_file}': {e}")

        self.failed_keys = defaultdict(set)

    def get_working_key(self, service):
        """Get a working API key for the specified service"""
        keys_list = self.all_keys.get(service, [])
        working_keys = [k for k in keys_list if k not in self.failed_keys[service]]

        if not working_keys:
            raise Exception(f"No working API keys available for '{service}'")

        return working_keys[0]

    def mark_key_failed(self, service, api_key):
        """Mark a specific API key as failed"""
        self.failed_keys[service].add(api_key)
        print(f"⚠️ Marked {service} key as failed: ...{api_key[-4:]}")

    def _post(self, url, api_key, payload):
        """Shared raw HTTP POST for OpenAI-compatible APIs"""
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        response = requests.post(url, headers=headers, json=payload, timeout=60)

        if response.status_code != 200:
            raise Exception(f"HTTP {response.status_code}: {response.text}")

        data = response.json()
        return data["choices"][0]["message"]["content"]

    def deepseek(self):
        """Generate essay using DeepSeek via raw HTTP"""
        service = 'key'
        max_retries = 12

        for attempt in range(max_retries):
            try:
                api_key = self.get_working_key(service)
            except Exception as e:
                raise Exception(f"DeepSeek key exhaustion: {e}")

            try:
                return self._post(
                    url="https://openrouter.ai/api/v1/chat/completions",
                    api_key=api_key,
                    payload={
                        "model": "deepseek/deepseek-chat",
                        "messages": [{"role": "user", "content": self.prompt}],
                        "max_tokens": 2000
                    }
                )

            except Exception as e:
                error_msg = str(e).lower()
                print(f"DeepSeek attempt {attempt + 1} failed (...{api_key[-4:]}): {e}")

                if any(err in error_msg for err in ['401', '402', '403', '429', 'quota', 'rate limit', 'invalid', 'authentication']):
                    self.mark_key_failed(service, api_key)
                    print('marked API key as failed')

                if attempt == max_retries - 1:
                    raise Exception(f"All DeepSeek API keys failed after {max_retries} attempts")

                time.sleep(1)

        raise Exception("DeepSeek generation failed")

    def chatgpt(self):
        """Generate essay using ChatGPT via OpenRouter"""
        service = 'key'
        max_retries = 12

        for attempt in range(max_retries):
            try:
                api_key = self.get_working_key(service)
            except Exception as e:
                raise Exception(f"ChatGPT key exhaustion: {e}")

            try:
                return self._post(
                    url="https://openrouter.ai/api/v1/chat/completions",
                    api_key=api_key,
                    payload={
                        "model": "openai/gpt-4o-mini",
                        "messages": [{"role": "user", "content": self.prompt}],
                        "max_tokens": 2000
                    }
                )

            except Exception as e:
                error_msg = str(e).lower()
                print(f"ChatGPT attempt {attempt + 1} failed (...{api_key[-4:]}): {e}")

                if any(err in error_msg for err in ['401', '402',  '403', '429', 'quota', 'rate limit', 'invalid', 'authentication']):
                    self.mark_key_failed(service, api_key)

                if attempt == max_retries - 1:
                    raise Exception(f"All ChatGPT API keys failed after {max_retries} attempts")

                time.sleep(1)

        raise Exception("ChatGPT generation failed")
    
    def gemini(self):
        """Generate essay using Gemini via OpenRouter"""
        service = 'key'
        max_retries = 12

        for attempt in range(max_retries):
            try:
                api_key = self.get_working_key(service)
            except Exception as e:
                raise Exception(f"Gemini key exhaustion: {e}")

            try:
                return self._post(
                    url="https://openrouter.ai/api/v1/chat/completions",
                    api_key=api_key,
                    payload={
                        "model": "google/gemini-2.5-flash",
                        "messages": [{"role": "user", "content": self.prompt}],
                        "max_tokens": 2000
                    }
                )

            except Exception as e:
                error_msg = str(e).lower()
                print(f"Gemini attempt {attempt + 1} failed (...{api_key[-4:]}): {e}")

                if any(err in error_msg for err in ['401', '402', '403', '429', 'quota', 'rate limit', 'invalid', 'authentication', 'api key']):
                    self.mark_key_failed(service, api_key)

                if attempt == max_retries - 1:
                    raise Exception(f"All Gemini API keys failed after {max_retries} attempts")

                time.sleep(1)
        raise Exception("Gemini generation failed")