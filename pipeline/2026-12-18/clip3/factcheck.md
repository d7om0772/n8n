# تقرير التحقق: clip3 (Compiling shaders و Advanced Shader Delivery)

**القرار: معتمد (approved)**

**السبب:** الشرح ثابت من DirectX Developer Blog (2025): الشيدرز مسؤولة عن "lighting, texturing, physics"، و"specific to the game, GPU, and driver"، والتجهيز وقت اللعب "can cause stuttering". والخبر من Windows Experience Blog (9 ديسمبر 2026): ASD يجهّزها مسبقاً ويوصلها "at download time"، و"up to 10x faster on first launch" لألعاب زي Gears of War: E-Day و Forza Horizon 6، و"will soon expand beyond the Microsoft Store and XBOX PC app to the Epic Games Store and Steam". و"several minutes" بدون ASD من DirectX Blog (أكتوبر 2026). ما فيه أدوات طرف ثالث ولا شي يلمس مواضيع تيك توك الخطرة.

**النص:** 74 كلمة بعد التعديل (حوالي 32.7 ث). بدون CTA. آخر جملة خلاصة.

## التعديلات (3)
1. سطر 2: "كيف يرسم الإضاءة **والظلال**." ← "كيف يرسم الإضاءة **والخامات**." (المصدر يقول "lighting, texturing, physics"، والظلال مو مذكورة). عدّلت كمان الفكرة البصرية "ضوء، ظل" ← "ضوء، خامة".
2. سطر 4: "وإذا جهّزتها وسط اللعب **يصير** تقطيع." ← "وإذا جهّزتها وسط اللعب **ممكن يصير** تقطيع." (المصدر: "can cause stuttering"، مو دايماً).
3. سطر 6: "وحسب مايكروسوفت، أول تشغيل أسرع لين عشر مرات." ← "وحسب مايكروسوفت، أول تشغيل **في بعض الألعاب** أسرع لين عشر مرات." (الرقم لألعاب معيّنة: Gears of War: E-Day و Forza Horizon 6).

## ملاحظة للناشر (الكابشن)
- الشروط لو انذكرت: Windows 11 24H2 أو أحدث، وكروت RTX كلها، و AMD RDNA 1 لين RDNA 4، و Intel Arc B570 و B580، و Snapdragon X2 (DirectX Blog أكتوبر 2026).
- Steam و Epic "قريباً" بدون موعد. لا تكتب موعد.
- رقم Tom's Hardware (95%) ما انفتح، فلا ينكتب.

## مصدر الكابشن
المصدر: Microsoft (Windows Experience Blog و DirectX Developer Blog)
