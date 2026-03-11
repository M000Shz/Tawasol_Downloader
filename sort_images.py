# -*- coding: utf-8 -*-
"""
Sort images from 'أسماء' into semantic subfolders by matching filenames to category keywords.
"""
from __future__ import annotations

import os
import shutil

SOURCE_FOLDER = os.path.join("Tawasol_Offline_Assets_Full", "أسماء")
BASE_FOLDER = "Tawasol_Offline_Assets_Full"

CATEGORIES = {
    "فواكه": ["تفاح", "موز", "برتقال", "عنب", "فراولة", "بطيخ", "تمر", "خوخ", "مانجو", "ليمون", "كرز"],
    "خضار": ["طماطم", "خيار", "جزر", "بصل", "بطاطس", "ثوم", "خس", "فلفل", "باذنجان", "قرع"],
    "مشروبات": ["ماء", "عصير", "حليب", "قهوة", "شاي"],
    "أطعمة": ["خبز", "جبن", "لحم", "دجاج", "سمك", "بيض", "أرز", "مكرونة", "بيتزا", "كيك", "شوكولاتة", "شطيرة", "حلوى"],
    "حيوانات": ["قط", "كلب", "أسد", "فيل", "حصان", "بقرة", "طائر", "سمكة", "دجاجة", "قرد", "خروف", "أرنب", "بطة"],
    "مواصلات": ["سيارة", "طائرة", "قطار", "دراجة", "سفينة", "قارب", "حافلة", "باص"],
    "ألعاب": ["كرة", "لعبة", "مكعبات", "لغز", "طائرة_ورقية", "دمية"],
    "ملابس": ["قميص", "بنطلون", "فستان", "حذاء", "قبعة", "نظارة", "جاكيت", "معطف", "جورب", "تنورة"],
    "أماكن": ["مدرسة", "مستشفى", "بيت", "منزل", "حديقة", "مسجد", "مطار", "مطعم", "سوق", "شارع"],
    "أدوات_منزلية": ["كرسي", "طاولة", "سرير", "باب", "نافذة", "تلفاز", "ثلاجة", "غسالة", "مكيف", "ملعقة", "شوكة", "صحن", "كوب"],
}

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".svg"}


def is_image(filename: str) -> bool:
    """Check if file has an image extension."""
    return os.path.splitext(filename)[1].lower() in IMAGE_EXTENSIONS


def find_category(name_without_ext: str) -> str | None:
    """Return first category whose keywords match the name, or None."""
    name_clean = name_without_ext.strip()
    for category_name, keywords in CATEGORIES.items():
        if any(kw in name_clean for kw in keywords):
            return category_name
    return None


def main():
    if not os.path.isdir(SOURCE_FOLDER):
        print("المجلد غير موجود:", SOURCE_FOLDER)
        return

    moved_count = 0
    uncategorized = []

    for filename in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, filename)
        if not os.path.isfile(file_path):
            continue
        if not is_image(filename):
            continue

        name_wo_ext = os.path.splitext(filename)[0]
        category = find_category(name_wo_ext)

        if category is None:
            uncategorized.append(filename)
            continue

        target_dir = os.path.join(BASE_FOLDER, category)
        os.makedirs(target_dir, exist_ok=True)
        target_path = os.path.join(target_dir, filename)

        if os.path.exists(target_path):
            base, ext = os.path.splitext(filename)
            n = 1
            while os.path.exists(target_path):
                target_path = os.path.join(target_dir, f"{base}_{n}{ext}")
                n += 1

        shutil.move(file_path, target_path)
        print(f"تم نقل '{name_wo_ext}' → {category}")
        moved_count += 1

    print(f"\nاكتمل الفرز! تم نقل {moved_count} صورة إلى تصنيفاتها.")

    if uncategorized:
        print(f"\nلم تُصنّف {len(uncategorized)} صورة:")
        for f in uncategorized[:50]:
            print(f"   • {f}")
        if len(uncategorized) > 50:
            print(f"   ... و {len(uncategorized) - 50} ملفاً آخر.")


if __name__ == "__main__":
    main()
