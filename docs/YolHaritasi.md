# Yol haritası

Kendi başınıza tekrar ederken bu sırayı izleyin.

## 01.TemelCSharp

- `Dersler/Ders01_Tipler.cs` — int, string, bool, decimal, var, nullable
- `Dersler/Ders02_Kosullar.cs` — if, switch expression
- `Dersler/Ders03_Donguler.cs` — for, foreach

**Kontrol sorusu:** `int?` ile `int` arasındaki fark nedir?

## 02.FonksiyonlarVeAkis

- `Dersler/Ders04_Metodlar.cs` — parametre, overload, try/catch
- `Servisler/MesajServisi.cs` — domain'e giriş

**Kontrol sorusu:** `static` metod ne zaman kullanılır?

## 03.OopVeYapilar

- `Interfaces/INotifier.cs` — sözleşme
- `Notifiers/` — implementasyonlar
- `Models/Product.cs` — encapsulation
- `Dersler/Ders05_Oop.cs` — `new` ile elle bağlama
- `Dersler/Ders06_Koleksiyonlar.cs` — `List<INotifier>`

**Kontrol sorusu:** Neden `List<EmailNotifier>` yerine `List<INotifier>`?

## 04.MiniWebApi

1. `Program.cs` — bölüm bölüm okuyun (Builder → DI → Pipeline → Controllers)
2. `Services/` — kayıtların karşılığı
3. Swagger → `api/ders/di/*` endpoint'lerini art arda çağırın
4. `Mapping/ProductProfile.cs` — AutoMapper

**Kontrol sorusu:** Repository neden Singleton, ProductService neden Scoped?

## Sonraki adımlar (bu repo dışı)

- Entity Framework Core
- JWT Authentication
- xUnit ile test
