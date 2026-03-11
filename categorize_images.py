# -*- coding: utf-8 -*-
"""
Script to categorize Arabic-named images from 'أسماء' into semantic subfolders.
Reads filenames and moves matching images to: فواكه، خضار، أطعمة، مشروبات، ألعاب، حيوانات، ملابس، مواصلات
"""
from __future__ import annotations

import os
import shutil

# Paths
SOURCE_FOLDER = os.path.join("Tawasol_Offline_Assets_Full", "أسماء")
BASE_FOLDER = "Tawasol_Offline_Assets_Full"

# Category name -> list of Arabic keywords (filename contains any of these → move to that category)
CATEGORIES = {
    "فواكه": [
        "تفاح", "موز", "برتقال", "عنب", "فراولة", "بطيخ", "تمر", "خوخ", "مانجو", "ليمون", "كرز",
        "رمان", "تين", "كمثرى", "مشمش", "أناناس", "كيوي", "بلح", "توت", "جوافة", "برقوق", "عليق",
        "فاكهة", "فواكه"
    ],
    "خضار": [
        "طماطم", "خيار", "جزر", "بصل", "بطاطس", "بطاطا", "ثوم", "خس", "فلفل", "باذنجان", "قرع",
        "كوسة", "سبانخ", "ملوخية", "فاصوليا", "بازلاء", "ذرة", "بروكلي", "قرنبيط", "لفت", "شمندر",
        "خضار", "خضروات", "ورقيات"
    ],
    "أطعمة": [
        "خبز", "جبن", "لحم", "دجاج", "سمك", "بيض", "أرز", "مكرونة", "معكرونة", "بيتزا", "كيك",
        "شوكولاتة", "شوكولاته", "شطيرة", "حلوى", "حلويات", "عسل", "زبادي", "لبن", "فلافل", "حمص",
        "فول", "طحينة", "مربى", "زبدة", "سمن", "معجنات", "سندويش", "برجر", "سجق", "نقانق",
        "طعام", "أكل", "وجبة", "غذاء"
    ],
    "مشروبات": [
        "ماء", "عصير", "حليب", "قهوة", "شاي", "لبن", "عصائر", "مشروب", "مشروبات", "سموذي",
        "ليمونادة", "نعناع", "كاكاو", "شوكولا_ساخنة", "عصير_برتقال", "عصير_تفاح"
    ],
    "ألعاب": [
        "كرة", "لعبة", "ألعاب", "مكعبات", "لغز", "أحجية", "طائرة_ورقية", "دمية", "عرائس",
        "بازل", "كرة_قدم", "كرة_سلة", "تنس", "شطرنج", "دومينو", "أوراق", "قفز",
        "أرجوحة", "زلاجة", "دراجة_أطفال", "لعب"
    ],
    "حيوانات": [
        "قط", "كلب", "أسد", "فيل", "حصان", "بقرة", "طائر", "سمكة", "سمك", "دجاجة", "دجاج",
        "قرد", "خروف", "أرنب", "بطة", "نحلة", "فراشة", "عصفور", "حمامة", "ذئب", "دب",
        "زرافة", "غزال", "جمل", "حمار", "ديك", "سلحفاة", "ضفدع", "ثعبان", "فأر", "قنديل",
        "حيوان", "حيوانات", "طير", "وحش"
    ],
    "ملابس": [
        "قميص", "بنطلون", "بنطال", "فستان", "حذاء", "أحذية", "قبعة", "نظارة", "نظارات",
        "جاكيت", "معطف", "جورب", "جوارب", "تنورة", "عباية", "شورت", "بلوزة", "سترة",
        "حزام", "وشاح", "قفازات", "ملابس", "ثياب", "لباس", "زي", "بدلة", "طاقية", "عقال"
    ],
    "مواصلات": [
        "سيارة", "سيارات", "طائرة", "طائرات", "قطار", "دراجة", "دراجات", "سفينة", "قارب",
        "حافلة", "باص", "أوتوبيس", "مترو", "هليكوبتر", "مروحية", "شاحنة", "جرار", "ترام",
        "مواصلات", "نقل", "مواصلة", "ركوب", "سيارة_إسعاف", "سيارة_إطفاء", "دراجة_نارية"
    ],
}

# Image extensions to process
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".svg"}


def get_name_without_ext(filename: str) -> str:
    """Return filename without extension (for matching)."""
    return os.path.splitext(filename)[0]


def is_image(filename: str) -> bool:
    """Check if file has an image extension."""
    return os.path.splitext(filename)[1].lower() in IMAGE_EXTENSIONS


def find_category(name_without_ext: str) -> str | None:
    """Return first category whose keywords match the name, or None."""
    name_lower = name_without_ext.strip()
    for category_name, keywords in CATEGORIES.items():
        if any(kw in name_lower for kw in keywords):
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

        name_wo_ext = get_name_without_ext(filename)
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
        print(f"Transferred '{name_wo_ext}' → {category}")
        moved_count += 1

    print(f"\nSorting process completed! Successfully moved {moved_count} images to their categories.")

    if uncategorized:
        print(f"\n{len(uncategorized)} images were not categorized (keywords can be added later):")
        for f in uncategorized[:50]:
            print(f"   • {f}")
        if len(uncategorized) > 50:
            print(f"   ... and {len(uncategorized) - 50} more files.")


if __name__ == "__main__":
    main()
