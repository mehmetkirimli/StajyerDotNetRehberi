// ============================================================================
// DERS-02: Koşullar (if / else / switch)
// ============================================================================
// Öğrenme hedefleri:
//   • if / else if / else ile dallanma
//   • switch expression (modern C# sözdizimi)
// ============================================================================

namespace TemelCSharp.Dersler;

public static class Ders02_Kosullar
{
    public static void Calistir()
    {
        Console.WriteLine(">>> DERS-02: Koşullar");
        Console.WriteLine();

        int puan = 72;

        if (puan >= 90)
            Console.WriteLine("Not: A — Mükemmel");
        else if (puan >= 70)
            Console.WriteLine("Not: B — İyi");
        else if (puan >= 50)
            Console.WriteLine("Not: C — Geçer");
        else
            Console.WriteLine("Not: F — Tekrar çalış");

        // switch expression — değer döndürebilir
        string gun = "Cuma";
        string mesaj = gun switch
        {
            "Pazartesi" or "Salı" => "Hafta başı — toplantı günü",
            "Cuma" => "Hafta sonu yaklaşıyor",
            _ => "Standart iş günü"
        };
        Console.WriteLine($"Gün: {gun} → {mesaj}");
    }
}
