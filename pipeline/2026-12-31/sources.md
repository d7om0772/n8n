# مصادر دفعة 2026-12-31 (مقطع واحد)

## clip1 | كرتك ممكن فيه أنوية مطفية من المصنع (20:00، بدون وسم): معتمد بعد تعديل

- **ورقة NVIDIA RTX Blackwell** (PDF، الملحق B): https://images.nvidia.com/aem-dam/Solutions/geforce/blackwell/nvidia-rtx-blackwell-gpu-architecture.pdf
- **TechSpot، What is Chip Binning:** https://www.techspot.com/article/2039-chip-binning/
- **Tom's Hardware، مراجعة RTX 5070 Ti:** https://www.tomshardware.com/pc-components/gpus/nvidia-geforce-rtx-5070-ti-review-asus

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| RTX 5080 و RTX 5070 Ti على نفس الشريحة | مؤكد | ورقة NVIDIA، الجدولين 4 و5 | 2026-12-30 | الاثنين GB203 |
| الـ 5080 أنويتها شغالة كاملة (10,752) | مؤكد | ورقة NVIDIA، الملحق B + [صفحة 5080](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5080/) | 2026-12-30 | "The full GB203 chip ... 84 SMs ... 10,752 CUDA Cores"، وجدول الـ 5080 فيه نفس الأرقام (84 SM، و112 ROPs، و65,536KB L2) |
| الـ 5070 Ti فيها 8,960 نواة | مؤكد | ورقة NVIDIA، الجدول 5 + [صفحة عائلة 5070](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5070-family/) | 2026-12-30 | 70 وحدة SM |
| سدس الأنوية مطفي في الـ 5070 Ti | مصحّح | حسبة من ورقة NVIDIA | 2026-12-30 | (10,752 − 8,960) ÷ 10,752 = 1,792 ÷ 10,752 = سدس بالضبط (14 من 84). كانت "سدسها" وتنفهم الشريحة كلها، والسدس للأنوية بس (ROPs ‏96 من 112، وL2 ‏48 من 64 ميقا) |
| الأرقام لكروت الديسكتوب | مضاف (على الشاشة) | [NVIDIA، لابتوبات RTX 50](https://www.nvidia.com/en-us/geforce/laptops/50-series/) | 2026-12-30 | نسخة اللابتوب من RTX 5080 فيها 7,680 نواة |
| مو كل شريحة تطلع سليمة | مؤكد | TechSpot | 2026-12-30 | يشرح عيوب التصنيع وفحص الشرايح |
| الجزء المعيوب ينطفي والشريحة تنباع في منتج أقل بدل ما تنرمي | مؤكد | TechSpot + مراجعة Tom's Hardware | 2026-12-30 | TechSpot: "less-than-perfect parts ... sold as lower performing processors with cores disabled". Tom's عن الـ 5080 والـ 5070 Ti: "anything that can't meet the criteria can potentially be used in a 5070 Ti". السبب من الموقعين، مو من NVIDIA |
| أحياناً ينطفي جزء سليم عشان منتج أرخص | مؤكد | TechSpot | 2026-12-30 | "Sometimes, perfectly functional dies have sections switched off, just to ensure there is sufficient output". ويأكده مقال ComputerBase بتاريخ 2026-12-29 (انفتح، ورابطه في ideas.md للاستخدام الداخلي بس): الإطفاء لفئات سعر مختلفة، والأولوية للمعيوب "Aber nicht nur" |
| وهذا معتاد | مؤكد | مراجعة Tom's Hardware + TechSpot | 2026-12-30 | "common practice"، و"All chip makers like Nvidia, AMD, Intel, Qualcomm" |
| ما يعني إن كرتك ناقص، ورقم الأنوية في مواصفاته هو الشغال | مصحّح | صفحة عائلة 5070 + ورقة NVIDIA | 2026-12-30 | مواصفات الـ 5070 Ti تكتب 8,960 (الشغال)، مو 10,752 (الشريحة الكاملة). كانت "كرتك مو ناقص"، وهذا حكم على كرت المشاهد نفسه وما نقدر نثبته |

ملاحظة للردود: لا تستشهد بمثال RTX 4080 في مقال TechSpot، لأنه يقول إنها AD102، وورقة NVIDIA تقول AD103.
