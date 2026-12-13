"""مولّد تلقائياً — مكتبة graylint لـ APL.

مكتبة graylint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graylint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAYLINT_FUNCS = {
    "جريلينت_إعداد_جريلينت_إعداد": "graylint.config.GraylintConfig",
    "جريلينت_كوماند_سطر_أضف_لينت_ارج": "graylint.command_line.add_lint_arg",
    "جريلينت_كوماند_سطر_ماك_ارجومينت_بارسير": "graylint.command_line.make_argument_parser",
    "جريلينت_لينتينج_ديف_سطر_مابينج": "graylint.linting.DiffLineMapping",
    "جريلينت_لينتينج_ديف_سطر_مابينج_جلب": "graylint.linting.DiffLineMapping.get",
    "جريلينت_لينتينج_شغّل_لينتير": "graylint.linting.run_linter",
    "جريلينت_لينتينج_شغّل_لينتيرس": "graylint.linting.run_linters",
    "جريلينت_لينتينج_شليكس_قسّم": "graylint.linting.shlex_split",
    "جريلينت_لينتينج_لينتير_ميساج": "graylint.linting.LinterMessage",
    "جريلينت_لينتينج_ماك_لينتير_ينف": "graylint.linting.make_linter_env",
    "جريلينت_لينتينج_ميساج_لوكاتيون": "graylint.linting.MessageLocation",
    "جريلينت_لينتينج_نورماليز_وهيتيسباك": "graylint.linting.normalize_whitespace",
}

GRAYLINT_CONSTS = {
    "جريلينت_لينتينج_PIPE": "graylint.linting.PIPE",
    "جريلينت_لينتينج_STDIN": "graylint.linting.STDIN",
    "جريلينت_لينتينج_نوافذ": "graylint.linting.WINDOWS",
    "جريلينت_لينتينج_وركتري": "graylint.linting.WORKTREE",
    "جريلينت_هيلب_LINT": "graylint.help.LINT",
    "جريلينت_هيلب_ديسكريبتيون": "graylint.help.DESCRIPTION",
}

IMPORT_MODULES = ['graylint', 'graylint.command_line', 'graylint.config', 'graylint.help', 'graylint.linting']
IMPORT_CHECK = r"(?<![\w.])(?:graylint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAYLINT_HELP = [
    "# graylint - مكتبة graylint للغة APL",
]

_GRAYLINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graylint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAYLINT_CONSTS:
        return GRAYLINT_CONSTS[word]
    if word in GRAYLINT_FUNCS:
        return GRAYLINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAYLINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAYLINT_TOKEN.sub(_graylint_replace, text)
