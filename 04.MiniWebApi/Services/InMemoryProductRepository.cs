using MiniWebApi.Interfaces;
using MiniWebApi.Models;

namespace MiniWebApi.Services;

/// <summary>
/// Singleton: Tüm istekler aynı listeyi paylaşır (bellek içi "veritabanı").
/// Uygulama yeniden başlayınca veriler sıfırlanır.
/// </summary>
public class InMemoryProductRepository : IProductRepository
{
    private readonly List<Product> _products =
    [
        new() { Id = 1, Name = "C# Temel Kitap", Price = 199.90m },
        new() { Id = 2, Name = ".NET 8 Rehberi", Price = 249.90m }
    ];

    private int _nextId = 3;

    public IReadOnlyList<Product> GetAll() => _products.AsReadOnly();

    public Product? GetById(int id) => _products.FirstOrDefault(p => p.Id == id);

    public Product Add(Product product)
    {
        product.Id = _nextId++;
        _products.Add(product);
        return product;
    }
}
