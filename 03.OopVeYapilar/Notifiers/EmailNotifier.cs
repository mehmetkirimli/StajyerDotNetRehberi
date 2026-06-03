using OopVeYapilar.Interfaces;

namespace OopVeYapilar.Notifiers;

public class EmailNotifier : INotifier
{
    public string KanalAdi => "E-posta";

    public string Gonder(string mesaj)
        => $"[EMAIL] {mesaj}";
}
