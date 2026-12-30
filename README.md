# arabic-human-writing

صياغة عربية بشرية بلا فواصل والتنوين على آخر حرف.

| المهارة | الاستخدام |
| --- | --- |
| legal-drafting | العقود والإنذارات والخطابات |
| whatsapp-messages | رسائل الواتساب |
| social-posts | منشورات التواصل |
| marketing-copy | الإعلانات وصفحات البيع |
| humanize-review | تنقيح نص جاهز |

## التثبيت

**على claude.ai:** ارفع ملف المهارة من مجلد `dist` في إعدادات المهارات. كل ملف مستقل.

**في Claude Code** من داخل مجلد المشروع:

```
/plugin marketplace add ./
/plugin install arabic-human-writing@arabic-writing-market
```

## التطوير
عدّل القواعد المشتركة في `shared` ثم شغّل:

```
python3 scripts/build.py
python3 -m unittest discover tests
claude plugin validate .
```

## مصدر الفكرة
استفدنا من طريقة التنظيم والأفكار في blader/humanizer وalikwan/humanizer-arabic وderabia/humanizer-pro وkarem505/arabic-humanizer. النصوص هنا مكتوبة من جديد.

المهارة القانونية لا تغني عن مراجعة محام مختص.
