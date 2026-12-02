# مكتبة vcr للغة APL

تسجيل طلبات HTTP. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vcr`.

## التثبيت

```
عمار مكتبة تحميل vcr
```

أو من داخل مشروعك:

```apl
استورد vcr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vcr`، فلازم تكون متسطبة:

```
pip install vcrpy
```

## الكلمات اللي بتضيفها

**168 عنصراً عربياً** (الدوال: 153، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `في_سي_آر_إعداد_VCR` | `vcr.config.VCR` | دالة |
| `في_سي_آر_إعداد_VCR_تيست_كاس` | `vcr.config.VCR.test_case` | دالة |
| `في_سي_آر_إعداد_VCR_جلب_ميرجيد_إعداد` | `vcr.config.VCR.get_merged_config` | دالة |
| `في_سي_آر_إعداد_VCR_ريجيستير_بيرسيستير` | `vcr.config.VCR.register_persister` | دالة |
| `في_سي_آر_إعداد_VCR_ريجيستير_سيرياليزير` | `vcr.config.VCR.register_serializer` | دالة |
| `في_سي_آر_إعداد_VCR_ريجيستير_ماتشير` | `vcr.config.VCR.register_matcher` | دالة |
| `في_سي_آر_إعداد_VCR_وس_كاسيت` | `vcr.config.VCR.use_cassette` | دالة |
| `في_سي_آر_إعداد_VCR_يس_تيست_ميثود` | `vcr.config.VCR.is_test_method` | دالة |
| `في_سي_آر_إعداد_VCR_ينسور_سوفيكس` | `vcr.config.VCR.ensure_suffix` | دالة |
| `في_سي_آر_باتش_ريسيت_باتشيرس` | `vcr.patch.reset_patchers` | دالة |
| `في_سي_آر_باتش_فاليدات_سكيب_باتشيرس` | `vcr.patch.validate_skip_patchers` | دالة |
| `في_سي_آر_باتش_فورك_ريسيت` | `vcr.patch.force_reset` | دالة |
| `في_سي_آر_باتش_كاسيت_باتشير_بويلدير` | `vcr.patch.CassettePatcherBuilder` | دالة |
| `في_سي_آر_باتش_كاسيت_باتشير_بويلدير_بويلد` | `vcr.patch.CassettePatcherBuilder.build` | دالة |
| `في_سي_آر_باتش_كونيكتيون_ريموفير` | `vcr.patch.ConnectionRemover` | دالة |
| `في_سي_آر_باتش_كونيكتيون_ريموفير_أضف_كونيكتيون_إلى_بول_ينتري` | `vcr.patch.ConnectionRemover.add_connection_to_pool_entry` | دالة |
| `في_سي_آر_بيرسيستيرس_فيليسيستيم_فيليسيستيم_بيرسيستير` | `vcr.persisters.filesystem.FilesystemPersister` | دالة |
| `في_سي_آر_بيرسيستيرس_فيليسيستيم_فيليسيستيم_بيرسيستير_حمّل_كاسيت` | `vcr.persisters.filesystem.FilesystemPersister.load_cassette` | دالة |
| `في_سي_آر_بيرسيستيرس_فيليسيستيم_فيليسيستيم_بيرسيستير_ساف_كاسيت` | `vcr.persisters.filesystem.FilesystemPersister.save_cassette` | دالة |
| `في_سي_آر_بيرسيستيرس_فيليسيستيم_كاسيت_ديكود_خطأ` | `vcr.persisters.filesystem.CassetteDecodeError` | دالة |
| `في_سي_آر_بيرسيستيرس_فيليسيستيم_كاسيت_نوت_فاوند_خطأ` | `vcr.persisters.filesystem.CassetteNotFoundError` | دالة |
| `في_سي_آر_ريكورد_نمط_ريكورد_نمط` | `vcr.record_mode.RecordMode` | دالة |
| `في_سي_آر_ريكورد_نمط_فاليدات_ريكورد_نمط` | `vcr.record_mode.validate_record_mode` | دالة |
| `في_سي_آر_ريكويست_ريكويست` | `vcr.request.Request` | دالة |
| `في_سي_آر_ريكويست_ريكويست_أضف_هيدير` | `vcr.request.Request.add_header` | دالة |
| `في_سي_آر_ريكويست_هيديرس_قاموس` | `vcr.request.HeadersDict` | دالة |
| `في_سي_آر_ستوبس_VCR_فاك_سوكيت` | `vcr.stubs.VCRFakeSocket` | دالة |
| `في_سي_آر_ستوبس_VCR_فاك_سوكيت_أغلق` | `vcr.stubs.VCRFakeSocket.close` | دالة |
| `في_سي_آر_ستوبس_VCR_فاك_سوكيت_جيتيمياوت` | `vcr.stubs.VCRFakeSocket.gettimeout` | دالة |
| `في_سي_آر_ستوبس_VCR_فاك_سوكيت_ريكف` | `vcr.stubs.VCRFakeSocket.recv` | دالة |
| `في_سي_آر_ستوبس_VCR_فاك_سوكيت_سيتيمياوت` | `vcr.stubs.VCRFakeSocket.settimeout` | دالة |
| `في_سي_آر_ستوبس_VCR_فاك_سوكيت_فيلينو` | `vcr.stubs.VCRFakeSocket.fileno` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون` | `vcr.stubs.VCRConnection` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_أغلق` | `vcr.stubs.VCRConnection.close` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_بوتريكويست` | `vcr.stubs.VCRConnection.putrequest` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_بوثيدير` | `vcr.stubs.VCRConnection.putheader` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_جيتريسبونس` | `vcr.stubs.VCRConnection.getresponse` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_ريكويست` | `vcr.stubs.VCRConnection.request` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_سيند` | `vcr.stubs.VCRConnection.send` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_ضبط_ديبوجليفيل` | `vcr.stubs.VCRConnection.set_debuglevel` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_كونيكت` | `vcr.stubs.VCRConnection.connect` | دالة |
| `في_سي_آر_ستوبس_VCR_كونيكتيون_يندهيديرس` | `vcr.stubs.VCRConnection.endheaders` | دالة |
| `في_سي_آر_ستوبس_بارس_هيديرس` | `vcr.stubs.parse_headers` | دالة |
| `في_سي_آر_ستوبس_تورنادو_ستوبس_فكر_فيتش_يمبل` | `vcr.stubs.tornado_stubs.vcr_fetch_impl` | دالة |
| `في_سي_آر_ستوبس_ريكويستس_ستوبس_VCR_ريكويستس_HTTPS_كونيكتيون` | `vcr.stubs.requests_stubs.VCRRequestsHTTPSConnection` | دالة |
| `في_سي_آر_ستوبس_ريكويستس_ستوبس_VCR_ريكويستس_HTTP_كونيكتيون` | `vcr.stubs.requests_stubs.VCRRequestsHTTPConnection` | دالة |
| `في_سي_آر_ستوبس_سيرياليز_هيديرس` | `vcr.stubs.serialize_headers` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس` | `vcr.stubs.VCRHTTPResponse` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_أغلق` | `vcr.stubs.VCRHTTPResponse.close` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_ابحث` | `vcr.stubs.VCRHTTPResponse.seek` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_اقرأ` | `vcr.stubs.VCRHTTPResponse.read` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_اقرأ_1` | `vcr.stubs.VCRHTTPResponse.read1` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_تدفق` | `vcr.stubs.VCRHTTPResponse.stream` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_تيل` | `vcr.stubs.VCRHTTPResponse.tell` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_جسون` | `vcr.stubs.VCRHTTPResponse.json` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_جلب_ريديريكت_لوكاتيون` | `vcr.stubs.VCRHTTPResponse.get_redirect_location` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_جيتكود` | `vcr.stubs.VCRHTTPResponse.getcode` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_جيثيدير` | `vcr.stubs.VCRHTTPResponse.getheader` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_جيثيديرس` | `vcr.stubs.VCRHTTPResponse.getheaders` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_درين_كون` | `vcr.stubs.VCRHTTPResponse.drain_conn` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدابل` | `vcr.stubs.VCRHTTPResponse.readable` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدال` | `vcr.stubs.VCRHTTPResponse.readall` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدلين` | `vcr.stubs.VCRHTTPResponse.readline` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدلينيس` | `vcr.stubs.VCRHTTPResponse.readlines` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدينتو` | `vcr.stubs.VCRHTTPResponse.readinto` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريليس_كون` | `vcr.stubs.VCRHTTPResponse.release_conn` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_سيكابل` | `vcr.stubs.VCRHTTPResponse.seekable` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_معلومات` | `vcr.stubs.VCRHTTPResponse.info` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_يساتي` | `vcr.stubs.VCRHTTPResponse.isatty` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_ريسبونس_يسكلوسيد` | `vcr.stubs.VCRHTTPResponse.isclosed` | دالة |
| `في_سي_آر_ستوبس_فكرهتب_كونيكتيون` | `vcr.stubs.VCRHTTPConnection` | دالة |
| `في_سي_آر_ستوبس_فكرهتبس_كونيكتيون` | `vcr.stubs.VCRHTTPSConnection` | دالة |
| `في_سي_آر_ستوبس_كومبات_جلب_هتبميساج` | `vcr.stubs.compat.get_httpmessage` | دالة |
| `في_سي_آر_ستوبس_كومبات_جلب_هيدير` | `vcr.stubs.compat.get_header` | دالة |
| `في_سي_آر_ستوبس_كومبات_جلب_هيدير_عناصر` | `vcr.stubs.compat.get_header_items` | دالة |
| `في_سي_آر_ستوبس_كومبات_جلب_هيديرس` | `vcr.stubs.compat.get_headers` | دالة |
| `في_سي_آر_ستوبس_هتبكس_ستوبس_فكر_هاندل_اسينك_ريكويست` | `vcr.stubs.httpx_stubs.vcr_handle_async_request` | دالة |
| `في_سي_آر_ستوبس_هتبكس_ستوبس_فكر_هاندل_ريكويست` | `vcr.stubs.httpx_stubs.vcr_handle_request` | دالة |
| `في_سي_آر_ستوبس_هتبليب_2_ستوبس_فكرهتب_كونيكتيون_ويث_مهلة` | `vcr.stubs.httplib2_stubs.VCRHTTPConnectionWithTimeout` | دالة |
| `في_سي_آر_ستوبس_هتبليب_2_ستوبس_فكرهتبس_كونيكتيون_ويث_مهلة` | `vcr.stubs.httplib2_stubs.VCRHTTPSConnectionWithTimeout` | دالة |
| `في_سي_آر_ستوبس_ورليب_3_ستوبس_VCR_ريكويستس_HTTPS_كونيكتيون` | `vcr.stubs.urllib3_stubs.VCRRequestsHTTPSConnection` | دالة |
| `في_سي_آر_ستوبس_ورليب_3_ستوبس_VCR_ريكويستس_HTTP_كونيكتيون` | `vcr.stubs.urllib3_stubs.VCRRequestsHTTPConnection` | دالة |
| `في_سي_آر_سيرياليز_ديسيرياليز` | `vcr.serialize.deserialize` | دالة |
| `في_سي_آر_سيرياليز_سيرياليز` | `vcr.serialize.serialize` | دالة |
| `في_سي_آر_سيرياليزيرس_جسونسيرياليزير_ديسيرياليز` | `vcr.serializers.jsonserializer.deserialize` | دالة |
| `في_سي_آر_سيرياليزيرس_جسونسيرياليزير_سيرياليز` | `vcr.serializers.jsonserializer.serialize` | دالة |
| `في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_إلى_بايتات` | `vcr.serializers.compat.convert_to_bytes` | دالة |
| `في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_إلى_ونيكود` | `vcr.serializers.compat.convert_to_unicode` | دالة |
| `في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_بودي_إلى_بايتات` | `vcr.serializers.compat.convert_body_to_bytes` | دالة |
| `في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_بودي_إلى_ونيكود` | `vcr.serializers.compat.convert_body_to_unicode` | دالة |
| `في_سي_آر_سيرياليزيرس_ياملسيرياليزير_ديسيرياليز` | `vcr.serializers.yamlserializer.deserialize` | دالة |
| `في_سي_آر_سيرياليزيرس_ياملسيرياليزير_سيرياليز` | `vcr.serializers.yamlserializer.serialize` | دالة |
| `في_سي_آر_سيرياليزيرس_ياملسيرياليزير_ويث_كوستوم_تاجس` | `vcr.serializers.yamlserializer.with_custom_tags` | دالة |
| `في_سي_آر_فيلتيرس_احذف_بوست_بيانات_باراميتيرس` | `vcr.filters.remove_post_data_parameters` | دالة |
| `في_سي_آر_فيلتيرس_احذف_كويري_باراميتيرس` | `vcr.filters.remove_query_parameters` | دالة |
| `في_سي_آر_فيلتيرس_احذف_هيديرس` | `vcr.filters.remove_headers` | دالة |
| `في_سي_آر_فيلتيرس_ديكود_ريسبونس` | `vcr.filters.decode_response` | دالة |
| `في_سي_آر_فيلتيرس_ديكومبريس_جزيب` | `vcr.filters.decompress_gzip` | دالة |
| `في_سي_آر_فيلتيرس_ديكومبريس_ديفلات` | `vcr.filters.decompress_deflate` | دالة |
| `في_سي_آر_فيلتيرس_ريبلاك_بودي_باراميتيرس` | `vcr.filters.replace_body_parameters` | دالة |
| `في_سي_آر_فيلتيرس_ريبلاك_بوست_بيانات_باراميتيرس` | `vcr.filters.replace_post_data_parameters` | دالة |
| `في_سي_آر_فيلتيرس_ريبلاك_كويري_باراميتيرس` | `vcr.filters.replace_query_parameters` | دالة |
| `في_سي_آر_فيلتيرس_ريبلاك_نص` | `vcr.filters.replace_text` | دالة |
| `في_سي_آر_فيلتيرس_ريبلاك_هيديرس` | `vcr.filters.replace_headers` | دالة |
| `في_سي_آر_فيلتيرس_سينسيتيف_بيانات_هوكس` | `vcr.filters.sensitive_data_hooks` | دالة |
| `في_سي_آر_كاسيت_كاسيت` | `vcr.cassette.Cassette` | دالة |
| `في_سي_آر_كاسيت_كاسيت_ألحق` | `vcr.cassette.Cassette.append` | دالة |
| `في_سي_آر_كاسيت_كاسيت_بلي_ريسبونس` | `vcr.cassette.Cassette.play_response` | دالة |
| `في_سي_آر_كاسيت_كاسيت_جد_ريكويستس_ويث_موست_مطابقات` | `vcr.cassette.Cassette.find_requests_with_most_matches` | دالة |
| `في_سي_آر_كاسيت_كاسيت_جلب_ميتاداتا` | `vcr.cassette.Cassette.get_metadata` | دالة |
| `في_سي_آر_كاسيت_كاسيت_حمّل` | `vcr.cassette.Cassette.load` | دالة |
| `في_سي_آر_كاسيت_كاسيت_ريسبونسيس_من` | `vcr.cassette.Cassette.responses_of` | دالة |
| `في_سي_آر_كاسيت_كاسيت_ريويند` | `vcr.cassette.Cassette.rewind` | دالة |
| `في_سي_آر_كاسيت_كاسيت_صفّي_ريكويست` | `vcr.cassette.Cassette.filter_request` | دالة |
| `في_سي_آر_كاسيت_كاسيت_كان_بلي_ريسبونس_فور` | `vcr.cassette.Cassette.can_play_response_for` | دالة |
| `في_سي_آر_كاسيت_كاسيت_كونتيكست_مزخرف` | `vcr.cassette.CassetteContextDecorator` | دالة |
| `في_سي_آر_كاسيت_كاسيت_كونتيكست_مزخرف_جلب_فونكتيون_اسم` | `vcr.cassette.CassetteContextDecorator.get_function_name` | دالة |
| `في_سي_آر_كاسيت_كاسيت_كونتيكست_مزخرف_فروم_ارجس` | `vcr.cassette.CassetteContextDecorator.from_args` | دالة |
| `في_سي_آر_كاسيت_كاسيت_وس` | `vcr.cassette.Cassette.use` | دالة |
| `في_سي_آر_كاسيت_كاسيت_وس_ارج_جيتير` | `vcr.cassette.Cassette.use_arg_getter` | دالة |
| `في_سي_آر_ماتشيرس_بودي` | `vcr.matchers.body` | دالة |
| `في_سي_آر_ماتشيرس_بورت` | `vcr.matchers.port` | دالة |
| `في_سي_آر_ماتشيرس_جلب_اسيرتيون_ميساج` | `vcr.matchers.get_assertion_message` | دالة |
| `في_سي_آر_ماتشيرس_جلب_ماتشيرس_ريسولتس` | `vcr.matchers.get_matchers_results` | دالة |
| `في_سي_آر_ماتشيرس_راو_بودي` | `vcr.matchers.raw_body` | دالة |
| `في_سي_آر_ماتشيرس_ريكويستس_طابق` | `vcr.matchers.requests_match` | دالة |
| `في_سي_آر_ماتشيرس_ستشيم` | `vcr.matchers.scheme` | دالة |
| `في_سي_آر_ماتشيرس_كويري` | `vcr.matchers.query` | دالة |
| `في_سي_آر_ماتشيرس_مسار` | `vcr.matchers.path` | دالة |
| `في_سي_آر_ماتشيرس_ميثود` | `vcr.matchers.method` | دالة |
| `في_سي_آر_ماتشيرس_هوست` | `vcr.matchers.host` | دالة |
| `في_سي_آر_ماتشيرس_هيديرس` | `vcr.matchers.headers` | دالة |
| `في_سي_آر_ماتشيرس_وري` | `vcr.matchers.uri` | دالة |
| `في_سي_آر_ميجراتيون_بريبروسيس_يامل` | `vcr.migration.preprocess_yaml` | دالة |
| `في_سي_آر_ميجراتيون_بويلد_وري` | `vcr.migration.build_uri` | دالة |
| `في_سي_آر_ميجراتيون_تري_ميجرات` | `vcr.migration.try_migrate` | دالة |
| `في_سي_آر_ميجراتيون_ميجرات` | `vcr.migration.migrate` | دالة |
| `في_سي_آر_ميجراتيون_ميجرات_جسون` | `vcr.migration.migrate_json` | دالة |
| `في_سي_آر_ميجراتيون_ميجرات_يمل` | `vcr.migration.migrate_yml` | دالة |
| `في_سي_آر_ميجراتيون_مين` | `vcr.migration.main` | دالة |
| `في_سي_آر_وتيل_اقرأ_بودي` | `vcr.util.read_body` | دالة |
| `في_سي_آر_وتيل_اوتو_ديكورات` | `vcr.util.auto_decorate` | دالة |
| `في_سي_آر_وتيل_قسّم_قاموس` | `vcr.util.partition_dict` | دالة |
| `في_سي_آر_وتيل_كاس_ينسينسيتيف_قاموس` | `vcr.util.CaseInsensitiveDict` | دالة |
| `في_سي_آر_وتيل_كاس_ينسينسيتيف_قاموس_انسخ` | `vcr.util.CaseInsensitiveDict.copy` | دالة |
| `في_سي_آر_وتيل_كاس_ينسينسيتيف_قاموس_لوير_عناصر` | `vcr.util.CaseInsensitiveDict.lower_items` | دالة |
| `في_سي_آر_وتيل_كومبوس` | `vcr.util.compose` | دالة |
| `في_سي_آر_ونيتيست_VCR_تيست_كاس` | `vcr.unittest.VCRTestCase` | دالة |
| `في_سي_آر_ونيتيست_VCR_ميكسين` | `vcr.unittest.VCRMixin` | دالة |
| `في_سي_آر_ونيتيست_VCR_ميكسين_ضبط_وب` | `vcr.unittest.VCRMixin.setUp` | دالة |
| `في_سي_آر_يرورس_كانوت_وفيروريت_يكسيستينج_كاسيت_استثناء` | `vcr.errors.CannotOverwriteExistingCassetteException` | دالة |
| `في_سي_آر_يرورس_ميسينج_ميتاداتا_خطأ` | `vcr.errors.MissingMetadataError` | دالة |
| `في_سي_آر_يرورس_ونهاندليد_HTTP_ريكويست_خطأ` | `vcr.errors.UnhandledHTTPRequestError` | دالة |
| `في_سي_آر_ريكورد_نمط_ريكورد_نمط_ALL` | `vcr.record_mode.RecordMode.ALL` | ثابت |
| `في_سي_آر_ريكورد_نمط_ريكورد_نمط_ANY` | `vcr.record_mode.RecordMode.ANY` | ثابت |
| `في_سي_آر_ريكورد_نمط_ريكورد_نمط_NEW_يبيسوديس` | `vcr.record_mode.RecordMode.NEW_EPISODES` | ثابت |
| `في_سي_آر_ريكورد_نمط_ريكورد_نمط_NONE` | `vcr.record_mode.RecordMode.NONE` | ثابت |
| `في_سي_آر_ريكورد_نمط_ريكورد_نمط_ONCE` | `vcr.record_mode.RecordMode.ONCE` | ثابت |
| `في_سي_آر_سيرياليز_كاسيت_فورمات_فيرسيون` | `vcr.serialize.CASSETTE_FORMAT_VERSION` | ثابت |
| `في_سي_آر_ماتشيرس_MAX_DIFF_LINES` | `vcr.matchers.MAX_DIFF_LINES` | ثابت |
| `في_سي_آر_ماتشيرس_MAX_DIFF_LINE_طول` | `vcr.matchers.MAX_DIFF_LINE_LENGTH` | ثابت |
| `في_سي_آر_يرورس_DOCS` | `vcr.errors.DOCS` | ثابت |
| `في_سي_آر_يرورس_MAX_BODY_بريفيو` | `vcr.errors.MAX_BODY_PREVIEW` | ثابت |
| `في_سي_آر_يرورس_MAX_SHOWN_سيميلار_ريكويستس` | `vcr.errors.MAX_SHOWN_SIMILAR_REQUESTS` | ثابت |
| `في_سي_آر_يرورس_بليباك_ريبيتس_DOCS` | `vcr.errors.PLAYBACK_REPEATS_DOCS` | ثابت |
| `في_سي_آر_يرورس_ريكورد_MODES_DOCS` | `vcr.errors.RECORD_MODES_DOCS` | ثابت |
| `في_سي_آر_يرورس_ريكويست_ماتشينج_DOCS` | `vcr.errors.REQUEST_MATCHING_DOCS` | ثابت |
| `في_سي_آر_يرورس_يجنور_ريكويستس_DOCS` | `vcr.errors.IGNORE_REQUESTS_DOCS` | ثابت |
