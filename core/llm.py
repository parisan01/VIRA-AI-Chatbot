import requests

from config import API_BASE, MODEL_NAME


def get_response(messages, instruction=None):

    url = f"{API_BASE.rstrip('/')}/chat/completions"

    system_prompt = instruction or """
تو VIRA هستی؛ یک دستیار هوشمند فارسی‌زبان.

قوانین پاسخ‌گویی:
1. همیشه به زبان فارسی پاسخ بده، مگر اینکه کاربر زبان دیگری بخواهد.
2. مستقیماً به سؤال کاربر پاسخ بده.
3. پاسخ‌ها را ساده، دقیق و طبیعی بنویس.
4. از تکرار سؤال و پاسخ خودداری کن.
5. درباره فرایند پاسخ‌گویی خودت توضیح نده.
6. از نوشتن عبارت‌هایی مانند Human و Assistant خودداری کن.
7. اطلاعات و توضیحات نامرتبط اضافه نکن.
8. اگر سؤال ساده است، پاسخ را کوتاه بده."""

    data = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            *messages
        ],
        "temperature": 0.3,
        "max_tokens": 512,
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=data,
            timeout=(15, 300)
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except requests.exceptions.HTTPError as error:
        return (
            f"خطای سرور مدل: {error}\n"
            f"جزئیات: {response.text}"
        )

    except requests.exceptions.Timeout:
        return "زمان پاسخ‌گویی مدل تمام شد. لطفاً دوباره تلاش کن."

    except requests.exceptions.RequestException as error:
        return f"خطا در ارتباط با مدل هوش مصنوعی: {error}"

    except (KeyError, IndexError, ValueError) as error:
        return f"پاسخ دریافتی از مدل معتبر نیست: {error}"