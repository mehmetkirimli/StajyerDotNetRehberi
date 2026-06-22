// ============================================================================
// OopController — INotifier demo (03.OopVeYapilar ile karşılaştırın)
// ============================================================================
// 03'te: INotifier notifier = new EmailNotifier();  → elle new
// 04'te: constructor'a INotifier gelir              → DI container verir
//
// İki endpoint bilinçli olarak farklı inject eder:
//   /bildirim     → INotifier  (varsayılan kanal — Program.cs'te EmailNotifier kayıtlı)
//   /bildirim-sms → SmsNotifier (her zaman SMS — concrete tip ile zorunlu seçim)
//
// EmailNotifier burada görünmez; INotifier isteyince container EmailNotifier üretir.
// Ödev: Program.cs'te INotifier kaydını SmsNotifier yapın → /bildirim SMS döner.
// ============================================================================

using Microsoft.AspNetCore.Mvc;
using MiniWebApi.Interfaces;
using MiniWebApi.Services;

namespace MiniWebApi.Controllers;

[ApiController]
[Route("api/ders/oop")]
[Tags("Ders — OOP")]
public class OopController : ControllerBase
{
    // INotifier = sözleşme. Gerçek sınıf Program.cs'teki AddScoped<INotifier, ...> ile belirlenir.
    private readonly INotifier _notifier;

    // SmsNotifier = somut sınıf. Aynı anda hem varsayılan kanal hem SMS istendiğinde kullanılır.
    private readonly SmsNotifier _sms;

    public OopController(INotifier notifier, SmsNotifier sms)
    {
        _notifier = notifier;
        _sms = sms;
    }

    /// <summary>Varsayılan bildirim kanalı (şu an E-posta — INotifier → EmailNotifier kaydı)</summary>
    [HttpGet("bildirim")]
    public IActionResult Bildirim()
    {
        var mesaj = _notifier.Gonder("Swagger üzerinden test mesajı");
        return Ok(new { _notifier.KanalAdi, mesaj });
    }

    /// <summary>SMS kanalı — INotifier değil, doğrudan SmsNotifier inject edildi</summary>
    [HttpGet("bildirim-sms")]
    public IActionResult BildirimSms()
    {
        var mesaj = _sms.Gonder("SMS kanalı demo");
        return Ok(new { _sms.KanalAdi, mesaj });
    }
}
