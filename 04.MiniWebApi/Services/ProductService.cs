using AutoMapper;
using MiniWebApi.Dtos;
using MiniWebApi.Interfaces;
using MiniWebApi.Models;

namespace MiniWebApi.Services;

/// <summary>
/// Scoped iş mantığı servisi — her HTTP isteğinde yeni instance (tipik pattern).
/// </summary>
public class ProductService : IProductService
{
    private readonly IProductRepository _repository;
    private readonly IMapper _mapper;

    public ProductService(IProductRepository repository, IMapper mapper)
    {
        _repository = repository;
        _mapper = mapper;
    }

    public IReadOnlyList<ProductDto> GetAll()
        => _mapper.Map<List<ProductDto>>(_repository.GetAll());

    public ProductDto? GetById(int id)
    {
        var product = _repository.GetById(id);
        return product is null ? null : _mapper.Map<ProductDto>(product);
    }

    public ProductDto Create(CreateProductRequest request)
    {
        var entity = _mapper.Map<Product>(request);
        var saved = _repository.Add(entity);
        return _mapper.Map<ProductDto>(saved);
    }
}
