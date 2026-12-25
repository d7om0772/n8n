# تقرير التحقق: clip1 (17:00، explore)

**القرار: معتمد (approved)**

السبب: الحل ينطبق على نفس الأجهزة اللي يتكلم عنها المقطع، والخطوات من صفحات Microsoft. القصة منقولة كرواية، والسبب مذكور إنه ما تأكد.

## ردود على النقاط المرفوعة
- **Hibernate على أجهزة Modern Standby:** متوفر. Microsoft Learn تقول: "Modern standby PCs supporting Win32 apps must also support Hibernate". ومدونة Microsoft (نوفمبر 2026) تشرح كيف ينتقل الجهاز من Modern Standby إلى Hibernate، و TweakTown طبّقها على لابتوب Modern Standby. سطر InstantGo في صفحة الدعم يعارض هذا، بس "ممكن ما يتوفر على كل الأجهزة" باقي صحيح ومكانه الكابشن.
- **التفعيل:** الخطوة القديمة في السكربت ما تحل المشكلة. مربع Shutdown settings يضيف Hibernate لقائمة Start بس. اللي يظهره في قائمة الغطا هو الأمر powercfg /hibernate on من Terminal كمسؤول.
- **"نص صاحي":** مقبولة. TechSpot كتبت "only half asleep".
- **سبب التلف والقصة:** صياغتهم سليمة، ولا تنشال "ويقول" ولا "السبب ما تأكد".

## التعديلات (3)
1. "أما Hibernate فيحفظ شغلك على الـ SSD ويطفي تقريباً، بس يفتح أبطأ." ← "أما Hibernate فيحفظ شغلك ويطفي تقريباً، بس يفتح أبطأ."
2. "ما تلقى Hibernate؟ فعّله من Change settings." ← "ما تلقى Hibernate؟ شغّله بهذا الأمر من Terminal كمسؤول." والأمر مكتوب على الشاشة.
3. "وعند When I close the lid اختر Hibernate." ← "وعند When I close the lid اختر Hibernate، واحفظ." والشاشة فيها عمودين وزر Save changes.

الطول 73 كلمة (حوالي 32.2 ث).

## ملاحظات للإنتاج والكابشن
- الأمر على الشاشة بالحرف: `powercfg /hibernate on`. الصوت يقول "بهذا الأمر"، فلازم يبان من أول السطر لآخره.
- بدون اسم شركة اللابتوب، وبدون درجات حرارة، وبدون نار أو تهويل.
- للكابشن: مو كل لابتوب فيه Modern Standby، و Hibernate ممكن ما يتوفر على كل الأجهزة. والقصة رواية صاحب الجهاز.

**مصدر الكابشن:** المصدر: Microsoft و TechSpot
