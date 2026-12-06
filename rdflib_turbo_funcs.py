"""مولّد تلقائياً — مكتبة rdflib_turbo لـ APL.

مكتبة rdflib_turbo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rdflib_turbo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RDFLIB_TURBO_FUNCS = {
    "ردفليب_توربو_جراف_RDF_ليب_ستور": "rdflib_turbo.graph.RDFLibStore",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_أضف": "rdflib_turbo.graph.RDFLibStore.add",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_أضف_جراف": "rdflib_turbo.graph.RDFLibStore.add_graph",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_أغلق": "rdflib_turbo.graph.RDFLibStore.close",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_احذف": "rdflib_turbo.graph.RDFLibStore.remove",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_احذف_جراف": "rdflib_turbo.graph.RDFLibStore.remove_graph",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_افتراضي_جراف": "rdflib_turbo.graph.RDFLibStore.default_graph",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_بريفيكس": "rdflib_turbo.graph.RDFLibStore.prefix",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_بيند": "rdflib_turbo.graph.RDFLibStore.bind",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_تريبليس": "rdflib_turbo.graph.RDFLibStore.triples",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_حدّث": "rdflib_turbo.graph.RDFLibStore.update",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_رولباك": "rdflib_turbo.graph.RDFLibStore.rollback",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_كوميت": "rdflib_turbo.graph.RDFLibStore.commit",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_كونتيكستس": "rdflib_turbo.graph.RDFLibStore.contexts",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_كويري": "rdflib_turbo.graph.RDFLibStore.query",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_ناميسباسيس": "rdflib_turbo.graph.RDFLibStore.namespaces",
    "ردفليب_توربو_جراف_RDF_ليب_ستور_ناميسباك": "rdflib_turbo.graph.RDFLibStore.namespace",
    "ردفليب_توربو_جراف_جراف": "rdflib_turbo.graph.Graph",
    "ردفليب_توربو_جراف_جراف_بارس": "rdflib_turbo.graph.Graph.parse",
    "ردفليب_توربو_جراف_جراف_ترانساكتيون": "rdflib_turbo.graph.Graph.transaction",
    "ردفليب_توربو_جراف_جراف_حدّث": "rdflib_turbo.graph.Graph.update",
    "ردفليب_توربو_جراف_جراف_كويري": "rdflib_turbo.graph.Graph.query",
    "ردفليب_توربو_جراف_ستور_داتاسيت": "rdflib_turbo.graph.StoreDataset",
    "ردفليب_توربو_جراف_ستور_داتاسيت_إلى_ردفليب": "rdflib_turbo.graph.StoreDataset.to_rdflib",
    "ردفليب_توربو_جراف_ستور_داتاسيت_بارس": "rdflib_turbo.graph.StoreDataset.parse",
    "ردفليب_توربو_جراف_ستور_داتاسيت_ترانساكتيون": "rdflib_turbo.graph.StoreDataset.transaction",
    "ردفليب_توربو_جراف_ستور_داتاسيت_جراف": "rdflib_turbo.graph.StoreDataset.graph",
    "ردفليب_توربو_جراف_ستور_داتاسيت_جلب_كونتيكست": "rdflib_turbo.graph.StoreDataset.get_context",
    "ردفليب_توربو_جراف_ستور_داتاسيت_حدّث": "rdflib_turbo.graph.StoreDataset.update",
    "ردفليب_توربو_جراف_ستور_داتاسيت_فروم_ردفليب": "rdflib_turbo.graph.StoreDataset.from_rdflib",
    "ردفليب_توربو_جراف_ستور_داتاسيت_كوادس": "rdflib_turbo.graph.StoreDataset.quads",
    "ردفليب_توربو_جراف_ستور_داتاسيت_كويري": "rdflib_turbo.graph.StoreDataset.query",
    "ردفليب_توربو_جراف_ستور_داتاسيت_ينفير_فرق": "rdflib_turbo.graph.StoreDataset.infer_delta",
    "ردفليب_توربو_ستور_ترانساكتيون": "rdflib_turbo.store.Transaction",
    "ردفليب_توربو_ستور_ترانساكتيون_حدّث": "rdflib_turbo.store.Transaction.update",
    "ردفليب_توربو_ستور_ستور": "rdflib_turbo.store.Store",
    "ردفليب_توربو_ستور_ستور_أغلق": "rdflib_turbo.store.Store.close",
    "ردفليب_توربو_ستور_ستور_ترانساكتيون": "rdflib_turbo.store.Store.transaction",
    "ردفليب_توربو_ستور_ستور_حدّث": "rdflib_turbo.store.Store.update",
    "ردفليب_توربو_ستور_فاليداتيون_خطأ": "rdflib_turbo.store.ValidationError",
    "ردفليب_توربو_ستور_ينفيرينك_وبيراتيونس": "rdflib_turbo.store.InferenceOperations",
    "ردفليب_توربو_ستور_ينفيرينك_وبيراتيونس_ينفير": "rdflib_turbo.store.InferenceOperations.infer",
    "ردفليب_توربو_كومبار_إلى_كانونيكال_جراف": "rdflib_turbo.compare.to_canonical_graph",
    "ردفليب_توربو_كومبار_جراف_ديف": "rdflib_turbo.compare.graph_diff",
    "ردفليب_توربو_كومبار_يسومورفيك": "rdflib_turbo.compare.isomorphic",
}

RDFLIB_TURBO_CONSTS = {
    "ردفليب_توربو_TYPE_تشيكينج": "rdflib_turbo.TYPE_CHECKING",
    "ردفليب_توربو_جراف_داتاسيت_افتراضي_GRAPH_ID": "rdflib_turbo.graph.DATASET_DEFAULT_GRAPH_ID",
    "ردفليب_توربو_كومبار_افتراضي_WORK_بودجيت": "rdflib_turbo.compare.DEFAULT_WORK_BUDGET",
}

IMPORT_MODULES = ['rdflib_turbo', 'rdflib_turbo.compare', 'rdflib_turbo.graph', 'rdflib_turbo.store']
IMPORT_CHECK = r"(?<![\w.])(?:rdflib_turbo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RDFLIB_TURBO_HELP = [
    "# rdflib_turbo - مكتبة rdflib_turbo للغة APL",
]

_RDFLIB_TURBO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rdflib_turbo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RDFLIB_TURBO_CONSTS:
        return RDFLIB_TURBO_CONSTS[word]
    if word in RDFLIB_TURBO_FUNCS:
        return RDFLIB_TURBO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RDFLIB_TURBO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RDFLIB_TURBO_TOKEN.sub(_rdflib_turbo_replace, text)
