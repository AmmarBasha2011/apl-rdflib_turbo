# مكتبة rdflib_turbo للغة APL

مكتبة rdflib_turbo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rdflib_turbo`.

## التثبيت

```
عمار مكتبة تحميل rdflib_turbo
```

أو من داخل مشروعك:

```apl
استورد rdflib_turbo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rdflib_turbo`، فلازم تكون متسطبة:

```
pip install rdflib-turbo
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 45، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ردفليب_توربو_جراف_RDF_ليب_ستور` | `rdflib_turbo.graph.RDFLibStore` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_أضف` | `rdflib_turbo.graph.RDFLibStore.add` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_أضف_جراف` | `rdflib_turbo.graph.RDFLibStore.add_graph` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_أغلق` | `rdflib_turbo.graph.RDFLibStore.close` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_احذف` | `rdflib_turbo.graph.RDFLibStore.remove` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_احذف_جراف` | `rdflib_turbo.graph.RDFLibStore.remove_graph` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_افتراضي_جراف` | `rdflib_turbo.graph.RDFLibStore.default_graph` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_بريفيكس` | `rdflib_turbo.graph.RDFLibStore.prefix` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_بيند` | `rdflib_turbo.graph.RDFLibStore.bind` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_تريبليس` | `rdflib_turbo.graph.RDFLibStore.triples` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_حدّث` | `rdflib_turbo.graph.RDFLibStore.update` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_رولباك` | `rdflib_turbo.graph.RDFLibStore.rollback` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_كوميت` | `rdflib_turbo.graph.RDFLibStore.commit` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_كونتيكستس` | `rdflib_turbo.graph.RDFLibStore.contexts` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_كويري` | `rdflib_turbo.graph.RDFLibStore.query` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_ناميسباسيس` | `rdflib_turbo.graph.RDFLibStore.namespaces` | دالة |
| `ردفليب_توربو_جراف_RDF_ليب_ستور_ناميسباك` | `rdflib_turbo.graph.RDFLibStore.namespace` | دالة |
| `ردفليب_توربو_جراف_جراف` | `rdflib_turbo.graph.Graph` | دالة |
| `ردفليب_توربو_جراف_جراف_بارس` | `rdflib_turbo.graph.Graph.parse` | دالة |
| `ردفليب_توربو_جراف_جراف_ترانساكتيون` | `rdflib_turbo.graph.Graph.transaction` | دالة |
| `ردفليب_توربو_جراف_جراف_حدّث` | `rdflib_turbo.graph.Graph.update` | دالة |
| `ردفليب_توربو_جراف_جراف_كويري` | `rdflib_turbo.graph.Graph.query` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت` | `rdflib_turbo.graph.StoreDataset` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_إلى_ردفليب` | `rdflib_turbo.graph.StoreDataset.to_rdflib` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_بارس` | `rdflib_turbo.graph.StoreDataset.parse` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_ترانساكتيون` | `rdflib_turbo.graph.StoreDataset.transaction` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_جراف` | `rdflib_turbo.graph.StoreDataset.graph` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_جلب_كونتيكست` | `rdflib_turbo.graph.StoreDataset.get_context` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_حدّث` | `rdflib_turbo.graph.StoreDataset.update` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_فروم_ردفليب` | `rdflib_turbo.graph.StoreDataset.from_rdflib` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_كوادس` | `rdflib_turbo.graph.StoreDataset.quads` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_كويري` | `rdflib_turbo.graph.StoreDataset.query` | دالة |
| `ردفليب_توربو_جراف_ستور_داتاسيت_ينفير_فرق` | `rdflib_turbo.graph.StoreDataset.infer_delta` | دالة |
| `ردفليب_توربو_ستور_ترانساكتيون` | `rdflib_turbo.store.Transaction` | دالة |
| `ردفليب_توربو_ستور_ترانساكتيون_حدّث` | `rdflib_turbo.store.Transaction.update` | دالة |
| `ردفليب_توربو_ستور_ستور` | `rdflib_turbo.store.Store` | دالة |
| `ردفليب_توربو_ستور_ستور_أغلق` | `rdflib_turbo.store.Store.close` | دالة |
| `ردفليب_توربو_ستور_ستور_ترانساكتيون` | `rdflib_turbo.store.Store.transaction` | دالة |
| `ردفليب_توربو_ستور_ستور_حدّث` | `rdflib_turbo.store.Store.update` | دالة |
| `ردفليب_توربو_ستور_فاليداتيون_خطأ` | `rdflib_turbo.store.ValidationError` | دالة |
| `ردفليب_توربو_ستور_ينفيرينك_وبيراتيونس` | `rdflib_turbo.store.InferenceOperations` | دالة |
| `ردفليب_توربو_ستور_ينفيرينك_وبيراتيونس_ينفير` | `rdflib_turbo.store.InferenceOperations.infer` | دالة |
| `ردفليب_توربو_كومبار_إلى_كانونيكال_جراف` | `rdflib_turbo.compare.to_canonical_graph` | دالة |
| `ردفليب_توربو_كومبار_جراف_ديف` | `rdflib_turbo.compare.graph_diff` | دالة |
| `ردفليب_توربو_كومبار_يسومورفيك` | `rdflib_turbo.compare.isomorphic` | دالة |
| `ردفليب_توربو_TYPE_تشيكينج` | `rdflib_turbo.TYPE_CHECKING` | ثابت |
| `ردفليب_توربو_جراف_داتاسيت_افتراضي_GRAPH_ID` | `rdflib_turbo.graph.DATASET_DEFAULT_GRAPH_ID` | ثابت |
| `ردفليب_توربو_كومبار_افتراضي_WORK_بودجيت` | `rdflib_turbo.compare.DEFAULT_WORK_BUDGET` | ثابت |
