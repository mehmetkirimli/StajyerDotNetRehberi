using Microsoft.AspNetCore.Mvc;
using MiniWebApi.Interfaces;
using MiniWebApi.Services;

namespace MiniWebApi.Controllers;

[ApiController]
[Route("api/ders/oop")]
[Tags("Ders — OOP")]
public class OopController : ControllerBase
{
    private readonly INotifier _notifier;
    private readonly SmsNotifier _sms;

    public OopController(INotifier notifier, SmsNotifier sms)
    {
        _notifier = notifier;
        _sms = sms;
    }

    /// <summary>03.OopVeYapilar'daki INotifier — bu kez DI ile inject edildi</summary>
    [HttpGet("bildirim")]
    public IActionResult Bildirim()
    {
        var mesaj = _notifier.Gonder("Swagger üzerinden test mesajı");
        return Ok(new { _notifier.KanalAdi, mesaj });
    }

    /// <summary>SmsNotifier ayrı kayıt — concrete tip ile çözümleme</summary>
    [HttpGet("bildirim-sms")]
    public IActionResult BildirimSms()
    {
        var mesaj = _sms.Gonder("SMS kanalı demo");
        return Ok(new { _sms.KanalAdi, mesaj });
    }
}
