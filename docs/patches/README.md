# RDF4J Windows Test Düzeltmeleri

Bu yama, RDF4J'nin shacl-repairs dalındaki aşağıdaki kaynak kod
sürümü üzerinde hazırlanmıştır:

e4586affece3388cc047b6a7cb033b0b59746d79

## Değişiklikler

- ZipUtilTest: Açılan ZIP dosyalarının test sonunda kapatılması.
- EvaluationStrategyTest: Her testten sonra RepositoryManager'ın kapatılması.
- AbstractShaclTest: Kaynak yollarındaki Windows ayraçlarının `/` ile değiştirilmesi.

Bu değişiklikler test altyapısına yöneliktir; onarım algoritmasına
yapılmış bir araştırma katkısı değildir.

## Uygulama

Belirtilen RDF4J sürümünün temiz bir kopyasında, depo ana klasöründen:

git apply --check <yama-dosyasının-yolu>
git apply <yama-dosyasının-yolu>

Mevcut çalışma kopyasında düzeltmeler zaten uygulanmıştır;
yama tekrar uygulanmamalıdır.

## Doğrulama Ortamı

- Windows 10
- Eclipse Temurin JDK 21.0.13.1
- Apache Maven 3.10.2
- Java yerel ayarı: en_US

SHACL modülü ve bağımlılıkları aşağıdaki komutla başarıyla derlenmiştir:

mvn -pl core/sail/shacl -am install

Java yerel ayarı ilgili PowerShell oturumunda şöyle ayarlanmıştır:

$env:JAVA_TOOL_OPTIONS = "$env:JAVA_TOOL_OPTIONS -Duser.language=en -Duser.country=US"