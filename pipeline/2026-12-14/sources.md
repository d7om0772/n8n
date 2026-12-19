# مصادر دفعة 2026-12-14

## clip2 | prefetch-myth (20:00)

المصادر (كلها انفتحت وانقرت في 2026-12-14):
- **[MS-MYERS]** Microsoft Learn (أرشيف مدونات MSDN)، Ryan Myers: Misinformation and the The Prefetch Flag
  https://learn.microsoft.com/en-nz/archive/blogs/ryanmy/misinformation-and-the-the-prefetch-flag
- **[WL]** Windows Latest (26 أكتوبر 2026): Deleting Prefetch to speed up Windows actually made PCs slower, and a Microsoft developer explained why. اختبار على Windows 11، وينقل عن فريق Microsoft Incident Response.
  https://www.windowslatest.com/2026/10/26/microsoft-explains-why-deleting-prefetch-can-slow-down-windows-11-as-its-designed-to-speed-up-app-launches/
- **[SANS]** SANS Internet Storm Center: Forensic Value of Prefetch
  https://isc.sans.edu/diary/29168
- **[MS-PERF]** Microsoft Support: Tips to improve PC performance in Windows
  https://support.microsoft.com/en-us/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows
- **[MS-SENSE]** Microsoft Support: Manage drive space with Storage Sense
  https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/manage-drive-space-with-storage-sense
- **[TT]** دليل الطلب (مو ادعاء في المقطع): ‎@nodex2d في تيك توك، 1,482,077 مشاهدة (11/12)
  https://www.tiktok.com/@nodex2d/video/7718136402973576470

| الادعاء | الحكم | المصدر | ملاحظة |
|---|---|---|---|
| Prefetch يسجّل وش يحتاج البرنامج وقت يفتح ويجهّزه أسرع المرة الجاية | مؤكد | [MS-MYERS] + [WL] + [SANS] | MYERS: "it tracks what code pages are used by an application, and the next time that application loads, it loads those pages in advance". WL ينقل عن Microsoft IR: "designed to speed up the subsequent launch of applications" ومفعّل افتراضياً في ويندوز المكتبي |
| حذفه يخلي ويندوز يبنيه من جديد | مؤكد | [MS-MYERS] | "XP will just re-create that data anyways" |
| البرامج تفتح أبطأ شوي بعد الحذف | مؤكد (بصياغة "شوي") | [MS-MYERS] + [WL] | MYERS: "putting a temporary dent in your PC's performance". WL على Windows 11: تأخير بسيط في Word و Edge و Chrome، وواضح في البرامج الثقيلة والأجهزة الضعيفة. ما نقول "أبطأ بكثير" |
| ويندوز يحذف القديم بنفسه، وما يحتاج تنظيف | مؤكد | [WL] + [SANS] + [MS-MYERS] | Windows 8 وأحدث: 1,024 ملف بالكثير ويحذف الأقدم (WL عن Microsoft IR، و SANS). XP كان يقص فوق 128 (MYERS). الرقم ما ينذكر في المقطع |
| حجمه صغير وحذفه ما يوفر مساحة تذكر | مؤكد | [WL] | "deleting them doesn't free any meaningful space". القياس: حوالي 27MB و 13MB |
| الملفات المؤقتة تنمسح من Settings ← System ← Storage ← Temporary files | مؤكد | [MS-PERF] + [MS-SENSE] | "Select Start > Settings > System > Storage. Select Temporary files … then select Remove files." |
| برامج بدء التشغيل تبطّئ الجهاز وتنطفي من Task Manager | مؤكد | [MS-PERF] | "Apps that run at startup can slow boot time and increase background usage." و"Press Ctrl + Shift + Esc to open Task Manager. Select Startup apps" |
| النصيحة منتشرة | مؤكد | [TT] | دليل ترند، وما ينذكر اسم الحساب في المقطع |
