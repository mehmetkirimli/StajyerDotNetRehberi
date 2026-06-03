using MiniWebApi.Interfaces;

namespace MiniWebApi.Endpoints;

public static class DiEndpoints
{
    public static void MapDiEndpoints(this WebApplication app)
    {
        var group = app.MapGroup("/api/ders/di")
            .WithTags("Ders — Dependency Injection");

        group.MapGet("/singleton", (ISingletonLifetimeService svc) =>
            Results.Ok(ToResponse(svc)))
            .WithSummary("Singleton — uygulama açıkken aynı InstanceId");

        group.MapGet("/scoped", (IScopedLifetimeService svc) =>
            Results.Ok(ToResponse(svc)))
            .WithSummary("Scoped — aynı HTTP isteğinde aynı InstanceId");

        group.MapGet("/transient", (ITransientLifetimeService svc) =>
            Results.Ok(ToResponse(svc)))
            .WithSummary("Transient — her endpoint çağrısında yeni InstanceId");

        // Aynı istek içinde iki kez Scoped çöz — ID'ler eşit olmalı
        group.MapGet("/scoped-ayni-istek", (IServiceProvider sp) =>
        {
            var birinci = sp.GetRequiredService<IScopedLifetimeService>();
            var ikinci = sp.GetRequiredService<IScopedLifetimeService>();

            return Results.Ok(new
            {
                aciklama = "Aynı HTTP isteğinde iki Scoped çözümleme",
                birinciId = birinci.InstanceId,
                ikinciId = ikinci.InstanceId,
                ayniInstance = birinci.InstanceId == ikinci.InstanceId
            });
        })
        .WithSummary("Scoped kanıtı: ayniInstance true olmalı");

        group.MapGet("/karsilastir", (
            ISingletonLifetimeService singleton,
            IScopedLifetimeService scoped,
            ITransientLifetimeService transient) =>
        {
            return Results.Ok(new
            {
                singleton = ToResponse(singleton),
                scoped = ToResponse(scoped),
                transient = ToResponse(transient),
                ipucu = "Bu endpoint'i art arda çağırın; singleton id sabit kalır."
            });
        })
        .WithSummary("Üç lifetime yan yana");
    }

    private static object ToResponse(ILifetimeInfo svc) => new
    {
        svc.LifetimeName,
        svc.InstanceId,
        svc.CreatedAt
    };
}
