using OopVeYapilar.Dersler;

namespace OopVeYapilar;

public static class DersCalistirici
{
    public static void TumDersleriCalistir()
    {
        Console.WriteLine("╔══════════════════════════════════════════════════════════╗");
        Console.WriteLine("║  03.OopVeYapilar — Class, interface, polymorphism        ║");
        Console.WriteLine("╚══════════════════════════════════════════════════════════╝");
        Console.WriteLine();

        Ders05_Oop.Calistir();
        Console.WriteLine(new string('-', 60));

        Ders06_Koleksiyonlar.Calistir();

        Console.WriteLine();
        Console.WriteLine("Tamamlandı. Çıkmak için bir tuşa basın...");
        Console.ReadKey();
    }
}
