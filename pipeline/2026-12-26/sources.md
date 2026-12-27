# المصادر: دفعة 2026-12-26

موظف التحقق. تاريخ الوصول لكل الروابط: 2026-12-25. كل رابط هنا انفتح وانقرأ محتواه في هذا التشغيل.
ما انفتح (403) وما انكتب كمصدر: دليل Corsair لنقل الجهاز، وصفحة XMG للشحن، و Pureinfotech، و ZenTalk (ASUS).

## clip1 | لابتوبك المقفول ممكن يكون صاحي (17:00، explore): معتمد بعد تعديل

المصادر:
- **[MS-PD]** Microsoft Learn: Platform design for modern standby
  https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/platform-design-for-modern-standby
- **[MS-MS]** Microsoft Learn: What is Modern Standby
  https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/modern-standby
- **[MS-BLOG]** Microsoft Windows OS Platform Blog: A dynamic approach to sleep (2026-11-11، محدّث 2026-11-17)
  https://techcommunity.microsoft.com/blog/windowsosplatform/a-dynamic-approach-to-sleep/4572688
- **[MS-SUP]** Microsoft Support: Shut down, sleep, or hibernate your PC
  https://support.microsoft.com/en-us/windows/experience/power-battery/shut-down-sleep-or-hibernate-your-pc
- **[MS-HIB]** Microsoft Learn: How to disable and re-enable hibernation
  https://learn.microsoft.com/en-us/troubleshoot/windows-client/setup-upgrade-and-drivers/disable-and-re-enable-hibernation
- **[MS-LID]** Microsoft Learn: Lid switch close action
  https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/power-button-and-lid-settings-lid-switch-close-action
- **[MS-PS]** Microsoft Learn: System power states
  https://learn.microsoft.com/en-us/windows/win32/power/system-power-states
- **[TT-H]** TweakTown: دليل Hibernate على لابتوب Modern Standby
  https://www.tweaktown.com/guides/11720/windows-11-hibernated-my-laptop-5-times-without-asking-so-i-put-the-hibernate-button-back/index.html
- **[TS-L]** TechSpot (2026-12-22)
  https://www.techspot.com/news/115077-gigabyte-gaming-laptop-melted-own-keys-while-sleeping.html
- **[TT-L]** TweakTown (فيه تحديث 23 ديسمبر)
  https://www.tweaktown.com/news/115416/gigabyte-gaming-laptop-reportedly-overheated-overnight-and-melted-its-own-keyboard/index.html
- **[WC-L]** Wccftech (2026-12-22)
  https://wccftech.com/gigabyte-aorus-15-xe4-warped-bubbled-keycaps-sleep-mode/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| لابتوبك المقفول ممكن يكون صاحي | مؤكد | [MS-MS] | 2026-12-25 | قفل الغطا يدخّله Modern Standby، و"On occasion, the system stays in the active mode (with the screen off)". "ممكن" ضرورية: مو كل لابتوب فيه هذا الوضع |
