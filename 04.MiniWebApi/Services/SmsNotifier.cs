using MiniWebApi.Interfaces;

namespace MiniWebApi.Services;

/// <summary>
/// İkinci bildirim kanalı. INotifier varsayılanı değil; OopController'da SmsNotifier olarak ayrı inject edilir.
/// </summary>
public class SmsNotifier : INotifier
{
    public string KanalAdi => "SMS";
    public string Gonder(string mesaj) => $"[SMS] {mesaj}";
}
