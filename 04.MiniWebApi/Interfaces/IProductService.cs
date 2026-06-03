using MiniWebApi.Dtos;

namespace MiniWebApi.Interfaces;

public interface IProductService
{
    IReadOnlyList<ProductDto> GetAll();
    ProductDto? GetById(int id);
    ProductDto Create(CreateProductRequest request);
}
