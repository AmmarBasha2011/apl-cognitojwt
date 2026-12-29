Last updated: 2026-12-07

# مكتبة cognitojwt للغة APL

مكتبة cognitojwt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cognitojwt`.

## التثبيت

```
عمار مكتبة تحميل cognitojwt
```

أو من داخل مشروعك:

```apl
استورد cognitojwt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cognitojwt`، فلازم تكون متسطبة:

```
pip install cognitojwt
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 27، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوجنيتوجوت_توكين_وتيلس_تشيك_توكين_وس` | `cognitojwt.token_utils.check_token_use` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_تشيك_كلينت_يد` | `cognitojwt.token_utils.check_client_id` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_تشيك_منتهي` | `cognitojwt.token_utils.check_expired` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_تشيك_يسويد_عند` | `cognitojwt.token_utils.check_issued_at` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_تشيك_يسوير` | `cognitojwt.token_utils.check_issuer` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_جلب_ونفيريفيد_كليمس` | `cognitojwt.token_utils.get_unverified_claims` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_جلب_ونفيريفيد_هيديرس` | `cognitojwt.token_utils.get_unverified_headers` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_فيريفي_سيجناتور` | `cognitojwt.token_utils.verify_signature` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_فيريفي_كليمس` | `cognitojwt.token_utils.verify_claims` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_وارن_يف_يمبتي_كلينت_يد` | `cognitojwt.token_utils.warn_if_empty_client_id` | دالة |
| `كوجنيتوجوت_جوت_اسينك_جلب_بوبليك_مفتاح_اسينك` | `cognitojwt.jwt_async.get_public_key_async` | دالة |
| `كوجنيتوجوت_جوت_اسينك_جلب_مفاتيح_اسينك` | `cognitojwt.jwt_async.get_keys_async` | دالة |
| `كوجنيتوجوت_جوت_اسينك_ديكود_اسينك` | `cognitojwt.jwt_async.decode_async` | دالة |
| `كوجنيتوجوت_جوت_تزامن_جلب_بوبليك_مفتاح` | `cognitojwt.jwt_sync.get_public_key` | دالة |
| `كوجنيتوجوت_جوت_تزامن_جلب_مفاتيح` | `cognitojwt.jwt_sync.get_keys` | دالة |
| `كوجنيتوجوت_جوت_تزامن_ديكود` | `cognitojwt.jwt_sync.decode` | دالة |
| `كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير` | `cognitojwt.verifier.CognitoJWTVerifier` | دالة |
| `كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير_امسح_ذاكرة_مؤقتة` | `cognitojwt.verifier.CognitoJWTVerifier.clear_cache` | دالة |
| `كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير_فيريفي` | `cognitojwt.verifier.CognitoJWTVerifier.verify` | دالة |
| `كوجنيتوجوت_فيريفير_كوجنيتو_JWT_فيريفير_فيريفي_اسينك` | `cognitojwt.verifier.CognitoJWTVerifier.verify_async` | دالة |
| `كوجنيتوجوت_يكسيبتيونس_JWKS_خطأ` | `cognitojwt.exceptions.JWKSError` | دالة |
| `كوجنيتوجوت_يكسيبتيونس_توكين_منتهي_خطأ` | `cognitojwt.exceptions.TokenExpiredError` | دالة |
| `كوجنيتوجوت_يكسيبتيونس_كوجنيتو_JWT_استثناء` | `cognitojwt.exceptions.CognitoJWTException` | دالة |
| `كوجنيتوجوت_يكسيبتيونس_مالفورميد_توكين_خطأ` | `cognitojwt.exceptions.MalformedTokenError` | دالة |
| `كوجنيتوجوت_يكسيبتيونس_ينفاليد_سيجناتور_خطأ` | `cognitojwt.exceptions.InvalidSignatureError` | دالة |
| `كوجنيتوجوت_يكسيبتيونس_ينفاليد_كليم_خطأ` | `cognitojwt.exceptions.InvalidClaimError` | دالة |
| `كوجنيتوجوت_يكسيبتيونس_ينفاليد_وسير_بول_خطأ` | `cognitojwt.exceptions.InvalidUserPoolError` | دالة |
| `كوجنيتوجوت_توكين_وتيلس_يسوير_تيمبلات` | `cognitojwt.token_utils.ISSUER_TEMPLATE` | ثابت |
| `كوجنيتوجوت_كونستانتس_HTTP_مهلة` | `cognitojwt.constants.HTTP_TIMEOUT` | ثابت |
| `كوجنيتوجوت_كونستانتس_JWKS_PATH_ENV` | `cognitojwt.constants.JWKS_PATH_ENV` | ثابت |
| `كوجنيتوجوت_كونستانتس_KEYS_CACHE_SIZE` | `cognitojwt.constants.KEYS_CACHE_SIZE` | ثابت |
| `كوجنيتوجوت_كونستانتس_KEYS_MAX_AGE` | `cognitojwt.constants.KEYS_MAX_AGE` | ثابت |
| `كوجنيتوجوت_كونستانتس_KEYS_ريفريش_ينتيرفال` | `cognitojwt.constants.KEYS_REFRESH_INTERVAL` | ثابت |
| `كوجنيتوجوت_كونستانتس_MAX_IAT_SKEW` | `cognitojwt.constants.MAX_IAT_SKEW` | ثابت |
| `كوجنيتوجوت_كونستانتس_MAX_TOKEN_SIZE` | `cognitojwt.constants.MAX_TOKEN_SIZE` | ثابت |
| `كوجنيتوجوت_كونستانتس_بوبليك_KEYS_URL_تيمبلات` | `cognitojwt.constants.PUBLIC_KEYS_URL_TEMPLATE` | ثابت |
| `كوجنيتوجوت_كونستانتس_يسوير_تيمبلات` | `cognitojwt.constants.ISSUER_TEMPLATE` | ثابت |
