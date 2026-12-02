# مكتبة factory_boy للغة APL

مصانع بيانات الاختبار. كلمات عربية للغة APL تلف حزمة Python الحقيقية `factory`.

## التثبيت

```
عمار مكتبة تحميل factory_boy
```

أو من داخل مشروعك:

```apl
استورد factory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `factory`، فلازم تكون متسطبة:

```
pip install factory_boy
```

## الكلمات اللي بتضيفها

**214 عنصراً عربياً** (الدوال: 188، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مصنع_أساس_أساس_فاكتوري` | `factory.base.BaseFactory` | دالة |
| `مصنع_أساس_أساس_فاكتوري_إنشاء` | `factory.base.BaseFactory.create` | دالة |
| `مصنع_أساس_أساس_فاكتوري_إنشاء_باتش` | `factory.base.BaseFactory.create_batch` | دالة |
| `مصنع_أساس_أساس_فاكتوري_بويلد` | `factory.base.BaseFactory.build` | دالة |
| `مصنع_أساس_أساس_فاكتوري_بويلد_باتش` | `factory.base.BaseFactory.build_batch` | دالة |
| `مصنع_أساس_أساس_فاكتوري_جينيرات` | `factory.base.BaseFactory.generate` | دالة |
| `مصنع_أساس_أساس_فاكتوري_جينيرات_باتش` | `factory.base.BaseFactory.generate_batch` | دالة |
| `مصنع_أساس_أساس_فاكتوري_ريسيت_تسلسل` | `factory.base.BaseFactory.reset_sequence` | دالة |
| `مصنع_أساس_أساس_فاكتوري_ستوب` | `factory.base.BaseFactory.stub` | دالة |
| `مصنع_أساس_أساس_فاكتوري_ستوب_باتش` | `factory.base.BaseFactory.stub_batch` | دالة |
| `مصنع_أساس_أساس_فاكتوري_سيمبل_جينيرات` | `factory.base.BaseFactory.simple_generate` | دالة |
| `مصنع_أساس_أساس_فاكتوري_سيمبل_جينيرات_باتش` | `factory.base.BaseFactory.simple_generate_batch` | دالة |
| `مصنع_أساس_أساس_قائمة_فاكتوري` | `factory.base.BaseListFactory` | دالة |
| `مصنع_أساس_أساس_قاموس_فاكتوري` | `factory.base.BaseDictFactory` | دالة |
| `مصنع_أساس_أساس_ميتا` | `factory.base.BaseMeta` | دالة |
| `مصنع_أساس_جلب_فاكتوري_باسيس` | `factory.base.get_factory_bases` | دالة |
| `مصنع_أساس_خيار_افتراضي` | `factory.base.OptionDefault` | دالة |
| `مصنع_أساس_خيار_افتراضي_ابلي` | `factory.base.OptionDefault.apply` | دالة |
| `مصنع_أساس_ريسولف_اتريبوت` | `factory.base.resolve_attribute` | دالة |
| `مصنع_أساس_ستوب_فاكتوري` | `factory.base.StubFactory` | دالة |
| `مصنع_أساس_ستوب_فاكتوري_إنشاء` | `factory.base.StubFactory.create` | دالة |
| `مصنع_أساس_ستوب_فاكتوري_بويلد` | `factory.base.StubFactory.build` | دالة |
| `مصنع_أساس_ستوب_وبجيكت` | `factory.base.StubObject` | دالة |
| `مصنع_أساس_فاكتوري` | `factory.base.Factory` | دالة |
| `مصنع_أساس_فاكتوري_خيارات` | `factory.base.FactoryOptions` | دالة |
| `مصنع_أساس_فاكتوري_خيارات_التالي_تسلسل` | `factory.base.FactoryOptions.next_sequence` | دالة |
| `مصنع_أساس_فاكتوري_خيارات_بريبار_ارجومينتس` | `factory.base.FactoryOptions.prepare_arguments` | دالة |
| `مصنع_أساس_فاكتوري_خيارات_جلب_موديل_كلاس` | `factory.base.FactoryOptions.get_model_class` | دالة |
| `مصنع_أساس_فاكتوري_خيارات_ريسيت_تسلسل` | `factory.base.FactoryOptions.reset_sequence` | دالة |
| `مصنع_أساس_فاكتوري_خيارات_كونتريبوت_إلى_كلاس` | `factory.base.FactoryOptions.contribute_to_class` | دالة |
| `مصنع_أساس_فاكتوري_خيارات_وس_بوستجينيراتيون_ريسولتس` | `factory.base.FactoryOptions.use_postgeneration_results` | دالة |
| `مصنع_أساس_فاكتوري_خيارات_ينستانتيات` | `factory.base.FactoryOptions.instantiate` | دالة |
| `مصنع_أساس_فاكتوري_ميتا_كلاس` | `factory.base.FactoryMetaClass` | دالة |
| `مصنع_أساس_قائمة_فاكتوري` | `factory.base.ListFactory` | دالة |
| `مصنع_أساس_قاموس_فاكتوري` | `factory.base.DictFactory` | دالة |
| `مصنع_أساس_وس_ستراتيجي` | `factory.base.use_strategy` | دالة |
| `مصنع_التشيمي_SQL_التشيمي_خيارات` | `factory.alchemy.SQLAlchemyOptions` | دالة |
| `مصنع_التشيمي_SQL_التشيمي_موديل_فاكتوري` | `factory.alchemy.SQLAlchemyModelFactory` | دالة |
| `مصنع_بويلدير_بارس_ديكلاراتيونس` | `factory.builder.parse_declarations` | دالة |
| `مصنع_بويلدير_بويلد_ستيب` | `factory.builder.BuildStep` | دالة |
| `مصنع_بويلدير_بويلد_ستيب_ريسولف` | `factory.builder.BuildStep.resolve` | دالة |
| `مصنع_بويلدير_بويلد_ستيب_ريكورس` | `factory.builder.BuildStep.recurse` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط` | `factory.builder.DeclarationSet` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_اربط` | `factory.builder.DeclarationSet.join` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_اس_قاموس` | `factory.builder.DeclarationSet.as_dict` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_انسخ` | `factory.builder.DeclarationSet.copy` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_حدّث` | `factory.builder.DeclarationSet.update` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_صفّي` | `factory.builder.DeclarationSet.filter` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_قسّم` | `factory.builder.DeclarationSet.split` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_قيم` | `factory.builder.DeclarationSet.values` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ضبط_مرتب` | `factory.builder.DeclarationSet.sorted` | دالة |
| `مصنع_بويلدير_ديكلاراتيون_ويث_كونتيكست` | `factory.builder.DeclarationWithContext` | دالة |
| `مصنع_بويلدير_ريسولفير` | `factory.builder.Resolver` | دالة |
| `مصنع_بويلدير_ستيب_بويلدير` | `factory.builder.StepBuilder` | دالة |
| `مصنع_بويلدير_ستيب_بويلدير_بويلد` | `factory.builder.StepBuilder.build` | دالة |
| `مصنع_بويلدير_ستيب_بويلدير_ريكورس` | `factory.builder.StepBuilder.recurse` | دالة |
| `مصنع_دجانجو_باسورد` | `factory.django.Password` | دالة |
| `مصنع_دجانجو_جلب_موديل` | `factory.django.get_model` | دالة |
| `مصنع_دجانجو_دجانجو_خيارات` | `factory.django.DjangoOptions` | دالة |
| `مصنع_دجانجو_دجانجو_خيارات_جلب_موديل_كلاس` | `factory.django.DjangoOptions.get_model_class` | دالة |
| `مصنع_دجانجو_دجانجو_موديل_فاكتوري` | `factory.django.DjangoModelFactory` | دالة |
| `مصنع_دجانجو_ملف_فيلد` | `factory.django.FileField` | دالة |
| `مصنع_دجانجو_ملف_فيلد_يفالوات` | `factory.django.FileField.evaluate` | دالة |
| `مصنع_دجانجو_موت_سيجنالس` | `factory.django.mute_signals` | دالة |
| `مصنع_دجانجو_موت_سيجنالس_انسخ` | `factory.django.mute_signals.copy` | دالة |
| `مصنع_دجانجو_موت_سيجنالس_وراب_ميثود` | `factory.django.mute_signals.wrap_method` | دالة |
| `مصنع_دجانجو_يماج_فيلد` | `factory.django.ImageField` | دالة |
| `مصنع_ديكلاراتيونس_أساس_ديكلاراتيون` | `factory.declarations.BaseDeclaration` | دالة |
| `مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_ونرول_كونتيكست` | `factory.declarations.BaseDeclaration.unroll_context` | دالة |
| `مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_يفالوات` | `factory.declarations.BaseDeclaration.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_يفالوات_بر` | `factory.declarations.BaseDeclaration.evaluate_pre` | دالة |
| `مصنع_ديكلاراتيونس_باراميتير` | `factory.declarations.Parameter` | دالة |
| `مصنع_ديكلاراتيونس_باراميتير_اس_ديكلاراتيونس` | `factory.declarations.Parameter.as_declarations` | دالة |
| `مصنع_ديكلاراتيونس_باراميتير_جلب_ريفديبس` | `factory.declarations.Parameter.get_revdeps` | دالة |
| `مصنع_ديكلاراتيونس_باراميتيريد_اتريبوت` | `factory.declarations.ParameteredAttribute` | دالة |
| `مصنع_ديكلاراتيونس_باراميتيريد_اتريبوت_جينيرات` | `factory.declarations.ParameteredAttribute.generate` | دالة |
| `مصنع_ديكلاراتيونس_باراميتيريد_اتريبوت_يفالوات` | `factory.declarations.ParameteredAttribute.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون` | `factory.declarations.PostGeneration` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_استدعاء` | `factory.declarations.PostGeneration.call` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون` | `factory.declarations.PostGenerationDeclaration` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون_استدعاء` | `factory.declarations.PostGenerationDeclaration.call` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون_يفالوات_بوست` | `factory.declarations.PostGenerationDeclaration.evaluate_post` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_كونتيكست` | `factory.declarations.PostGenerationContext` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_ميثود_استدعاء` | `factory.declarations.PostGenerationMethodCall` | دالة |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_ميثود_استدعاء_استدعاء` | `factory.declarations.PostGenerationMethodCall.call` | دالة |
| `مصنع_ديكلاراتيونس_ترانسفورمير` | `factory.declarations.Transformer` | دالة |
| `مصنع_ديكلاراتيونس_ترانسفورمير_يفالوات_بر` | `factory.declarations.Transformer.evaluate_pre` | دالة |
| `مصنع_ديكلاراتيونس_تريت` | `factory.declarations.Trait` | دالة |
| `مصنع_ديكلاراتيونس_تريت_اس_ديكلاراتيونس` | `factory.declarations.Trait.as_declarations` | دالة |
| `مصنع_ديكلاراتيونس_تريت_جلب_ريفديبس` | `factory.declarations.Trait.get_revdeps` | دالة |
| `مصنع_ديكلاراتيونس_تسلسل` | `factory.declarations.Sequence` | دالة |
| `مصنع_ديكلاراتيونس_تسلسل_يفالوات` | `factory.declarations.Sequence.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_ديبجيتاتر` | `factory.declarations.deepgetattr` | دالة |
| `مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري` | `factory.declarations.RelatedFactory` | دالة |
| `مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_استدعاء` | `factory.declarations.RelatedFactory.call` | دالة |
| `مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_جلب_فاكتوري` | `factory.declarations.RelatedFactory.get_factory` | دالة |
| `مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_قائمة` | `factory.declarations.RelatedFactoryList` | دالة |
| `مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_قائمة_استدعاء` | `factory.declarations.RelatedFactoryList.call` | دالة |
| `مصنع_ديكلاراتيونس_سكيب` | `factory.declarations.Skip` | دالة |
| `مصنع_ديكلاراتيونس_سوب_فاكتوري` | `factory.declarations.SubFactory` | دالة |
| `مصنع_ديكلاراتيونس_سوب_فاكتوري_جلب_فاكتوري` | `factory.declarations.SubFactory.get_factory` | دالة |
| `مصنع_ديكلاراتيونس_سوب_فاكتوري_يفالوات` | `factory.declarations.SubFactory.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_سيلف_اتريبوت` | `factory.declarations.SelfAttribute` | دالة |
| `مصنع_ديكلاراتيونس_سيلف_اتريبوت_يفالوات` | `factory.declarations.SelfAttribute.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_سيمبل_باراميتير` | `factory.declarations.SimpleParameter` | دالة |
| `مصنع_ديكلاراتيونس_سيمبل_باراميتير_اس_ديكلاراتيونس` | `factory.declarations.SimpleParameter.as_declarations` | دالة |
| `مصنع_ديكلاراتيونس_سيمبل_باراميتير_وراب` | `factory.declarations.SimpleParameter.wrap` | دالة |
| `مصنع_ديكلاراتيونس_قائمة` | `factory.declarations.List` | دالة |
| `مصنع_ديكلاراتيونس_قاموس` | `factory.declarations.Dict` | دالة |
| `مصنع_ديكلاراتيونس_كسول_اتريبوت` | `factory.declarations.LazyAttribute` | دالة |
| `مصنع_ديكلاراتيونس_كسول_اتريبوت_تسلسل` | `factory.declarations.LazyAttributeSequence` | دالة |
| `مصنع_ديكلاراتيونس_كسول_اتريبوت_تسلسل_يفالوات` | `factory.declarations.LazyAttributeSequence.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_كسول_اتريبوت_يفالوات` | `factory.declarations.LazyAttribute.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_كسول_فونكتيون` | `factory.declarations.LazyFunction` | دالة |
| `مصنع_ديكلاراتيونس_كسول_فونكتيون_يفالوات` | `factory.declarations.LazyFunction.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_كونتينير_اتريبوت` | `factory.declarations.ContainerAttribute` | دالة |
| `مصنع_ديكلاراتيونس_كونتينير_اتريبوت_يفالوات` | `factory.declarations.ContainerAttribute.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_مكرر` | `factory.declarations.Iterator` | دالة |
| `مصنع_ديكلاراتيونس_مكرر_ريسيت` | `factory.declarations.Iterator.reset` | دالة |
| `مصنع_ديكلاراتيونس_مكرر_يفالوات` | `factory.declarations.Iterator.evaluate` | دالة |
| `مصنع_ديكلاراتيونس_ميب` | `factory.declarations.Maybe` | دالة |
| `مصنع_ديكلاراتيونس_ميب_يفالوات_بر` | `factory.declarations.Maybe.evaluate_pre` | دالة |
| `مصنع_ديكلاراتيونس_ميب_يفالوات_بوست` | `factory.declarations.Maybe.evaluate_post` | دالة |
| `مصنع_ديكلاراتيونس_نوت_بروفيديد` | `factory.declarations.NotProvided` | دالة |
| `مصنع_ديكلاراتيونس_ورديريد_ديكلاراتيون` | `factory.declarations.OrderedDeclaration` | دالة |
| `مصنع_عشوائي_جلب_عشوائي_حالة` | `factory.random.get_random_state` | دالة |
| `مصنع_عشوائي_ريسيد_عشوائي` | `factory.random.reseed_random` | دالة |
| `مصنع_عشوائي_ضبط_عشوائي_حالة` | `factory.random.set_random_state` | دالة |
| `مصنع_فاكير_فاكير` | `factory.faker.Faker` | دالة |
| `مصنع_فاكير_فاكير_أضف_بروفيدير` | `factory.faker.Faker.add_provider` | دالة |
| `مصنع_فاكير_فاكير_وفيريد_افتراضي_لغة` | `factory.faker.Faker.override_default_locale` | دالة |
| `مصنع_فاكير_فاكير_يفالوات` | `factory.faker.Faker.evaluate` | دالة |
| `مصنع_فوزي_أساس_فوزي_اتريبوت` | `factory.fuzzy.BaseFuzzyAttribute` | دالة |
| `مصنع_فوزي_أساس_فوزي_اتريبوت_فوز` | `factory.fuzzy.BaseFuzzyAttribute.fuzz` | دالة |
| `مصنع_فوزي_أساس_فوزي_اتريبوت_يفالوات` | `factory.fuzzy.BaseFuzzyAttribute.evaluate` | دالة |
| `مصنع_فوزي_أساس_فوزي_تاريخ_وقت` | `factory.fuzzy.BaseFuzzyDateTime` | دالة |
| `مصنع_فوزي_أساس_فوزي_تاريخ_وقت_فوز` | `factory.fuzzy.BaseFuzzyDateTime.fuzz` | دالة |
| `مصنع_فوزي_فوزي_اتريبوت` | `factory.fuzzy.FuzzyAttribute` | دالة |
| `مصنع_فوزي_فوزي_اتريبوت_فوز` | `factory.fuzzy.FuzzyAttribute.fuzz` | دالة |
| `مصنع_فوزي_فوزي_تاريخ` | `factory.fuzzy.FuzzyDate` | دالة |
| `مصنع_فوزي_فوزي_تاريخ_فوز` | `factory.fuzzy.FuzzyDate.fuzz` | دالة |
| `مصنع_فوزي_فوزي_تاريخ_وقت` | `factory.fuzzy.FuzzyDateTime` | دالة |
| `مصنع_فوزي_فوزي_تشويك` | `factory.fuzzy.FuzzyChoice` | دالة |
| `مصنع_فوزي_فوزي_تشويك_فوز` | `factory.fuzzy.FuzzyChoice.fuzz` | دالة |
| `مصنع_فوزي_فوزي_ديسيمال` | `factory.fuzzy.FuzzyDecimal` | دالة |
| `مصنع_فوزي_فوزي_ديسيمال_فوز` | `factory.fuzzy.FuzzyDecimal.fuzz` | دالة |
| `مصنع_فوزي_فوزي_عشري` | `factory.fuzzy.FuzzyFloat` | دالة |
| `مصنع_فوزي_فوزي_عشري_فوز` | `factory.fuzzy.FuzzyFloat.fuzz` | دالة |
| `مصنع_فوزي_فوزي_نص` | `factory.fuzzy.FuzzyText` | دالة |
| `مصنع_فوزي_فوزي_نص_فوز` | `factory.fuzzy.FuzzyText.fuzz` | دالة |
| `مصنع_فوزي_فوزي_نيف_تاريخ_وقت` | `factory.fuzzy.FuzzyNaiveDateTime` | دالة |
| `مصنع_فوزي_فوزي_ينتيجير` | `factory.fuzzy.FuzzyInteger` | دالة |
| `مصنع_فوزي_فوزي_ينتيجير_فوز` | `factory.fuzzy.FuzzyInteger.fuzz` | دالة |
| `مصنع_موجو_موجو_فاكتوري` | `factory.mogo.MogoFactory` | دالة |
| `مصنع_مونجوينجين_مونجو_ينجين_فاكتوري` | `factory.mongoengine.MongoEngineFactory` | دالة |
| `مصنع_هيلبيرس_إنشاء` | `factory.helpers.create` | دالة |
| `مصنع_هيلبيرس_إنشاء_باتش` | `factory.helpers.create_batch` | دالة |
| `مصنع_هيلبيرس_بوست_جينيراتيون` | `factory.helpers.post_generation` | دالة |
| `مصنع_هيلبيرس_بويلد` | `factory.helpers.build` | دالة |
| `مصنع_هيلبيرس_بويلد_باتش` | `factory.helpers.build_batch` | دالة |
| `مصنع_هيلبيرس_تسلسل` | `factory.helpers.sequence` | دالة |
| `مصنع_هيلبيرس_جينيرات` | `factory.helpers.generate` | دالة |
| `مصنع_هيلبيرس_جينيرات_باتش` | `factory.helpers.generate_batch` | دالة |
| `مصنع_هيلبيرس_ديبوج` | `factory.helpers.debug` | دالة |
| `مصنع_هيلبيرس_ستوب` | `factory.helpers.stub` | دالة |
| `مصنع_هيلبيرس_ستوب_باتش` | `factory.helpers.stub_batch` | دالة |
| `مصنع_هيلبيرس_سيمبل_جينيرات` | `factory.helpers.simple_generate` | دالة |
| `مصنع_هيلبيرس_سيمبل_جينيرات_باتش` | `factory.helpers.simple_generate_batch` | دالة |
| `مصنع_هيلبيرس_كسول_اتريبوت` | `factory.helpers.lazy_attribute` | دالة |
| `مصنع_هيلبيرس_كسول_اتريبوت_تسلسل` | `factory.helpers.lazy_attribute_sequence` | دالة |
| `مصنع_هيلبيرس_كونتينير_اتريبوت` | `factory.helpers.container_attribute` | دالة |
| `مصنع_هيلبيرس_ماك_فاكتوري` | `factory.helpers.make_factory` | دالة |
| `مصنع_هيلبيرس_مكرر` | `factory.helpers.iterator` | دالة |
| `مصنع_وتيلس_رتّب_ورديريد_وبجيكتس` | `factory.utils.sort_ordered_objects` | دالة |
| `مصنع_وتيلس_ريسيتابل_مكرر` | `factory.utils.ResetableIterator` | دالة |
| `مصنع_وتيلس_ريسيتابل_مكرر_ريسيت` | `factory.utils.ResetableIterator.reset` | دالة |
| `مصنع_وتيلس_سجل_برينت` | `factory.utils.log_pprint` | دالة |
| `مصنع_وتيلس_ورديريد_أساس` | `factory.utils.OrderedBase` | دالة |
| `مصنع_وتيلس_ورديريد_أساس_تاوتش_كريتيون_كاونتير` | `factory.utils.OrderedBase.touch_creation_counter` | دالة |
| `مصنع_وتيلس_يمبورت_وبجيكت` | `factory.utils.import_object` | دالة |
| `مصنع_يرورس_اسوسياتيد_كلاس_خطأ` | `factory.errors.AssociatedClassError` | دالة |
| `مصنع_يرورس_سيكليك_ديفينيتيون_خطأ` | `factory.errors.CyclicDefinitionError` | دالة |
| `مصنع_يرورس_فاكتوري_خطأ` | `factory.errors.FactoryError` | دالة |
| `مصنع_يرورس_ونسوبورتيد_ستراتيجي` | `factory.errors.UnsupportedStrategy` | دالة |
| `مصنع_يرورس_ونكنون_ستراتيجي` | `factory.errors.UnknownStrategy` | دالة |
| `مصنع_يرورس_ينفاليد_ديكلاراتيون_خطأ` | `factory.errors.InvalidDeclarationError` | دالة |
| `مصنع_ينومس_بويلدير_فاس` | `factory.enums.BuilderPhase` | دالة |
| `مصنع_ينومس_جلب_بويلدير_فاس` | `factory.enums.get_builder_phase` | دالة |
| `مصنع_BUILD_ستراتيجي` | `factory.BUILD_STRATEGY` | ثابت |
| `مصنع_STUB_ستراتيجي` | `factory.STUB_STRATEGY` | ثابت |
| `مصنع_إنشاء_ستراتيجي` | `factory.CREATE_STRATEGY` | ثابت |
| `مصنع_التشيمي_سيسيون_بيرسيستينك_FLUSH` | `factory.alchemy.SESSION_PERSISTENCE_FLUSH` | ثابت |
| `مصنع_التشيمي_سيسيون_بيرسيستينك_كوميت` | `factory.alchemy.SESSION_PERSISTENCE_COMMIT` | ثابت |
| `مصنع_دجانجو_افتراضي_DB_ALIAS` | `factory.django.DEFAULT_DB_ALIAS` | ثابت |
| `مصنع_دجانجو_ملف_فيلد_افتراضي_فيلينام` | `factory.django.FileField.DEFAULT_FILENAME` | ثابت |
| `مصنع_دجانجو_يماج_فيلد_افتراضي_فيلينام` | `factory.django.ImageField.DEFAULT_FILENAME` | ثابت |
| `مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_فاكتوري_بويلدير_PHASE` | `factory.declarations.BaseDeclaration.FACTORY_BUILDER_PHASE` | ثابت |
| `مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_كابتور_وفيريديس` | `factory.declarations.BaseDeclaration.CAPTURE_OVERRIDES` | ثابت |
| `مصنع_ديكلاراتيونس_أساس_ديكلاراتيون_ونرول_كونتيكست_قبل_يفالواتيون` | `factory.declarations.BaseDeclaration.UNROLL_CONTEXT_BEFORE_EVALUATION` | ثابت |
| `مصنع_ديكلاراتيونس_بوست_جينيراتيون_ديكلاراتيون_فاكتوري_بويلدير_PHASE` | `factory.declarations.PostGenerationDeclaration.FACTORY_BUILDER_PHASE` | ثابت |
| `مصنع_ديكلاراتيونس_ترانسفورمير_كابتور_وفيريديس` | `factory.declarations.Transformer.CAPTURE_OVERRIDES` | ثابت |
| `مصنع_ديكلاراتيونس_ترانسفورمير_ونرول_كونتيكست_قبل_يفالواتيون` | `factory.declarations.Transformer.UNROLL_CONTEXT_BEFORE_EVALUATION` | ثابت |
| `مصنع_ديكلاراتيونس_ريلاتيد_فاكتوري_ونرول_كونتيكست_قبل_يفالواتيون` | `factory.declarations.RelatedFactory.UNROLL_CONTEXT_BEFORE_EVALUATION` | ثابت |
| `مصنع_ديكلاراتيونس_سوب_فاكتوري_FORCE_تسلسل` | `factory.declarations.SubFactory.FORCE_SEQUENCE` | ثابت |
| `مصنع_ديكلاراتيونس_سوب_فاكتوري_ونرول_كونتيكست_قبل_يفالواتيون` | `factory.declarations.SubFactory.UNROLL_CONTEXT_BEFORE_EVALUATION` | ثابت |
| `مصنع_ديكلاراتيونس_قائمة_FORCE_تسلسل` | `factory.declarations.List.FORCE_SEQUENCE` | ثابت |
| `مصنع_ديكلاراتيونس_قاموس_FORCE_تسلسل` | `factory.declarations.Dict.FORCE_SEQUENCE` | ثابت |
| `مصنع_وتيلس_ورديريد_أساس_كريتيون_كاونتير_FIELD` | `factory.utils.OrderedBase.CREATION_COUNTER_FIELD` | ثابت |
| `مصنع_ينومس_BUILD_ستراتيجي` | `factory.enums.BUILD_STRATEGY` | ثابت |
| `مصنع_ينومس_STUB_ستراتيجي` | `factory.enums.STUB_STRATEGY` | ثابت |
| `مصنع_ينومس_إنشاء_ستراتيجي` | `factory.enums.CREATE_STRATEGY` | ثابت |
| `مصنع_ينومس_بويلدير_فاس_POST_ينستانتياتيون` | `factory.enums.BuilderPhase.POST_INSTANTIATION` | ثابت |
| `مصنع_ينومس_بويلدير_فاس_اتريبوت_ريسولوتيون` | `factory.enums.BuilderPhase.ATTRIBUTE_RESOLUTION` | ثابت |
| `مصنع_ينومس_سبليتير` | `factory.enums.SPLITTER` | ثابت |
