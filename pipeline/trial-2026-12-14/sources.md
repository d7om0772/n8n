# مصادر دفعة trial-2026-12-14

## clip1 | windows-errors-dism-sfc (17:00)

المصادر:
- **[MS-SFC]** Microsoft Support: Use the System File Checker tool to repair missing or corrupted system files
  https://support.microsoft.com/en-us/topic/use-the-system-file-checker-tool-to-repair-missing-or-corrupted-system-files-79aa86cb-ca52-166a-92a3-966e85d4094e
  (يحوّل الحين إلى https://support.microsoft.com/en-us/windows/experience/backup-recovery/use-the-system-file-checker-tool-to-repair-missing-or-corrupted-system-files ، ونفس المحتوى. ينطبق على Windows 10 و Windows 11)
- **[MS-DISM-BP]** Microsoft Learn: DISM Best Practices
  https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/deployment-image-servicing-and-management--dism--best-practices?view=windows-11
- **[MS-SFC-CMD]** Microsoft Learn: sfc (Windows Commands)
  https://learn.microsoft.com/windows-server/administration/windows-commands/sfc

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| ملفات النظام التالفة تسبب أخطاء غريبة (الهوك) | مؤكد | [MS-SFC] | 2026-12-13 | "Common symptoms include Windows features not working properly, system errors, or Windows becoming unresponsive or freezing." |
| Microsoft توصي تشغّل DISM قبل SFC | مؤكد | [MS-SFC] | 2026-12-13 | "You should run DISM prior to running the System File Checker." |
| افتح Command Prompt كمسؤول | مؤكد | [MS-SFC] | 2026-12-13 | "right-click Command Prompt, and then select Run as administrator" |
| بدون صلاحية المسؤول الأوامر ما تشتغل | مؤكد | [MS-DISM-BP] + [MS-SFC-CMD] | 2026-12-13 | DISM: "require elevated permissions ... This must be done even if you are logged on as an administrator." SFC: "System File Checker requires elevated permissions, and you must be an Administrator to run it." و"You must be logged on as a member of the Administrators group to run this command." |
| نص أمر DISM | مصحّح (على الشاشة) | [MS-SFC] | 2026-12-13 | كان على الشاشة "DISM /Restorehealth" (أمر ناقص ما يشتغل). صار الأمر الكامل: `DISM.exe /Online /Cleanup-image /Restorehealth` |
| DISM يجيب ملفات سليمة من Windows Update (فيحتاج نت) | مؤكد | [MS-SFC] | 2026-12-13 | "DISM uses Windows Update as the source to provide the necessary files." |
| DISM ياخذ كم دقيقة | مؤكد | [MS-SFC] | 2026-12-13 | "It may take several minutes for the command operation to be completed." |
| نص أمر SFC: sfc /scannow | مؤكد | [MS-SFC] + [MS-SFC-CMD] | 2026-12-13 | |
| SFC يفحص ملفات النظام ويبدّل التالف | مؤكد | [MS-SFC] | 2026-12-13 | "will scan all protected system files and replace corrupted files with a cached copy." |
| لا تقفل النافذة قبل 100% | مؤكد | [MS-SFC] | 2026-12-13 | "Do not close this Command Prompt window until the verification is 100% complete." |
| "ما لقيت أي مخالفات" = ملفات النظام سليمة | مؤكد | [MS-SFC] | 2026-12-13 | "did not find any integrity violations" ← "You do not have any missing or corrupted system files." |
| "...والمشكلة في مكان ثاني" | محذوف | لا يوجد | 2026-12-13 | استنتاج ما ذكرته Microsoft. وSFC يفحص الملفات المحمية بس، فما نقدر نجزم إن المشكلة برا ملفات النظام كلها. |
| "صلّحها" = العملية نجحت | مؤكد | [MS-SFC] | 2026-12-13 | "found corrupt files and successfully repaired them" ← "The operation was successful." |
| بعد الإصلاح سوّ ريستارت | محذوف | لا يوجد مصدر رسمي | 2026-12-13 | صفحة [MS-SFC] ما توصي بريستارت بعد هالنتيجة (توصي تشوف السجل). التوصية لقيتها بس في ردود مجتمع Microsoft Q&A ومدونات طرف ثالث. صفحة Microsoft "Run DISM and SFC" اللي طلعت في البحث تحوّل للصفحة الرئيسية، ما انفتح محتواها، فما اعتمدت عليها. |
