using OopVeYapilar.Interfaces;

namespace OopVeYapilar.Notifiers;

public class SmsNotifier : INotifier
{
    public string KanalAdi => "SMS";

    public string Gonder(string mesaj)
        => $"[SMS] {mesaj}";
}
