# Nasıl çalıştırılır?

## Visual Studio 2022

1. `StajyerDotNetRehberi.sln` açın.
2. Solution Explorer'da çalıştırmak istediğiniz projeye sağ tıklayın → **Set as Startup Project**.
3. **F5** (Debug) veya **Ctrl+F5** (Debug olmadan).

`04.MiniWebApi` için tarayıcıda Swagger açılır. Açılmazsa adres çubuğuna `/swagger` ekleyin.

## Komut satırı

Solution klasöründe:

```bash
dotnet restore
dotnet build
dotnet run --project 01.TemelCSharp
```

## Sorun giderme

| Sorun | Çözüm |
|--------|--------|
| SDK bulunamadı | `dotnet --list-sdks` — 8.0.x yüklü olmalı |
| HTTPS sertifika uyarısı | `dotnet dev-certs https --trust` |
| Port meşgul | `launchSettings.json` içinde portu değiştirin |

## İlk kez GitHub'dan indiren stajyer

1. Repo'yu clone edin.
2. `dotnet restore`
3. Sırayla 01 → 04 projelerini çalıştırın.
4. `04` için Swagger'da `GET /api/health` deneyin.
