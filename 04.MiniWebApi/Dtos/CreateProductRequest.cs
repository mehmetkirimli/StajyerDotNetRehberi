namespace MiniWebApi.Dtos;

/// <summary>POST isteği gövdesi — kullanıcıdan gelen veri.</summary>
public class CreateProductRequest
{
    public string Name { get; set; } = string.Empty;
    public decimal Price { get; set; }
}
