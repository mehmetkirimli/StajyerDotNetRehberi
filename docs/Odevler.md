# Ödevler

Eğitim sonrası veya evde tekrar için küçük görevler.

## Kolay

1. `01.TemelCSharp` içinde yeni bir `double` örneği ekleyin ve konsola yazdırın.
2. `02.FonksiyonlarVeAkis` — `MesajServisi`'ne maksimum uzunluk kontrolü ekleyin.
3. `03.OopVeYapilar` — `PushNotifier` sınıfı yazın (`INotifier` implement etsin).

## Orta

4. `04.MiniWebApi` — `INotifier` kaydını `SmsNotifier` olacak şekilde değiştirin; Swagger'dan test edin.
5. Yeni ürün POST edin (`POST /api/products`), ardından GET ile listede göründüğünü doğrulayın.
6. `scoped-ayni-istek` endpoint'ini 5 kez çağırın — her çağrıda `ayniInstance: true` olmalı.

## Zor (isteğe bağlı)

7. `ProductProfile`'a `ProductDto` → `Product` ters map ekleyin.
8. `ILogger` kullanarak `ProductService.Create` içine log yazın.
9. Yeni endpoint: hem Email hem SMS ile aynı mesajı gönderen `/api/ders/oop/tum-kanallar`.

## Teslim

Kendi branch'inizde commit atın veya eğitmeninize diff gönderin.
