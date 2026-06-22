using MiniWebApi.Interfaces;

namespace MiniWebApi.Services;

/// <summary>
/// INotifier'ın varsayılan implementasyonu — Program.cs: AddScoped&lt;INotifier, EmailNotifier&gt;
/// OopController'da INotifier inject edildiğinde runtime'da bu sınıf oluşturulur.
/// </summary>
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
