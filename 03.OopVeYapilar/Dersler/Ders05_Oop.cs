// ============================================================================
// DERS-05: OOP — Class, interface, polymorphism
// ============================================================================
// Öğrenme hedefleri:
//   • new ile nesne oluşturma (DI yok — bilinçli tercih)
//   • INotifier referansı üzerinden farklı implementasyonlar
//   • Polymorphism: aynı metot çağrısı, farklı davranış
// ============================================================================

using OopVeYapilar.Interfaces;
using OopVeYapilar.Models;
using OopVeYapilar.Notifiers;

namespace OopVeYapilar.Dersler;

public static class Ders05_Oop
{
    public static void Calistir()
    {
        Console.WriteLine(">>> DERS-05: OOP ve polymorphism");
        Console.WriteLine();

        // Elle bağlama — her notifier'ı kendimiz new'liyoruz
        // 04.MiniWebApi'de: builder.Services.AddTransient<INotifier, EmailNotifier>();
        INotifier email = new EmailNotifier();
        INotifier sms = new SmsNotifier();

        Console.WriteLine(email.Gonder("Hoş geldiniz!"));
        Console.WriteLine(sms.Gonder("Hoş geldiniz!"));

        var urun = new Product(1, "Stajyer Rehber Kitabı", 149.90m);
        Console.WriteLine($"Ürün: {urun}");
        urun.FiyatGuncelle(129.90m);
        Console.WriteLine($"İndirim sonrası: {urun}");
    }
}
