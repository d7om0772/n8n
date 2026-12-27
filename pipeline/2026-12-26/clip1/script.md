# clip1 (17:00، explore): لابتوبك المقفول ممكن يكون صاحي (مجال جديد: لابتوبات)

القصة سطر واحد دليل وبعدها الحل. اسم الشركة المصنعة للابتوب ما ينذكر. اللابتوب الزجاجي والمفتاح بين Sleep و Hibernate هم أبطال اللقطات. بدون درجات حرارة.

## الهوكات
| # | الصيغة | الهوك | وضوح | فضول | صلة | المجموع |
|---|---|---|---|---|---|---|
| A | ادعاء يكسر معتقد | لابتوبك المقفول؟ ممكن يكون صاحي. | 9 | 9 | 9 | 27 |
| B | مشكلة طارئة | لابتوبك المقفول يسخن داخل الشنطة؟ | 9 | 7 | 8 | 24 |
| C | اتهام لطيف | تقفل لابتوبك وتنام، وهو ما ينام. | 8 | 8 | 8 | 24 |

**المختار: A.** يكسر معتقد "قفلت الغطا يعني طفى" من أول ثانية، وقصير، ويختلف عن صيغة clip2.

## السكربت
| # | الجملة المنطوقة | النص على الشاشة | الفكرة البصرية | المدة |
|---|---|---|---|---|
| 1 | لابتوبك المقفول؟ ممكن يكون صاحي. | لابتوبك صاحي؟ | لابتوب زجاجي في المنتصف ينقفل غطاه وعليه هلال نوم، ونبضة برتقالية تبان من داخله | 2.2 |
| 2 | واحد قفل لابتوب القيمنق ونام، ويقول صحى ولقى أزراره ذايبة. | يقول: أزراره ذابت | كيبورد زجاجي وأزراره في المنتصف تتعوج، وسطر صغير: حسب صاحب الجهاز | 4.3 |
| 3 | السبب ما تأكد، بس المشتبه الأول وضع Modern Standby. | المشتبه: Modern Standby | عدسة تقرّب على المعالج، وشارة: السبب ما تأكد | 3.9 |
| 4 | يخلي الجهاز نص صاحي، وممكن يشتغل بالخلفية وهو مقفول. | نص صاحي | الغطا يصير شفاف، ومعالج مكتوب عليه CPU ينبض ومهمة خلفية تدور | 3.9 |
| 5 | أما Hibernate فيحفظ شغلك ويطفي تقريباً، بس يفتح أبطأ. | Hibernate: يحفظ ويطفي | ملفات تنزل لقطعة تخزين والنبضة تنطفي، وشارة: يفتح أبطأ | 4.0 |
| 6 | من Control Panel ادخل Power Options، واضغط Choose what closing the lid does. | Control Panel ← Power Options | 3 خطوات زجاجية: Control Panel ← Power Options ← Choose what closing the lid does | 5.7 |
| 7 | ما تلقى Hibernate؟ شغّله بهذا الأمر من Terminal كمسؤول. | powercfg /hibernate on | نافذة Terminal زجاجية في المنتصف والأمر ينكتب فيها حرف حرف: powercfg /hibernate on، وتحتها صغير: Run as administrator. لازم الأمر يبقى واضح طول السطر | 3.9 |
| 8 | وعند When I close the lid اختر Hibernate، واحفظ. | اختر Hibernate ثم Save changes | قائمة When I close the lid وفيها عمودين On battery و Plugged in، والاثنين على Hibernate مضيء بالبرتقالي، وزر Save changes ينضغط، والنبضة طافية | 3.9 |

## الحقائق للتحقق
1. قصة الأزرار: رواية صاحب لابتوب قيمنق (موديل 2022) إنه قفله ونام ولقى أزرار متعوجة/ذايبة. المصدر: TechSpot 115077، و TweakTown 115416، و Wccftech.
2. السبب ما تأكد، و Modern Standby هو المشتبه الأول فقط (TechSpot: Nobody has pinned down the cause yet, but the main suspect is Modern Standby).
3. Modern Standby: قفل الغطا ما يطفي الجهاز بالكامل، والنظام يقدر يصحى لمهام بالخلفية. Microsoft Learn: modern-standby. مو كل لابتوب فيه هذا الوضع (powercfg /a).
4. Hibernate يحفظ الشغل على التخزين ويستهلك تقريباً ولا طاقة، ويفتح أبطأ. مدونة Microsoft 4572688 وصفحة Microsoft Support.
5. المسار: Control Panel ← Power Options ← Choose what closing the lid does ← When I close the lid ← Hibernate. صفحة Microsoft Support: shut-down-sleep-or-hibernate-your-pc.
6. لو Hibernate مو ظاهر في قائمة الغطا: الأمر powercfg /hibernate on من Terminal كمسؤول (Microsoft Learn: disable-and-re-enable-hibernation). مربع Hibernate في Shutdown settings يضيفه لقائمة Start بس. الخيار ممكن ما يتوفر على كل الأجهزة (للكابشن).

words: 73
est_seconds: 32.2
