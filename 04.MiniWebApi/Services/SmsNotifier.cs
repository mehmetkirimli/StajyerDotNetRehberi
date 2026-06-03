using MiniWebApi.Interfaces;

namespace MiniWebApi.Services;

/// <summary>
/// DI container'a kayıtlı ikinci notifier — endpoint'te manuel çözülür (demo).
/// </summary>
public class SmsNotifier : INotifier
{
    public string KanalAdi => "SMS";
    public string Gonder(string mesaj) => $"[SMS] {mesaj}";
}
