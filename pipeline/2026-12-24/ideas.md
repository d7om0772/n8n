# أفكار دفعة 2026-12-24

> موظف الفكرة، رصد 2026-12-23 مساءً (الرياض). بدون Apify.
> **أسبوع وصفة AMD** (docs/strategy.md قسم 9، ممدد لين 12-28): clip1 و clip2 = `explore`، و clip3 = `amd-recipe`.
> **اختبارات الاستكشاف اللي قبل (ما تنعاد):** هوك "اتهام لطيف" (12-19 clip1)، وهوك "رقم صادم" (12-19 clip2)، وهوك "نهي مباشر" (12-23 clip1)، وشكل "قبل وبعد" (12-23 clip2).
> **عدّاد الوصفة:** NVIDIA ضد AMD = 1 (12-19)، و AMD ضد AMD = 1 (12-23)، و **Intel ضد AMD = 1 مع هالدفعة**.
> **وش اشتغل:** Schedulin، و WebSearch، وصفحات VideoCardz و Tom's Hardware و PCGH و ComputerBase و Club386 و TheFPSReview و Windows Latest و AMD و NVIDIA.
> **وش تعطل:** صفحات MSI و Gigabyte و Intel الرسمية ترجع 403، و TechPowerUp رجّع فحص bot. و WebSearch ما رجّع اختبار معالجات مكتبية Intel ضد AMD في آخر 60 يوم.

## الملخص

| المقطع | الوقت | الوسم | العنوان | الركيزة | الدرجة | الاختبار |
|---|---|---|---|---|---|---|
| clip1 | 17:00 | explore | يوتيوب يعيد نفس اللقطة والصوت ماشي؟ 3 علامات إنه تعريف AMD | مشكلة وحل | 7.9 (ط7 ت9 م8) | شكل "تشخيص بثلاث علامات" |
| clip2 | 20:00 | explore | كرت 2021 رجع للسوق جديد… وما يستاهل (RTX 3070 Ti) | أخبار هاردوير مشروحة | 8.0 (ط8 ت9 م7) | هوك "الحكم أول" |
| clip3 | 23:00 | amd-recipe | Intel ضعيف بالأجهزة المحمولة؟ Arc G3 Extreme ضد Ryzen Z2 Extreme | قرار شراء (الوصفة) | 7.2 (ط6 ت8 م8) | الوصفة: Intel ضد AMD (أول مرة) |

**تنبيه للسكربت:** clip1 فيه خلل عند AMD، و clip3 فيه AMD الأبطأ. خلّ اللغة محايدة في الاثنين، وبدون "AMD سيئة" أو "تعريفات AMD خربانة". وفي clip2 لا تسوي مقارنة طرفين ولا خرافة (ممنوعة في explore): الموضوع كرت واحد، والـ RTX 5060 مرجع لرقم الطاقة بس.

## أداء حسابنا (Schedulin، 2026-12-09 إلى 2026-12-24، حسابات تيربو بس)
- **المجموع:** انستقرام 22,281 ظهور و295 إعجاب و23 تعليق. تيك توك 15,888 ظهور و391 إعجاب و37 تعليق و96 مشاركة.
- **أعلى ظهور:** RTX 5070 ضد RX 9070 تيك توك **7,426** وانستقرام 3,060. و UEFI تيك توك **2,919** (كان 1,957 يوم 12-22، يعني لسا يكبر) وانستقرام 2,041. ووصفة 12-19 تيك توك 1,094 وانستقرام 1,517. و8GB VRAM تيك توك 1,071 وانستقرام 1,366. وأسعار الكروت تيك توك 634.
- **الأضعف على تيك توك:** Power mode 181، و shaders 178.
- **الدرس:** اللي يمس قطعة عند المشاهد باسمها (كرت أو ويندوز) يمشي. عشان كذا clip1 يذكر Radeon، و clip2 يذكر موديل واحد يعرفه الكل.

---

## clip1 (17:00): يوتيوب يعيد نفس اللقطة والصوت ماشي؟ 3 علامات إنه تعريف AMD

