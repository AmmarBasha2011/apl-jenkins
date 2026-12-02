# مكتبة jenkins للغة APL

واجهة جنكينز. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jenkins`.

## التثبيت

```
عمار مكتبة تحميل jenkins
```

أو من داخل مشروعك:

```apl
استورد jenkins
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jenkins`، فلازم تكون متسطبة:

```
pip install python-jenkins
```

## الكلمات اللي بتضيفها

**166 عنصراً عربياً** (الدوال: 99، الثوابت: 67).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جنكينز_باد_HTTP_استثناء` | `jenkins.BadHTTPException` | دالة |
| `جنكينز_بلوجينس_بلوجين` | `jenkins.plugins.Plugin` | دالة |
| `جنكينز_بلوجينس_بلوجين_فيرسيون` | `jenkins.plugins.PluginVersion` | دالة |
| `جنكينز_جينكينس` | `jenkins.Jenkins` | دالة |
| `جنكينز_جينكينس_إنشاء_بروموتيون` | `jenkins.Jenkins.create_promotion` | دالة |
| `جنكينز_جينكينس_إنشاء_جوب` | `jenkins.Jenkins.create_job` | دالة |
| `جنكينز_جينكينس_إنشاء_عرض` | `jenkins.Jenkins.create_view` | دالة |
| `جنكينز_جينكينس_إنشاء_فولدير` | `jenkins.Jenkins.create_folder` | دالة |
| `جنكينز_جينكينس_إنشاء_كريدينتيال` | `jenkins.Jenkins.create_credential` | دالة |
| `جنكينز_جينكينس_إنشاء_نود` | `jenkins.Jenkins.create_node` | دالة |
| `جنكينز_جينكينس_إيقاف_بويلد` | `jenkins.Jenkins.stop_build` | دالة |
| `جنكينز_جينكينس_احذف_بروموتيون` | `jenkins.Jenkins.delete_promotion` | دالة |
| `جنكينز_جينكينس_احذف_بويلد` | `jenkins.Jenkins.delete_build` | دالة |
| `جنكينز_جينكينس_احذف_جوب` | `jenkins.Jenkins.delete_job` | دالة |
| `جنكينز_جينكينس_احذف_عرض` | `jenkins.Jenkins.delete_view` | دالة |
| `جنكينز_جينكينس_احذف_كريدينتيال` | `jenkins.Jenkins.delete_credential` | دالة |
| `جنكينز_جينكينس_احذف_نود` | `jenkins.Jenkins.delete_node` | دالة |
| `جنكينز_جينكينس_استثناء` | `jenkins.JenkinsException` | دالة |
| `جنكينز_جينكينس_اسيرت_بروموتيون_يكسيستس` | `jenkins.Jenkins.assert_promotion_exists` | دالة |
| `جنكينز_جينكينس_اسيرت_جوب_يكسيستس` | `jenkins.Jenkins.assert_job_exists` | دالة |
| `جنكينز_جينكينس_اسيرت_عرض_يكسيستس` | `jenkins.Jenkins.assert_view_exists` | دالة |
| `جنكينز_جينكينس_اسيرت_فولدير` | `jenkins.Jenkins.assert_folder` | دالة |
| `جنكينز_جينكينس_اسيرت_كريدينتيال_يكسيستس` | `jenkins.Jenkins.assert_credential_exists` | دالة |
| `جنكينز_جينكينس_اسيرت_نود_يكسيستس` | `jenkins.Jenkins.assert_node_exists` | دالة |
| `جنكينز_جينكينس_انتظار_فور_نورمال_وب` | `jenkins.Jenkins.wait_for_normal_op` | دالة |
| `جنكينز_جينكينس_انسخ_جوب` | `jenkins.Jenkins.copy_job` | دالة |
| `جنكينز_جينكينس_بروموتيون_يكسيستس` | `jenkins.Jenkins.promotion_exists` | دالة |
| `جنكينز_جينكينس_بويلد_جوب` | `jenkins.Jenkins.build_job` | دالة |
| `جنكينز_جينكينس_بويلد_جوب_ورل` | `jenkins.Jenkins.build_job_url` | دالة |
| `جنكينز_جينكينس_تشيك_جينكينسفيل_سينتاكس` | `jenkins.Jenkins.check_jenkinsfile_syntax` | دالة |
| `جنكينز_جينكينس_جلب_بروموتيون_إعداد` | `jenkins.Jenkins.get_promotion_config` | دالة |
| `جنكينز_جينكينس_جلب_بروموتيون_اسم` | `jenkins.Jenkins.get_promotion_name` | دالة |
| `جنكينز_جينكينس_جلب_بروموتيونس` | `jenkins.Jenkins.get_promotions` | دالة |
| `جنكينز_جينكينس_جلب_بروموتيونس_معلومات` | `jenkins.Jenkins.get_promotions_info` | دالة |
| `جنكينز_جينكينس_جلب_بلوجين_معلومات` | `jenkins.Jenkins.get_plugin_info` | دالة |
| `جنكينز_جينكينس_جلب_بلوجينس` | `jenkins.Jenkins.get_plugins` | دالة |
| `جنكينز_جينكينس_جلب_بلوجينس_معلومات` | `jenkins.Jenkins.get_plugins_info` | دالة |
| `جنكينز_جينكينس_جلب_بويلد_ارتيفاكت` | `jenkins.Jenkins.get_build_artifact` | دالة |
| `جنكينز_جينكينس_جلب_بويلد_ارتيفاكت_اس_بايتات` | `jenkins.Jenkins.get_build_artifact_as_bytes` | دالة |
| `جنكينز_جينكينس_جلب_بويلد_تيست_ريبورت` | `jenkins.Jenkins.get_build_test_report` | دالة |
| `جنكينز_جينكينس_جلب_بويلد_ستاجيس` | `jenkins.Jenkins.get_build_stages` | دالة |
| `جنكينز_جينكينس_جلب_بويلد_كونسول_اوتبوت` | `jenkins.Jenkins.get_build_console_output` | دالة |
| `جنكينز_جينكينس_جلب_بويلد_معلومات` | `jenkins.Jenkins.get_build_info` | دالة |
| `جنكينز_جينكينس_جلب_بويلد_ينف_فارس` | `jenkins.Jenkins.get_build_env_vars` | دالة |
| `جنكينز_جينكينس_جلب_جوب_إعداد` | `jenkins.Jenkins.get_job_config` | دالة |
| `جنكينز_جينكينس_جلب_جوب_اسم` | `jenkins.Jenkins.get_job_name` | دالة |
| `جنكينز_جينكينس_جلب_جوب_معلومات` | `jenkins.Jenkins.get_job_info` | دالة |
| `جنكينز_جينكينس_جلب_جوب_معلومات_ريجيكس` | `jenkins.Jenkins.get_job_info_regex` | دالة |
| `جنكينز_جينكينس_جلب_جوبس` | `jenkins.Jenkins.get_jobs` | دالة |
| `جنكينز_جينكينس_جلب_رونينج_بويلدس` | `jenkins.Jenkins.get_running_builds` | دالة |
| `جنكينز_جينكينس_جلب_عرض_إعداد` | `jenkins.Jenkins.get_view_config` | دالة |
| `جنكينز_جينكينس_جلب_عرض_اسم` | `jenkins.Jenkins.get_view_name` | دالة |
| `جنكينز_جينكينس_جلب_عروض` | `jenkins.Jenkins.get_views` | دالة |
| `جنكينز_جينكينس_جلب_فيرسيون` | `jenkins.Jenkins.get_version` | دالة |
| `جنكينز_جينكينس_جلب_كريدينتيال_إعداد` | `jenkins.Jenkins.get_credential_config` | دالة |
| `جنكينز_جينكينس_جلب_كريدينتيال_معلومات` | `jenkins.Jenkins.get_credential_info` | دالة |
| `جنكينز_جينكينس_جلب_كل_جوبس` | `jenkins.Jenkins.get_all_jobs` | دالة |
| `جنكينز_جينكينس_جلب_كويوي_عنصر` | `jenkins.Jenkins.get_queue_item` | دالة |
| `جنكينز_جينكينس_جلب_كويوي_معلومات` | `jenkins.Jenkins.get_queue_info` | دالة |
| `جنكينز_جينكينس_جلب_معلومات` | `jenkins.Jenkins.get_info` | دالة |
| `جنكينز_جينكينس_جلب_نود_إعداد` | `jenkins.Jenkins.get_node_config` | دالة |
| `جنكينز_جينكينس_جلب_نود_معلومات` | `jenkins.Jenkins.get_node_info` | دالة |
| `جنكينز_جينكينس_جلب_نوديس` | `jenkins.Jenkins.get_nodes` | دالة |
| `جنكينز_جينكينس_جلب_نوديس_ويث_معلومات` | `jenkins.Jenkins.get_nodes_with_info` | دالة |
| `جنكينز_جينكينس_جلب_وهومي` | `jenkins.Jenkins.get_whoami` | دالة |
| `جنكينز_جينكينس_جوب_يكسيستس` | `jenkins.Jenkins.job_exists` | دالة |
| `جنكينز_جينكينس_جوبس_عدد` | `jenkins.Jenkins.jobs_count` | دالة |
| `جنكينز_جينكينس_جينكينس_افتح` | `jenkins.Jenkins.jenkins_open` | دالة |
| `جنكينز_جينكينس_جينكينس_افتح_تدفق` | `jenkins.Jenkins.jenkins_open_stream` | دالة |
| `جنكينز_جينكينس_جينكينس_ريكويست` | `jenkins.Jenkins.jenkins_request` | دالة |
| `جنكينز_جينكينس_ديبوج_جوب_معلومات` | `jenkins.Jenkins.debug_job_info` | دالة |
| `جنكينز_جينكينس_ديسابل_جوب` | `jenkins.Jenkins.disable_job` | دالة |
| `جنكينز_جينكينس_ديسابل_نود` | `jenkins.Jenkins.disable_node` | دالة |
| `جنكينز_جينكينس_ريكونفيج_بروموتيون` | `jenkins.Jenkins.reconfig_promotion` | دالة |
| `جنكينز_جينكينس_ريكونفيج_جوب` | `jenkins.Jenkins.reconfig_job` | دالة |
| `جنكينز_جينكينس_ريكونفيج_عرض` | `jenkins.Jenkins.reconfig_view` | دالة |
| `جنكينز_جينكينس_ريكونفيج_كريدينتيال` | `jenkins.Jenkins.reconfig_credential` | دالة |
| `جنكينز_جينكينس_ريكونفيج_نود` | `jenkins.Jenkins.reconfig_node` | دالة |
| `جنكينز_جينكينس_رينام_جوب` | `jenkins.Jenkins.rename_job` | دالة |
| `جنكينز_جينكينس_شغّل_سكريبت` | `jenkins.Jenkins.run_script` | دالة |
| `جنكينز_جينكينس_ضبط_التالي_بويلد_رقم` | `jenkins.Jenkins.set_next_build_number` | دالة |
| `جنكينز_جينكينس_عرض_يكسيستس` | `jenkins.Jenkins.view_exists` | دالة |
| `جنكينز_جينكينس_قائمة_كريدينتيالس` | `jenkins.Jenkins.list_credentials` | دالة |
| `جنكينز_جينكينس_كانسيل_كويوي` | `jenkins.Jenkins.cancel_queue` | دالة |
| `جنكينز_جينكينس_كريدينتيال_يكسيستس` | `jenkins.Jenkins.credential_exists` | دالة |
| `جنكينز_جينكينس_كويت_دون` | `jenkins.Jenkins.quiet_down` | دالة |
| `جنكينز_جينكينس_ميب_أضف_كرومب` | `jenkins.Jenkins.maybe_add_crumb` | دالة |
| `جنكينز_جينكينس_نود_يكسيستس` | `jenkins.Jenkins.node_exists` | دالة |
| `جنكينز_جينكينس_وبسيرت_جوب` | `jenkins.Jenkins.upsert_job` | دالة |
| `جنكينز_جينكينس_ويبياوت_جوب_وركسباك` | `jenkins.Jenkins.wipeout_job_workspace` | دالة |
| `جنكينز_جينكينس_يس_فولدير` | `jenkins.Jenkins.is_folder` | دالة |
| `جنكينز_جينكينس_ينابل_جوب` | `jenkins.Jenkins.enable_job` | دالة |
| `جنكينز_جينكينس_ينابل_نود` | `jenkins.Jenkins.enable_node` | دالة |
| `جنكينز_جينكينس_ينستال_بلوجين` | `jenkins.Jenkins.install_plugin` | دالة |
| `جنكينز_مهلة_استثناء` | `jenkins.TimeoutException` | دالة |
| `جنكينز_نوت_فاوند_استثناء` | `jenkins.NotFoundException` | دالة |
| `جنكينز_ورابيد_سيسيون` | `jenkins.WrappedSession` | دالة |
| `جنكينز_ورابيد_سيسيون_ميرج_ينفيرونمينت_سيتينجس` | `jenkins.WrappedSession.merge_environment_settings` | دالة |
| `جنكينز_يمبتي_ريسبونس_استثناء` | `jenkins.EmptyResponseException` | دالة |
| `جنكينز_ALL_بويلدس` | `jenkins.ALL_BUILDS` | ثابت |
| `جنكينز_BUILD_ENV_VARS` | `jenkins.BUILD_ENV_VARS` | ثابت |
| `جنكينز_BUILD_INFO` | `jenkins.BUILD_INFO` | ثابت |
| `جنكينز_BUILD_JOB` | `jenkins.BUILD_JOB` | ثابت |
| `جنكينز_BUILD_TEST_ريبورت` | `jenkins.BUILD_TEST_REPORT` | ثابت |
| `جنكينز_BUILD_WITH_بارامس_JOB` | `jenkins.BUILD_WITH_PARAMS_JOB` | ثابت |
| `جنكينز_BUILD_ارتيفاكت` | `jenkins.BUILD_ARTIFACT` | ثابت |
| `جنكينز_BUILD_ستاجيس` | `jenkins.BUILD_STAGES` | ثابت |
| `جنكينز_BUILD_كونسول_اوتبوت` | `jenkins.BUILD_CONSOLE_OUTPUT` | ثابت |
| `جنكينز_CHECK_جينكينسفيل_سينتاكس` | `jenkins.CHECK_JENKINSFILE_SYNTAX` | ثابت |
| `جنكينز_COPY_JOB` | `jenkins.COPY_JOB` | ثابت |
| `جنكينز_CRUMB_URL` | `jenkins.CRUMB_URL` | ثابت |
| `جنكينز_EMPTY_PROMO_إعداد_XML` | `jenkins.EMPTY_PROMO_CONFIG_XML` | ثابت |
| `جنكينز_EMPTY_VIEW_إعداد_XML` | `jenkins.EMPTY_VIEW_CONFIG_XML` | ثابت |
| `جنكينز_EMPTY_إعداد_XML` | `jenkins.EMPTY_CONFIG_XML` | ثابت |
| `جنكينز_EMPTY_فولدير_XML` | `jenkins.EMPTY_FOLDER_XML` | ثابت |
| `جنكينز_INFO` | `jenkins.INFO` | ثابت |
| `جنكينز_JOBS_QUERY` | `jenkins.JOBS_QUERY` | ثابت |
| `جنكينز_JOBS_QUERY_TREE` | `jenkins.JOBS_QUERY_TREE` | ثابت |
| `جنكينز_JOB_INFO` | `jenkins.JOB_INFO` | ثابت |
| `جنكينز_JOB_NAME` | `jenkins.JOB_NAME` | ثابت |
| `جنكينز_LIST_كريدينتيالس` | `jenkins.LIST_CREDENTIALS` | ثابت |
| `جنكينز_NODE_INFO` | `jenkins.NODE_INFO` | ثابت |
| `جنكينز_NODE_LIST` | `jenkins.NODE_LIST` | ثابت |
| `جنكينز_NODE_TYPE` | `jenkins.NODE_TYPE` | ثابت |
| `جنكينز_NODE_سكريبت_TEXT` | `jenkins.NODE_SCRIPT_TEXT` | ثابت |
| `جنكينز_PROMO_ريكونفيج_XML` | `jenkins.PROMO_RECONFIG_XML` | ثابت |
| `جنكينز_QUIET_DOWN` | `jenkins.QUIET_DOWN` | ثابت |
| `جنكينز_Q_INFO` | `jenkins.Q_INFO` | ثابت |
| `جنكينز_Q_ITEM` | `jenkins.Q_ITEM` | ثابت |
| `جنكينز_SET_JOB_BUILD_رقم` | `jenkins.SET_JOB_BUILD_NUMBER` | ثابت |
| `جنكينز_STOP_BUILD` | `jenkins.STOP_BUILD` | ثابت |
| `جنكينز_VIEW_JOBS` | `jenkins.VIEW_JOBS` | ثابت |
| `جنكينز_VIEW_NAME` | `jenkins.VIEW_NAME` | ثابت |
| `جنكينز_إعداد_JOB` | `jenkins.CONFIG_JOB` | ثابت |
| `جنكينز_إعداد_NODE` | `jenkins.CONFIG_NODE` | ثابت |
| `جنكينز_إعداد_VIEW` | `jenkins.CONFIG_VIEW` | ثابت |
| `جنكينز_إعداد_بروموتيون` | `jenkins.CONFIG_PROMOTION` | ثابت |
| `جنكينز_إعداد_كريدينتيال` | `jenkins.CONFIG_CREDENTIAL` | ثابت |
| `جنكينز_إنشاء_JOB` | `jenkins.CREATE_JOB` | ثابت |
| `جنكينز_إنشاء_NODE` | `jenkins.CREATE_NODE` | ثابت |
| `جنكينز_إنشاء_VIEW` | `jenkins.CREATE_VIEW` | ثابت |
| `جنكينز_إنشاء_بروموتيون` | `jenkins.CREATE_PROMOTION` | ثابت |
| `جنكينز_إنشاء_كريدينتيال` | `jenkins.CREATE_CREDENTIAL` | ثابت |
| `جنكينز_احذف_BUILD` | `jenkins.DELETE_BUILD` | ثابت |
| `جنكينز_احذف_JOB` | `jenkins.DELETE_JOB` | ثابت |
| `جنكينز_احذف_NODE` | `jenkins.DELETE_NODE` | ثابت |
| `جنكينز_احذف_VIEW` | `jenkins.DELETE_VIEW` | ثابت |
| `جنكينز_احذف_بروموتيون` | `jenkins.DELETE_PROMOTION` | ثابت |
| `جنكينز_افتراضي_ريتريس` | `jenkins.DEFAULT_RETRIES` | ثابت |
| `جنكينز_بروموتيون_INFO` | `jenkins.PROMOTION_INFO` | ثابت |
| `جنكينز_بروموتيون_NAME` | `jenkins.PROMOTION_NAME` | ثابت |
| `جنكينز_بلوجين_INFO` | `jenkins.PLUGIN_INFO` | ثابت |
| `جنكينز_توجل_وفلين` | `jenkins.TOGGLE_OFFLINE` | ثابت |
| `جنكينز_ديسابل_JOB` | `jenkins.DISABLE_JOB` | ثابت |
| `جنكينز_ريكونفيج_XML` | `jenkins.RECONFIG_XML` | ثابت |
| `جنكينز_رينام_JOB` | `jenkins.RENAME_JOB` | ثابت |
| `جنكينز_سكريبت_TEXT` | `jenkins.SCRIPT_TEXT` | ثابت |
| `جنكينز_كانسيل_QUEUE` | `jenkins.CANCEL_QUEUE` | ثابت |
| `جنكينز_كريدينتيال_INFO` | `jenkins.CREDENTIAL_INFO` | ثابت |
| `جنكينز_لاونتشير_JNLP` | `jenkins.LAUNCHER_JNLP` | ثابت |
| `جنكينز_لاونتشير_SSH` | `jenkins.LAUNCHER_SSH` | ثابت |
| `جنكينز_لاونتشير_كوماند` | `jenkins.LAUNCHER_COMMAND` | ثابت |
| `جنكينز_لاونتشير_نوافذ_سيرفيك` | `jenkins.LAUNCHER_WINDOWS_SERVICE` | ثابت |
| `جنكينز_وهومي_URL` | `jenkins.WHOAMI_URL` | ثابت |
| `جنكينز_ويبياوت_JOB_وركسباك` | `jenkins.WIPEOUT_JOB_WORKSPACE` | ثابت |
| `جنكينز_ينابل_JOB` | `jenkins.ENABLE_JOB` | ثابت |
