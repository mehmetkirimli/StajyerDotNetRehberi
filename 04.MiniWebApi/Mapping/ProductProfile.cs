using AutoMapper;
using MiniWebApi.Dtos;
using MiniWebApi.Models;

namespace MiniWebApi.Mapping;

/// <summary>
/// AutoMapper profili — hangi tip hangi tipe nasıl dönüşür burada tanımlanır.
/// Program.cs'de AddAutoMapper(typeof(ProductProfile)) ile yüklenir.
/// </summary>
public class ProductProfile : Profile
{
    public ProductProfile()
    {
        CreateMap<Product, ProductDto>()
            .ForMember(dest => dest.PriceFormatted,
                opt => opt.MapFrom(src => src.Price.ToString("C")));

        CreateMap<CreateProductRequest, Product>()
            .ForMember(dest => dest.Id, opt => opt.Ignore());
    }
}
