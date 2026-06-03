using TemelCSharp.Dersler;

namespace TemelCSharp;

/// <summary>
/// Tüm ders dosyalarını sırayla çalıştırır.
/// Tek bir dersi denemek için ilgili satırın yorumunu kaldırıp diğerlerini yorumlayabilirsiniz.
/// </summary>
public static class DersCalistirici
{
    public static void TumDersleriCalistir()
    {
        Console.WriteLine("╔══════════════════════════════════════════════════════════╗");
        Console.WriteLine("║  01.TemelCSharp — C# temel tipler ve kontrol akışı       ║");
        Console.WriteLine("╚══════════════════════════════════════════════════════════╝");
        Console.WriteLine();

        Ders01_Tipler.Calistir();
        Console.WriteLine(new string('-', 60));

        Ders02_Kosullar.Calistir();
        Console.WriteLine(new string('-', 60));

        Ders03_Donguler.Calistir();

        Console.WriteLine();
        Console.WriteLine("Tüm dersler tamamlandı. Çıkmak için bir tuşa basın...");
        Console.ReadKey();
    }
}