| واحد قفل لابتوب القيمنق ونام ولقى أزراره ذايبة | مؤكد كرواية | [TT-L] + [TS-L] | 2026-12-25 | كلام صاحبه: "warped, bubbled, and melted". كلمة "ويقول" لازم تبقى |
| السبب ما تأكد، والمشتبه الأول Modern Standby | مؤكد | [TS-L] | 2026-12-25 | "Nobody has pinned down the cause yet, but the main suspect is Modern Standby" |
| نص صاحي وممكن يشتغل بالخلفية وهو مقفول | مؤكد | [TS-L] + [MS-MS] | 2026-12-25 | TechSpot كتبها "only half asleep" |
| Hibernate يحفظ شغلك ويطفي تقريباً ويفتح أبطأ | مصحّح | [MS-BLOG] + [MS-PS] | 2026-12-25 | "saves your work to storage and uses almost no power, but resuming takes longer". شلنا "على الـ SSD" لأن مايكروسوفت تقول storage |
| هل Hibernate متوفر على أجهزة Modern Standby؟ | مؤكد (نعم) | [MS-PD] + [MS-BLOG] + [TT-H] | 2026-12-25 | "Modern standby PCs supporting Win32 apps must also support Hibernate". وسطر InstantGo في [MS-SUP] يعارضه، والمدونة الأحدث (نوفمبر 2026) تشرح انتقال Modern Standby إلى Hibernate. و[TT-H] سواها فعلاً على جهاز Modern Standby |
| المسار: Control Panel، Power Options، Choose what closing the lid does | مؤكد | [MS-SUP] + [WC-L] | 2026-12-25 | مايكروسوفت تكتب هذا الرابط في قسم ويندوز 10، وفي قسم 11 تدخل من Choose what the power buttons do لنفس القائمة. Wccftech كتبت المسار لويندوز 11 |
| ما تلقى Hibernate؟ فعّله من Change settings | مصحّح | [MS-HIB] + [TT-H] | 2026-12-25 | مربع Shutdown settings يضيفه لقائمة Start "without changing what happens when you close the lid". إظهاره في قائمة الغطا بالأمر powercfg /hibernate on من Terminal كمسؤول |
| When I close the lid ثم Hibernate | مصحّح | [MS-SUP] + [MS-LID] | 2026-12-25 | أضفنا الحفظ (Save changes)، والشاشة توضح عمودين: On battery و Plugged in |

## clip2 | كرته بـ 1,700 دولار والضمان رفضه (20:00، explore): معتمد بعد تعديل

المصادر:
- **[VC-W]** VideoCardz (2026-12-17)
  https://videocardz.com/newz/gigabyte-denies-warranty-on-2kg-rtx-4090-over-pcb-deformation-despite-owner-claiming-to-be-using-anti-sag-support
- **[FPS-W]** TheFPSReview (2026-12-18)
  https://www.thefpsreview.com/2026/12/18/replacement-denied-rma-rejections-from-graphics-card-manufacturers-accuse-users-of-improper-installations-resulting-in-scratched-connectors-or-warped-pcbs/
- **[GG-W]** GameGPU (2026-12-16)
  https://en.gamegpu.com/news/zhelezo/gigabyte-otkazala-v-garantijnom-remonte-geforce-rtx-4090-za-usd1700-iz-za-deformatsii-platy
- **[ASUS]** ASUS USA: Graphic Card Customer Induced Damage criteria (محدّث 2025-10-16)
  https://www.asus.com/us/support/faq/1045224/
- **[ASR]** ASRock: Graphic Card Customer Induced Damaged (نوفمبر 2023، For USA ONLY، PDF انقرأ كامل)
  https://www.asrock.com/support/RMA/ASRock%20Graphic%20Card%20Customer%20Induced%20Damage.pdf
- **[PCG]** PC Gamer: How to move your PC
  https://www.pcgamer.com/how-to-move-your-pc/
- **[DF]** darkFlash (شركة كيسات): How to Pack a Gaming PC for Moving or Shipping
  https://www.darkflash.com/us/article/how-to-pack-gaming-pc-for-moving-or-shipping
