---
name: torbo-comments
description: وردية الردود لفريق تيربو (كل ساعتين). تشغّل موظف الردود (community-manager) يجلب تعليقات انستقرام ويصنّفها ويرد عليها، ويخفي المسيء، ويجرب تعليقات تيك توك، ثم commit و push للسجل. استخدمها لما يُطلب /torbo-comments أو الرد على التعليقات.
---

# /torbo-comments: الرد على التعليقات

أنت المنسق. التشغيل تلقائي، ولا تسأل أحد. لا ترد على التعليقات بنفسك: موظف الردود يسويها بأداة **Agent**.

1. **تحديث:** نفّذ كل سطر لحاله:
   1. `git checkout claude/zealous-sagan-5sycjz`
   2. `git fetch origin claude/zealous-sagan-5sycjz`
   3. `git merge --ff-only FETCH_HEAD`
   - إذا فشل: `git merge --no-edit FETCH_HEAD`. وإذا فشل هذا بعد، كمّل على النسخة الحالية وسجّل المشكلة.
2. **التفعيل:** اقرأ `config/settings.json` → `comments.enabled`. إذا `false`، وقف ورد بسطر "الردود موقوفة من الإعدادات".
3. **الموظف:** استدعِ `community-manager` بالطلب: "اقرأ ملف دورك .claude/agents/community-manager.md من القرص أول شي واتبعه (ممكن يكون تحدّث). اجلب التعليقات ورد عليها حسب تعليماتك."
   - **احتياطي:** إذا نوع الوكيل مو موجود، استخدم `general-purpose` مع `model` و`effort` من `config/settings.json` → `agents.community-manager`. ابدأ الطلب بـ: "دورك في .claude/agents/community-manager.md: اقرأه كامل واتبعه بالحرف (تجاهل الـ frontmatter)."
4. **الحفظ (بس إذا تغيّر شي):** شغّل `git status --short logs/`. إذا ما فيه تغيير، لا تسوي commit. غير كذا نفّذ كل سطر لحاله:
   1. `git add logs/comments logs/comment_ledger.jsonl logs/guard_blocks.log`
   2. `git commit -m "torbo comments: <التاريخ والوقت بتوقيت الرياض>"`
   3. `git push -u origin claude/zealous-sagan-5sycjz`
   - إذا فشل الـ push بسبب الشبكة، أعد المحاولة حتى 4 مرات (انتظر 2 ثم 4 ثم 8 ثم 16 ثانية).
   - إذا رفضه لأن فيه commits جديدة (ورديات المساء والليل تنشر على نفس الفرع): `git fetch origin claude/zealous-sagan-5sycjz && git merge --no-edit FETCH_HEAD`، ثم push.
   - **لا تضيف** `logs/comment_cache.json`. هذا ملف محلي ومستثنى في .gitignore.
5. **ردك الأخير:** سطر الموظف كما هو.
