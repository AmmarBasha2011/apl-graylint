Last updated: 2026-12-13

# مكتبة graylint للغة APL

مكتبة graylint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `graylint`.

## التثبيت

```
عمار مكتبة تحميل graylint
```

أو من داخل مشروعك:

```apl
استورد graylint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `graylint`، فلازم تكون متسطبة:

```
pip install graylint
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 12، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جريلينت_إعداد_جريلينت_إعداد` | `graylint.config.GraylintConfig` | دالة |
| `جريلينت_كوماند_سطر_أضف_لينت_ارج` | `graylint.command_line.add_lint_arg` | دالة |
| `جريلينت_كوماند_سطر_ماك_ارجومينت_بارسير` | `graylint.command_line.make_argument_parser` | دالة |
| `جريلينت_لينتينج_ديف_سطر_مابينج` | `graylint.linting.DiffLineMapping` | دالة |
| `جريلينت_لينتينج_ديف_سطر_مابينج_جلب` | `graylint.linting.DiffLineMapping.get` | دالة |
| `جريلينت_لينتينج_شغّل_لينتير` | `graylint.linting.run_linter` | دالة |
| `جريلينت_لينتينج_شغّل_لينتيرس` | `graylint.linting.run_linters` | دالة |
| `جريلينت_لينتينج_شليكس_قسّم` | `graylint.linting.shlex_split` | دالة |
| `جريلينت_لينتينج_لينتير_ميساج` | `graylint.linting.LinterMessage` | دالة |
| `جريلينت_لينتينج_ماك_لينتير_ينف` | `graylint.linting.make_linter_env` | دالة |
| `جريلينت_لينتينج_ميساج_لوكاتيون` | `graylint.linting.MessageLocation` | دالة |
| `جريلينت_لينتينج_نورماليز_وهيتيسباك` | `graylint.linting.normalize_whitespace` | دالة |
| `جريلينت_لينتينج_PIPE` | `graylint.linting.PIPE` | ثابت |
| `جريلينت_لينتينج_STDIN` | `graylint.linting.STDIN` | ثابت |
| `جريلينت_لينتينج_نوافذ` | `graylint.linting.WINDOWS` | ثابت |
| `جريلينت_لينتينج_وركتري` | `graylint.linting.WORKTREE` | ثابت |
| `جريلينت_هيلب_LINT` | `graylint.help.LINT` | ثابت |
| `جريلينت_هيلب_ديسكريبتيون` | `graylint.help.DESCRIPTION` | ثابت |
