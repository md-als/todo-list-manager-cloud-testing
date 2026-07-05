# To-Do List Manager - Cloud Testing & Deployment

FastAPI tabanlı bir görev yönetimi mikroservisini; çok katmanlı testler, container altyapısı, Kubernetes dağıtımı, CI/CD ve gözlemlenebilirlik bileşenleriyle birlikte ele alan eğitim amaçlı takım projesidir.

## Project Purpose / Motivation

Projenin odağı karmaşık bir ürün geliştirmekten çok, küçük ve anlaşılır bir servis üzerinde tekrar üretilebilir bir kalite ve dağıtım hattı kurmaktır. Aynı uygulama davranışı birim, entegrasyon, API smoke, uçtan uca ve performans testleriyle doğrulanır; ardından Docker, Minikube, Helm ve GitOps katmanlarına taşınır.

## Features

- Görev oluşturma, listeleme, tamamlama ve silme
- Görevlere virgülle ayrılmış etiketler ekleme
- Toplam, açık ve tamamlanmış görev istatistikleri
- LocalStack S3 üzerinde dosya eki saklama
- Swagger/OpenAPI arayüzü ve sağlık kontrolü
- Prometheus metrikleri, Grafana panelleri ve OpenTelemetry/Jaeger tracing
- Pytest, Testcontainers, Playwright, Newman ve k6 ile çok katmanlı test yaklaşımı
- Docker Compose, Kubernetes manifestleri, Helm chart ve ArgoCD GitOps tanımı

## Technologies Used

| Alan | Teknolojiler |
| --- | --- |
| Backend | Python 3.11, FastAPI, SQLAlchemy, Jinja2 |
| Veri | SQLite, PostgreSQL, LocalStack S3 |
| Test | Pytest, Factory Boy, Faker, Testcontainers, Playwright |
| API ve performans | Postman, Newman, k6 |
| Container ve dağıtım | Docker, Docker Compose, Kubernetes, Minikube, Helm, ArgoCD |
| Gözlemlenebilirlik | Prometheus, Grafana, OpenTelemetry, Jaeger |
| CI/CD | GitHub Actions |

## System Architecture / Workflow

![Sistem mimarisi](docs/architecture.png)

Temel akış şöyledir:

1. Tarayıcı veya API istemcisi FastAPI servisine istek gönderir.
2. Servis görev ve etiket verisini SQLite ya da PostgreSQL üzerinde saklar.
3. Dosya ekleri yerel geliştirmede LocalStack'in S3 uyumlu servisine yüklenir.
4. Prometheus `/metrics` uç noktasını toplar; Grafana istek oranı, p95 gecikme ve durum kodlarını görselleştirir.
5. OpenTelemetry etkinleştirildiğinde trace verileri Jaeger'a gönderilir.
6. GitHub Actions kalite kontrollerini çalıştırır, Docker imajını doğrular ve Kubernetes manifestlerini dry-run ile denetler.
7. Minikube temel manifestleri, Helm paketlenmiş dağıtımı, ArgoCD ise GitOps senkronizasyonunu temsil eder.

Önemli klasörler:

```text
src/          Uygulama ve web arayüzü
tests/        Unit, integration ve E2E testleri
k8s/          Kubernetes manifestleri
charts/       Helm chart
gitops/       ArgoCD Application tanımı
monitoring/   Prometheus ve Grafana yapılandırmaları
postman/      API smoke test koleksiyonu
perf/         k6 yük testi
```

## Installation

### Gereksinimler

- Python 3.11+
- Docker ve Docker Compose
- Kubernetes dağıtımı için Minikube ve `kubectl`
- İsteğe bağlı: Helm, ArgoCD, Newman ve k6

### Python ile yerel kurulum

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.main:app --reload
```

Linux/macOS:

```bash
source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

Varsayılan yerel çalıştırma `sqlite:///./todos.db` kullanır.

## Docker Usage

Örnek ortam dosyasını kopyalayın ve yalnızca yerel geliştirme için uygun değerler belirleyin:

```powershell
Copy-Item .env.example .env
docker compose up --build -d
docker compose ps
```

Linux/macOS karşılığı:

```bash
cp .env.example .env
docker compose up --build -d
docker compose ps
```

Servisler:

| Servis | Adres |
| --- | --- |
| Uygulama | `http://localhost:8000` |
| Swagger | `http://localhost:8000/docs` |
| Prometheus | `http://localhost:9090` |
| Grafana | `http://localhost:3000` |
| Jaeger | `http://localhost:16686` |
| LocalStack | `http://localhost:4566` |

Ortamı kapatmak için:

```bash
docker compose down
```

## Usage

Swagger arayüzü üzerinden istekleri deneyebilir veya aşağıdaki örneği kullanabilirsiniz:

```bash
curl -X POST "http://localhost:8000/tasks?title=CI%20kontrolü&description=Pipeline%20sonucunu%20incele&tags=ci,test"
curl http://localhost:8000/tasks
```

### API Endpoints

