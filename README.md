# Mohammed Yahya — AI Automation & Integration Specialist

الموقع الشخصي · صفحة واحدة · HTML/CSS/JS نقي بلا فريمورك.

**مباشر:** https://mmando123.github.io/mohamed-yahya-site/

---

## البنية

```
index.html      الموقع كامل (HTML + CSS + JS في ملف واحد)
build-og.py     يعيد بناء صورة المشاركة الاجتماعية
assets/
  me.jpg              الصورة الشخصية
  logo.png            الشعار
  og.jpg              صورة المشاركة (1200×630)
  hero-bg.jpg         خلفية تقنية
  project-clinic.png  نظام عيادات
  project-pos.jpg     نظام نقاط بيع ومخزون
  project-autocore.jpg نظام إدارة مراكز صيانة
  cv.pdf              ← ضع سيرتك هنا (زر التحميل مربوط عليه)
```

## تشغيل محلي

```bash
npx serve .
```

## التعديل

- **بيانات التواصل والروابط:** ابحث في `index.html` عن `201023210928` و `mohamednail891`.
- **إضافة مشروع:** انسخ أي `<article class="card proj">` داخل `#projects` وبدّل الصورة والنصوص.
- **الألوان:** كلها متغيّرات CSS في `:root` أعلى `<style>`.
- **صورة المشاركة:** عدّل `build-og.py` ثم `python build-og.py`
  (يحتاج `pip install pillow` وملف `assets/og-raw.png` الأصلي).

## ملاحظات

- الثيم الداكن/الفاتح يُحفظ في `localStorage`.
- نموذج التواصل يفتح واتساب برسالة جاهزة — الموقع ثابت بلا خادم،
  ونموذج يوهم بالإرسال ثم يبتلع الرسالة أسوأ من عدمه.
- الصور `loading="lazy"` ما عدا الصورة الشخصية (فوق الطيّة).
