// ============================================================================
// DERS-06: List<T> ve interface koleksiyonu
// ============================================================================
// Öğrenme hedefleri:
//   • List<T> ile dinamik liste
//   • Interface tipinde liste — polymorphism ile döngü
// ============================================================================

using OopVeYapilar.Interfaces;
using OopVeYapilar.Notifiers;

namespace OopVeYapilar.Dersler;

public static class Ders06_Koleksiyonlar
{
    public static void Calistir()
    {
        Console.WriteLine(">>> DERS-06: List ve interface koleksiyonu");
        Console.WriteLine();

        List<INotifier> notifierlar =
        [
            new EmailNotifier(),
            new SmsNotifier()
        ];

        string mesaj = "Eğitim yarın 09:00'da başlıyor.";

        foreach (var notifier in notifierlar)
        {
            Console.WriteLine($"{notifier.KanalAdi}: {notifier.Gonder(mesaj)}");
        }
    }
}
