using Microsoft.AspNetCore.Mvc;
using MiniWebApi.Dtos;
using MiniWebApi.Interfaces;

namespace MiniWebApi.Controllers;

[ApiController]
[Route("api/products")]
[Tags("Ürünler — AutoMapper + Scoped servis")]
public class ProductsController : ControllerBase
{
    private readonly IProductService _productService;

    public ProductsController(IProductService productService)
    {
        _productService = productService;
    }

    /// <summary>Tüm ürünler (Product → ProductDto AutoMapper ile)</summary>
    [HttpGet]
    public IActionResult GetAll() => Ok(_productService.GetAll());

    /// <summary>Tek ürün</summary>
    [HttpGet("{id:int}")]
    public IActionResult GetById(int id)
    {
        var product = _productService.GetById(id);
        return product is null ? NotFound() : Ok(product);
    }

    /// <summary>Yeni ürün ekle (in-memory liste)</summary>
    [HttpPost]
    public IActionResult Create([FromBody] CreateProductRequest request)
    {
        if (string.IsNullOrWhiteSpace(request.Name))
            return BadRequest(new { hata = "Ürün adı zorunlu." });

        var created = _productService.Create(request);
        return CreatedAtAction(nameof(GetById), new { id = created.Id }, created);
    }
}
