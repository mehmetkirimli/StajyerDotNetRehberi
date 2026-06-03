namespace MiniWebApi.Endpoints;

public static class HealthEndpoints
{
    public static void MapHealthEndpoints(this WebApplication app)
    {
        app.MapGet("/api/health", (IConfiguration config) =>
        {
            return Results.Ok(new
            {
                durum = "Ayakta",
                uygulama = config["Uygulama:Ad"],
                versiyon = config["Uygulama:Versiyon"],
                zaman = DateTime.Now
            });
        })
        .WithTags("Sağlık")
        .WithSummary("API çalışıyor mu kontrol eder");
    }
}
