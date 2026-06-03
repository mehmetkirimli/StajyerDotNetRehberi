// ============================================================================
// Domain örneği: Bildirim mesajı hazırlama
// ============================================================================
// Bu sınıftaki static metodlar, 03.OopVeYapilar ve 04.MiniWebApi'deki
// "bildirim" hikâyesiyle aynı bağlamı paylaşır — projeler arası süreklilik.
// ============================================================================

namespace FonksiyonlarVeAkis.Servisler;

public static class MesajServisi
{
    public static void DemoCalistir()
    {
        Console.WriteLine(">>> MesajServisi demo");
        Console.WriteLine();

        string ham = "  sistem bakımı yapılacak  ";
        string temiz = Temizle(ham);
        string dogrulanmis = DogrulaVeFormatla(temiz, minUzunluk: 5);

        Console.WriteLine($"Ham: '{ham}'");
        Console.WriteLine($"Temiz: '{temiz}'");
        Console.WriteLine($"Sonuç: {dogrulanmis}");
    }

    public static string Temizle(string metin)
        => metin.Trim();

    public static string DogrulaVeFormatla(string metin, int minUzunluk)
    {
        if (string.IsNullOrWhiteSpace(metin))
            return "[HATA] Mesaj boş olamaz.";

        if (metin.Length < minUzunluk)
            return $"[HATA] En az {minUzunluk} karakter gerekli.";

        return $"[BİLDİRİM] {metin}";
    }
}
