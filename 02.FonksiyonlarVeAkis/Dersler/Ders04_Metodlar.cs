// ============================================================================
// DERS-04: Metodlar (fonksiyonlar)
// ============================================================================
// Öğrenme hedefleri:
//   • Parametre ve dönüş değeri
//   • Varsayılan parametre (default)
//   • Method overloading — aynı isim, farklı imza
//   • try / catch ile basit hata yakalama
// ============================================================================

namespace FonksiyonlarVeAkis.Dersler;

public static class Ders04_Metodlar
{
    public static void Calistir()
    {
        Console.WriteLine(">>> DERS-04: Metodlar");
        Console.WriteLine();

        Console.WriteLine(FormatlaMesaj("Merhaba stajyer"));
        Console.WriteLine(FormatlaMesaj("Önemli duyuru", onemli: true));
        Console.WriteLine($"Toplam: {Topla(3, 7)}");
        Console.WriteLine($"Üç sayı toplamı: {Topla(1, 2, 3)}");

        try
        {
            int sonuc = Bol(10, 2);
            Console.WriteLine(sonuc);


            while (true) 
            {
                Console.WriteLine("hayat");
            }
        }
        catch (DivideByZeroException ex)
        {
            Console.WriteLine($"Hata yakalandı: {ex.Message}");
        }
    }

  /// <summary>Mesajı konsola uygun formatta döndürür.</summary>
    public static string FormatlaMesaj(string mesaj, bool onemli = false)
    {
        return onemli ? $"!!! {mesaj.ToUpper()} !!!" : $"→ {mesaj}";
    }

    public static int Topla(int a, int b) => a + b;

    public static int Topla(int a, int b, int c) => a + b + c;

    public static int Bol(int pay, int payda)
    {
        if (payda == 0)
            throw new DivideByZeroException("Payda sıfır olamaz.");
        return pay / payda;
    }
}
