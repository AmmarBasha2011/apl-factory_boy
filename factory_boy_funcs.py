"""مولّد تلقائياً — مكتبة factory_boy لـ APL.

مصانع بيانات الاختبار.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية factory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACTORY_BOY_FUNCS = {
    "مصنع_أساس_أساس_فاكتوري": "factory.base.BaseFactory",
    "مصنع_أساس_أساس_فاكتوري_إنشاء": "factory.base.BaseFactory.create",
    "مصنع_أساس_أساس_فاكتوري_إنشاء_باتش": "factory.base.BaseFactory.create_batch",
    "مصنع_أساس_أساس_فاكتوري_بويلد": "factory.base.BaseFactory.build",
    "مصنع_أساس_أساس_فاكتوري_بويلد_باتش": "factory.base.BaseFactory.build_batch",
    "مصنع_أساس_أساس_فاكتوري_جينيرات": "factory.base.BaseFactory.generate",
    "مصنع_أساس_أساس_فاكتوري_جينيرات_باتش": "factory.base.BaseFactory.generate_batch",
    "مصنع_أساس_أساس_فاكتوري_ريسيت_تسلسل": "factory.base.BaseFactory.reset_sequence",
    "مصنع_أساس_أساس_فاكتوري_ستوب": "factory.base.BaseFactory.stub",
    "مصنع_أساس_أساس_فاكتوري_ستوب_باتش": "factory.base.BaseFactory.stub_batch",
    "مصنع_أساس_أساس_فاكتوري_سيمبل_جينيرات": "factory.base.BaseFactory.simple_generate",
    "مصنع_أساس_أساس_فاكتوري_سيمبل_جينيرات_باتش": "factory.base.BaseFactory.simple_generate_batch",
    "مصنع_أساس_أساس_قائمة_فاكتوري": "factory.base.BaseListFactory",
    "مصنع_أساس_أساس_قاموس_فاكتوري": "factory.base.BaseDictFactory",
    "مصنع_أساس_أساس_ميتا": "factory.base.BaseMeta",
    "مصنع_أساس_جلب_فاكتوري_باسيس": "factory.base.get_factory_bases",
    "مصنع_أساس_خيار_افتراضي": "factory.base.OptionDefault",
    "مصنع_أساس_خيار_افتراضي_ابلي": "factory.base.OptionDefault.apply",
    "مصنع_أساس_ريسولف_اتريبوت": "factory.base.resolve_attribute",
    "مصنع_أساس_ستوب_فاكتوري": "factory.base.StubFactory",
    "مصنع_أساس_ستوب_فاكتوري_إنشاء": "factory.base.StubFactory.create",
    "مصنع_أساس_ستوب_فاكتوري_بويلد": "factory.base.StubFactory.build",
    "مصنع_أساس_ستوب_وبجيكت": "factory.base.StubObject",
    "مصنع_أساس_فاكتوري": "factory.base.Factory",
    "مصنع_أساس_فاكتوري_خيارات": "factory.base.FactoryOptions",
    "مصنع_أساس_فاكتوري_خيارات_التالي_تسلسل": "factory.base.FactoryOptions.next_sequence",
    "مصنع_أساس_فاكتوري_خيارات_بريبار_ارجومينتس": "factory.base.FactoryOptions.prepare_arguments",
    "مصنع_أساس_فاكتوري_خيارات_جلب_موديل_كلاس": "factory.base.FactoryOptions.get_model_class",
    "مصنع_أساس_فاكتوري_خيارات_ريسيت_تسلسل": "factory.base.FactoryOptions.reset_sequence",
    "مصنع_أساس_فاكتوري_خيارات_كونتريبوت_إلى_كلاس": "factory.base.FactoryOptions.contribute_to_class",
    "مصنع_أساس_فاكتوري_خيارات_وس_بوستجينيراتيون_ريسولتس": "factory.base.FactoryOptions.use_postgeneration_results",
    "مصنع_أساس_فاكتوري_خيارات_ينستانتيات": "factory.base.FactoryOptions.instantiate",
    "مصنع_أساس_فاكتوري_ميتا_كلاس": "factory.base.FactoryMetaClass",
    "مصنع_أساس_قائمة_فاكتوري": "factory.base.ListFactory",
    "مصنع_أساس_قاموس_فاكتوري": "factory.base.DictFactory",
    "مصنع_أساس_وس_ستراتيجي": "factory.base.use_strategy",
    "مصنع_التشيمي_SQL_التشيمي_خيارات": "factory.alchemy.SQLAlchemyOptions",
    "مصنع_التشيمي_SQL_التشيمي_موديل_فاكتوري": "factory.alchemy.SQLAlchemyModelFactory",
    "مصنع_بويلدير_بارس_ديكلاراتيونس": "factory.builder.parse_declarations",
    "مصنع_بويلدير_بويلد_ستيب": "factory.builder.BuildStep",
    "مصنع_بويلدير_بويلد_ستيب_ريسولف": "factory.builder.BuildStep.resolve",
    "مصنع_بويلدير_بويلد_ستيب_ريكورس": "factory.builder.BuildStep.recurse",
    "مصنع_بويلدير_ديكلاراتيون_ضبط": "factory.builder.DeclarationSet",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_اربط": "factory.builder.DeclarationSet.join",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_اس_قاموس": "factory.builder.DeclarationSet.as_dict",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_انسخ": "factory.builder.DeclarationSet.copy",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_حدّث": "factory.builder.DeclarationSet.update",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_صفّي": "factory.builder.DeclarationSet.filter",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_قسّم": "factory.builder.DeclarationSet.split",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_قيم": "factory.builder.DeclarationSet.values",
    "مصنع_بويلدير_ديكلاراتيون_ضبط_مرتب": "factory.builder.DeclarationSet.sorted",
    "مصنع_بويلدير_ديكلاراتيون_ويث_كونتيكست": "factory.builder.DeclarationWithContext",
    "مصنع_بويلدير_ريسولفير": "factory.builder.Resolver",
    "مصنع_بويلدير_ستيب_بويلدير": "factory.builder.StepBuilder",
    "مصنع_بويلدير_ستيب_بويلدير_بويلد": "factory.builder.StepBuilder.build",
    "مصنع_بويلدير_ستيب_بويلدير_ريكورس": "factory.builder.StepBuilder.recurse",
    "مصنع_ديكلاراتيونس_أساس_ديكلاراتيون": "factory.declarations.BaseDeclaration",
    "مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_ونرول_كونتيكست": "factory.declarations.BaseDeclaration.unroll_context",
    "مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_يفالوات": "factory.declarations.BaseDeclaration.evaluate",
    "مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_يفالوات_بر": "factory.declarations.BaseDeclaration.evaluate_pre",
    "مصنع_ديكلاراتيونس_باراميتير": "factory.declarations.Parameter",
    "مصنع_ديكلاراتيونس_باراميتير_اس_ديكلاراتيونس": "factory.declarations.Parameter.as_declarations",
    "مصنع_ديكلاراتيونس_باراميتير_جلب_ريفديبس": "factory.declarations.Parameter.get_revdeps",
    "مصنع_ديكلاراتيونس_باراميتيريد_اتريبوت": "factory.declarations.ParameteredAttribute",
    "مصنع_ديكلاراتيونس_باراميتيريد_اتريبوت_جينيرات": "factory.declarations.ParameteredAttribute.generate",
    "مصنع_ديكلاراتيونس_باراميتيريد_اتريبوت_يفالوات": "factory.declarations.ParameteredAttribute.evaluate",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون": "factory.declarations.PostGeneration",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_استدعاء": "factory.declarations.PostGeneration.call",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون": "factory.declarations.PostGenerationDeclaration",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون_استدعاء": "factory.declarations.PostGenerationDeclaration.call",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون_يفالوات_بوست": "factory.declarations.PostGenerationDeclaration.evaluate_post",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_كونتيكست": "factory.declarations.PostGenerationContext",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_ميثود_استدعاء": "factory.declarations.PostGenerationMethodCall",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_ميثود_استدعاء_استدعاء": "factory.declarations.PostGenerationMethodCall.call",
    "مصنع_ديكلاراتيونس_ترانسفورمير": "factory.declarations.Transformer",
    "مصنع_ديكلاراتيونس_ترانسفورمير_يفالوات_بر": "factory.declarations.Transformer.evaluate_pre",
    "مصنع_ديكلاراتيونس_تريت": "factory.declarations.Trait",
    "مصنع_ديكلاراتيونس_تريت_اس_ديكلاراتيونس": "factory.declarations.Trait.as_declarations",
    "مصنع_ديكلاراتيونس_تريت_جلب_ريفديبس": "factory.declarations.Trait.get_revdeps",
    "مصنع_ديكلاراتيونس_تسلسل": "factory.declarations.Sequence",
    "مصنع_ديكلاراتيونس_تسلسل_يفالوات": "factory.declarations.Sequence.evaluate",
    "مصنع_ديكلاراتيونس_ديبجيتاتر": "factory.declarations.deepgetattr",
    "مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري": "factory.declarations.RelatedFactory",
    "مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_استدعاء": "factory.declarations.RelatedFactory.call",
    "مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_جلب_فاكتوري": "factory.declarations.RelatedFactory.get_factory",
    "مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_قائمة": "factory.declarations.RelatedFactoryList",
    "مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_قائمة_استدعاء": "factory.declarations.RelatedFactoryList.call",
    "مصنع_ديكلاراتيونس_سكيب": "factory.declarations.Skip",
    "مصنع_ديكلاراتيونس_سوب_فاكتوري": "factory.declarations.SubFactory",
    "مصنع_ديكلاراتيونس_سوب_فاكتوري_جلب_فاكتوري": "factory.declarations.SubFactory.get_factory",
    "مصنع_ديكلاراتيونس_سوب_فاكتوري_يفالوات": "factory.declarations.SubFactory.evaluate",
    "مصنع_ديكلاراتيونس_سيلف_اتريبوت": "factory.declarations.SelfAttribute",
    "مصنع_ديكلاراتيونس_سيلف_اتريبوت_يفالوات": "factory.declarations.SelfAttribute.evaluate",
    "مصنع_ديكلاراتيونس_سيمبل_باراميتير": "factory.declarations.SimpleParameter",
    "مصنع_ديكلاراتيونس_سيمبل_باراميتير_اس_ديكلاراتيونس": "factory.declarations.SimpleParameter.as_declarations",
    "مصنع_ديكلاراتيونس_سيمبل_باراميتير_وراب": "factory.declarations.SimpleParameter.wrap",
    "مصنع_ديكلاراتيونس_قائمة": "factory.declarations.List",
    "مصنع_ديكلاراتيونس_قاموس": "factory.declarations.Dict",
    "مصنع_ديكلاراتيونس_كسول_اتريبوت": "factory.declarations.LazyAttribute",
    "مصنع_ديكلاراتيونس_كسول_اتريبوت_تسلسل": "factory.declarations.LazyAttributeSequence",
    "مصنع_ديكلاراتيونس_كسول_اتريبوت_تسلسل_يفالوات": "factory.declarations.LazyAttributeSequence.evaluate",
    "مصنع_ديكلاراتيونس_كسول_اتريبوت_يفالوات": "factory.declarations.LazyAttribute.evaluate",
    "مصنع_ديكلاراتيونس_كسول_فونكتيون": "factory.declarations.LazyFunction",
    "مصنع_ديكلاراتيونس_كسول_فونكتيون_يفالوات": "factory.declarations.LazyFunction.evaluate",
    "مصنع_ديكلاراتيونس_كونتينير_اتريبوت": "factory.declarations.ContainerAttribute",
    "مصنع_ديكلاراتيونس_كونتينير_اتريبوت_يفالوات": "factory.declarations.ContainerAttribute.evaluate",
    "مصنع_ديكلاراتيونس_مكرر": "factory.declarations.Iterator",
    "مصنع_ديكلاراتيونس_مكرر_ريسيت": "factory.declarations.Iterator.reset",
    "مصنع_ديكلاراتيونس_مكرر_يفالوات": "factory.declarations.Iterator.evaluate",
    "مصنع_ديكلاراتيونس_ميب": "factory.declarations.Maybe",
    "مصنع_ديكلاراتيونس_ميب_يفالوات_بر": "factory.declarations.Maybe.evaluate_pre",
    "مصنع_ديكلاراتيونس_ميب_يفالوات_بوست": "factory.declarations.Maybe.evaluate_post",
    "مصنع_ديكلاراتيونس_نوت_بروفيديد": "factory.declarations.NotProvided",
    "مصنع_ديكلاراتيونس_ورديريد_ديكلاراتيون": "factory.declarations.OrderedDeclaration",
    "مصنع_عشوائي_جلب_عشوائي_حالة": "factory.random.get_random_state",
    "مصنع_عشوائي_ريسيد_عشوائي": "factory.random.reseed_random",
    "مصنع_عشوائي_ضبط_عشوائي_حالة": "factory.random.set_random_state",
    "مصنع_فاكير_فاكير": "factory.faker.Faker",
    "مصنع_فاكير_فاكير_أضف_بروفيدير": "factory.faker.Faker.add_provider",
    "مصنع_فاكير_فاكير_وفيريد_افتراضي_لغة": "factory.faker.Faker.override_default_locale",
    "مصنع_فاكير_فاكير_يفالوات": "factory.faker.Faker.evaluate",
    "مصنع_فوزي_أساس_فوزي_اتريبوت": "factory.fuzzy.BaseFuzzyAttribute",
    "مصنع_فوزي_أساس_فوزي_اتريبوت_فوز": "factory.fuzzy.BaseFuzzyAttribute.fuzz",
    "مصنع_فوزي_أساس_فوزي_اتريبوت_يفالوات": "factory.fuzzy.BaseFuzzyAttribute.evaluate",
    "مصنع_فوزي_أساس_فوزي_تاريخ_وقت": "factory.fuzzy.BaseFuzzyDateTime",
    "مصنع_فوزي_أساس_فوزي_تاريخ_وقت_فوز": "factory.fuzzy.BaseFuzzyDateTime.fuzz",
    "مصنع_فوزي_فوزي_اتريبوت": "factory.fuzzy.FuzzyAttribute",
    "مصنع_فوزي_فوزي_اتريبوت_فوز": "factory.fuzzy.FuzzyAttribute.fuzz",
    "مصنع_فوزي_فوزي_تاريخ": "factory.fuzzy.FuzzyDate",
    "مصنع_فوزي_فوزي_تاريخ_فوز": "factory.fuzzy.FuzzyDate.fuzz",
    "مصنع_فوزي_فوزي_تاريخ_وقت": "factory.fuzzy.FuzzyDateTime",
    "مصنع_فوزي_فوزي_تشويك": "factory.fuzzy.FuzzyChoice",
    "مصنع_فوزي_فوزي_تشويك_فوز": "factory.fuzzy.FuzzyChoice.fuzz",
    "مصنع_فوزي_فوزي_ديسيمال": "factory.fuzzy.FuzzyDecimal",
    "مصنع_فوزي_فوزي_ديسيمال_فوز": "factory.fuzzy.FuzzyDecimal.fuzz",
    "مصنع_فوزي_فوزي_عشري": "factory.fuzzy.FuzzyFloat",
    "مصنع_فوزي_فوزي_عشري_فوز": "factory.fuzzy.FuzzyFloat.fuzz",
    "مصنع_فوزي_فوزي_نص": "factory.fuzzy.FuzzyText",
    "مصنع_فوزي_فوزي_نص_فوز": "factory.fuzzy.FuzzyText.fuzz",
    "مصنع_فوزي_فوزي_نيف_تاريخ_وقت": "factory.fuzzy.FuzzyNaiveDateTime",
    "مصنع_فوزي_فوزي_ينتيجير": "factory.fuzzy.FuzzyInteger",
    "مصنع_فوزي_فوزي_ينتيجير_فوز": "factory.fuzzy.FuzzyInteger.fuzz",
    "مصنع_موجو_موجو_فاكتوري": "factory.mogo.MogoFactory",
    "مصنع_مونجوينجين_مونجو_ينجين_فاكتوري": "factory.mongoengine.MongoEngineFactory",
    "مصنع_هيلبيرس_إنشاء": "factory.helpers.create",
    "مصنع_هيلبيرس_إنشاء_باتش": "factory.helpers.create_batch",
    "مصنع_هيلبيرس_بوست_جينيراتيون": "factory.helpers.post_generation",
    "مصنع_هيلبيرس_بويلد": "factory.helpers.build",
    "مصنع_هيلبيرس_بويلد_باتش": "factory.helpers.build_batch",
    "مصنع_هيلبيرس_تسلسل": "factory.helpers.sequence",
    "مصنع_هيلبيرس_جينيرات": "factory.helpers.generate",
    "مصنع_هيلبيرس_جينيرات_باتش": "factory.helpers.generate_batch",
    "مصنع_هيلبيرس_ديبوج": "factory.helpers.debug",
    "مصنع_هيلبيرس_ستوب": "factory.helpers.stub",
    "مصنع_هيلبيرس_ستوب_باتش": "factory.helpers.stub_batch",
    "مصنع_هيلبيرس_سيمبل_جينيرات": "factory.helpers.simple_generate",
    "مصنع_هيلبيرس_سيمبل_جينيرات_باتش": "factory.helpers.simple_generate_batch",
    "مصنع_هيلبيرس_كسول_اتريبوت": "factory.helpers.lazy_attribute",
    "مصنع_هيلبيرس_كسول_اتريبوت_تسلسل": "factory.helpers.lazy_attribute_sequence",
    "مصنع_هيلبيرس_كونتينير_اتريبوت": "factory.helpers.container_attribute",
    "مصنع_هيلبيرس_ماك_فاكتوري": "factory.helpers.make_factory",
    "مصنع_هيلبيرس_مكرر": "factory.helpers.iterator",
    "مصنع_وتيلس_رتّب_ورديريد_وبجيكتس": "factory.utils.sort_ordered_objects",
    "مصنع_وتيلس_ريسيتابل_مكرر": "factory.utils.ResetableIterator",
    "مصنع_وتيلس_ريسيتابل_مكرر_ريسيت": "factory.utils.ResetableIterator.reset",
    "مصنع_وتيلس_سجل_برينت": "factory.utils.log_pprint",
    "مصنع_وتيلس_ورديريد_أساس": "factory.utils.OrderedBase",
    "مصنع_وتيلس_ورديريد_أساس_تاوتش_كريتيون_كاونتير": "factory.utils.OrderedBase.touch_creation_counter",
    "مصنع_وتيلس_يمبورت_وبجيكت": "factory.utils.import_object",
    "مصنع_يرورس_اسوسياتيد_كلاس_خطأ": "factory.errors.AssociatedClassError",
    "مصنع_يرورس_سيكليك_ديفينيتيون_خطأ": "factory.errors.CyclicDefinitionError",
    "مصنع_يرورس_فاكتوري_خطأ": "factory.errors.FactoryError",
    "مصنع_يرورس_ونسوبورتيد_ستراتيجي": "factory.errors.UnsupportedStrategy",
    "مصنع_يرورس_ونكنون_ستراتيجي": "factory.errors.UnknownStrategy",
    "مصنع_يرورس_ينفاليد_ديكلاراتيون_خطأ": "factory.errors.InvalidDeclarationError",
    "مصنع_ينومس_بويلدير_فاس": "factory.enums.BuilderPhase",
    "مصنع_ينومس_جلب_بويلدير_فاس": "factory.enums.get_builder_phase",
}

FACTORY_BOY_CONSTS = {
    "مصنع_BUILD_ستراتيجي": "factory.BUILD_STRATEGY",
    "مصنع_STUB_ستراتيجي": "factory.STUB_STRATEGY",
    "مصنع_إنشاء_ستراتيجي": "factory.CREATE_STRATEGY",
    "مصنع_التشيمي_سيسيون_بيرسيستينك_FLUSH": "factory.alchemy.SESSION_PERSISTENCE_FLUSH",
    "مصنع_التشيمي_سيسيون_بيرسيستينك_كوميت": "factory.alchemy.SESSION_PERSISTENCE_COMMIT",
    "مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_فاكتوري_بويلدير_PHASE": "factory.declarations.BaseDeclaration.FACTORY_BUILDER_PHASE",
    "مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_كابتور_وفيريديس": "factory.declarations.BaseDeclaration.CAPTURE_OVERRIDES",
    "مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_ونرول_كونتيكست_قبل_يفالواتيون": "factory.declarations.BaseDeclaration.UNROLL_CONTEXT_BEFORE_EVALUATION",
    "مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون_فاكتوري_بويلدير_PHASE": "factory.declarations.PostGenerationDeclaration.FACTORY_BUILDER_PHASE",
    "مصنع_ديكلاراتيونس_ترانسفورمير_كابتور_وفيريديس": "factory.declarations.Transformer.CAPTURE_OVERRIDES",
    "مصنع_ديكلاراتيونس_ترانسفورمير_ونرول_كونتيكست_قبل_يفالواتيون": "factory.declarations.Transformer.UNROLL_CONTEXT_BEFORE_EVALUATION",
    "مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_ونرول_كونتيكست_قبل_يفالواتيون": "factory.declarations.RelatedFactory.UNROLL_CONTEXT_BEFORE_EVALUATION",
    "مصنع_ديكلاراتيونس_سوب_فاكتوري_FORCE_تسلسل": "factory.declarations.SubFactory.FORCE_SEQUENCE",
    "مصنع_ديكلاراتيونس_سوب_فاكتوري_ونرول_كونتيكست_قبل_يفالواتيون": "factory.declarations.SubFactory.UNROLL_CONTEXT_BEFORE_EVALUATION",
    "مصنع_ديكلاراتيونس_قائمة_FORCE_تسلسل": "factory.declarations.List.FORCE_SEQUENCE",
    "مصنع_ديكلاراتيونس_قاموس_FORCE_تسلسل": "factory.declarations.Dict.FORCE_SEQUENCE",
    "مصنع_وتيلس_ورديريد_أساس_كريتيون_كاونتير_FIELD": "factory.utils.OrderedBase.CREATION_COUNTER_FIELD",
    "مصنع_ينومس_BUILD_ستراتيجي": "factory.enums.BUILD_STRATEGY",
    "مصنع_ينومس_STUB_ستراتيجي": "factory.enums.STUB_STRATEGY",
    "مصنع_ينومس_إنشاء_ستراتيجي": "factory.enums.CREATE_STRATEGY",
    "مصنع_ينومس_بويلدير_فاس_POST_ينستانتياتيون": "factory.enums.BuilderPhase.POST_INSTANTIATION",
    "مصنع_ينومس_بويلدير_فاس_اتريبوت_ريسولوتيون": "factory.enums.BuilderPhase.ATTRIBUTE_RESOLUTION",
    "مصنع_ينومس_سبليتير": "factory.enums.SPLITTER",
}

IMPORT_MODULES = ['factory', 'factory.alchemy', 'factory.base', 'factory.builder', 'factory.declarations', 'factory.enums', 'factory.errors', 'factory.faker', 'factory.fuzzy', 'factory.helpers', 'factory.mogo', 'factory.mongoengine', 'factory.random', 'factory.utils']
IMPORT_CHECK = r"(?<![\w.])(?:factory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACTORY_BOY_HELP = [
    "# factory_boy - مصانع بيانات الاختبار",
]

_FACTORY_BOY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _factory_boy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACTORY_BOY_CONSTS:
        return FACTORY_BOY_CONSTS[word]
    if word in FACTORY_BOY_FUNCS:
        return FACTORY_BOY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACTORY_BOY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACTORY_BOY_TOKEN.sub(_factory_boy_replace, text)