| Method | Endpoint | Açıklama |
| --- | --- | --- |
| `GET` | `/` | Web arayüzü |
| `GET` | `/health` | Sağlık kontrolü |
| `GET` | `/metrics` | Prometheus metrikleri |
| `GET` | `/tasks` | Görevleri listeler |
| `POST` | `/tasks` | Query parametreleriyle görev oluşturur: `title`, `description`, `tags` |
| `PUT` | `/tasks/{task_id}/complete` | Görevi tamamlandı olarak işaretler |
| `DELETE` | `/tasks/{task_id}` | Görevi siler |
| `GET` | `/tasks/stats/overview` | Görev ve etiket istatistiklerini döndürür |
| `POST` | `/tasks/{task_id}/attachment` | En fazla 5 MB dosya eki yükler |

## Testing Process

Test yaklaşımı hızlı birim testlerinden gerçek altyapı ve kullanıcı akışlarına doğru genişler.

```bash
# Unit testleri ve coverage
pytest tests/unit --cov=src

# PostgreSQL Testcontainers entegrasyon testleri (Docker gerekir)
pytest tests/integration -v

# Playwright E2E testleri
playwright install chromium
pytest tests/e2e -v

# Postman/Newman smoke testi (uygulama çalışıyor olmalı)
newman run postman/collection.json

# k6 performans testi (10 VU, 30 saniye, p95 < 500 ms)
k6 run perf/load-test.js
```

Bu paylaşım paketi üzerinde izole bağımlılık ortamında çalıştırılan temel unit test sonucu: **17 passed, toplam coverage %81**. Sonradan eklenen dosya adı ve boyut sınırı güvenlik testleri de ayrıca geçti. Proje raporundaki daha geniş test koşumunda entegrasyon/E2E dahil 18 testin geçtiği ve k6 p95 gecikmesinin test ortamında 40.47 ms olduğu kaydedilmiştir. Performans değerleri donanıma ve çalışma ortamına bağlıdır; garanti olarak değerlendirilmemelidir.

## Kubernetes / Minikube Deployment

```bash
minikube start
minikube image build -t todo-list-manager:latest .
kubectl apply -f k8s/
kubectl rollout status deployment/todo-list-manager
kubectl get pods,svc
minikube service todo-list-manager-service --url
```

Kaynakları kaldırmak için:

```bash
kubectl delete -f k8s/
```

Helm ile alternatif dağıtım:

```bash
helm lint charts/todo-list-manager
helm upgrade --install todo-list-manager charts/todo-list-manager --namespace todo --create-namespace
```

ArgoCD kullanmadan önce `gitops/argocd-application.yaml` içindeki `YOUR_GITHUB_USERNAME` yer tutucusunu kendi GitHub kullanıcı adınızla değiştirin.

## CI/CD Pipeline

`.github/workflows/ci.yml`, `main` dalına yapılan push ve pull request işlemlerinde şu kalite hattını çalıştırır:

1. Python 3.11 ortamı ve bağımlılıkların kurulması
2. Black format kontrolü
3. Playwright Chromium bağımlılıklarının kurulması
4. Pytest ve en az %70 coverage kapısı
5. Docker imajının oluşturulması
6. Minikube kurulumu ve Kubernetes manifestlerinin client-side dry-run kontrolü
7. Uygulama sağlık kontrolü ve Newman smoke testi

Workflow mevcut haliyle bir registry'ye imaj göndermez ve gerçek bir cluster'a otomatik üretim dağıtımı yapmaz; dağıtım adımları doğrulama amaçlıdır.

## Screenshots / Diagrams

Mimari diyagram `docs/architecture.png` altında tutulur. Repo kişisel veri ve gereksiz büyük dosyalardan arındırıldığı için ekip raporu, sunum ve demo videosu public pakete dahil edilmemiştir.

## What I Learned

- Test piramidi, hızlı geri bildirim ile gerçekçi sistem doğrulaması arasında denge kurar.
- LocalStack, gerçek bir AWS hesabı veya gerçek erişim anahtarı kullanmadan S3 davranışını test etmeyi sağlar.
- Docker Compose ve Minikube aynı servisi farklı dağıtım katmanlarında tekrar üretilebilir hale getirir.
- Prometheus/Grafana genel sistem davranışını, OpenTelemetry/Jaeger ise tekil istek akışını görünür kılar.
- Coverage ve smoke test kapılarını CI içine almak, manuel doğrulamaya bağımlılığı azaltır.

## Future Improvements

- Kimlik doğrulama ve rol tabanlı yetkilendirme
- Dosya türü doğrulama, zararlı içerik taraması ve S3 için imzalı URL'ler
- Alembic ile veritabanı migration yönetimi
- Container registry'ye imaj gönderme, imaj tarama ve imzalama
- Ayrı staging/production Helm değerleri ve Kubernetes Secret entegrasyonu
- Bağımlılık güncelleme botu, SAST ve secret scanning
- Kalıcı PostgreSQL/S3 veri hacimleri ve yedekleme stratejisi

## Disclaimer / Ethical Note

Bu proje eğitim ve yerel demo amacıyla hazırlanmıştır. Doğrudan internete veya üretim ortamına açılacak şekilde güvenlik açısından sertleştirilmemiştir. `.env`, gerçek bulut anahtarları, tokenlar, kişisel bilgiler ve veritabanı dökümleri repoya eklenmemelidir. Kaynak koddaki varsayılan `test` AWS değerleri yalnızca LocalStack içindir ve gerçek AWS kimlik bilgisi değildir. Üretim kullanımı öncesinde [SECURITY.md](SECURITY.md) içindeki güvenlik gereksinimleri uygulanmalıdır.

## License

Bu proje [MIT License](LICENSE) ile lisanslanmıştır.
