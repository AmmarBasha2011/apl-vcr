"""مولّد تلقائياً — مكتبة vcr لـ APL.

تسجيل طلبات HTTP.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vcr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VCR_FUNCS = {
    "في_سي_آر_إعداد_VCR": "vcr.config.VCR",
    "في_سي_آر_إعداد_VCR_تيست_كاس": "vcr.config.VCR.test_case",
    "في_سي_آر_إعداد_VCR_جلب_ميرجيد_إعداد": "vcr.config.VCR.get_merged_config",
    "في_سي_آر_إعداد_VCR_ريجيستير_بيرسيستير": "vcr.config.VCR.register_persister",
    "في_سي_آر_إعداد_VCR_ريجيستير_سيرياليزير": "vcr.config.VCR.register_serializer",
    "في_سي_آر_إعداد_VCR_ريجيستير_ماتشير": "vcr.config.VCR.register_matcher",
    "في_سي_آر_إعداد_VCR_وس_كاسيت": "vcr.config.VCR.use_cassette",
    "في_سي_آر_إعداد_VCR_يس_تيست_ميثود": "vcr.config.VCR.is_test_method",
    "في_سي_آر_إعداد_VCR_ينسور_سوفيكس": "vcr.config.VCR.ensure_suffix",
    "في_سي_آر_باتش_ريسيت_باتشيرس": "vcr.patch.reset_patchers",
    "في_سي_آر_باتش_فاليدات_سكيب_باتشيرس": "vcr.patch.validate_skip_patchers",
    "في_سي_آر_باتش_فورك_ريسيت": "vcr.patch.force_reset",
    "في_سي_آر_باتش_كاسيت_باتشير_بويلدير": "vcr.patch.CassettePatcherBuilder",
    "في_سي_آر_باتش_كاسيت_باتشير_بويلدير_بويلد": "vcr.patch.CassettePatcherBuilder.build",
    "في_سي_آر_باتش_كونيكتيون_ريموفير": "vcr.patch.ConnectionRemover",
    "في_سي_آر_باتش_كونيكتيون_ريموفير_أضف_كونيكتيون_إلى_بول_ينتري": "vcr.patch.ConnectionRemover.add_connection_to_pool_entry",
    "في_سي_آر_بيرسيستيرس_فيليسيستيم_فيليسيستيم_بيرسيستير": "vcr.persisters.filesystem.FilesystemPersister",
    "في_سي_آر_بيرسيستيرس_فيليسيستيم_فيليسيستيم_بيرسيستير_حمّل_كاسيت": "vcr.persisters.filesystem.FilesystemPersister.load_cassette",
    "في_سي_آر_بيرسيستيرس_فيليسيستيم_فيليسيستيم_بيرسيستير_ساف_كاسيت": "vcr.persisters.filesystem.FilesystemPersister.save_cassette",
    "في_سي_آر_بيرسيستيرس_فيليسيستيم_كاسيت_ديكود_خطأ": "vcr.persisters.filesystem.CassetteDecodeError",
    "في_سي_آر_بيرسيستيرس_فيليسيستيم_كاسيت_نوت_فاوند_خطأ": "vcr.persisters.filesystem.CassetteNotFoundError",
    "في_سي_آر_ريكورد_نمط_ريكورد_نمط": "vcr.record_mode.RecordMode",
    "في_سي_آر_ريكورد_نمط_فاليدات_ريكورد_نمط": "vcr.record_mode.validate_record_mode",
    "في_سي_آر_ريكويست_ريكويست": "vcr.request.Request",
    "في_سي_آر_ريكويست_ريكويست_أضف_هيدير": "vcr.request.Request.add_header",
    "في_سي_آر_ريكويست_هيديرس_قاموس": "vcr.request.HeadersDict",
    "في_سي_آر_ستوبس_VCR_فاك_سوكيت": "vcr.stubs.VCRFakeSocket",
    "في_سي_آر_ستوبس_VCR_فاك_سوكيت_أغلق": "vcr.stubs.VCRFakeSocket.close",
    "في_سي_آر_ستوبس_VCR_فاك_سوكيت_جيتيمياوت": "vcr.stubs.VCRFakeSocket.gettimeout",
    "في_سي_آر_ستوبس_VCR_فاك_سوكيت_ريكف": "vcr.stubs.VCRFakeSocket.recv",
    "في_سي_آر_ستوبس_VCR_فاك_سوكيت_سيتيمياوت": "vcr.stubs.VCRFakeSocket.settimeout",
    "في_سي_آر_ستوبس_VCR_فاك_سوكيت_فيلينو": "vcr.stubs.VCRFakeSocket.fileno",
    "في_سي_آر_ستوبس_VCR_كونيكتيون": "vcr.stubs.VCRConnection",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_أغلق": "vcr.stubs.VCRConnection.close",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_بوتريكويست": "vcr.stubs.VCRConnection.putrequest",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_بوثيدير": "vcr.stubs.VCRConnection.putheader",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_جيتريسبونس": "vcr.stubs.VCRConnection.getresponse",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_ريكويست": "vcr.stubs.VCRConnection.request",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_سيند": "vcr.stubs.VCRConnection.send",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_ضبط_ديبوجليفيل": "vcr.stubs.VCRConnection.set_debuglevel",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_كونيكت": "vcr.stubs.VCRConnection.connect",
    "في_سي_آر_ستوبس_VCR_كونيكتيون_يندهيديرس": "vcr.stubs.VCRConnection.endheaders",
    "في_سي_آر_ستوبس_بارس_هيديرس": "vcr.stubs.parse_headers",
    "في_سي_آر_ستوبس_تورنادو_ستوبس_فكر_فيتش_يمبل": "vcr.stubs.tornado_stubs.vcr_fetch_impl",
    "في_سي_آر_ستوبس_ريكويستس_ستوبس_VCR_ريكويستس_HTTPS_كونيكتيون": "vcr.stubs.requests_stubs.VCRRequestsHTTPSConnection",
    "في_سي_آر_ستوبس_ريكويستس_ستوبس_VCR_ريكويستس_HTTP_كونيكتيون": "vcr.stubs.requests_stubs.VCRRequestsHTTPConnection",
    "في_سي_آر_ستوبس_سيرياليز_هيديرس": "vcr.stubs.serialize_headers",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس": "vcr.stubs.VCRHTTPResponse",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_أغلق": "vcr.stubs.VCRHTTPResponse.close",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_ابحث": "vcr.stubs.VCRHTTPResponse.seek",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_اقرأ": "vcr.stubs.VCRHTTPResponse.read",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_اقرأ_1": "vcr.stubs.VCRHTTPResponse.read1",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_تدفق": "vcr.stubs.VCRHTTPResponse.stream",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_تيل": "vcr.stubs.VCRHTTPResponse.tell",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_جسون": "vcr.stubs.VCRHTTPResponse.json",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_جلب_ريديريكت_لوكاتيون": "vcr.stubs.VCRHTTPResponse.get_redirect_location",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_جيتكود": "vcr.stubs.VCRHTTPResponse.getcode",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_جيثيدير": "vcr.stubs.VCRHTTPResponse.getheader",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_جيثيديرس": "vcr.stubs.VCRHTTPResponse.getheaders",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_درين_كون": "vcr.stubs.VCRHTTPResponse.drain_conn",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدابل": "vcr.stubs.VCRHTTPResponse.readable",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدال": "vcr.stubs.VCRHTTPResponse.readall",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدلين": "vcr.stubs.VCRHTTPResponse.readline",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدلينيس": "vcr.stubs.VCRHTTPResponse.readlines",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريدينتو": "vcr.stubs.VCRHTTPResponse.readinto",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_ريليس_كون": "vcr.stubs.VCRHTTPResponse.release_conn",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_سيكابل": "vcr.stubs.VCRHTTPResponse.seekable",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_معلومات": "vcr.stubs.VCRHTTPResponse.info",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_يساتي": "vcr.stubs.VCRHTTPResponse.isatty",
    "في_سي_آر_ستوبس_فكرهتب_ريسبونس_يسكلوسيد": "vcr.stubs.VCRHTTPResponse.isclosed",
    "في_سي_آر_ستوبس_فكرهتب_كونيكتيون": "vcr.stubs.VCRHTTPConnection",
    "في_سي_آر_ستوبس_فكرهتبس_كونيكتيون": "vcr.stubs.VCRHTTPSConnection",
    "في_سي_آر_ستوبس_كومبات_جلب_هتبميساج": "vcr.stubs.compat.get_httpmessage",
    "في_سي_آر_ستوبس_كومبات_جلب_هيدير": "vcr.stubs.compat.get_header",
    "في_سي_آر_ستوبس_كومبات_جلب_هيدير_عناصر": "vcr.stubs.compat.get_header_items",
    "في_سي_آر_ستوبس_كومبات_جلب_هيديرس": "vcr.stubs.compat.get_headers",
    "في_سي_آر_ستوبس_هتبكس_ستوبس_فكر_هاندل_اسينك_ريكويست": "vcr.stubs.httpx_stubs.vcr_handle_async_request",
    "في_سي_آر_ستوبس_هتبكس_ستوبس_فكر_هاندل_ريكويست": "vcr.stubs.httpx_stubs.vcr_handle_request",
    "في_سي_آر_ستوبس_هتبليب_2_ستوبس_فكرهتب_كونيكتيون_ويث_مهلة": "vcr.stubs.httplib2_stubs.VCRHTTPConnectionWithTimeout",
    "في_سي_آر_ستوبس_هتبليب_2_ستوبس_فكرهتبس_كونيكتيون_ويث_مهلة": "vcr.stubs.httplib2_stubs.VCRHTTPSConnectionWithTimeout",
    "في_سي_آر_ستوبس_ورليب_3_ستوبس_VCR_ريكويستس_HTTPS_كونيكتيون": "vcr.stubs.urllib3_stubs.VCRRequestsHTTPSConnection",
    "في_سي_آر_ستوبس_ورليب_3_ستوبس_VCR_ريكويستس_HTTP_كونيكتيون": "vcr.stubs.urllib3_stubs.VCRRequestsHTTPConnection",
    "في_سي_آر_سيرياليز_ديسيرياليز": "vcr.serialize.deserialize",
    "في_سي_آر_سيرياليز_سيرياليز": "vcr.serialize.serialize",
    "في_سي_آر_سيرياليزيرس_جسونسيرياليزير_ديسيرياليز": "vcr.serializers.jsonserializer.deserialize",
    "في_سي_آر_سيرياليزيرس_جسونسيرياليزير_سيرياليز": "vcr.serializers.jsonserializer.serialize",
    "في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_إلى_بايتات": "vcr.serializers.compat.convert_to_bytes",
    "في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_إلى_ونيكود": "vcr.serializers.compat.convert_to_unicode",
    "في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_بودي_إلى_بايتات": "vcr.serializers.compat.convert_body_to_bytes",
    "في_سي_آر_سيرياليزيرس_كومبات_كونفيرت_بودي_إلى_ونيكود": "vcr.serializers.compat.convert_body_to_unicode",
    "في_سي_آر_سيرياليزيرس_ياملسيرياليزير_ديسيرياليز": "vcr.serializers.yamlserializer.deserialize",
    "في_سي_آر_سيرياليزيرس_ياملسيرياليزير_سيرياليز": "vcr.serializers.yamlserializer.serialize",
    "في_سي_آر_سيرياليزيرس_ياملسيرياليزير_ويث_كوستوم_تاجس": "vcr.serializers.yamlserializer.with_custom_tags",
    "في_سي_آر_فيلتيرس_احذف_بوست_بيانات_باراميتيرس": "vcr.filters.remove_post_data_parameters",
    "في_سي_آر_فيلتيرس_احذف_كويري_باراميتيرس": "vcr.filters.remove_query_parameters",
    "في_سي_آر_فيلتيرس_احذف_هيديرس": "vcr.filters.remove_headers",
    "في_سي_آر_فيلتيرس_ديكود_ريسبونس": "vcr.filters.decode_response",
    "في_سي_آر_فيلتيرس_ديكومبريس_جزيب": "vcr.filters.decompress_gzip",
    "في_سي_آر_فيلتيرس_ديكومبريس_ديفلات": "vcr.filters.decompress_deflate",
    "في_سي_آر_فيلتيرس_ريبلاك_بودي_باراميتيرس": "vcr.filters.replace_body_parameters",
    "في_سي_آر_فيلتيرس_ريبلاك_بوست_بيانات_باراميتيرس": "vcr.filters.replace_post_data_parameters",
    "في_سي_آر_فيلتيرس_ريبلاك_كويري_باراميتيرس": "vcr.filters.replace_query_parameters",
    "في_سي_آر_فيلتيرس_ريبلاك_نص": "vcr.filters.replace_text",
    "في_سي_آر_فيلتيرس_ريبلاك_هيديرس": "vcr.filters.replace_headers",
    "في_سي_آر_فيلتيرس_سينسيتيف_بيانات_هوكس": "vcr.filters.sensitive_data_hooks",
    "في_سي_آر_كاسيت_كاسيت": "vcr.cassette.Cassette",
    "في_سي_آر_كاسيت_كاسيت_ألحق": "vcr.cassette.Cassette.append",
    "في_سي_آر_كاسيت_كاسيت_بلي_ريسبونس": "vcr.cassette.Cassette.play_response",
    "في_سي_آر_كاسيت_كاسيت_جد_ريكويستس_ويث_موست_مطابقات": "vcr.cassette.Cassette.find_requests_with_most_matches",
    "في_سي_آر_كاسيت_كاسيت_جلب_ميتاداتا": "vcr.cassette.Cassette.get_metadata",
    "في_سي_آر_كاسيت_كاسيت_حمّل": "vcr.cassette.Cassette.load",
    "في_سي_آر_كاسيت_كاسيت_ريسبونسيس_من": "vcr.cassette.Cassette.responses_of",
    "في_سي_آر_كاسيت_كاسيت_ريويند": "vcr.cassette.Cassette.rewind",
    "في_سي_آر_كاسيت_كاسيت_صفّي_ريكويست": "vcr.cassette.Cassette.filter_request",
    "في_سي_آر_كاسيت_كاسيت_كان_بلي_ريسبونس_فور": "vcr.cassette.Cassette.can_play_response_for",
    "في_سي_آر_كاسيت_كاسيت_كونتيكست_مزخرف": "vcr.cassette.CassetteContextDecorator",
    "في_سي_آر_كاسيت_كاسيت_كونتيكست_مزخرف_جلب_فونكتيون_اسم": "vcr.cassette.CassetteContextDecorator.get_function_name",
    "في_سي_آر_كاسيت_كاسيت_كونتيكست_مزخرف_فروم_ارجس": "vcr.cassette.CassetteContextDecorator.from_args",
    "في_سي_آر_كاسيت_كاسيت_وس": "vcr.cassette.Cassette.use",
    "في_سي_آر_كاسيت_كاسيت_وس_ارج_جيتير": "vcr.cassette.Cassette.use_arg_getter",
    "في_سي_آر_ماتشيرس_بودي": "vcr.matchers.body",
    "في_سي_آر_ماتشيرس_بورت": "vcr.matchers.port",
    "في_سي_آر_ماتشيرس_جلب_اسيرتيون_ميساج": "vcr.matchers.get_assertion_message",
    "في_سي_آر_ماتشيرس_جلب_ماتشيرس_ريسولتس": "vcr.matchers.get_matchers_results",
    "في_سي_آر_ماتشيرس_راو_بودي": "vcr.matchers.raw_body",
    "في_سي_آر_ماتشيرس_ريكويستس_طابق": "vcr.matchers.requests_match",
    "في_سي_آر_ماتشيرس_ستشيم": "vcr.matchers.scheme",
    "في_سي_آر_ماتشيرس_كويري": "vcr.matchers.query",
    "في_سي_آر_ماتشيرس_مسار": "vcr.matchers.path",
    "في_سي_آر_ماتشيرس_ميثود": "vcr.matchers.method",
    "في_سي_آر_ماتشيرس_هوست": "vcr.matchers.host",
    "في_سي_آر_ماتشيرس_هيديرس": "vcr.matchers.headers",
    "في_سي_آر_ماتشيرس_وري": "vcr.matchers.uri",
    "في_سي_آر_ميجراتيون_بريبروسيس_يامل": "vcr.migration.preprocess_yaml",
    "في_سي_آر_ميجراتيون_بويلد_وري": "vcr.migration.build_uri",
    "في_سي_آر_ميجراتيون_تري_ميجرات": "vcr.migration.try_migrate",
    "في_سي_آر_ميجراتيون_ميجرات": "vcr.migration.migrate",
    "في_سي_آر_ميجراتيون_ميجرات_جسون": "vcr.migration.migrate_json",
    "في_سي_آر_ميجراتيون_ميجرات_يمل": "vcr.migration.migrate_yml",
    "في_سي_آر_ميجراتيون_مين": "vcr.migration.main",
    "في_سي_آر_وتيل_اقرأ_بودي": "vcr.util.read_body",
    "في_سي_آر_وتيل_اوتو_ديكورات": "vcr.util.auto_decorate",
    "في_سي_آر_وتيل_قسّم_قاموس": "vcr.util.partition_dict",
    "في_سي_آر_وتيل_كاس_ينسينسيتيف_قاموس": "vcr.util.CaseInsensitiveDict",
    "في_سي_آر_وتيل_كاس_ينسينسيتيف_قاموس_انسخ": "vcr.util.CaseInsensitiveDict.copy",
    "في_سي_آر_وتيل_كاس_ينسينسيتيف_قاموس_لوير_عناصر": "vcr.util.CaseInsensitiveDict.lower_items",
    "في_سي_آر_وتيل_كومبوس": "vcr.util.compose",
    "في_سي_آر_ونيتيست_VCR_تيست_كاس": "vcr.unittest.VCRTestCase",
    "في_سي_آر_ونيتيست_VCR_ميكسين": "vcr.unittest.VCRMixin",
    "في_سي_آر_ونيتيست_VCR_ميكسين_ضبط_وب": "vcr.unittest.VCRMixin.setUp",
    "في_سي_آر_يرورس_كانوت_وفيروريت_يكسيستينج_كاسيت_استثناء": "vcr.errors.CannotOverwriteExistingCassetteException",
    "في_سي_آر_يرورس_ميسينج_ميتاداتا_خطأ": "vcr.errors.MissingMetadataError",
    "في_سي_آر_يرورس_ونهاندليد_HTTP_ريكويست_خطأ": "vcr.errors.UnhandledHTTPRequestError",
}

VCR_CONSTS = {
    "في_سي_آر_ريكورد_نمط_ريكورد_نمط_ALL": "vcr.record_mode.RecordMode.ALL",
    "في_سي_آر_ريكورد_نمط_ريكورد_نمط_ANY": "vcr.record_mode.RecordMode.ANY",
    "في_سي_آر_ريكورد_نمط_ريكورد_نمط_NEW_يبيسوديس": "vcr.record_mode.RecordMode.NEW_EPISODES",
    "في_سي_آر_ريكورد_نمط_ريكورد_نمط_NONE": "vcr.record_mode.RecordMode.NONE",
    "في_سي_آر_ريكورد_نمط_ريكورد_نمط_ONCE": "vcr.record_mode.RecordMode.ONCE",
    "في_سي_آر_سيرياليز_كاسيت_فورمات_فيرسيون": "vcr.serialize.CASSETTE_FORMAT_VERSION",
    "في_سي_آر_ماتشيرس_MAX_DIFF_LINES": "vcr.matchers.MAX_DIFF_LINES",
    "في_سي_آر_ماتشيرس_MAX_DIFF_LINE_طول": "vcr.matchers.MAX_DIFF_LINE_LENGTH",
    "في_سي_آر_يرورس_DOCS": "vcr.errors.DOCS",
    "في_سي_آر_يرورس_MAX_BODY_بريفيو": "vcr.errors.MAX_BODY_PREVIEW",
    "في_سي_آر_يرورس_MAX_SHOWN_سيميلار_ريكويستس": "vcr.errors.MAX_SHOWN_SIMILAR_REQUESTS",
    "في_سي_آر_يرورس_بليباك_ريبيتس_DOCS": "vcr.errors.PLAYBACK_REPEATS_DOCS",
    "في_سي_آر_يرورس_ريكورد_MODES_DOCS": "vcr.errors.RECORD_MODES_DOCS",
    "في_سي_آر_يرورس_ريكويست_ماتشينج_DOCS": "vcr.errors.REQUEST_MATCHING_DOCS",
    "في_سي_آر_يرورس_يجنور_ريكويستس_DOCS": "vcr.errors.IGNORE_REQUESTS_DOCS",
}

IMPORT_MODULES = ['vcr', 'vcr.cassette', 'vcr.config', 'vcr.errors', 'vcr.filters', 'vcr.matchers', 'vcr.migration', 'vcr.patch', 'vcr.persisters.filesystem', 'vcr.record_mode', 'vcr.request', 'vcr.serialize', 'vcr.serializers.compat', 'vcr.serializers.jsonserializer', 'vcr.serializers.yamlserializer', 'vcr.stubs', 'vcr.stubs.compat', 'vcr.stubs.httplib2_stubs', 'vcr.stubs.httpx_stubs', 'vcr.stubs.requests_stubs', 'vcr.stubs.tornado_stubs', 'vcr.stubs.urllib3_stubs', 'vcr.unittest', 'vcr.util']
IMPORT_CHECK = r"(?<![\w.])(?:vcr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VCR_HELP = [
    "# vcr - تسجيل طلبات HTTP",
]

_VCR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vcr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VCR_CONSTS:
        return VCR_CONSTS[word]
    if word in VCR_FUNCS:
        return VCR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VCR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VCR_TOKEN.sub(_vcr_replace, text)
