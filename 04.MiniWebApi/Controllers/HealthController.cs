using Microsoft.AspNetCore.Mvc;

namespace MiniWebApi.Controllers;

[ApiController]
[Route("api/health")]
[Tags("Sağlık")]
public class HealthController : ControllerBase
{
    private readonly IConfiguration _config;

    public HealthController(IConfiguration config)
    {
        _config = config;
    }

    /// <summary>API çalışıyor mu kontrol eder</summary>
    [HttpGet]
    public IActionResult Get()
    {
        return Ok(new
        {
            durum = "Ayakta",
            uygulama = _config["Uygulama:Ad"],
            versiyon = _config["Uygulama:Versiyon"],
            zaman = DateTime.Now
        });
    }
}