- **[NZXT]** NZXT Support: How to Package your Gaming PC for RMA Service (H6 Series)
  https://support.nzxt.com/hc/en-us/articles/20372919912859-How-to-Package-your-Gaming-PC-for-RMA-Service-H6-Series

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| RTX 4090 انشرى من سنتين تقريباً بـ 1,700 دولار | مؤكد كرواية | [VC-W] + [FPS-W] | 2026-12-25 | سعر الشراء وقتها، مو سعر اليوم |
| صار يعطي شاشة سودا | مؤكد كرواية | [VC-W] | 2026-12-25 | "random black screens with fans running at maximum speed" |
| الرد: اللوحة معوجة، مرفوض | مؤكد كرواية | [VC-W] + [GG-W] | 2026-12-25 | حسب مراسلات نشرها صاحب الكرت. بحثنا وما لقينا إن القرار تغيّر لين 2026-12-25 |
| صوّره قبل يرسله، وحامل من أول يوم | مؤكد كرواية | [GG-W] + [VC-W] | 2026-12-25 | "since the first day of use" |
| شروط ASUS بأمريكا ما تغطي تلف اللوحة أو الأطراف الذهبية | مؤكد | [ASUS] | 2026-12-25 | "Cracks or damage to the PCB" و"damaged gold plating on the gold fingers". ما كتبت كلمة bent |
| شروط ASRock بأمريكا نفس الشي | مؤكد | [ASR] | 2026-12-25 | "Scratch or cut on the gold finger surface" و"PCB that is bent and damaged"، والنتيجة "Out of Warranty" |
| فلا تشحن جهازك والكرت مركّب | مصحّح | [PCG] + [DF] + [NZXT] | 2026-12-25 | مو قاعدة مطلقة: NZXT تطلب الكرت مركّب مع دعامتها وقت الضمان. صارت "الأسلم تفك الكرت"، وتدعمها darkFlash: "usually the safer option" |
| صوّر الأطراف والوجهين والرقم التسلسلي | نصيحة منا | [ASR] | 2026-12-25 | خدش الأطراف وخدش أي وجه من اللوحة وشيل الرقم التسلسلي كلها أسباب رفض في وثيقة ASRock، والرقم التسلسلي "must be clearly visible" |
| الصور ما تضمن حقك، بس تقوّي موقفك | مؤكد كنصيحة | [VC-W] + [GG-W] | 2026-12-25 | انرفض مع إنه صوّر، و GamersNexus طلبت صور ما قبل الشحن عشان تشوف إذا تدعم موقفه |

## clip3 | RX 7900 XTX ضد RX 9070 XT (23:00، amd-recipe): معتمد بعد تعديل

المصادر:
- **[TS-51]** TechSpot (نُشر 2026-10-28، عمره 59 يوم يوم النشر)
  https://www.techspot.com/review/3191-radeon-9070-xt-vs-radeon-7900-xtx/
- **[TS-FSR]** TechSpot (نُشر 2026-12-02)
  https://www.techspot.com/review/3204-radeon-9070-xt-vs-7900-xtx-fsr-upscaling-performance/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| 51 لعبة والمتوسط تقريباً تعادل | مؤكد | [TS-51] | 2026-12-25 | "nearly identical in terms of performance". 1440p و 4K، وإعدادين جودة، Ryzen 7 9800X3D. خمس ألعاب بس فرقها فوق 10% |
| Counter-Strike 2: القديم يسبق بـ 32% على 4K | مؤكد | [TS-51] | 2026-12-25 | "a massive 32% increase at 4K" على Very High. على Medium 25%، وعلى 1440p 18% إلى 22% |
| بعض الألعاب تستفيد من عرض ذاكرته وقوته الحسابية | مؤكد كجملة عامة | [TS-51] | 2026-12-25 | "specific titles where the older 7900 XTX flagship flexes its memory bandwidth and compute muscle". المصدر ما ربط السبب بـ CS2 بالاسم |
| الجديد غالباً أقوى بالراي تريسنق | مؤكد | [TS-51] | 2026-12-25 | "generally comes out on top". مو دايم: في Fortnite القديم أسرع 14% معه |
| مع FSR متوسط الجديد أعلى 11% على 4K | مصحّح | [TS-FSR] | 2026-12-25 | الرقم صح، بس من اختبار ثاني بـ 15 لعبة، فصار النص يقولها. بدون FSR كان الجديد أعلى 5% في نفس الألعاب، يعني مو كل الـ 11% من FSR |
| عندك القديم؟ لا تبدّله | مؤكد | [TS-51] + [TS-FSR] | 2026-12-25 | "a sidegrade at best, so don't do that" |
| بتشتري جديد؟ خذ RX 9070 XT | مؤكد | [TS-FSR] | 2026-12-25 | "If you're buying a GPU today for gaming, the 9070 XT is a better choice than the 7900 XTX" |
