using MiniWebApi.Interfaces;

namespace MiniWebApi.Services;

public abstract class LifetimeInfoBase : ILifetimeInfo
{
    protected LifetimeInfoBase(string lifetimeName)
    {
        InstanceId = Guid.NewGuid();
        CreatedAt = DateTime.UtcNow;
        LifetimeName = lifetimeName;
    }

    public Guid InstanceId { get; }
    public DateTime CreatedAt { get; }
    public string LifetimeName { get; }
}

public class SingletonLifetimeService : LifetimeInfoBase, ISingletonLifetimeService
{
    public SingletonLifetimeService() : base("Singleton") { }
}

public class ScopedLifetimeService : LifetimeInfoBase, IScopedLifetimeService
{
    public ScopedLifetimeService() : base("Scoped") { }
}

public class TransientLifetimeService : LifetimeInfoBase, ITransientLifetimeService
{
    public TransientLifetimeService() : base("Transient") { }
}
