"""مولّد تلقائياً — مكتبة jenkins لـ APL.

واجهة جنكينز.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jenkins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JENKINS_FUNCS = {
    "جنكينز_باد_HTTP_استثناء": "jenkins.BadHTTPException",
    "جنكينز_بلوجينس_بلوجين": "jenkins.plugins.Plugin",
    "جنكينز_بلوجينس_بلوجين_فيرسيون": "jenkins.plugins.PluginVersion",
    "جنكينز_جينكينس": "jenkins.Jenkins",
    "جنكينز_جينكينس_إنشاء_بروموتيون": "jenkins.Jenkins.create_promotion",
    "جنكينز_جينكينس_إنشاء_جوب": "jenkins.Jenkins.create_job",
    "جنكينز_جينكينس_إنشاء_عرض": "jenkins.Jenkins.create_view",
    "جنكينز_جينكينس_إنشاء_فولدير": "jenkins.Jenkins.create_folder",
    "جنكينز_جينكينس_إنشاء_كريدينتيال": "jenkins.Jenkins.create_credential",
    "جنكينز_جينكينس_إنشاء_نود": "jenkins.Jenkins.create_node",
    "جنكينز_جينكينس_إيقاف_بويلد": "jenkins.Jenkins.stop_build",
    "جنكينز_جينكينس_احذف_بروموتيون": "jenkins.Jenkins.delete_promotion",
    "جنكينز_جينكينس_احذف_بويلد": "jenkins.Jenkins.delete_build",
    "جنكينز_جينكينس_احذف_جوب": "jenkins.Jenkins.delete_job",
    "جنكينز_جينكينس_احذف_عرض": "jenkins.Jenkins.delete_view",
    "جنكينز_جينكينس_احذف_كريدينتيال": "jenkins.Jenkins.delete_credential",
    "جنكينز_جينكينس_احذف_نود": "jenkins.Jenkins.delete_node",
    "جنكينز_جينكينس_استثناء": "jenkins.JenkinsException",
    "جنكينز_جينكينس_اسيرت_بروموتيون_يكسيستس": "jenkins.Jenkins.assert_promotion_exists",
    "جنكينز_جينكينس_اسيرت_جوب_يكسيستس": "jenkins.Jenkins.assert_job_exists",
    "جنكينز_جينكينس_اسيرت_عرض_يكسيستس": "jenkins.Jenkins.assert_view_exists",
    "جنكينز_جينكينس_اسيرت_فولدير": "jenkins.Jenkins.assert_folder",
    "جنكينز_جينكينس_اسيرت_كريدينتيال_يكسيستس": "jenkins.Jenkins.assert_credential_exists",
    "جنكينز_جينكينس_اسيرت_نود_يكسيستس": "jenkins.Jenkins.assert_node_exists",
    "جنكينز_جينكينس_انتظار_فور_نورمال_وب": "jenkins.Jenkins.wait_for_normal_op",
    "جنكينز_جينكينس_انسخ_جوب": "jenkins.Jenkins.copy_job",
    "جنكينز_جينكينس_بروموتيون_يكسيستس": "jenkins.Jenkins.promotion_exists",
    "جنكينز_جينكينس_بويلد_جوب": "jenkins.Jenkins.build_job",
    "جنكينز_جينكينس_بويلد_جوب_ورل": "jenkins.Jenkins.build_job_url",
    "جنكينز_جينكينس_تشيك_جينكينسفيل_سينتاكس": "jenkins.Jenkins.check_jenkinsfile_syntax",
    "جنكينز_جينكينس_جلب_بروموتيون_إعداد": "jenkins.Jenkins.get_promotion_config",
    "جنكينز_جينكينس_جلب_بروموتيون_اسم": "jenkins.Jenkins.get_promotion_name",
    "جنكينز_جينكينس_جلب_بروموتيونس": "jenkins.Jenkins.get_promotions",
    "جنكينز_جينكينس_جلب_بروموتيونس_معلومات": "jenkins.Jenkins.get_promotions_info",
    "جنكينز_جينكينس_جلب_بلوجين_معلومات": "jenkins.Jenkins.get_plugin_info",
    "جنكينز_جينكينس_جلب_بلوجينس": "jenkins.Jenkins.get_plugins",
    "جنكينز_جينكينس_جلب_بلوجينس_معلومات": "jenkins.Jenkins.get_plugins_info",
    "جنكينز_جينكينس_جلب_بويلد_ارتيفاكت": "jenkins.Jenkins.get_build_artifact",
    "جنكينز_جينكينس_جلب_بويلد_ارتيفاكت_اس_بايتات": "jenkins.Jenkins.get_build_artifact_as_bytes",
    "جنكينز_جينكينس_جلب_بويلد_تيست_ريبورت": "jenkins.Jenkins.get_build_test_report",
    "جنكينز_جينكينس_جلب_بويلد_ستاجيس": "jenkins.Jenkins.get_build_stages",
    "جنكينز_جينكينس_جلب_بويلد_كونسول_اوتبوت": "jenkins.Jenkins.get_build_console_output",
    "جنكينز_جينكينس_جلب_بويلد_معلومات": "jenkins.Jenkins.get_build_info",
    "جنكينز_جينكينس_جلب_بويلد_ينف_فارس": "jenkins.Jenkins.get_build_env_vars",
    "جنكينز_جينكينس_جلب_جوب_إعداد": "jenkins.Jenkins.get_job_config",
    "جنكينز_جينكينس_جلب_جوب_اسم": "jenkins.Jenkins.get_job_name",
    "جنكينز_جينكينس_جلب_جوب_معلومات": "jenkins.Jenkins.get_job_info",
    "جنكينز_جينكينس_جلب_جوب_معلومات_ريجيكس": "jenkins.Jenkins.get_job_info_regex",
    "جنكينز_جينكينس_جلب_جوبس": "jenkins.Jenkins.get_jobs",
    "جنكينز_جينكينس_جلب_رونينج_بويلدس": "jenkins.Jenkins.get_running_builds",
    "جنكينز_جينكينس_جلب_عرض_إعداد": "jenkins.Jenkins.get_view_config",
    "جنكينز_جينكينس_جلب_عرض_اسم": "jenkins.Jenkins.get_view_name",
    "جنكينز_جينكينس_جلب_عروض": "jenkins.Jenkins.get_views",
    "جنكينز_جينكينس_جلب_فيرسيون": "jenkins.Jenkins.get_version",
    "جنكينز_جينكينس_جلب_كريدينتيال_إعداد": "jenkins.Jenkins.get_credential_config",
    "جنكينز_جينكينس_جلب_كريدينتيال_معلومات": "jenkins.Jenkins.get_credential_info",
    "جنكينز_جينكينس_جلب_كل_جوبس": "jenkins.Jenkins.get_all_jobs",
    "جنكينز_جينكينس_جلب_كويوي_عنصر": "jenkins.Jenkins.get_queue_item",
    "جنكينز_جينكينس_جلب_كويوي_معلومات": "jenkins.Jenkins.get_queue_info",
    "جنكينز_جينكينس_جلب_معلومات": "jenkins.Jenkins.get_info",
    "جنكينز_جينكينس_جلب_نود_إعداد": "jenkins.Jenkins.get_node_config",
    "جنكينز_جينكينس_جلب_نود_معلومات": "jenkins.Jenkins.get_node_info",
    "جنكينز_جينكينس_جلب_نوديس": "jenkins.Jenkins.get_nodes",
    "جنكينز_جينكينس_جلب_نوديس_ويث_معلومات": "jenkins.Jenkins.get_nodes_with_info",
    "جنكينز_جينكينس_جلب_وهومي": "jenkins.Jenkins.get_whoami",
    "جنكينز_جينكينس_جوب_يكسيستس": "jenkins.Jenkins.job_exists",
    "جنكينز_جينكينس_جوبس_عدد": "jenkins.Jenkins.jobs_count",
    "جنكينز_جينكينس_جينكينس_افتح": "jenkins.Jenkins.jenkins_open",
    "جنكينز_جينكينس_جينكينس_افتح_تدفق": "jenkins.Jenkins.jenkins_open_stream",
    "جنكينز_جينكينس_جينكينس_ريكويست": "jenkins.Jenkins.jenkins_request",
    "جنكينز_جينكينس_ديبوج_جوب_معلومات": "jenkins.Jenkins.debug_job_info",
    "جنكينز_جينكينس_ديسابل_جوب": "jenkins.Jenkins.disable_job",
    "جنكينز_جينكينس_ديسابل_نود": "jenkins.Jenkins.disable_node",
    "جنكينز_جينكينس_ريكونفيج_بروموتيون": "jenkins.Jenkins.reconfig_promotion",
    "جنكينز_جينكينس_ريكونفيج_جوب": "jenkins.Jenkins.reconfig_job",
    "جنكينز_جينكينس_ريكونفيج_عرض": "jenkins.Jenkins.reconfig_view",
    "جنكينز_جينكينس_ريكونفيج_كريدينتيال": "jenkins.Jenkins.reconfig_credential",
    "جنكينز_جينكينس_ريكونفيج_نود": "jenkins.Jenkins.reconfig_node",
    "جنكينز_جينكينس_رينام_جوب": "jenkins.Jenkins.rename_job",
    "جنكينز_جينكينس_شغّل_سكريبت": "jenkins.Jenkins.run_script",
    "جنكينز_جينكينس_ضبط_التالي_بويلد_رقم": "jenkins.Jenkins.set_next_build_number",
    "جنكينز_جينكينس_عرض_يكسيستس": "jenkins.Jenkins.view_exists",
    "جنكينز_جينكينس_قائمة_كريدينتيالس": "jenkins.Jenkins.list_credentials",
    "جنكينز_جينكينس_كانسيل_كويوي": "jenkins.Jenkins.cancel_queue",
    "جنكينز_جينكينس_كريدينتيال_يكسيستس": "jenkins.Jenkins.credential_exists",
    "جنكينز_جينكينس_كويت_دون": "jenkins.Jenkins.quiet_down",
    "جنكينز_جينكينس_ميب_أضف_كرومب": "jenkins.Jenkins.maybe_add_crumb",
    "جنكينز_جينكينس_نود_يكسيستس": "jenkins.Jenkins.node_exists",
    "جنكينز_جينكينس_وبسيرت_جوب": "jenkins.Jenkins.upsert_job",
    "جنكينز_جينكينس_ويبياوت_جوب_وركسباك": "jenkins.Jenkins.wipeout_job_workspace",
    "جنكينز_جينكينس_يس_فولدير": "jenkins.Jenkins.is_folder",
    "جنكينز_جينكينس_ينابل_جوب": "jenkins.Jenkins.enable_job",
    "جنكينز_جينكينس_ينابل_نود": "jenkins.Jenkins.enable_node",
    "جنكينز_جينكينس_ينستال_بلوجين": "jenkins.Jenkins.install_plugin",
    "جنكينز_مهلة_استثناء": "jenkins.TimeoutException",
    "جنكينز_نوت_فاوند_استثناء": "jenkins.NotFoundException",
    "جنكينز_ورابيد_سيسيون": "jenkins.WrappedSession",
    "جنكينز_ورابيد_سيسيون_ميرج_ينفيرونمينت_سيتينجس": "jenkins.WrappedSession.merge_environment_settings",
    "جنكينز_يمبتي_ريسبونس_استثناء": "jenkins.EmptyResponseException",
}

JENKINS_CONSTS = {
    "جنكينز_ALL_بويلدس": "jenkins.ALL_BUILDS",
    "جنكينز_BUILD_ENV_VARS": "jenkins.BUILD_ENV_VARS",
    "جنكينز_BUILD_INFO": "jenkins.BUILD_INFO",
    "جنكينز_BUILD_JOB": "jenkins.BUILD_JOB",
    "جنكينز_BUILD_TEST_ريبورت": "jenkins.BUILD_TEST_REPORT",
    "جنكينز_BUILD_WITH_بارامس_JOB": "jenkins.BUILD_WITH_PARAMS_JOB",
    "جنكينز_BUILD_ارتيفاكت": "jenkins.BUILD_ARTIFACT",
    "جنكينز_BUILD_ستاجيس": "jenkins.BUILD_STAGES",
    "جنكينز_BUILD_كونسول_اوتبوت": "jenkins.BUILD_CONSOLE_OUTPUT",
    "جنكينز_CHECK_جينكينسفيل_سينتاكس": "jenkins.CHECK_JENKINSFILE_SYNTAX",
    "جنكينز_COPY_JOB": "jenkins.COPY_JOB",
    "جنكينز_CRUMB_URL": "jenkins.CRUMB_URL",
    "جنكينز_EMPTY_PROMO_إعداد_XML": "jenkins.EMPTY_PROMO_CONFIG_XML",
    "جنكينز_EMPTY_VIEW_إعداد_XML": "jenkins.EMPTY_VIEW_CONFIG_XML",
    "جنكينز_EMPTY_إعداد_XML": "jenkins.EMPTY_CONFIG_XML",
    "جنكينز_EMPTY_فولدير_XML": "jenkins.EMPTY_FOLDER_XML",
    "جنكينز_INFO": "jenkins.INFO",
    "جنكينز_JOBS_QUERY": "jenkins.JOBS_QUERY",
    "جنكينز_JOBS_QUERY_TREE": "jenkins.JOBS_QUERY_TREE",
    "جنكينز_JOB_INFO": "jenkins.JOB_INFO",
    "جنكينز_JOB_NAME": "jenkins.JOB_NAME",
    "جنكينز_LIST_كريدينتيالس": "jenkins.LIST_CREDENTIALS",
    "جنكينز_NODE_INFO": "jenkins.NODE_INFO",
    "جنكينز_NODE_LIST": "jenkins.NODE_LIST",
    "جنكينز_NODE_TYPE": "jenkins.NODE_TYPE",
    "جنكينز_NODE_سكريبت_TEXT": "jenkins.NODE_SCRIPT_TEXT",
    "جنكينز_PROMO_ريكونفيج_XML": "jenkins.PROMO_RECONFIG_XML",
    "جنكينز_QUIET_DOWN": "jenkins.QUIET_DOWN",
    "جنكينز_Q_INFO": "jenkins.Q_INFO",
    "جنكينز_Q_ITEM": "jenkins.Q_ITEM",
    "جنكينز_SET_JOB_BUILD_رقم": "jenkins.SET_JOB_BUILD_NUMBER",
    "جنكينز_STOP_BUILD": "jenkins.STOP_BUILD",
    "جنكينز_VIEW_JOBS": "jenkins.VIEW_JOBS",
    "جنكينز_VIEW_NAME": "jenkins.VIEW_NAME",
    "جنكينز_إعداد_JOB": "jenkins.CONFIG_JOB",
    "جنكينز_إعداد_NODE": "jenkins.CONFIG_NODE",
    "جنكينز_إعداد_VIEW": "jenkins.CONFIG_VIEW",
    "جنكينز_إعداد_بروموتيون": "jenkins.CONFIG_PROMOTION",
    "جنكينز_إعداد_كريدينتيال": "jenkins.CONFIG_CREDENTIAL",
    "جنكينز_إنشاء_JOB": "jenkins.CREATE_JOB",
    "جنكينز_إنشاء_NODE": "jenkins.CREATE_NODE",
    "جنكينز_إنشاء_VIEW": "jenkins.CREATE_VIEW",
    "جنكينز_إنشاء_بروموتيون": "jenkins.CREATE_PROMOTION",
    "جنكينز_إنشاء_كريدينتيال": "jenkins.CREATE_CREDENTIAL",
    "جنكينز_احذف_BUILD": "jenkins.DELETE_BUILD",
    "جنكينز_احذف_JOB": "jenkins.DELETE_JOB",
    "جنكينز_احذف_NODE": "jenkins.DELETE_NODE",
    "جنكينز_احذف_VIEW": "jenkins.DELETE_VIEW",
    "جنكينز_احذف_بروموتيون": "jenkins.DELETE_PROMOTION",
    "جنكينز_افتراضي_ريتريس": "jenkins.DEFAULT_RETRIES",
    "جنكينز_بروموتيون_INFO": "jenkins.PROMOTION_INFO",
    "جنكينز_بروموتيون_NAME": "jenkins.PROMOTION_NAME",
    "جنكينز_بلوجين_INFO": "jenkins.PLUGIN_INFO",
    "جنكينز_توجل_وفلين": "jenkins.TOGGLE_OFFLINE",
    "جنكينز_ديسابل_JOB": "jenkins.DISABLE_JOB",
    "جنكينز_ريكونفيج_XML": "jenkins.RECONFIG_XML",
    "جنكينز_رينام_JOB": "jenkins.RENAME_JOB",
    "جنكينز_سكريبت_TEXT": "jenkins.SCRIPT_TEXT",
    "جنكينز_كانسيل_QUEUE": "jenkins.CANCEL_QUEUE",
    "جنكينز_كريدينتيال_INFO": "jenkins.CREDENTIAL_INFO",
    "جنكينز_لاونتشير_JNLP": "jenkins.LAUNCHER_JNLP",
    "جنكينز_لاونتشير_SSH": "jenkins.LAUNCHER_SSH",
    "جنكينز_لاونتشير_كوماند": "jenkins.LAUNCHER_COMMAND",
    "جنكينز_لاونتشير_نوافذ_سيرفيك": "jenkins.LAUNCHER_WINDOWS_SERVICE",
    "جنكينز_وهومي_URL": "jenkins.WHOAMI_URL",
    "جنكينز_ويبياوت_JOB_وركسباك": "jenkins.WIPEOUT_JOB_WORKSPACE",
    "جنكينز_ينابل_JOB": "jenkins.ENABLE_JOB",
}

IMPORT_MODULES = ['jenkins', 'jenkins.plugins']
IMPORT_CHECK = r"(?<![\w.])(?:jenkins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JENKINS_HELP = [
    "# jenkins - واجهة جنكينز",
]

_JENKINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jenkins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JENKINS_CONSTS:
        return JENKINS_CONSTS[word]
    if word in JENKINS_FUNCS:
        return JENKINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JENKINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JENKINS_TOKEN.sub(_jenkins_replace, text)
