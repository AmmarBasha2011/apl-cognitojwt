"""مولّد تلقائياً — مكتبة cognitojwt لـ APL.

مكتبة cognitojwt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cognitojwt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COGNITOJWT_FUNCS = {
    "كوجنيتوجوت_توكين_وتيلس_تشيك_توكين_وس": "cognitojwt.token_utils.check_token_use",
    "كوجنيتوجوت_توكين_وتيلس_تشيك_كلينت_يد": "cognitojwt.token_utils.check_client_id",
    "كوجنيتوجوت_توكين_وتيلس_تشيك_منتهي": "cognitojwt.token_utils.check_expired",
    "كوجنيتوجوت_توكين_وتيلس_تشيك_يسويد_عند": "cognitojwt.token_utils.check_issued_at",
    "كوجنيتوجوت_توكين_وتيلس_تشيك_يسوير": "cognitojwt.token_utils.check_issuer",
    "كوجنيتوجوت_توكين_وتيلس_جلب_ونفيريفيد_كليمس": "cognitojwt.token_utils.get_unverified_claims",
    "كوجنيتوجوت_توكين_وتيلس_جلب_ونفيريفيد_هيديرس": "cognitojwt.token_utils.get_unverified_headers",
    "كوجنيتوجوت_توكين_وتيلس_فيريفي_سيجناتور": "cognitojwt.token_utils.verify_signature",
    "كوجنيتوجوت_توكين_وتيلس_فيريفي_كليمس": "cognitojwt.token_utils.verify_claims",
    "كوجنيتوجوت_توكين_وتيلس_وارن_يف_يمبتي_كلينت_يد": "cognitojwt.token_utils.warn_if_empty_client_id",
    "كوجنيتوجوت_جوت_اسينك_جلب_بوبليك_مفتاح_اسينك": "cognitojwt.jwt_async.get_public_key_async",
    "كوجنيتوجوت_جوت_اسينك_جلب_مفاتيح_اسينك": "cognitojwt.jwt_async.get_keys_async",
    "كوجنيتوجوت_جوت_اسينك_ديكود_اسينك": "cognitojwt.jwt_async.decode_async",
    "كوجنيتوجوت_جوت_تزامن_جلب_بوبليك_مفتاح": "cognitojwt.jwt_sync.get_public_key",
    "كوجنيتوجوت_جوت_تزامن_جلب_مفاتيح": "cognitojwt.jwt_sync.get_keys",
    "كوجنيتوجوت_جوت_تزامن_ديكود": "cognitojwt.jwt_sync.decode",
    "كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير": "cognitojwt.verifier.CognitoJWTVerifier",
    "كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير_امسح_ذاكرة_مؤقتة": "cognitojwt.verifier.CognitoJWTVerifier.clear_cache",
    "كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير_فيريفي": "cognitojwt.verifier.CognitoJWTVerifier.verify",
    "كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير_فيريفي_اسينك": "cognitojwt.verifier.CognitoJWTVerifier.verify_async",
    "كوجنيتوجوت_يكسيبتيونس_JWKS_خطأ": "cognitojwt.exceptions.JWKSError",
    "كوجنيتوجوت_يكسيبتيونس_توكين_منتهي_خطأ": "cognitojwt.exceptions.TokenExpiredError",
    "كوجنيتوجوت_يكسيبتيونس_كوجنيتو_JWT_استثناء": "cognitojwt.exceptions.CognitoJWTException",
    "كوجنيتوجوت_يكسيبتيونس_مالفورميد_توكين_خطأ": "cognitojwt.exceptions.MalformedTokenError",
    "كوجنيتوجوت_يكسيبتيونس_ينفاليد_سيجناتور_خطأ": "cognitojwt.exceptions.InvalidSignatureError",
    "كوجنيتوجوت_يكسيبتيونس_ينفاليد_كليم_خطأ": "cognitojwt.exceptions.InvalidClaimError",
    "كوجنيتوجوت_يكسيبتيونس_ينفاليد_وسير_بول_خطأ": "cognitojwt.exceptions.InvalidUserPoolError",
}

COGNITOJWT_CONSTS = {
    "كوجنيتوجوت_توكين_وتيلس_يسوير_تيمبلات": "cognitojwt.token_utils.ISSUER_TEMPLATE",
    "كوجنيتوجوت_كونستانتس_HTTP_مهلة": "cognitojwt.constants.HTTP_TIMEOUT",
    "كوجنيتوجوت_كونستانتس_JWKS_PATH_ENV": "cognitojwt.constants.JWKS_PATH_ENV",
    "كوجنيتوجوت_كونستانتس_KEYS_CACHE_SIZE": "cognitojwt.constants.KEYS_CACHE_SIZE",
    "كوجنيتوجوت_كونستانتس_KEYS_MAX_AGE": "cognitojwt.constants.KEYS_MAX_AGE",
    "كوجنيتوجوت_كونستانتس_KEYS_ريفريش_ينتيرفال": "cognitojwt.constants.KEYS_REFRESH_INTERVAL",
    "كوجنيتوجوت_كونستانتس_MAX_IAT_SKEW": "cognitojwt.constants.MAX_IAT_SKEW",
    "كوجنيتوجوت_كونستانتس_MAX_TOKEN_SIZE": "cognitojwt.constants.MAX_TOKEN_SIZE",
    "كوجنيتوجوت_كونستانتس_بوبليك_KEYS_URL_تيمبلات": "cognitojwt.constants.PUBLIC_KEYS_URL_TEMPLATE",
    "كوجنيتوجوت_كونستانتس_يسوير_تيمبلات": "cognitojwt.constants.ISSUER_TEMPLATE",
}

IMPORT_MODULES = ['cognitojwt', 'cognitojwt.constants', 'cognitojwt.exceptions', 'cognitojwt.jwt_async', 'cognitojwt.jwt_sync', 'cognitojwt.token_utils', 'cognitojwt.verifier']
IMPORT_CHECK = r"(?<![\w.])(?:cognitojwt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COGNITOJWT_HELP = [
    "# cognitojwt - مكتبة cognitojwt للغة APL",
]

_COGNITOJWT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cognitojwt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COGNITOJWT_CONSTS:
        return COGNITOJWT_CONSTS[word]
    if word in COGNITOJWT_FUNCS:
        return COGNITOJWT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COGNITOJWT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COGNITOJWT_TOKEN.sub(_cognitojwt_replace, text)
