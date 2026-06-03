using MiniWebApi.Dtos;
using MiniWebApi.Interfaces;

namespace MiniWebApi.Endpoints;

public static class ProductEndpoints
{
    public static void MapProductEndpoints(this WebApplication app)
    {
        var group = app.MapGroup("/api/products")
            .WithTags("Ürünler — AutoMapper + Scoped servis");

        group.MapGet("/", (IProductService service) =>
            Results.Ok(service.GetAll()))
            .WithSummary("Tüm ürünler (Product → ProductDto AutoMapper ile)");

        group.MapGet("/{id:int}", (int id, IProductService service) =>
        {
            var product = service.GetById(id);
            return product is null ? Results.NotFound() : Results.Ok(product);
        })
        .WithSummary("Tek ürün");

        group.MapPost("/", (CreateProductRequest request, IProductService service) =>
        {
            if (string.IsNullOrWhiteSpace(request.Name))
                return Results.BadRequest(new { hata = "Ürün adı zorunlu." });

            var created = service.Create(request);
            return Results.Created($"/api/products/{created.Id}", created);
        })
        .WithSummary("Yeni ürün ekle (in-memory liste)");
    }
}
