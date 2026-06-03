namespace MiniWebApi.Interfaces;

public interface INotifier
{
    string KanalAdi { get; }
    string Gonder(string mesaj);
}
