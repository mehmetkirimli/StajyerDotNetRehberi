namespace OopVeYapilar.Models;

/// <summary>
/// Encapsulation örneği: fiyat alanı private set ile dışarıdan keyfi değiştirilemez.
/// 04.MiniWebApi'de ProductDto ile API katmanına taşınacak.
/// </summary>
public class Product
{
    public int Id { get; set; }
    public string Name { get; set; } = string.Empty;

    public decimal Price { get; private set; }

    public Product(int id, string name, decimal price)
    {
        Id = id;
        Name = name;
        FiyatGuncelle(price);
    }

    public void FiyatGuncelle(decimal yeniFiyat)
    {
        if (yeniFiyat < 0)
            throw new ArgumentException("Fiyat negatif olamaz.");
        Price = yeniFiyat;
    }

    public override string ToString()
        => $"#{Id} {Name} — {Price:C}";
}
