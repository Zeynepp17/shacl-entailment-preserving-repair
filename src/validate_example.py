from pathlib import Path

from rdflib import Graph
from owlrl import DeductiveClosure, OWLRL_Semantics
from pyshacl import validate


# Projenin ana klasörünü bul.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Somut verileri ve ontoloji tanımlarını ayrı ayrı oku.
data = Graph().parse(
    PROJECT_ROOT / "data/toy/university.ttl",
    format="turtle",
)

ontology = Graph().parse(
    PROJECT_ROOT / "ontologies/university.ttl",
    format="turtle",
)

shapes = Graph().parse(
    PROJECT_ROOT / "rules/university_shapes.ttl",
    format="turtle",
)

print(f"Açık veri üçlüsü sayısı: {len(data)}")

# Orijinal veriyi değiştirmeden birleşik bir çalışma grafı oluştur.
closure = Graph()
for triple in data:
    closure.add(triple)
for triple in ontology:
    closure.add(triple)

# OWL RL kurallarından elde edilen bilgileri çalışma grafına ekle.
DeductiveClosure(OWLRL_Semantics).expand(closure)

# Çıkarımlar zaten hesaplandığı için ek çıkarım çalıştırma.
conforms, report_graph, report_text = validate(
    data_graph=closure,
    shacl_graph=shapes,
    inference="none",
    advanced=False,
)

print(f"SHACL kurallarına uygun mu? {conforms}")
print(report_text)
from rdflib import Namespace, RDF

EX = Namespace("https://example.org/university/")

print(
    "Ders 1 açık veride Course olarak kayıtlı mı?",
    (EX.course1, RDF.type, EX.Course) in data,
)

print(
    "Ders 1 çıkarımlar sonrasında Course mu?",
    (EX.course1, RDF.type, EX.Course) in closure,
)

research_query = """
PREFIX ex: <https://example.org/university/>

SELECT DISTINCT ?student
WHERE {
    ?student ex:enrolledIn ?course .
    ?course a ex:ResearchCourse .
}
"""

print("Araştırma dersine kayıtlı kişiler:")
for row in closure.query(research_query):
    print(row.student)

def evaluate_repair(label, triple_to_delete):
    # Her onarımı aynı başlangıç verisinin ayrı bir kopyasında uygula.
    repaired_data = Graph()
    for triple in data:
        repaired_data.add(triple)

    repaired_data.remove(triple_to_delete)

    # Çıkarımları onarılmış açık veriden yeniden hesapla.
    repaired_closure = Graph()
    for triple in repaired_data:
        repaired_closure.add(triple)
    for triple in ontology:
        repaired_closure.add(triple)

    DeductiveClosure(OWLRL_Semantics).expand(repaired_closure)

    repair_conforms, _, _ = validate(
        data_graph=repaired_closure,
        shacl_graph=shapes,
        inference="none",
        advanced=False,
    )

    answers = {
        row.student
        for row in repaired_closure.query(research_query)
    }

    print(f"\n{label}")
    print("Silinen üçlü:", triple_to_delete)
    print("Değişiklik sayısı: 1")
    print("SHACL kurallarına uygun mu?", repair_conforms)
    print("Araştırma dersi sorgusunda Ali korunuyor mu?", EX.ali in answers)


evaluate_repair(
    "Onarım A — Ders 1 kaydını sil",
    (EX.ali, EX.enrolledIn, EX.course1),
)

evaluate_repair(
    "Onarım B — Ders 2 kaydını sil",
    (EX.ali, EX.enrolledIn, EX.course2),
)