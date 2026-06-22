using Microsoft.AspNetCore.Mvc;
using MiniWebApi.Interfaces;

namespace MiniWebApi.Controllers;

[ApiController]
[Route("api/ders/di")]
[Tags("Ders — Dependency Injection")]
public class DiController : ControllerBase
{
    private readonly ISingletonLifetimeService _singleton;
    private readonly IScopedLifetimeService _scoped;
    private readonly ITransientLifetimeService _transient;
    private readonly IServiceProvider _serviceProvider;

    public DiController(
        ISingletonLifetimeService singleton,
        IScopedLifetimeService scoped,
        ITransientLifetimeService transient,
        IServiceProvider serviceProvider)
    {
        _singleton = singleton;
        _scoped = scoped;
        _transient = transient;
        _serviceProvider = serviceProvider;
    }

    /// <summary>Singleton — uygulama açıkken aynı InstanceId</summary>
    [HttpGet("singleton")]
    public IActionResult Singleton() => Ok(ToResponse(_singleton));

    /// <summary>Scoped — aynı HTTP isteğinde aynı InstanceId</summary>
    [HttpGet("scoped")]
    public IActionResult Scoped() => Ok(ToResponse(_scoped));

    /// <summary>Transient — her controller çağrısında yeni InstanceId</summary>
    [HttpGet("transient")]
    public IActionResult Transient() => Ok(ToResponse(_transient));

    /// <summary>Scoped kanıtı: ayniInstance true olmalı</summary>
    [HttpGet("scoped-ayni-istek")]
    public IActionResult ScopedAyniIstek()
    {
        var birinci = _serviceProvider.GetRequiredService<IScopedLifetimeService>();
        var ikinci = _serviceProvider.GetRequiredService<IScopedLifetimeService>();

        return Ok(new
        {
            aciklama = "Aynı HTTP isteğinde iki Scoped çözümleme",
            birinciId = birinci.InstanceId,
            ikinciId = ikinci.InstanceId,
            ayniInstance = birinci.InstanceId == ikinci.InstanceId
        });
    }

    /// <summary>Üç lifetime yan yana</summary>
    [HttpGet("karsilastir")]
    public IActionResult Karsilastir()
    {
        return Ok(new
        {
            singleton = ToResponse(_singleton),
            scoped = ToResponse(_scoped),
            transient = ToResponse(_transient),
            ipucu = "Bu endpoint'i art arda çağırın; singleton id sabit kalır."
        });
    }

    private static object ToResponse(ILifetimeInfo svc) => new
    {
        svc.LifetimeName,
        svc.InstanceId,
        svc.CreatedAt
    };
}