- **الوسم:** explore
- **الاختبار:** شكل جديد: **"تشخيص بثلاث علامات"** (ثلاث بطاقات تتأشر وحدة وحدة: الصوت ماشي ✓، كرتك Radeon ✓، تعريفك 26.12.1 ✓، وبعدها الحل). كل مقاطع "مشكلة وحل" السابقة تبدأ بمسار أزرار على طول. الهوك "مشكلة طارئة" العادي، فالمتغير الوحيد هو الشكل.
- **الركيزة:** مشكلة وحل
- **الدرجات:** ط7 ت9 م8 = **7.9** (كانت #1 في الاحتياط). الطلب 7 مو أعلى، لأن المتأثرين أصحاب Radeon بس.
- **الدليل:**
  - **الجديد من يوم انحطت في البنك: AMD ردّت.** VideoCardz (2026-12-20، انفتح): https://videocardz.com/newz/amd-investigates-video-playback-issues-affecting-its-latest-radeon-driver : ممثل AMD في Reddit (AMD_Vik) أكد إن مختبِر في برنامج Vanguard بكرت RDNA 3 شاف نفس التكرار في Firefox، والفرق التقنية تتابعه.
  - Club386 (21/12، انفتح): https://www.club386.com/amd-software-adrenalin-edition-26-11-2-video-bug/ : المشكلة "p1'd internally"، وما فيه موعد لإصلاح.
  - TheFPSReview (2026-12-21، انفتح): https://www.thefpsreview.com/2026/12/21/amds-adrenalin-26-12-1-driver-is-making-videos-stutter-and-loop-on-some-radeon-cards-and-amd-says-a-vanguard-tester-saw-it-too/ : "The most reliable fix reported so far is rolling back to Adrenalin 26.11.2, released November 18".
  - **الرسمي (انفتح اليوم):** ملاحظات 26.12.1: https://www.amd.com/en/resources/support-articles/release-notes/RN-RAD-WIN-26-12-1.html . المشكلة **مو مذكورة** في Known Issues، وفيها: "When downgrading to a previous version… it is recommended to use the AMD Cleanup Utility". وصفحة التعريفات السابقة فيها 26.11.2 WHQL بتاريخ 2026-11-18 (مثال RX 7800 XT): https://www.amd.com/en/support/downloads/previous-drivers.html/graphics/radeon-rx/radeon-rx-7000-series/amd-radeon-rx-7800-xt.html . وصفحة الأداة: https://www.amd.com/en/resources/support-articles/faqs/GPU-601.html .
  - **ما فيه إصلاح لين اليوم:** صفحة التعريف الحالي لسا 26.12.1 (2026-12-16): https://www.amd.com/en/support/downloads/drivers.html/graphics/radeon-rx/radeon-rx-7000-series/amd-radeon-rx-7800-xt.html ، وصفحة ملاحظات 26.12.2 ما هي موجودة (404).
  - تغطية ثانية من نتائج البحث: Notebookcheck و TechPowerUp و Guru3D و Wccftech و TweakTown.
- **الزاوية:** الواحد يحسبه النت أو المتصفح أو الكرت خرب. ثلاث علامات تقول لك في ثواني إنه التعريف، والحل ترجع نسخة وحدة.
- **نقاط لازم تنقال (2–3):**
  1. العلامات: الصورة تعيد نفس الثانية والصوت مكمّل، وكرتك Radeon (أغلب التقارير RX 7000 وبعض RX 6000)، وتعريفك 26.12.1.
  2. الحل: ارجع لتعريف 26.11.2 من موقع AMD، وامسح الحالي بـ AMD Cleanup Utility قبل.
  3. ما تبي ترجع؟ اطفِ Hardware acceleration من إعدادات المتصفح لين ينزل الإصلاح (المعالج يشتغل أكثر).
- **منع التكرار:** مقطع 12-23 clip2 عن **أداء** التعريفات (قبل وبعد)، وهذا عن **خلل عرض فيديو** وحله. لا تذكر فيه أرقام فريمات.
- **حقائق يثبتها موظف التحقق:**
  - **أول شي:** هل نزل 26.12.2 أو hotfix وقت التحقق؟ لو نزل، الحل يصير "حدّث" بدل "ارجع"، وقل للمنسق.
  - الصياغة: "AMD تحقق فيها" أو "ممثل AMD أكد إنهم يتابعونها". **لا تقول** إن AMD أكدت الخلل رسمياً في ملاحظات التعريف. وانتبه: Club386 يقول AMD "reproduced"، و VideoCardz و TheFPSReview يقولون إن مختبِر واحد شافها وغيره ما قدر يعيدها. خذ بالأدق (مختبِر واحد).
  - الموديلات: RX 7900 XTX و7900 GRE و7800 XT و7700 XT و7600 XT و7600، و RX 6750 XT. تقارير RX 9000 من Club386 بس، فلا تنقال.
  - الرجوع لـ 26.11.2 و AMD Cleanup Utility (توصية AMD عند الرجوع).
  - إطفاء Hardware acceleration يوقف التكرار ويزيد شغل المعالج (TheFPSReview).
  - وين يشوف المستخدم رقم التعريف في AMD Software (اسم الصفحة بالضبط من AMD، ما فتحتها).
  - **ممنوع** ذكر تبديل ملفات DLL (حل غير رسمي).
- **فكرة بصرية:** نافذة فيديو زجاجية تعيد نفس الإطار (حلقة) وتحتها موجة صوت ماشية بدون توقف. بعدها 3 بطاقات تتأشر، وبعدها شريط نسخ: 26.12.1 يرجع لـ 26.11.2. بدون شعار يوتيوب ولا AMD.

---

## clip2 (20:00): كرت 2021 رجع للسوق جديد… وما يستاهل (RTX 3070 Ti)

- **الوسم:** explore
- **الاختبار:** صيغة هوك **"الحكم أول"**: نقول الحكم في أول جملة وبعدها السبب (مثال: "كرت 2021 رجع جديد، وما يستاهل."). صيغة "حكم" من strategy.md قسم 5 ما استخدمناها كهوك. الشكل والركيزة عاديين، فالمتغير الوحيد هو الهوك. **لا تبدأ بـ "لا تشتري"** (هوك النهي اختبار 12-23)، ولا برقم صادم (اختبار 12-19).
- **الركيزة:** أخبار هاردوير مشروحة
- **الدرجات:** ط8 ت9 م7 = **8.0** (أعلى فكرة اليوم، فتاخذ 20:00)
- **الدليل:**
  - VideoCardz (2026-12-18، انفتح): https://videocardz.com/newz/geforce-rtx-3070-ti-officially-returns-uses-repurposed-rtx-3080-ti-gpu : Gainward ترجع تبيعه في الصين بـ 3,648 يوان (544 دولار)، بين RTX 5060 (529) و RTX 5060 Ti 8GB (589). 8GB ذاكرة، و320 واط، ونزل أول مرة في يونيو 2021 بـ 599.
  - **ليش الحين غير 12-23** (كان مستبعد لأنه الصين بس): Gigabyte مدرجته في مواقعها العالمية (VideoCardz، 2026-12-19، انفتح): https://videocardz.com/newz/gigabyte-officially-relaunches-geforce-rtx-3070-ti-gaming-oc-with-ga102-gpu ، و MSI بكرتين 320 واط، ومتاجر ألمانية تعرضه بـ 620 و664.90 يورو بدون تأكيد توفر (VideoCardz، 2026-12-21، انفتح): https://videocardz.com/newz/msi-lists-new-geforce-rtx-3070-ti-ventus-plus-cards-based-on-ga102-gpu .
  - PCGH (2026-12-21، انفتح): https://www.pcgameshardware.de/Geforce-RTX-3070-Ti-Grafikkarte-277502/Specials/noch-gut-RTX-3070-Ti-vs-RTX-5060-Stromverbrauch-Einschaetzung-1562995/ : أداؤه المتوقع بين RTX 5060 و RTX 5060 Ti 8GB، "bei annähernd doppelter Leistungsaufnahme" (قرابة ضعف الاستهلاك)، وبدون Frame Generation، والخلاصة: "Unser Rat: Finger weg".
  - **الرسمي (انفتح):** NVIDIA RTX 5060 = 145 واط و RTX 5060 Ti = 180 واط: https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5060-family/ ، و RTX 3070 Ti الأصلي = 290 واط: https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3070-3070ti/ .
  - **السبب:** تقرير (مو مؤكد من NVIDIA) إنها خفّضت توزيع الكروت 20–30% (انفتح): https://videocardz.com/newz/nvidia-reportedly-cuts-gaming-gpu-supply-by-another-20-30-for-q4 .
  - تغطية ثانية: TheFPSReview (2026-12-21، انفتح): https://www.thefpsreview.com/2026/12/21/nvidias-rtx-3070-ti-returns-with-a-bigger-older-gpu-inside-and-a-european-price-above-its-2021-launch/ ، ومن نتائج البحث Guru3D و Wccftech و TweakTown و TechPowerUp و Digital Trends.
  - **من حسابنا:** مقاطع الكروت أعلى ظهور تيك توك عندنا (7,426 و1,094 و1,071).
- **الزاوية:** الكروت شحّت لدرجة إن كرت عمره 5 سنين رجع ينباع جديد. شكله فرصة، بس ياكل كهرب أكثر من ضعف RTX 5060، وفيه نفس الـ 8GB، وبدون Frame Generation.
- **نقاط لازم تنقال (2–3):**
  1. الخبر: RTX 3070 Ti (نزل 2021) رجع جديد، بدأ في الصين، و MSI و Gigabyte حطوه في مواقعهم. NVIDIA ما أكدت توفره برا الصين.
  2. الأرقام: 320 واط ضد 145 للـ RTX 5060، ونفس الـ 8GB، وبدون Frame Generation.
  3. الخلاصة: بسعر قريب من RTX 5060 ما يستاهل. الأحدث يعطيك أداء قريب بنص الكهرب.
- **الأسعار:** سعرين بالكثير، والأفضل سعر الصين (544 ضد 529 دولار) لأنه من نفس السوق ونفس المصدر. لا تخلط اليورو بالدولار، ولا تحوّل للريال.
- **منع التكرار:** مقطع أسعار الكروت (12-19) عن سبب الغلا (الذاكرة)، و8GB VRAM (12-17) عن كفاية الذاكرة. هذا خبر منتج واحد رجع. الـ 8GB تنذكر بكلمة وحدة بس.
- **حقائق يثبتها موظف التحقق:**
  - 320 واط رقم الشركات (Gainward و MSI حسب VideoCardz). صفحات MSI و Gigabyte ترجع 403 من عندنا، فجرب مصدر ثاني (Guru3D أو Wccftech).
  - 145 واط من صفحة NVIDIA، والنسبة 320/145 = 2.2 ("أكثر من الضعف" صحيحة ضد RTX 5060).
  - الأداء **تقدير** من PCGH مو اختبار للكرت الجديد ("noch keine der neuen Ti-Karten auf dem PCGH-Teststand")، فالصياغة "أداؤه المتوقع قريب من RTX 5060".
  - Frame Generation: ما يدعمه RTX 30 رسمياً (NVIDIA DLSS: https://www.nvidia.com/en-us/geforce/technologies/dlss/ ).
  - "NVIDIA ما أكدت التوفر برا الصين" (VideoCardz 19/12)، وهل تغيّر شي وقت التحقق. ولا تقول إنه متوفر في السعودية.
  - سبب الرجوع "حسب التقارير"، وتخفيض 20–30% مو مؤكد من NVIDIA.
- **فكرة بصرية:** كرت زجاجي عليه "2021" يطلع من صندوق ويلف التاريخ لـ 2026. بعدها عمودين طاقة (320 ضد 145) والأول يتعدى الثاني بأكثر من الضعف، وبعدها ختم الحكم.

---

## clip3 (23:00): Intel ضعيف بالأجهزة المحمولة؟ Arc G3 Extreme ضد Ryzen Z2 Extreme

- **الوسم:** amd-recipe
- **الركيزة:** قرار شراء (الوصفة)
- **الدرجات:** ط6 ت8 م8 = **7.2**
- **ليش مو الأعلى درجة:** RX 9070 XT ضد RTX 5070 Ti درجته 7.4، بس ما ينفع اليوم. البنك مانعه بنفس يوم مقطع تعريفات (clip1 عن تعريف Radeon)، ونفس الكرتين كانوا في clip2 أمس (12-23)، ومع clip2 يصير اليوم 3 مقاطع كروت. فهذي أعلى فكرة **تنفع اليوم**، والثانية محفوظة لـ 12-25 أو بعده.
- **نقطة الضعف (بصراحة):** ما عندنا أي رقم من حسابنا عن الأجهزة المحمولة، وجمهورها أصغر من جمهور الكروت. اللي يعوض: الشركتين نفسهم لهم جمهور كبير، وأول Intel ضد AMD في التجربة.

### شروط الوصفة (strategy.md قسم 9)
| الشرط | كيف تحقق |
|---|---|
| طرفين لهم جمهور | Intel (Arc G3 Extreme في Acer Predator Atlas 8) ضد AMD (Ryzen Z2 Extreme في Lenovo Legion Go 2، و Ryzen AI Z2 Extreme في ROG Xbox Ally X) |
| خرافة بكلام الناس | "Intel ضعيف بالأجهزة المحمولة". أصلها حقيقي: أول جهاز MSI Claw بمعالج Intel "failed to keep pace with the performance of AMD Ryzen Z1 Extreme devices" (Windows Central، انفتح): https://www.windowscentral.com/gaming/pc-gaming/msi-claw-8-ai-plus-review |
| اختبار في آخر 60 يوم | Tom's Hardware، مراجعة Acer Predator Atlas 8، **2026-12-18** (عمرها 6 أيام، انفتح): https://www.tomshardware.com/video-games/handheld-gaming/acer-predator-atlas-8-review-the-best-priced-arc-g3-extreme-handheld-yet-but-still-pricey |
| رقم يقلب المتوقع | Cyberpunk 2077 على 1200p: Intel **على البطارية 49 فريم**، و AMD **على الكهرب 46** (ROG Xbox Ally X) و34 (Legion Go 2). يعني Intel بدون شاحن أسرع من AMD بالشاحن |
| ميزة للطرف الثاني | السعر: ROG Xbox Ally X بـ 999.99 دولار ضد 1,449.99 (فرق 450)، و Tom's يسميه "a solid choice". وكمان Legion Go 2 شاشته OLED، و Atlas 8 شاشته IPS "merely average" |
| حكم مشروط | تبي أعلى فريمات في جهاز محمول؟ Intel. تبي توفر 450 دولار وتلعب مرتاح؟ AMD |

- **أرقام ثانية من نفس الاختبار (1200p، للاختيار):** Cyberpunk على الكهرب 54 ضد 46 و34، وعلى البطارية 49 ضد 34 و30. و Red Dead Redemption 2 على الكهرب 76 ضد 50 (Legion Go 2) و45 (Ally X). و Shadow of the Tomb Raider 70 ضد 47 (Legion Go 2).
- **يأكد الاتجاه:** Tom's في مراجعة MSI Claw 8 EX AI+ (2026-06-23، نفس معالج Intel، برا نافذة الـ 60 يوم): https://www.tomshardware.com/video-games/handheld-gaming/msi-claw-8-ex-ai-plus-review : "20 to 30+ FPS advantage over its peers". و Tom's عن ROG Xbox Ally X20 (2026-10-26، انفتح): https://www.tomshardware.com/video-games/handheld-gaming/asus-rog-xbox-ally-x20-tested-same-performance-more-comfortable-and-a-glorious-oled-screen : "Neither will play games as well as the Intel Arc G3".
- **الزاوية:** أول محمول بمعالج Intel كان أبطأ من منافسيه. الحين انقلبت: على البطارية يسبق AMD وهو على الشاحن. بس تدفع 450 دولار زيادة.
- **الهوك المقترح:** "Intel ضعيف بالأجهزة المحمولة؟ هذا كلام قديم." (الصياغة النهائية لموظف السكربت، ≤ 7 كلمات).
- **نقاط لازم تنقال (2–3):**
  1. كان صحيح: أول محمول بمعالج Intel كان أبطأ من منافسه بمعالج AMD.
  2. الرقم (قبل الثانية 15): Cyberpunk، Intel على البطارية 49 فريم، و AMD على الكهرب 46.
  3. ميزة AMD: أرخص بـ 450 دولار. وبعدها الحكم المشروط، وهو آخر جملة.
- **منع التكرار:** ما عندنا أي مقطع عن الأجهزة المحمولة، والزوج جديد.
- **حقائق يثبتها موظف التحقق:**
  - الأرقام بالحرف من فقرة Cyberpunk: Atlas 8 "54 FPS at 1200p, dropping to 49 FPS on battery"، و Legion Go 2 و Ally X "34 and 46 FPS at 1200p when plugged in but only 30 and 34 FPS on battery".
  - **الدقة:** المراجعة تقول 1200p للكل، بس Tom's قال في مراجعة Claw إن Ally X ينختبر على 1080p لأن شاشته 16:9. يعني Ally X يرسم بكسلات أقل، والمقارنة لصالحه مو ضده. الأسلم تقول "بنفس الإعدادات" بدون "نفس الدقة"، أو تستخدم Legion Go 2 (54 ضد 34).
  - **الطاقة:** وش وضع الطاقة لكل جهاز في الاختبار (المراجعة تذكر 25 واط و35 واط للـ Atlas). لا تقول "بنفس الاستهلاك".
  - الاختبار بإعداد Steam Deck Preset، والأجهزة المختبرة 3 موديلات، فالصياغة "في اختبار Tom's Hardware" مو "كل أجهزة Intel".
  - السعرين (999.99 و1,449.99) أمريكا، وقت المراجعة. سعرين بالكثير.
  - الاسم: Ally X فيه "Ryzen **AI** Z2 Extreme"، و Legion Go 2 فيه "Ryzen Z2 Extreme". مواصفات AMD (انفتح): https://www.amd.com/en/products/processors/handhelds/ryzen-z-series/z2-series/z2-extreme.html . صفحة Intel الرسمية ترجع 403 من عندنا.
- **فكرة بصرية:** جهازين محمولين زجاجيين بلونين ثابتين. الأول عليه أيقونة بطارية (49)، والثاني عليه شاحن (46)، والعداد يطلع لين Intel يسبق. بعدها بطاقة السعر تميل لـ AMD، وبعدها الحكم المشروط. بدون شعارات ولا ألوان الشركات.
- **للكابشن (موظف السكربت):** سؤال هوية مثل "فريق Intel ولا AMD؟"، وهاشتاقات بأسماء المنتجين.

### مرشحات الوصفة (5)
| الزوج | الاختبار | الدرجة | القرار |
|---|---|---|---|
| RX 9070 XT ضد RTX 5070 Ti | ComputerBase 2026-11-27 | 7.4 (ط8 ت6 م8) | ما ينفع اليوم (السبب فوق). مرشح أول لـ 12-25 أو بعده |
| **Arc G3 Extreme ضد Ryzen Z2 Extreme** | Tom's Hardware 2026-12-18 | **7.2** (ط6 ت8 م8) | **اختيرت** |
| RX 7900 XTX ضد RX 9070 XT | TechSpot 2026-10-28 و2026-12-02 | 5.9 | احتياط، والاختبار الأول يطلع من النافذة 12-27 |
| Windows 11 ضد Linux | ComputerBase 2026-12-01 | 5.5 | احتياط |
| RTX 5060 Ti 8GB ضد RX 9060 XT 8GB | Club386 2026-12-19: https://www.club386.com/nvidia-geforce-rtx-5060-ti-8gb-vs-amd-radeon-rx-9060-xt-8gb/ | بدون درجة | **ما تحقق الوصفة:** NVIDIA أسرع في أغلب الاختبارات بفرق سعر 9 جنيه بس، فما فيه رقم يقلب المتوقع ولا حكم يعطي الطرف الثاني شي |

---

## مرشحات ثانية (راحت للبنك)

| الفكرة | الدرجة | ليش ما انختارت |
|---|---|---|
| أسعار كروت RX 9000 بترتفع في يناير؟ | 7.0 (ط7 ت8 م6) | إشاعة و AMD ما أكدت، وقريبة من مقطع أسعار الكروت (12-19) |
| SSD بدأ يرخص؟ تخفيض 60% في اليابان | 6.9 (ط6 ت8 م7) | اليابان بس، ومحركات خارجية |
| NVIDIA App: لقطة شاشة وحدة تشغّل معالجك نص ساعة؟ | 6.9 (ط6 ت9 م6) | تقرير مستخدم واحد، و NVIDIA ما أكدت |
| شاشة OLED بتحترق؟ (بنك) | 6.9 | أقل من clip1 و clip2 |
| Copilot ياخذ 5GB من جهازك؟ الرقم يخدعك | 6.8 (ط5 ت9 م7) | مصدر واحد |
| أجهزة قيمنق جديدة تجي برام مستعمل | 5.9 (ط5 ت7 م6) | شركة يابانية وحدة |

## استُبعدت

| الفكرة | السبب |
|---|---|
| i9-14900KS ضد 9950X3D2 (PCGH، نوفمبر) | أجهزة معدّلة بكسر سرعة، مو قرار شراء |
| RTX 5080 بكسر السرعة ضد RTX 5090 (PCGH، ديسمبر) | NVIDIA ضد نفسها وكسر سرعة |
| RX 9070 XT ضد RTX 5090 (TechSpot 2026-10-14) | برا نافذة الـ 60 يوم |
| Ryzen 5 3600 ضد 5800X3D (TechSpot) | الزاوية كلها GTA 6 |
| DLSS على Radeon | مود غير رسمي، ممنوع حسب سياسات تيك توك |
| أي خبر GTA على PC أو كسر حماية PS5 | مواضيع خطرة على سياسات تيك توك |
| Intel Nova Lake | تسريبات |
