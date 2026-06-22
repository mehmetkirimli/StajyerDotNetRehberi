using Microsoft.AspNetCore.Mvc;

namespace MiniWebApi.Controllers;

[ApiController]
public class HomeController : ControllerBase
{
    [HttpGet("/")]
    [ApiExplorerSettings(IgnoreApi = true)]
    public IActionResult Index() => Redirect("/swagger");
}
