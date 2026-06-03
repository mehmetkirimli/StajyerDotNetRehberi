namespace MiniWebApi.Interfaces;

/// <summary>DI lifetime demo — her interface farklı lifetime ile kayıtlı.</summary>
public interface ISingletonLifetimeService : ILifetimeInfo { }

public interface IScopedLifetimeService : ILifetimeInfo { }

public interface ITransientLifetimeService : ILifetimeInfo { }

public interface ILifetimeInfo
{
    Guid InstanceId { get; }
    DateTime CreatedAt { get; }
    string LifetimeName { get; }
}
