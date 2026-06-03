// ============================================================================
// DERS-03: Döngüler (for / foreach)
// ============================================================================
// Öğrenme hedefleri:
//   • for döngüsü — sayı bilinen tekrarlar
//   • foreach — koleksiyon üzerinde gezinme
// ============================================================================

namespace TemelCSharp.Dersler;

public static class Ders03_Donguler
{
    public static void Calistir()
    {
        Console.WriteLine(">>> DERS-03: Döngüler");
        Console.WriteLine();

        Console.Write("for ile 1-5: ");
        for (int i = 1; i <= 5; i++)
            Console.Write($"{i} ");

        Console.WriteLine();

        string[] teknolojiler = ["C#", ".NET", "Visual Studio", "Git"];
        Console.Write("foreach ile liste: ");
        foreach (var tech in teknolojiler)
            Console.Write($"[{tech}] ");

        Console.WriteLine();
    }
}
