# Stajyer .NET Rehberi

C# ve .NET 8 öğrenimi için **4 projeli** örnek solution. Basitten zora: console ile dil temelleri → OOP → Web API (Controller), DI ve AutoMapper.

## Gereksinimler

- [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0)
- Visual Studio 2022 (**ASP.NET and web development** workload)

## Kurulum

```bash
git clone <repo-url>
cd StajyerDotNetRehberi
dotnet restore
```

Visual Studio: `StajyerDotNetRehberi.sln` dosyasını açın.

## Projeler (sırayla)

| # | Proje | Tür | Konu |
|---|--------|-----|------|
| 01 | `01.TemelCSharp` | Console | Tipler, if/switch, döngüler |
| 02 | `02.FonksiyonlarVeAkis` | Console | Metodlar, validasyon |
| 03 | `03.OopVeYapilar` | Console | Class, interface, polymorphism |
| 04 | `04.MiniWebApi` | Web API | Program.cs, Controller'lar, DI, lifecycle, Swagger, AutoMapper |

## Çalıştırma

### Console (01–03)

Solution Explorer → projeye sağ tık → **Set as Startup Project** → **F5**

veya:

```bash
dotnet run --project 01.TemelCSharp
dotnet run --project 02.FonksiyonlarVeAkis
dotnet run --project 03.OopVeYapilar
```

### Web API (04)

```bash
dotnet run --project 04.MiniWebApi
```

Tarayıcı: **https://localhost:7080/swagger** (veya `http://localhost:5080/swagger`)

## 2 günlük eğitim özeti

**Gün 1:** `01` → `02` → `03` (kod dosyalarındaki `DERS-XX` etiketlerini takip edin)

**Gün 2:** `03` tekrar (kısa) → `04` (`Program.cs` + Swagger endpoint'leri)

## Swagger'da denenecek endpoint'ler

- `GET /api/health` — API ayakta mı
- `GET /api/ders/oop/bildirim` — DI ile INotifier
- `GET /api/ders/di/singleton` — lifecycle demo
- `GET /api/ders/di/scoped-ayni-istek` — scoped kanıtı
- `GET /api/products` — AutoMapper + in-memory liste

## Dokümantasyon

- [docs/YolHaritasi.md](docs/YolHaritasi.md)
- [docs/Odevler.md](docs/Odevler.md)
- [docs/NASIL-CALISTIRILIR.md](docs/NASIL-CALISTIRILIR.md)

## Bilinçli olarak yok

Veritabanı, Entity Framework, Docker, MediatR, Authentication.
