"""Thin clients for the visitor's own Claude (Anthropic API) and Higgsfield (api.higgsfield.ai) accounts.

Keys live only in the Streamlit session of the person who typed them. They are never written to disk or logged.
"""

import base64
import json
import re
import time
import uuid

import anthropic
import requests

HF_BASE = "https://api.higgsfield.ai"

CLAUDE_MODELS = {
    "Claude Sonnet 5.5 (fast, cheaper)": "claude-sonnet-5-5",
    "Claude Opus 5.5 (best quality)": "claude-opus-5-5",
}


class HiggsfieldError(RuntimeError):
    pass


class Higgsfield:
    def __init__(self, key_id: str, key_secret: str):
        self.headers = {"Authorization": f"Key {key_id.strip()}:{key_secret.strip()}"}

    def _post(self, path: str, body: dict, idempotent: bool = False) -> dict:
        headers = dict(self.headers)
        if idempotent:
            headers["Idempotency-Key"] = str(uuid.uuid4())
        r = requests.post(f"{HF_BASE}/{path.lstrip('/')}", json=body, headers=headers, timeout=60)
        if r.status_code == 401:
            raise HiggsfieldError("Higgsfield rejected the key (401 Invalid credentials).")
        if r.status_code >= 400:
            raise HiggsfieldError(f"Higgsfield {r.status_code} on {path}: {r.text[:400]}")
        return r.json() if r.text else {}

    def validate(self) -> None:
        """Checks the key with a free cost estimate (nothing is generated or charged)."""
        self._post("estimate/higgsfield-ai/soul/v2/standard", {"prompt": "test", "aspect_ratio": "1:1"})

    def estimate_usd(self, endpoint: str, body: dict) -> str | None:
        try:
            return self._post(f"estimate/{endpoint}", body).get("usd")
        except HiggsfieldError:
            return None

    def upload_image(self, data: bytes, content_type: str = "image/jpeg") -> str:
        info = self._post("files/generate-upload-url", {"content_type": content_type})
        put = requests.put(info["upload_url"], data=data, headers=info.get("upload_headers") or {"Content-Type": content_type}, timeout=120)
        if put.status_code >= 400:
            raise HiggsfieldError(f"Upload failed ({put.status_code}).")
        return info["public_url"]

    def run(self, endpoint: str, body: dict, timeout_s: int = 600, on_status=None) -> dict:
        job = self._post(endpoint, body, idempotent=True)
        status_url = job.get("status_url") or f"{HF_BASE}/requests/{job['request_id']}/status"
        start = time.time()
        while True:
            r = requests.get(status_url, headers=self.headers, timeout=30)
            r.raise_for_status()
            res = r.json()
            status = res.get("status")
            if on_status:
                on_status(status)
            if status == "completed":
                return res
            if status in ("failed", "nsfw", "canceled"):
                raise HiggsfieldError(f"Job ended with status '{status}': {res.get('error', '')}")
            if time.time() - start > timeout_s:
                raise HiggsfieldError("Timed out waiting for Higgsfield. The job may still finish in your Higgsfield console.")
            time.sleep(3)

    @staticmethod
    def output_urls(result: dict) -> list[str]:
        urls = [i["url"] for i in result.get("images", []) if i.get("url")]
        if result.get("video", {}).get("url"):
            urls.append(result["video"]["url"])
        return urls


class Claude:
    def __init__(self, api_key: str, model: str):
        self.client = anthropic.Anthropic(api_key=api_key.strip())
        self.model = model

    def validate(self) -> None:
        self.client.models.list(limit=1)

    def ask(self, system: str, text: str, images: list[bytes] | None = None, max_tokens: int = 4000) -> str:
        content = []
        for img in images or []:
            content.append({
                "type": "image",
                "source": {"type": "base64", "media_type": "image/jpeg", "data": base64.b64encode(img).decode()},
            })
        content.append({"type": "text", "text": text})
        resp = self.client.messages.create(
            model=self.model, max_tokens=max_tokens, system=system,
            messages=[{"role": "user", "content": content}],
        )
        return "".join(b.text for b in resp.content if b.type == "text")


def extract_json(text: str):
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    raw = m.group(1) if m else text[text.find("[") if "[" in text else text.find("{"):]
    return json.loads(raw)
