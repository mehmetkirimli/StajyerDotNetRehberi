namespace MiniWebApi.Dtos;

/// <summary>
/// DTO (Data Transfer Object): API'den dışarıya veri taşırken kullanılan sade model.
/// Domain Product'tan ayrı tutulur — istemciye gereksiz alan sızdırmayız.
/// </summary>
public class ProductDto
{
    public int Id { get; set; }
    public string Name { get; set; } = string.Empty;
    public decimal Price { get; set; }
    public string PriceFormatted { get; set; } = string.Empty;
}
