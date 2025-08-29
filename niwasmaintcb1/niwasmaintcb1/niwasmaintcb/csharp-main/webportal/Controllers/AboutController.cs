using Microsoft.AspNetCore.Mvc;

namespace webportal.Controllers
{
    public class AboutController : Controller
    {
        public IActionResult Index()
        {
            return View();
        }
    }
}
