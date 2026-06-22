// ============================================================================
// 04.MiniWebApi — Program.cs (uygulama giriş noktası)
// ============================================================================
// Bu dosya .NET web uygulamasının kalbidir. Sıra genelde şöyledir:
//   1) WebApplication.CreateBuilder → servisleri ve yapılandırmayı hazırla
//   2) builder.Services → DI kayıtları (Singleton / Scoped / Transient)
//   3) var app = builder.Build() → uygulamayı oluştur
//   4) Middleware pipeline (Swagger, HTTPS vb.)
//   5) app.MapControllers() → Controller tabanlı API route'ları
//   6) app.Run() → sunucuyu başlat
// ============================================================================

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

// --- Bildirim servisleri (OopController demo) ---
// INotifier isteyen her yere varsayılan olarak EmailNotifier gider.
// EmailNotifier'ı controller'da yazmıyoruz; interface üzerinden çalışıyoruz (gevşek bağlılık).
builder.Services.AddScoped<INotifier, EmailNotifier>();

// SmsNotifier ayrıca somut tip olarak da kayıtlı — /api/ders/oop/bildirim-sms bunu kullanır.
// Aynı interface'in iki implementasyonunu aynı anda kullanmak için concrete inject gerekir.
builder.Services.AddScoped<SmsNotifier>();

// Lifecycle demo servisleri — her biri farklı lifetime
builder.Services.AddSingleton<ISingletonLifetimeService, SingletonLifetimeService>();
builder.Services.AddScoped<IScopedLifetimeService, ScopedLifetimeService>();
builder.Services.AddTransient<ITransientLifetimeService, TransientLifetimeService>();

// AutoMapper — Profile sınıflarını tarar
builder.Services.AddAutoMapper(typeof(ProductProfile));

builder.Services.AddControllers();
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

// ===== BÖLÜM 5: Controller'lar =====
app.MapControllers();

// ===== BÖLÜM 6: Sunucuyu çalıştır =====
app.Run();
