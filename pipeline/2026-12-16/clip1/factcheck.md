# تقرير التحقق: clip1 (SSD health، شيّك عمر قرصك من ويندوز 11) - بديل

## القرار: معتمد

**السبب:** كل الادعاءات اللي بقت ثابتة بمصدر انفتح وانقرأ (Microsoft Support وMicrosoft Tech Community وWindows Central وTom's Hardware وSanDisk). النصيحة آمنة: قراءة معلومات من الإعدادات بس، بدون BIOS ولا تعديل ولا مسح بيانات، وفيها نصيحة النسخة الاحتياطية من مايكروسوفت نفسها.

**سياسات تيك توك:** الموضوع ما هو من المواضيع الخطرة. قصة Antigravity خلل في برنامج رسمي من Google وانصلح بتحديث رسمي، وما فيه "فيروس" ولا "برنامج خبيث" ولا "اختراق" ولا تحميل غير رسمي. الرسومات المقترحة بدون جمجمة أو تحذير مرعب. ما فيه كلمات طُعم.

### نقاط موظف السكربت
| النقطة | الحكم | المصدر |
|---|---|---|
| مسار الإعدادات (Settings > System > Storage > Advanced storage settings > Disks & volumes > Properties) | مؤكد | Microsoft Support (نص ويندوز 11 حرفياً) + Windows Central |
| اسم "Drive health" | مؤكد من مصدر ثانوي | صفحة مايكروسوفت ما تسمي العنوان (تقول "disk health attributes")، بس Windows Central يقول "under the \"Drive health\" section" مع لقطة شاشة من الإعدادات. اللقطات 6 و9 ما تغيرت |
| الخصائص الثلاث | مؤكد | Microsoft Support: "three disk health attributes": Estimated remaining life وAvailable spare وTemperature، وشرحها يطابق الترجمة في الصوت |
| نصيحة النسخة الاحتياطية | مؤكد | Microsoft Support: "We strongly recommend you pay attention to this message. Back up your data" |
| الفحص على NVMe بس | مؤكد | Microsoft Support: "Windows only monitors NVM SSD and not SATA SSD or hard disk drives (HDD)" |
| أرقام Tom's Hardware عن Antigravity | مؤكد مع تعديل بسيط | "The first report claimed the tool wrote 287GB in around three and a half hours". أضفنا "حوالي". الإصلاح: App v2.40.1 (14 ديسمبر) وCLI v1.5.31 (15 ديسمبر). ادعاء 20% بلاغ ثاني منفصل، وهو مو منطوق |
| "عمر الـ SSD بالكتابة مو بالسنين" | مصحّح | مايكروسوفت تقول: "Each flash memory cell can only be written so many times" و"Generally, reads do not wear out NAND flash". بس SanDisk تقول "most SSDs will last anywhere from 5 to 10 years"، فنفي السنين بشكل كامل ما يثبت. الجملة صارت عن حد الكتابة بس |

## التعديلات (قبل ← بعد)
1. **voice.txt سطر 2 + script.md لقطة 2:** "تدري ليش يهم؟ لأن عمره بالكتابة عليه، مو بالسنين." ← "تدري ليش يهم؟ لأن عمره يخلص بالكتابة عليه، كل خلية لها حد." (Microsoft Tech Community + SanDisk)
2. **script.md لقطة 2 (النص على الشاشة):** "العمر بالكتابة" ← "الكتابة تستهلكه" (بنفس المعنى المصحّح). ومدة اللقطة من 4.5 ث إلى 5 ث.
3. **voice.txt سطر 3 + script.md لقطة 3:** "في ثلاث ساعات ونص" ← "في حوالي ثلاث ساعات ونص" (Tom's Hardware: "around three and a half hours").

تحديث عدد الكلمات في script.md: من 118 إلى 122 (حوالي 55.5 ث، تحت حد 60). وانضافت "ملاحظة التحقق" في آخر script.md.

## ملاحظات للإنتاج والنشر
- النص على الشاشة "287GB / 3.5h" مقبول، والصوت فيه "حسب بلاغ" و"حوالي".
- أرقام لوح Drive health لازم تبقى معلّمة "مثال" زي ما السكربت يقول.
- لا تكتب "أكلت 20% من عمر القرص" في الكابشن: هذا بلاغ ثاني منفصل.
- لو احتاج الكابشن اسم الأداة: "Google Antigravity"، وصياغة "خلل وانصلح بتحديث".

## مصدر الكابشن
المصدر: Microsoft Support و Tom's Hardware
