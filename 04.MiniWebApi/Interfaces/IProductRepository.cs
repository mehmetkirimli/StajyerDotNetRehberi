using MiniWebApi.Models;

namespace MiniWebApi.Interfaces;

/// <summary>
/// Veri erişim sözleşmesi. Gerçek projede EF ile SQL implementasyonu olur;
/// burada bellek içi (in-memory) liste kullanıyoruz — DB yok.
/// </summary>
public interface IProductRepository
{
    IReadOnlyList<Product> GetAll();
    Product? GetById(int id);
    Product Add(Product product);
}
