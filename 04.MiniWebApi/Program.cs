// ============================================================================
// 04.MiniWebApi — Program.cs (uygulama giriş noktası)
// ============================================================================
// Bu dosya .NET web uygulamasının kalbidir. Sıra genelde şöyledir:
//   1) WebApplication.CreateBuilder → servisleri ve yapılandırmayı hazırla
//   2) builder.Services → DI kayıtları (Singleton / Scoped / Transient)
//   3) var app = builder.Build() → uygulamayı oluştur
//   4) Middleware pipeline (Swagger, HTTPS vb.)
//   5) app.MapGet / MapGroup → endpoint'ler (Minimal API)
//   6) app.Run() → sunucuyu başlat
// ============================================================================

using MiniWebApi.Endpoints;
using MiniWebApi.Interfaces;
using MiniWebApi.Mapping;
using MiniWebApi.Services;

// ===== BÖLÜM 1: Builder — host ve servis altyapısı =====
var builder = WebApplication.CreateBuilder(args);

// ===== BÖLÜM 2: Servis kayıtları (Dependency Injection) =====
//
// Lifetime özet:
//   Singleton  → Uygulama boyunca tek instance (paylaşılan cache, config)
//   Scoped     → Her HTTP isteği için bir instance (tipik iş mantığı)
//   Transient  → Her çözümde yeni instance (hafif, stateless yardımcılar)
//
// Stajyer notu: Aynı interface'e farklı sınıflar bağlanabilir;
// burada bildirim için Email varsayılan kayıt olarak kullanılıyor.

builder.Services.AddSingleton<IProductRepository, InMemoryProductRepository>();

builder.Services.AddScoped<IProductService, ProductService>();
builder.Services.AddScoped<INotifier, EmailNotifier>();
builder.Services.AddScoped<SmsNotifier>();

// Lifecycle demo servisleri — her biri farklı lifetime
builder.Services.AddSingleton<ISingletonLifetimeService, SingletonLifetimeService>();
builder.Services.AddScoped<IScopedLifetimeService, ScopedLifetimeService>();
builder.Services.AddTransient<ITransientLifetimeService, TransientLifetimeService>();

// AutoMapper — Profile sınıflarını tarar
builder.Services.AddAutoMapper(typeof(ProductProfile));

builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen(options =>
{
    options.SwaggerDoc("v1", new() { Title = "Stajyer .NET Rehberi API", Version = "v1" });
});

// ===== BÖLÜM 3: Uygulamayı derle =====
var app = builder.Build();

// ===== BÖLÜM 4: Middleware pipeline (istek işleme hattı) =====
if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI(options =>
    {
        options.SwaggerEndpoint("/swagger/v1/swagger.json", "Stajyer API v1");
    });
}

app.UseHttpsRedirection();

// ===== BÖLÜM 5: Endpoint'ler =====
app.MapGet("/", () => Results.Redirect("/swagger"))
    .ExcludeFromDescription();

app.MapHealthEndpoints();
app.MapOopEndpoints();
app.MapDiEndpoints();
app.MapProductEndpoints();

// ===== BÖLÜM 6: Sunucuyu çalıştır =====
app.Run();
