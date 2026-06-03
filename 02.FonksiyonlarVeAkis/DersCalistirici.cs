using FonksiyonlarVeAkis.Dersler;
using FonksiyonlarVeAkis.Servisler;

namespace FonksiyonlarVeAkis;

public static class DersCalistirici
{
    public static void TumDersleriCalistir()
    {
        Console.WriteLine("╔══════════════════════════════════════════════════════════╗");
        Console.WriteLine("║  02.FonksiyonlarVeAkis — Metodlar ve akış                ║");
        Console.WriteLine("╚══════════════════════════════════════════════════════════╝");
        Console.WriteLine();

        Ders04_Metodlar.Calistir();
        Console.WriteLine(new string('-', 60));

        MesajServisi.DemoCalistir();

        Console.WriteLine();
        Console.WriteLine("Tamamlandı. Çıkmak için bir tuşa basın...");
        Console.ReadKey();
    }
}
