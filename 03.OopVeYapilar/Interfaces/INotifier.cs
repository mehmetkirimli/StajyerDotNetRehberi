namespace OopVeYapilar.Interfaces;

/// <summary>
/// Bildirim gönderen tüm sınıfların uyması gereken sözleşme (contract).
/// Interface kullanmak, "nasıl gönderildiğini" çağıran koddan gizler.
/// </summary>
public interface INotifier
{
    string KanalAdi { get; }
    string Gonder(string mesaj);
}
