using MiniWebApi.Interfaces;
using MiniWebApi.Services;

namespace MiniWebApi.Endpoints;

public static class OopEndpoints
{
    public static void MapOopEndpoints(this WebApplication app)
    {
        var group = app.MapGroup("/api/ders/oop")
            .WithTags("Ders — OOP");

        // INotifier container'dan gelir (EmailNotifier kayıtlı)
        group.MapGet("/bildirim", (INotifier notifier) =>
        {
            var mesaj = notifier.Gonder("Swagger üzerinden test mesajı");
            return Results.Ok(new { notifier.KanalAdi, mesaj });
        })
        .WithSummary("03.OopVeYapilar'daki INotifier — bu kez DI ile inject edildi");

        // İkinci implementasyonu göstermek için SmsNotifier doğrudan inject
        group.MapGet("/bildirim-sms", (SmsNotifier sms) =>
        {
            var mesaj = sms.Gonder("SMS kanalı demo");
            return Results.Ok(new { sms.KanalAdi, mesaj });
        })
        .WithSummary("SmsNotifier ayrı kayıt — concrete tip ile çözümleme");
    }
}
