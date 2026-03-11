# -*- coding: utf-8 -*-
"""
Download Tawasol symbol images from API and save into Tawasol_Offline_Assets_Full by category.
"""
import os
import requests

API_URL = "https://globalsymbols.com/api/v1/labels/search"
BASE_FOLDER = "Tawasol_Offline_Assets_Full"

ARABIC_LETTERS = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"

CATEGORIES_AR = {
    "noun": "أسماء",
    "verb": "أفعال",
    "adjective": "صفات",
    "adverb": "ظروف",
    "preposition": "حروف_جر",
    "pronoun": "ضمائر",
    "conjunction": "أدوات_ربط",
    "interjection": "تعجب",
    "article": "أدوات_تعريف",
    "modifier": "معدلات"
}


def get_extension_from_url(url: str) -> str:
    """Extract image extension from URL (ignore query string). Default to 'png'."""
    path = url.split("?")[0]
    ext = path.rstrip("/").split(".")[-1].lower()
    return ext if ext in ("jpg", "jpeg", "png", "gif", "webp", "svg") else "png"


def main():
    os.makedirs(BASE_FOLDER, exist_ok=True)
    downloaded_ids = set()

    print("جاري تحميل المكتبة... قد يستغرق الأمر بضع دقائق.\n")

    for letter in ARABIC_LETTERS:
        print(f"البحث عن صور للحرف: {letter}")
        params = {
            "query": letter,
            "symbolset": "tawasol",
            "language": "ara",
            "limit": 100,
        }
        try:
            response = requests.get(API_URL, params=params, timeout=30)
        except requests.RequestException as e:
            print(f"  خطأ في الاتصال: {e}")
            continue

        if response.status_code != 200:
            print(f"  استجابة غير ناجحة: {response.status_code}")
            continue

        data = response.json()
        if not isinstance(data, list):
            continue

        for item in data:
            picto = item.get("picto")
            if not picto:
                continue

            picto_id = picto.get("id")
            if picto_id in downloaded_ids:
                continue
            downloaded_ids.add(picto_id)

            image_name = item.get("text", "بدون_اسم").replace("/", "-").replace("\\", "-")
            part_of_speech = picto.get("part_of_speech", "other")
            image_url = picto.get("image_url")

            folder_name = CATEGORIES_AR.get(part_of_speech, "أخرى")
            category_path = os.path.join(BASE_FOLDER, folder_name)
            os.makedirs(category_path, exist_ok=True)

            if not image_url:
                continue

            file_extension = get_extension_from_url(image_url)
            final_path = os.path.join(category_path, f"{image_name}.{file_extension}")

            try:
                img_response = requests.get(image_url, timeout=30)
                img_response.raise_for_status()
                with open(final_path, "wb") as f:
                    f.write(img_response.content)
                print(f"تم الحفظ: {folder_name} / {image_name}.{file_extension}")
            except Exception as e:
                print(f"فشل التحميل {image_name}: {e}")

    print(f"\nاكتمل التحميل! تم تحميل {len(downloaded_ids)} صورة فريدة إلى {BASE_FOLDER}.")


if __name__ == "__main__":
    main()