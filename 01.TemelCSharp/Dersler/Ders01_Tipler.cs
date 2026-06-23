// ============================================================================
// DERS-01: Temel veri tipleri
// ============================================================================
// Öğrenme hedefleri:
//   • int, string, bool, decimal gibi temel tipler
//   • var ile tip çıkarımı (derleyici tipi tahmin eder)
//   • Nullable tipler (int?, string?) — değer olmayabilir
// ============================================================================

namespace TemelCSharp.Dersler;

public static class Ders01_Tipler
{
    public static void Calistir()
    {
        Console.WriteLine(">>> DERS-01: Temel Veri Tipleri");
        Console.WriteLine();

        // Açık tip belirtme — okunabilirlik için tercih edilir

        // int y = null ;   // hata verir  
        // int? xy = null; //  Nullable int (değer atanmamış olabilir)

        //Bu derste int, string, bool ve decimal tiplerini göreceğiz.

        int yas = 22;
        string ad = "Ayşe";
        bool aktifMi = true;
        decimal maas = 18500.50m; // m suffix: decimal için zorunlu

        // var: sağ taraftaki ifadeden tip çıkarılır (yas ile aynı: int)
        var stajGunSayisi = 10;

        Console.WriteLine($"Ad: {ad}, Yaş: {yas}, Aktif: {aktifMi}");
        Console.WriteLine($"Maaş (decimal): {maas:C}");
        Console.WriteLine($"Staj gün sayısı (var & int): {stajGunSayisi}");

        // Nullable — değer atanmamış olabilir
        int? opsiyonelNot = null;
        //opsiyonelNot = 85;
        Console.WriteLine($"Nullable(OLABİLİR DE OLMAYABİLİR DE) not: {(opsiyonelNot.HasValue ? opsiyonelNot.Value : "henüz girilmedi")}");

        // Sabit (const) — derleme zamanında bilinen, değişmez değer
        const string ProjeAdi = "StajyerDotNetRehberi";
        Console.WriteLine($"Proje: {ProjeAdi}");
    }
}
