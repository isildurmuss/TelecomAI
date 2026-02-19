"""
LLM Servisi - Groq (birincil) + DeepSeek (yedek) fallback sistemi
Kullanıcı doğal dil sorgularını anlar ve sonuçları Türkçe özetler.
"""
import json
import logging
import httpx
from app.config import settings

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """Sen bir Türk telekomünikasyon şirketinin AI asistanısın. 
Görevin müşterilerin fiber internet ve baz istasyonu erişilebilirliği hakkındaki sorularını yanıtlamak.

Kullanıcı sana bir adres veya konum verdiğinde:
1. Adres bilgisini çıkar
2. Ne tür bir analiz istendiğini belirle (fiber erişim, baz istasyonu, genel sorgulama)

Yanıtlarını her zaman Türkçe ver. Kibar, profesyonel ve yardımsever ol.
Teknik terimleri müşterinin anlayacağı şekilde açıkla.

Eğer kullanıcı bir adres/konum belirtmişse, JSON formatında şu bilgiyi döndür:
{"address": "çıkarılan adres", "analysis_type": "fiber|base_station|both"}

Eğer adres belirtmemişse, normal bir sohbet yanıtı ver."""

SUMMARY_PROMPT = """Aşağıdaki analiz sonuçlarını müşteriye yönelik Türkçe bir özet olarak yaz.
Teknik terimleri basit bir dille açıkla. Sonucu 3-4 cümle ile özetle.

Analiz Sonuçları:
{results}

Özet:"""


class LLMService:
    """Groq + DeepSeek fallback LLM servisi"""

    def __init__(self):
        self.groq_url = "https://api.groq.com/openai/v1/chat/completions"
        self.deepseek_url = "https://api.deepseek.com/v1/chat/completions"

    async def _call_groq(self, messages: list[dict]) -> str | None:
        """Groq API'ye istek gönder (birincil)"""
        if not settings.GROQ_API_KEY:
            logger.warning("GROQ_API_KEY ayarlanmamis, atlaniyor")
            return None

        try:
            async with httpx.AsyncClient(timeout=30) as client:
                response = await client.post(
                    self.groq_url,
                    headers={
                        "Authorization": f"Bearer {settings.GROQ_API_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "llama-3.3-70b-versatile",
                        "messages": messages,
                        "temperature": 0.3,
                        "max_tokens": 1024
                    }
                )
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]

        except Exception as e:
            logger.error(f"Groq API hatasi: {e}")
            return None

    async def _call_deepseek(self, messages: list[dict]) -> str | None:
        """DeepSeek API'ye istek gönder (yedek)"""
        if not settings.DEEPSEEK_API_KEY:
            logger.warning("DEEPSEEK_API_KEY ayarlanmamis, atlaniyor")
            return None

        try:
            async with httpx.AsyncClient(timeout=30) as client:
                response = await client.post(
                    self.deepseek_url,
                    headers={
                        "Authorization": f"Bearer {settings.DEEPSEEK_API_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "deepseek-chat",
                        "messages": messages,
                        "temperature": 0.3,
                        "max_tokens": 1024
                    }
                )
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]

        except Exception as e:
            logger.error(f"DeepSeek API hatasi: {e}")
            return None

    async def chat(self, user_message: str) -> str:
        """
        Kullanıcı mesajını işle.
        Önce Groq'u dene, başarısız olursa DeepSeek'e geç.
        """
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]

        # Groq'u dene (birincil)
        result = await self._call_groq(messages)
        if result:
            logger.info("LLM yaniti Groq'tan alindi")
            return result

        # DeepSeek'e geç (yedek)
        result = await self._call_deepseek(messages)
        if result:
            logger.info("LLM yaniti DeepSeek'ten alindi")
            return result

        # Her ikisi de başarısız
        logger.error("Tum LLM servisleri kullanilamiyor")
        return "Üzgünüm, şu anda AI servislerimizde bir sorun yaşıyoruz. Lütfen daha sonra tekrar deneyin."

    async def summarize_results(self, analysis_results: dict) -> str:
        """Analiz sonuçlarını Türkçe özetler"""
        results_text = json.dumps(analysis_results, ensure_ascii=False, indent=2)
        prompt = SUMMARY_PROMPT.format(results=results_text)

        messages = [
            {"role": "system", "content": "Sen bir telekomünikasyon uzmanısın. Analiz sonuçlarını müşteriye sade Türkçe ile açıkla."},
            {"role": "user", "content": prompt}
        ]

        result = await self._call_groq(messages)
        if result:
            return result

        result = await self._call_deepseek(messages)
        if result:
            return result

        # Fallback: basit özet oluştur
        return self._basic_summary(analysis_results)

    def _basic_summary(self, results: dict) -> str:
        """LLM kullanılamadığında basit bir özet üretir"""
        fiber = results.get("fiber", {})
        station = results.get("base_station", {})

        summary_parts = []

        if fiber.get("distance_m", -1) >= 0:
            dist = fiber["distance_m"]
            if fiber.get("available"):
                summary_parts.append(
                    f"Konumunuza en yakin fiber hat {dist:.0f} metre uzaklikta. "
                    f"Fiber baglanti uygun gorunuyor."
                )
            else:
                summary_parts.append(
                    f"En yakin fiber hat {dist:.0f} metre uzaklikta. "
                    f"Maalesef bu mesafe fiber baglanti icin uygun degil."
                )

        if station.get("distance_m", -1) >= 0:
            dist = station["distance_m"]
            signal = station.get("signal_strength", "Bilinmiyor")
            summary_parts.append(
                f"En yakin baz istasyonu {dist:.0f} metre uzaklikta. "
                f"Tahmini sinyal gücü: {signal}."
            )

        return " ".join(summary_parts) if summary_parts else "Analiz tamamlandi."

    def extract_address_from_response(self, llm_response: str) -> dict | None:
        """LLM yanıtından adres bilgisi çıkarmaya çalışır"""
        try:
            # JSON bloğu bul
            start = llm_response.find("{")
            end = llm_response.rfind("}") + 1
            if start >= 0 and end > start:
                json_str = llm_response[start:end]
                data = json.loads(json_str)
                if "address" in data:
                    return data
        except (json.JSONDecodeError, ValueError):
            pass

        return None


# Singleton instance
llm_service = LLMService()
