using MiniWebApi.Interfaces;

namespace MiniWebApi.Services;

public class EmailNotifier : INotifier
{
    private readonly ILogger<EmailNotifier> _logger;

    public EmailNotifier(ILogger<EmailNotifier> logger)
    {
        _logger = logger;
        _logger.LogInformation("EmailNotifier oluşturuldu (Scoped/Transient ise istek veya çözüm başına)");
    }

    public string KanalAdi => "E-posta";

    public string Gonder(string mesaj) => $"[EMAIL] {mesaj}";
}
